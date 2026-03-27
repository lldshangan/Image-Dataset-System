"""Main FastAPI application."""

from contextlib import asynccontextmanager
from typing import AsyncGenerator, Dict

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import init_db
from app.api.datasets import router as datasets_router
from app.api.images import router as images_router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator:
    """Application lifespan events."""
    # Startup
    init_db()
    yield
    # Shutdown


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="""
## 图片数据集管理系统

提供数据集的增删改查功能，支持图片上传和管理。

### 功能
- **数据集管理**: 创建、查询、更新、删除数据集
- **图片管理**: 上传图片、查询数据集图片、删除图片

### 使用说明
1. 先创建数据集
2. 上传图片到指定数据集
3. 通过数据集ID查询图片
    """,
    lifespan=lifespan,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files for image serving
app.mount("/static", StaticFiles(directory=str(settings.upload_dir)), name="static")

# Include routers
app.include_router(datasets_router)
app.include_router(images_router)


@app.get("/", tags=["首页"])
def root() -> Dict:
    """Root endpoint."""
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "docs": "/docs",
        "redoc": "/redoc",
    }


@app.get("/health", tags=["健康检查"])
def health_check() -> Dict:
    """Health check endpoint."""
    return {"status": "healthy"}
