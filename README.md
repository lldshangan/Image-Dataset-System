# 图片数据集管理系统

> Image Dataset Management System - A FastAPI-based backend for managing image datasets.

## 项目概述

本项目是一个轻量级的图片数据集管理系统，使用 FastAPI 构建后端 API，支持数据集的增删改查和图片上传管理。

### 技术栈

| 技术 | 用途 |
|------|------|
| FastAPI | Web 框架 |
| SQLAlchemy | ORM |
| Pydantic | 数据验证 |
| SQLite | 数据库 |
| uv | 包管理 |
| Ruff | 代码格式化 |
| MyPy | 类型检查 |

## 功能特性

- **数据集管理**: 创建、查询、更新、删除数据集
- **图片管理**: 上传图片、查询数据集图片、删除图片
- **文件存储**: 本地文件系统存储
- **API 文档**: 自动生成 Swagger UI 和 ReDoc

## 项目结构

```
image-dataset-system/
├── app/
│   ├── __init__.py
│   ├── main.py              # 应用入口
│   ├── api/
│   │   ├── __init__.py
│   │   ├── datasets.py      # 数据集 API
│   │   └── images.py        # 图片 API
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py        # 配置管理
│   │   └── database.py      # 数据库连接
│   ├── models/
│   │   ├── __init__.py
│   │   └── dataset.py       # 数据库模型
│   └── schemas/
│       ├── __init__.py
│       ├── dataset.py       # 数据集 Schema
│       └── image.py         # 图片 Schema
├── tests/
│   ├── __init__.py
│   ├── test_datasets.py
│   └── test_images.py
├── uploads/                  # 图片存储目录
├── pyproject.toml
├── README.md
└── .gitignore
```

## 数据库设计

### 数据集表 (datasets)

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键，自增 |
| name | VARCHAR(100) | 数据集名称 |
| description | TEXT | 数据集描述 |
| created_at | DATETIME | 创建时间 |
| updated_at | DATETIME | 更新时间 |

### 图片表 (images)

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键，自增 |
| filename | VARCHAR(255) | 系统文件名 |
| original_filename | VARCHAR(255) | 原始文件名 |
| file_path | VARCHAR(500) | 文件存储路径 |
| file_size | INTEGER | 文件大小(字节) |
| content_type | VARCHAR(50) | MIME 类型 |
| dataset_id | INTEGER | 外键，关联数据集 |
| created_at | DATETIME | 上传时间 |

## API 接口文档

### 数据集管理

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /datasets/ | 创建数据集 |
| GET | /datasets/ | 获取所有数据集 |
| GET | /datasets/{id} | 获取指定数据集 |
| PUT | /datasets/{id} | 更新数据集 |
| DELETE | /datasets/{id} | 删除数据集 |

### 图片管理

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /images/ | 上传图片 |
| GET | /images/dataset/{id} | 获取数据集图片 |
| GET | /images/{id} | 获取图片详情 |
| DELETE | /images/{id} | 删除图片 |

## PowerShell 操作流程

### 1. 创建项目文件夹并进入

```powershell
cd D:\
mkdir image-dataset-system
cd image-dataset-system
```

### 2. Git 初始化

```powershell
git init
```

### 3. uv 初始化与安装依赖

```powershell
# 安装 uv (如果未安装)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# 使用 uv 创建虚拟环境并安装依赖
uv venv
uv sync
```

### 4. 启动项目

```powershell
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. 代码格式化 (Ruff)

```powershell
uv run ruff format .
```

### 6. 类型检查 (MyPy)

```powershell
uv run mypy app
```

### 7. Git 提交

```powershell
git add .
git commit -m "feat: 初始化图片数据集管理系统"
```

### 8. 接口访问地址

```
API 文档:     http://localhost:8000/docs
ReDoc 文档:   http://localhost:8000/redoc
健康检查:     http://localhost:8000/health
根路径:      http://localhost:8000/
```

## Apifox 演示步骤

### 准备工作

1. 下载并安装 [Apifox](https://www.apifox.cn/)
2. 打开 Apifox，创建新项目
3. 设置基础 URL: `http://localhost:8000`

### 1. 创建数据集 (CREATE)

**接口信息**
- 方法: `POST`
- 路径: `/datasets/`
- 请求体:
```json
{
  "name": "风景数据集",
  "description": "收集风景照片的数据集"
}
```

**操作步骤**
1. 在 Apifox 中新建请求
2. 选择 POST 方法，输入 URL: `http://localhost:8000/datasets/`
3. 设置 Header: `Content-Type: application/json`
4. 在 Body 中选择 raw JSON，输入上述请求体
5. 点击发送，查看响应

**预期响应**:
```json
{
  "name": "风景数据集",
  "description": "收集风景照片的数据集",
  "id": 1,
  "created_at": "2026-03-27T10:00:00",
  "updated_at": "2026-03-27T10:00:00"
}
```

### 2. 查询所有数据集 (READ - List)

**接口信息**
- 方法: `GET`
- 路径: `/datasets/`

**操作步骤**
1. 新建请求，选择 GET 方法
2. 输入 URL: `http://localhost:8000/datasets/`
3. 点击发送

**预期响应**:
```json
{
  "total": 1,
  "datasets": [...]
}
```

### 3. 查询单个数据集 (READ - Single)

**接口信息**
- 方法: `GET`
- 路径: `/datasets/{id}`

**操作步骤**
1. 新建请求，选择 GET 方法
2. 输入 URL: `http://localhost:8000/datasets/1`
3. 点击发送

**预期响应**: 返回 id=1 的数据集详情

### 4. 更新数据集 (UPDATE)

**接口信息**
- 方法: `PUT`
- 路径: `/datasets/{id}`
- 请求体:
```json
{
  "name": "风景数据集（更新）",
  "description": "更新后的描述"
}
```

**操作步骤**
1. 新建请求，选择 PUT 方法
2. 输入 URL: `http://localhost:8000/datasets/1`
3. 设置 Header: `Content-Type: application/json`
4. 在 Body 中输入更新后的 JSON
5. 点击发送

### 5. 删除数据集 (DELETE)

**接口信息**
- 方法: `DELETE`
- 路径: `/datasets/{id}`

**操作步骤**
1. 新建请求，选择 DELETE 方法
2. 输入 URL: `http://localhost:8000/datasets/1`
3. 点击发送

**注意**: 删除数据集时会同时删除其所有图片文件

### 6. 上传图片

**接口信息**
- 方法: `POST`
- 路径: `/images/`
- 表单字段:
  - `file`: 图片文件
  - `dataset_id`: 数据集 ID

**操作步骤**
1. 新建请求，选择 POST 方法
2. 输入 URL: `http://localhost:8000/images/`
3. 选择 Body 类型为 `multipart/form-data`
4. 添加字段:
   - `dataset_id`: `1`
   - `file`: 选择一张本地图片文件
5. 点击发送

**预期响应**:
```json
{
  "message": "图片上传成功",
  "image": {
    "id": 1,
    "filename": "xxx.jpg",
    "original_filename": "landscape.jpg",
    "file_path": "uploads/1/xxx.jpg",
    "file_size": 12345,
    "content_type": "image/jpeg",
    "dataset_id": 1,
    "created_at": "2026-03-27T10:05:00"
  }
}
```

### 7. 查询数据集图片

**接口信息**
- 方法: `GET`
- 路径: `/images/dataset/{dataset_id}`

**操作步骤**
1. 新建请求，选择 GET 方法
2. 输入 URL: `http://localhost:8000/images/dataset/1`
3. 点击发送

**预期响应**:
```json
{
  "total": 3,
  "images": [...]
}
```

## 运行项目

### 方式一：使用 uv (推荐)

```bash
# 安装依赖
uv sync

# 启动服务器
uv run uvicorn app.main:app --reload --port 8000
```

### 方式二：直接运行

```bash
# 安装依赖
pip install fastapi uvicorn sqlalchemy pydantic pydantic-settings python-multipart

# 启动服务器
python -m uvicorn app.main:app --reload --port 8000
```

### 方式三：PowerShell 脚本启动

```powershell
# 在项目根目录执行
.\start.ps1
```

## 开发规范

### 代码风格

- 遵循 PEP 8
- 使用 Ruff 进行格式化
- 行长度限制: 100 字符

### 类型提示

- 所有函数必须有类型提示
- 使用 MyPy 进行静态类型检查

### 命名规范

- 类名: PascalCase (如 `DatasetModel`)
- 函数名: snake_case (如 `create_dataset`)
- 常量: UPPER_SNAKE_CASE (如 `MAX_FILE_SIZE`)

### Git 提交规范

```
feat: 新功能
fix: 修复 bug
docs: 文档更新
style: 代码格式（不影响功能）
refactor: 重构
test: 测试
chore: 构建/工具
```

## 测试

### 运行所有测试

```bash
uv run pytest
```

### 运行特定测试

```bash
uv run pytest tests/test_datasets.py
```

### 查看测试覆盖率

```bash
uv run pytest --cov=app tests/
```

## 环境变量

| 变量 | 默认值 | 说明 |
|------|--------|------|
| APP_NAME | 图片数据集管理系统 | 应用名称 |
| DEBUG | true | 调试模式 |
| DATABASE_URL | sqlite:///./image_dataset.db | 数据库连接 |
| UPLOAD_DIR | ./uploads | 上传目录 |
| MAX_FILE_SIZE | 10485760 | 最大文件大小(10MB) |

## License

MIT License

## 数据集管理功能