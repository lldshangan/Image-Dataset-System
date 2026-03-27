"""Image API endpoints."""

import os
import uuid
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.config import settings
from app.models.dataset import Dataset, Image
from app.schemas.image import ImageResponse, ImageListResponse, UploadResponse

router = APIRouter(prefix="/images", tags=["图片管理"])


def validate_file(file: UploadFile) -> str:
    """Validate uploaded file is an image."""
    if not file.filename:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="文件名为空")

    ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
    if ext not in settings.allowed_extensions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"不支持的文件类型 .{ext}，支持的类型: {', '.join(settings.allowed_extensions)}",
        )

    return ext


@router.post("/", response_model=UploadResponse, status_code=status.HTTP_201_CREATED)
def upload_image(
    file: UploadFile = File(..., description="图片文件"),
    dataset_id: int = Form(..., description="数据集ID"),
    db: Session = Depends(get_db),
) -> dict:
    """
    上传图片到指定数据集。

    - **file**: 图片文件（必填）
    - **dataset_id**: 数据集ID（必填）
    """
    # Check if dataset exists
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not dataset:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"数据集 {dataset_id} 不存在"
        )

    # Validate file
    ext = validate_file(file)

    # Generate unique filename
    unique_filename = f"{uuid.uuid4().hex}.{ext}"
    file_path = settings.upload_dir / str(dataset_id)
    file_path.mkdir(parents=True, exist_ok=True)
    full_path = file_path / unique_filename

    # Save file
    content = file.file.read()
    if len(content) > settings.max_file_size:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"文件大小超过限制 {settings.max_file_size // (1024 * 1024)}MB",
        )

    with open(full_path, "wb") as f:
        f.write(content)

    # Create image record
    image = Image(
        filename=unique_filename,
        original_filename=file.filename or "unknown",
        file_path=str(full_path),
        file_size=len(content),
        content_type=file.content_type or f"image/{ext}",
        dataset_id=dataset_id,
    )
    db.add(image)
    db.commit()
    db.refresh(image)

    return {"message": "图片上传成功", "image": image}


@router.get("/dataset/{dataset_id}", response_model=ImageListResponse)
def get_images_by_dataset(dataset_id: int, db: Session = Depends(get_db)) -> dict:
    """
    获取指定数据集的所有图片。

    - **dataset_id**: 数据集ID
    """
    # Check if dataset exists
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not dataset:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"数据集 {dataset_id} 不存在"
        )

    images = db.query(Image).filter(Image.dataset_id == dataset_id).all()
    return {"total": len(images), "images": images}


@router.get("/{image_id}", response_model=ImageResponse)
def get_image(image_id: int, db: Session = Depends(get_db)) -> Image:
    """
    获取指定图片的详细信息。

    - **image_id**: 图片ID
    """
    image = db.query(Image).filter(Image.id == image_id).first()
    if not image:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"图片 {image_id} 不存在")
    return image


@router.delete("/{image_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_image(image_id: int, db: Session = Depends(get_db)) -> None:
    """
    删除指定图片。

    - **image_id**: 图片ID

    注意：会同时删除物理文件。
    """
    image = db.query(Image).filter(Image.id == image_id).first()
    if not image:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"图片 {image_id} 不存在")

    # Delete physical file
    file_path = Path(image.file_path)
    if file_path.exists():
        os.remove(file_path)

    db.delete(image)
    db.commit()
