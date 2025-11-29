import asyncio
import threading
from typing import Dict, List, Callable, Any, Optional
from datetime import datetime, timedelta
from app.services.log_service import LogService

class TaskManager:
    """后台任务管理器"""
    
    def __init__(self, log_service: LogService):
        self.log_service = log_service
        self.tasks: Dict[str, asyncio.Task] = {}
        self.scheduled_tasks: Dict[str, Dict[str, Any]] = {}
        self.running = False
        self.loop = None
        self.thread = None
    
    def start(self):
        """启动任务管理器"""
        if self.running:
            return
        
        self.running = True
        self.thread = threading.Thread(target=self._run_event_loop, daemon=True)
        self.thread.start()
        asyncio.run_coroutine_threadsafe(self.log_service.info("TaskManager", "任务管理器已启动"), self.loop)
    
    def stop(self):
        """停止任务管理器"""
        if not self.running:
            return
        
        self.running = False
        for task in self.tasks.values():
            task.cancel()
        
        if self.loop:
            self.loop.call_soon_threadsafe(self.loop.stop)
        
        if self.thread:
            self.thread.join()
        
        asyncio.run_coroutine_threadsafe(self.log_service.info("TaskManager", "任务管理器已停止"), self.loop)
    
    def _run_event_loop(self):
        """运行事件循环"""
        self.loop = asyncio.new_event_loop()
        asyncio.set_event_loop(self.loop)
        self.loop.run_forever()
    
    def add_task(self, task_id: str, coro) -> bool:
        """添加异步任务"""
        if not self.running:
            asyncio.run_coroutine_threadsafe(self.log_service.warning("TaskManager", "任务管理器未运行"), self.loop)
            return False
        
        if task_id in self.tasks:
            asyncio.run_coroutine_threadsafe(self.log_service.warning("TaskManager", f"任务已存在: {task_id}"), self.loop)
            return False
        
        task = self.loop.create_task(coro)
        self.tasks[task_id] = task
        
        # 添加任务完成回调
        task.add_done_callback(lambda t: self._task_done_callback(task_id, t))
        
        asyncio.run_coroutine_threadsafe(self.log_service.info("TaskManager", f"任务已添加: {task_id}"), self.loop)
        return True
    
    def _task_done_callback(self, task_id: str, task: asyncio.Task):
        """任务完成回调"""
        if task_id in self.tasks:
            del self.tasks[task_id]
        
        try:
            result = task.result()
            asyncio.run_coroutine_threadsafe(
                self.log_service.info("TaskManager", f"任务完成: {task_id}", {"result": str(result)}), 
                self.loop
            )
        except asyncio.CancelledError:
            asyncio.run_coroutine_threadsafe(
                self.log_service.info("TaskManager", f"任务已取消: {task_id}"), 
                self.loop
            )
        except Exception as e:
            asyncio.run_coroutine_threadsafe(
                self.log_service.error("TaskManager", f"任务执行出错: {task_id}", {"error": str(e)}), 
                self.loop
            )
    
    def cancel_task(self, task_id: str) -> bool:
        """取消任务"""
        if task_id not in self.tasks:
            return False
        
        task = self.tasks[task_id]
        task.cancel()
        return True
    
    def get_task_status(self, task_id: str) -> Optional[str]:
        """获取任务状态"""
        if task_id not in self.tasks:
            return None
        
        task = self.tasks[task_id]
        if task.done():
            if task.cancelled():
                return "cancelled"
            else:
                return "completed"
        else:
            return "running"
    
    def schedule_task(self, task_id: str, coro, interval: int, delay: int = 0) -> bool:
        """调度周期性任务"""
        if task_id in self.scheduled_tasks:
            asyncio.run_coroutine_threadsafe(self.log_service.warning("TaskManager", f"调度任务已存在: {task_id}"), self.loop)
            return False
        
        self.scheduled_tasks[task_id] = {
            "coro": coro,
            "interval": interval,
            "delay": delay,
            "next_run": datetime.utcnow() + timedelta(seconds=delay)
        }
        
        # 启动调度器
        self.add_task(f"scheduler_{task_id}", self._scheduler_loop(task_id))
        
        asyncio.run_coroutine_threadsafe(self.log_service.info("TaskManager", f"任务已调度: {task_id}", {
            "interval": interval,
            "delay": delay
        }), self.loop)
        return True
    
    async def _scheduler_loop(self, task_id: str):
        """调度器循环"""
        while self.running and task_id in self.scheduled_tasks:
            try:
                task_info = self.scheduled_tasks[task_id]
                now = datetime.utcnow()
                
                if now >= task_info["next_run"]:
                    # 执行任务
                    await task_info["coro"]
                    
                    # 更新下次运行时间
                    task_info["next_run"] = now + timedelta(seconds=task_info["interval"])
                
                # 等待一小段时间
                await asyncio.sleep(1)
            except Exception as e:
                await self.log_service.error("TaskManager", f"调度任务执行出错: {task_id}", {"error": str(e)})
                await asyncio.sleep(10)  # 出错后等待更长时间
    
    def cancel_scheduled_task(self, task_id: str) -> bool:
        """取消调度任务"""
        if task_id not in self.scheduled_tasks:
            return False
        
        del self.scheduled_tasks[task_id]
        
        # 取消调度器任务
        self.cancel_task(f"scheduler_{task_id}")
        return True
    
    def get_all_tasks(self) -> Dict[str, str]:
        """获取所有任务状态"""
        statuses = {}
        for task_id, task in self.tasks.items():
            statuses[task_id] = self.get_task_status(task_id)
        return statuses
    
    def get_scheduled_tasks(self) -> List[str]:
        """获取所有调度任务"""
        return list(self.scheduled_tasks.keys())
