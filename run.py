#!/usr/bin/env python3
import os
import sys
import subprocess
import argparse
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description='智能文件管理系统启动脚本')
    parser.add_argument(
        'mode', 
        nargs='?', 
        default='dev', 
        choices=['dev', 'prod', 'test', 'cli'],
        help='运行模式: dev(开发), prod(生产), test(测试), cli(命令行)'
    )
    parser.add_argument(
        '--host', 
        default='0.0.0.0', 
        help='主机地址 (仅dev/prod模式有效)'
    )
    parser.add_argument(
        '--port', 
        type=int, 
        default=8000, 
        help='端口号 (仅dev/prod模式有效)'
    )
    parser.add_argument(
        '--reload', 
        action='store_true', 
        help='启用热重载 (仅dev模式有效)'
    )
    
    args = parser.parse_args()
    
    # 设置项目根目录
    project_root = Path(__file__).parent
    os.chdir(project_root)
    
    if args.mode == 'cli':
        # 运行CLI模式
        from app.cli import main as cli_main
        sys.argv = sys.argv[1:]  # 移除脚本名称
        cli_main()
    elif args.mode == 'test':
        # 运行测试
        print("运行测试...")
        result = subprocess.run([
            sys.executable, '-m', 'pytest', 'tests/', '-v'
        ])
        sys.exit(result.returncode)
    elif args.mode in ['dev', 'prod']:
        # 运行Web服务
        if args.mode == 'dev':
            print(f"启动开发服务器: http://{args.host}:{args.port}")
            cmd = [
                sys.executable, '-m', 'uvicorn', 
                'app.main:app',
                '--host', args.host,
                '--port', str(args.port)
            ]
            if args.reload:
                cmd.append('--reload')
        else:
            print(f"启动生产服务器: http://{args.host}:{args.port}")
            cmd = [
                sys.executable, '-m', 'uvicorn',
                'app.main:app',
                '--host', args.host,
                '--port', str(args.port),
                '--workers', '4'
            ]
        
        # 设置环境变量
        env = os.environ.copy()
        env['PYTHONPATH'] = str(project_root)
        
        # 启动服务
        try:
            subprocess.run(cmd, env=env)
        except KeyboardInterrupt:
            print("\n服务器已停止")
        except Exception as e:
            print(f"启动服务器时出错: {e}")
            sys.exit(1)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
