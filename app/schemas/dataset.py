"""Pydantic schemas for datasets."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class DatasetBase(BaseModel):
    """Base schema for dataset."""

    name: str = Field(..., min_length=1, max_length=100, description="数据集名称")
    description: Optional[str] = Field(None, description="数据集描述")


class DatasetCreate(DatasetBase):
    """Schema for creating a dataset."""

    pass


class DatasetUpdate(BaseModel):
    """Schema for updating a dataset."""

    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None


class ImageSchema(BaseModel):
    """Schema for image."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    filename: str
    original_filename: str
    file_path: str
    file_size: int
    content_type: str
    dataset_id: int
    created_at: datetime


class DatasetResponse(DatasetBase):
    """Schema for dataset response."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime


class DatasetDetailResponse(DatasetBase):
    """Schema for detailed dataset response with images."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
    images: list[ImageSchema] = []


class DatasetListResponse(BaseModel):
    """Schema for dataset list response."""

    total: int
    datasets: list[DatasetResponse]
