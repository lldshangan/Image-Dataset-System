"""Application configuration."""

from pathlib import Path
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    app_name: str = "图片数据集管理系统"
    app_version: str = "1.0.0"
    debug: bool = True

    # Database
    database_url: str = "sqlite:///./image_dataset.db"

    # File upload
    upload_dir: Path = Path("./uploads")
    max_file_size: int = 10 * 1024 * 1024  # 10MB

    # Allowed image extensions
    allowed_extensions: set[str] = {"jpg", "jpeg", "png", "gif", "bmp", "webp"}

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()

# Ensure upload directory exists
settings.upload_dir.mkdir(parents=True, exist_ok=True)
