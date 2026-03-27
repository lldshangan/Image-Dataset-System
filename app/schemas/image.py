"""Pydantic schemas for images."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class ImageBase(BaseModel):
    """Base schema for image."""

    filename: str
    original_filename: str
    file_path: str
    file_size: int
    content_type: str


class ImageCreate(BaseModel):
    """Schema for creating an image record."""

    original_filename: str
    file_path: str
    file_size: int
    content_type: str
    dataset_id: int


class ImageResponse(ImageBase):
    """Schema for image response."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    dataset_id: int
    created_at: datetime


class ImageListResponse(BaseModel):
    """Schema for image list response."""

    total: int
    images: list[ImageResponse]


class UploadResponse(BaseModel):
    """Schema for upload response."""

    message: str
    image: ImageResponse
