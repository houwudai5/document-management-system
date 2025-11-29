# Makefile for Smart File Manager

# 变量定义
PYTHON := python3
PIP := pip
DOCKER := docker
DOCKER_COMPOSE := docker-compose
TEST_DIR := tests
APP_DIR := app

# 默认目标
.PHONY: help
help: ## 显示帮助信息
	@echo "智能文件管理系统 Makefile"
	@echo ""
	@echo "用法:"
	@echo "  make <target>"
	@echo ""
	@echo "目标:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

# 安装依赖
.PHONY: install
install: ## 安装项目依赖
	$(PIP) install -r requirements.txt

# 安装开发依赖
.PHONY: install-dev
install-dev: ## 安装开发依赖
	$(PIP) install -r requirements-dev.txt

# 启动开发服务器
.PHONY: dev
dev: ## 启动开发服务器
	$(PYTHON) run.py dev --reload

# 启动生产服务器
.PHONY: prod
prod: ## 启动生产服务器
	$(PYTHON) run.py prod

# 运行测试
.PHONY: test
test: ## 运行测试
	$(PYTHON) run.py test

# 运行CLI
.PHONY: cli
cli: ## 运行命令行工具
	$(PYTHON) run.py cli

# 代码格式化
.PHONY: format
format: ## 格式化代码
	black $(APP_DIR) $(TEST_DIR)
	isort $(APP_DIR) $(TEST_DIR)

# 代码检查
.PHONY: lint
lint: ## 运行代码检查
	flake8 $(APP_DIR) $(TEST_DIR)
	mypy $(APP_DIR)

# 安全检查
.PHONY: security
security: ## 运行安全检查
	bandit -r $(APP_DIR)

# 构建Docker镜像
.PHONY: build
build: ## 构建Docker镜像
	$(DOCKER_COMPOSE) build

# 启动Docker服务
.PHONY: up
up: ## 启动Docker服务
	$(DOCKER_COMPOSE) up -d

# 停止Docker服务
.PHONY: down
down: ## 停止Docker服务
	$(DOCKER_COMPOSE) down

# 查看Docker服务日志
.PHONY: logs
logs: ## 查看Docker服务日志
	$(DOCKER_COMPOSE) logs -f

# 初始化数据库
.PHONY: init-db
init-db: ## 初始化数据库
	$(PYTHON) app/main.py init

# 清理临时文件
.PHONY: clean
clean: ## 清理临时文件和缓存
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	rm -rf htmlcov/
	rm -rf .coverage

# 安装预提交钩子
.PHONY: pre-commit
pre-commit: ## 安装预提交钩子
	pre-commit install

# 运行所有检查
.PHONY: check
check: lint security ## 运行所有代码检查

# 运行所有测试和检查
.PHONY: ci
ci: test check ## 运行CI测试

# 创建requirements-dev.txt文件
.PHONY: req-dev
req-dev: ## 创建开发依赖文件
	@echo "# 开发依赖" > requirements-dev.txt
	@echo "pytest>=6.2.5" >> requirements-dev.txt
	@echo "black>=21.9b0" >> requirements-dev.txt
	@echo "isort>=5.9.3" >> requirements-dev.txt
	@echo "flake8>=3.9.2" >> requirements-dev.txt
	@echo "mypy>=0.910" >> requirements-dev.txt
	@echo "bandit>=1.7.0" >> requirements-dev.txt
	@echo "pre-commit>=2.15.0" >> requirements-dev.txt
	@echo "pytest-cov>=2.12.1" >> requirements-dev.txt
	@echo "requirements-dev.txt 已创建"

# 显示项目信息
.PHONY: info
info: ## 显示项目信息
	@echo "智能文件资源管理系统"
	@echo "=================="
	@echo "Python版本: $$(python --version)"
	@echo "项目路径: $$(pwd)"
	@echo "应用目录: $(APP_DIR)"
	@echo "测试目录: $(TEST_DIR)"

# 数据库备份
.PHONY: backup-db
backup-db: ## 备份数据库
	@echo "正在备份数据库..."
	@if [ -f .env ]; then \
		export $$(grep -v '^#' .env | xargs); \
		mongodump --uri="$${DATABASE_URL}" --out=./backups/$$(date +%Y%m%d_%H%M%S); \
		echo "数据库备份完成"; \
	else \
		echo "请先创建 .env 文件"; \
	fi

# 数据库恢复
.PHONY: restore-db
restore-db: ## 恢复数据库 (需要指定备份目录)
restore-db: ## 恢复数据库
	@echo "请使用 mongorestore 命令手动恢复数据库"
	@echo "示例: mongorestore --uri=<database_url> <backup_directory>"
