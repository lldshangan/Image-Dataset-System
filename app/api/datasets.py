"""Dataset API endpoints."""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.dataset import Dataset
from app.schemas.dataset import (
    DatasetCreate,
    DatasetUpdate,
    DatasetResponse,
    DatasetDetailResponse,
    DatasetListResponse,
)

router = APIRouter(prefix="/datasets", tags=["数据集管理"])


@router.post("/", response_model=DatasetResponse, status_code=status.HTTP_201_CREATED)
def create_dataset(dataset: DatasetCreate, db: Session = Depends(get_db)) -> Dataset:
    """
    创建新数据集。

    - **name**: 数据集名称（必填）
    - **description**: 数据集描述（可选）
    """
    db_dataset = Dataset(name=dataset.name, description=dataset.description)
    db.add(db_dataset)
    db.commit()
    db.refresh(db_dataset)
    return db_dataset


@router.get("/", response_model=DatasetListResponse)
def list_datasets(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> dict:
    """
    获取所有数据集列表。

    - **skip**: 跳过记录数（分页）
    - **limit**: 返回记录数限制
    """
    total = db.query(Dataset).count()
    datasets = db.query(Dataset).offset(skip).limit(limit).all()
    return {"total": total, "datasets": datasets}


@router.get("/{dataset_id}", response_model=DatasetDetailResponse)
def get_dataset(dataset_id: int, db: Session = Depends(get_db)) -> Dataset:
    """
    获取指定数据集的详细信息。

    - **dataset_id**: 数据集ID
    """
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not dataset:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"数据集 {dataset_id} 不存在"
        )
    return dataset


@router.put("/{dataset_id}", response_model=DatasetResponse)
def update_dataset(
    dataset_id: int, dataset_update: DatasetUpdate, db: Session = Depends(get_db)
) -> Dataset:
    """
    更新指定数据集。

    - **dataset_id**: 数据集ID
    - **name**: 新名称（可选）
    - **description**: 新描述（可选）
    """
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not dataset:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"数据集 {dataset_id} 不存在"
        )

    update_data = dataset_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(dataset, key, value)

    db.commit()
    db.refresh(dataset)
    return dataset


@router.delete("/{dataset_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_dataset(dataset_id: int, db: Session = Depends(get_db)) -> None:
    """
    删除指定数据集。

    - **dataset_id**: 数据集ID

    注意：删除数据集时会同时删除其所有图片文件。
    """
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not dataset:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"数据集 {dataset_id} 不存在"
        )

    # Delete associated image files
    import os
    from pathlib import Path

    for image in dataset.images:
        file_path = Path(image.file_path)
        if file_path.exists():
            os.remove(file_path)

    db.delete(dataset)
    db.commit()
