class SnakeGame {
    constructor() {
        this.canvas = document.getElementById('game-canvas');
        this.ctx = this.canvas.getContext('2d');
        this.scoreElement = document.getElementById('score');
        this.highScoreElement = document.getElementById('high-score');
        this.startBtn = document.getElementById('start-btn');
        this.pauseBtn = document.getElementById('pause-btn');
        this.restartBtn = document.getElementById('restart-btn');
        
        // 游戏设置
        this.gridSize = 20;
        this.tileCount = this.canvas.width / this.gridSize;
        
        // 游戏状态
        this.score = 0;
        this.highScore = localStorage.getItem('snakeHighScore') || 0;
        this.gameSpeed = 120; // 毫秒
        this.gameRunning = false;
        this.gamePaused = false;
        this.gameLoop = null;
        
        // 蛇的初始状态
        this.snake = [
            {x: 10, y: 10} // 头部
        ];
        this.food = {};
        this.velocity = {x: 0, y: 0}; // 移动方向
        this.nextVelocity = {x: 0, y: 0}; // 下一步方向
        
        this.init();
    }
    
    init() {
        this.highScoreElement.textContent = this.highScore;
        this.setupEventListeners();
        this.generateFood();
        this.draw();
    }
    
    setupEventListeners() {
        // 按钮事件
        this.startBtn.addEventListener('click', () => this.startGame());
        this.pauseBtn.addEventListener('click', () => this.togglePause());
        this.restartBtn.addEventListener('click', () => this.restartGame());
        
        // 键盘事件
        document.addEventListener('keydown', (e) => this.handleKeyPress(e));
        
        // 方向控制按钮事件
        document.getElementById('up-btn').addEventListener('click', () => this.changeDirection('up'));
        document.getElementById('down-btn').addEventListener('click', () => this.changeDirection('down'));
        document.getElementById('left-btn').addEventListener('click', () => this.changeDirection('left'));
        document.getElementById('right-btn').addEventListener('click', () => this.changeDirection('right'));
    }
    
    handleKeyPress(e) {
        if (!this.gameRunning && !this.gamePaused) return;
        
        switch(e.key) {
            case 'ArrowUp':
                if (this.velocity.y === 0) {
                    this.nextVelocity = {x: 0, y: -1};
                }
                break;
            case 'ArrowDown':
                if (this.velocity.y === 0) {
                    this.nextVelocity = {x: 0, y: 1};
                }
                break;
            case 'ArrowLeft':
                if (this.velocity.x === 0) {
                    this.nextVelocity = {x: -1, y: 0};
                }
                break;
            case 'ArrowRight':
                if (this.velocity.x === 0) {
                    this.nextVelocity = {x: 1, y: 0};
                }
                break;
            case ' ':
                e.preventDefault();
                this.togglePause();
                break;
        }
    }
    
    startGame() {
        if (this.gameRunning) return;
        
        this.gameRunning = true;
        this.gamePaused = false;
        this.startBtn.disabled = true;
        this.pauseBtn.disabled = false;
        
        this.gameLoop = setInterval(() => {
            if (!this.gamePaused) {
                this.update();
                this.draw();
            }
        }, this.gameSpeed);
    }
    
    togglePause() {
        if (!this.gameRunning) return;
        
        this.gamePaused = !this.gamePaused;
        this.pauseBtn.textContent = this.gamePaused ? '继续' : '暂停';
    }
    
    restartGame() {
        // 清除游戏循环
        if (this.gameLoop) {
            clearInterval(this.gameLoop);
        }
        
        // 重置游戏状态
        this.score = 0;
        this.scoreElement.textContent = this.score;
        this.snake = [{x: 10, y: 10}];
        this.velocity = {x: 0, y: 0};
        this.nextVelocity = {x: 0, y: 0};
        this.gameRunning = false;
        this.gamePaused = false;
        
        // 更新按钮状态
        this.startBtn.disabled = false;
        this.pauseBtn.disabled = true;
        this.pauseBtn.textContent = '暂停';
        
        // 重新生成食物
        this.generateFood();
        
        // 重新绘制
        this.draw();
    }
    
    update() {
        // 更新方向
        this.velocity = {...this.nextVelocity};
        
        // 如果没有移动方向，不更新
        if (this.velocity.x === 0 && this.velocity.y === 0) return;
        
        // 计算新头部位置
        const head = {...this.snake[0]};
        head.x += this.velocity.x;
        head.y += this.velocity.y;
        
        // 检查边界碰撞
        if (head.x < 0 || head.x >= this.tileCount || head.y < 0 || head.y >= this.tileCount) {
            this.gameOver();
            return;
        }
        
        // 检查自身碰撞
        for (let segment of this.snake) {
            if (head.x === segment.x && head.y === segment.y) {
                this.gameOver();
                return;
            }
        }
        
        // 将新头部添加到蛇身
        this.snake.unshift(head);
        
        // 检查是否吃到食物
        if (head.x === this.food.x && head.y === this.food.y) {
            // 增加分数
            this.score += 10;
            this.scoreElement.textContent = this.score;
            
            // 更新最高分
            if (this.score > this.highScore) {
                this.highScore = this.score;
                this.highScoreElement.textContent = this.highScore;
                localStorage.setItem('snakeHighScore', this.highScore);
            }
            
            // 生成新食物
            this.generateFood();
        } else {
            // 移除尾部（如果没有吃到食物）
            this.snake.pop();
        }
    }
    
    generateFood() {
        // 生成随机位置的食物
        this.food = {
            x: Math.floor(Math.random() * this.tileCount),
            y: Math.floor(Math.random() * this.tileCount)
        };
        
        // 确保食物不在蛇身上
        for (let segment of this.snake) {
            if (this.food.x === segment.x && this.food.y === segment.y) {
                return this.generateFood();
            }
        }
    }
    
    draw() {
        // 清空画布
        this.ctx.fillStyle = '#f7fafc';
        this.ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);
        
        // 绘制网格线
        this.ctx.strokeStyle = '#e2e8f0';
        this.ctx.lineWidth = 0.5;
        for (let i = 0; i <= this.tileCount; i++) {
            // 垂直线
            this.ctx.beginPath();
            this.ctx.moveTo(i * this.gridSize, 0);
            this.ctx.lineTo(i * this.gridSize, this.canvas.height);
            this.ctx.stroke();
            
            // 水平线
            this.ctx.beginPath();
            this.ctx.moveTo(0, i * this.gridSize);
            this.ctx.lineTo(this.canvas.width, i * this.gridSize);
            this.ctx.stroke();
        }
        
        // 绘制蛇
        this.snake.forEach((segment, index) => {
            if (index === 0) {
                // 蛇头
                this.ctx.fillStyle = '#48bb78';
            } else {
                // 蛇身
                this.ctx.fillStyle = '#4fd1c5';
            }
            
            this.ctx.fillRect(
                segment.x * this.gridSize, 
                segment.y * this.gridSize, 
                this.gridSize - 1, 
                this.gridSize - 1
            );
            
            // 蛇头的眼睛
            if (index === 0) {
                this.ctx.fillStyle = '#2d3748';
                const eyeSize = this.gridSize / 5;
                
                // 根据方向绘制眼睛
                if (this.velocity.x === 1) { // 向右
                    this.ctx.fillRect(
                        (segment.x + 0.7) * this.gridSize, 
                        (segment.y + 0.2) * this.gridSize, 
                        eyeSize, 
                        eyeSize
                    );
                    this.ctx.fillRect(
                        (segment.x + 0.7) * this.gridSize, 
                        (segment.y + 0.7) * this.gridSize, 
                        eyeSize, 
                        eyeSize
                    );
                } else if (this.velocity.x === -1) { // 向左
                    this.ctx.fillRect(
                        (segment.x + 0.2) * this.gridSize, 
                        (segment.y + 0.2) * this.gridSize, 
                        eyeSize, 
                        eyeSize
                    );
                    this.ctx.fillRect(
                        (segment.x + 0.2) * this.gridSize, 
                        (segment.y + 0.7) * this.gridSize, 
                        eyeSize, 
                        eyeSize
                    );
                } else if (this.velocity.y === -1) { // 向上
                    this.ctx.fillRect(
                        (segment.x + 0.2) * this.gridSize, 
                        (segment.y + 0.2) * this.gridSize, 
                        eyeSize, 
                        eyeSize
                    );
                    this.ctx.fillRect(
                        (segment.x + 0.7) * this.gridSize, 
                        (segment.y + 0.2) * this.gridSize, 
                        eyeSize, 
                        eyeSize
                    );
                } else if (this.velocity.y === 1) { // 向下
                    this.ctx.fillRect(
                        (segment.x + 0.2) * this.gridSize, 
                        (segment.y + 0.7) * this.gridSize, 
                        eyeSize, 
                        eyeSize
                    );
                    this.ctx.fillRect(
                        (segment.x + 0.7) * this.gridSize, 
                        (segment.y + 0.7) * this.gridSize, 
                        eyeSize, 
                        eyeSize
                    );
                }
            }
        });
        
        // 绘制食物
        this.ctx.fillStyle = '#e53e3e';
        this.ctx.beginPath();
        this.ctx.arc(
            (this.food.x + 0.5) * this.gridSize,
            (this.food.y + 0.5) * this.gridSize,
            this.gridSize / 2 - 1,
            0,
            Math.PI * 2
        );
        this.ctx.fill();
    }
    
    gameOver() {
        // 停止游戏循环
        clearInterval(this.gameLoop);
        this.gameRunning = false;
        this.gamePaused = false;
        
        // 更新按钮状态
        this.startBtn.disabled = false;
        this.pauseBtn.disabled = true;
        this.pauseBtn.textContent = '暂停';
        
        // 显示游戏结束对话框
        this.showGameOverDialog();
    }
    
    showGameOverDialog() {
        // 创建游戏结束对话框
        const gameOverDialog = document.createElement('div');
        gameOverDialog.className = 'game-over';
        gameOverDialog.innerHTML = `
            <h2>游戏结束!</h2>
            <p>最终得分: ${this.score}</p>
            <p>最高分: ${this.highScore}</p>
            <button onclick="this.parentElement.remove()">确定</button>
        `;
        
        document.body.appendChild(gameOverDialog);
    }
    
    changeDirection(direction) {
        if (!this.gameRunning || this.gamePaused) return;
        
        switch(direction) {
            case 'up':
                if (this.velocity.y === 0) {
                    this.nextVelocity = {x: 0, y: -1};
                }
                break;
            case 'down':
                if (this.velocity.y === 0) {
                    this.nextVelocity = {x: 0, y: 1};
                }
                break;
            case 'left':
                if (this.velocity.x === 0) {
                    this.nextVelocity = {x: -1, y: 0};
                }
                break;
            case 'right':
                if (this.velocity.x === 0) {
                    this.nextVelocity = {x: 1, y: 0};
                }
                break;
        }
    }
}

// 初始化游戏
document.addEventListener('DOMContentLoaded', () => {
    new SnakeGame();
});
