"""Tests for image API."""

import io
import pytest
from fastapi.testclient import TestClient
from PIL import Image as PILImage

from app.main import app
from app.core.database import Base, engine


@pytest.fixture(scope="module")
def client():
    """Create test client."""
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def test_dataset(client):
    """Create a test dataset."""
    response = client.post(
        "/datasets/", json={"name": "图片测试数据集", "description": "用于图片测试"}
    )
    return response.json()


@pytest.fixture
def sample_image():
    """Create a sample image file."""
    img = PILImage.new("RGB", (100, 100), color="red")
    img_bytes = io.BytesIO()
    img.save(img_bytes, format="JPEG")
    img_bytes.seek(0)
    return img_bytes


class TestImageAPI:
    """Test image API endpoints."""

    def test_upload_image(self, client, test_dataset, sample_image):
        """Test uploading an image."""
        dataset_id = test_dataset["id"]
        response = client.post(
            "/images/",
            files={"file": ("test.jpg", sample_image, "image/jpeg")},
            data={"dataset_id": dataset_id},
        )
        assert response.status_code == 201
        data = response.json()
        assert data["message"] == "图片上传成功"
        assert "image" in data
        assert data["image"]["dataset_id"] == dataset_id

    def test_get_images_by_dataset(self, client, test_dataset, sample_image):
        """Test getting images by dataset."""
        dataset_id = test_dataset["id"]

        # Upload an image first
        img_bytes = sample_image
        client.post(
            "/images/",
            files={"file": ("test.jpg", img_bytes, "image/jpeg")},
            data={"dataset_id": dataset_id},
        )

        # Get images
        response = client.get(f"/images/dataset/{dataset_id}")
        assert response.status_code == 200
        data = response.json()
        assert "total" in data
        assert "images" in data
        assert data["total"] >= 1

    def test_get_nonexistent_dataset_images(self, client):
        """Test getting images from non-existent dataset."""
        response = client.get("/images/dataset/99999")
        assert response.status_code == 404

    def test_delete_image(self, client, test_dataset, sample_image):
        """Test deleting an image."""
        dataset_id = test_dataset["id"]

        # Upload an image
        img_bytes = sample_image
        upload_response = client.post(
            "/images/",
            files={"file": ("test.jpg", img_bytes, "image/jpeg")},
            data={"dataset_id": dataset_id},
        )
        image_id = upload_response.json()["image"]["id"]

        # Delete the image
        response = client.delete(f"/images/{image_id}")
        assert response.status_code == 204

        # Verify deletion
        get_response = client.get(f"/images/{image_id}")
        assert get_response.status_code == 404
