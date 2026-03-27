"""Tests for dataset API."""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.core.database import Base, engine, SessionLocal


@pytest.fixture(scope="module")
def client():
    """Create test client."""
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def db_session():
    """Create database session for tests."""
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


class TestDatasetAPI:
    """Test dataset API endpoints."""

    def test_create_dataset(self, client):
        """Test creating a dataset."""
        response = client.post(
            "/datasets/", json={"name": "测试数据集", "description": "用于测试的数据集"}
        )
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "测试数据集"
        assert data["description"] == "用于测试的数据集"
        assert "id" in data

    def test_list_datasets(self, client):
        """Test listing datasets."""
        # Create a dataset first
        client.post("/datasets/", json={"name": "列表测试"})

        response = client.get("/datasets/")
        assert response.status_code == 200
        data = response.json()
        assert "total" in data
        assert "datasets" in data
        assert data["total"] >= 1

    def test_get_dataset(self, client):
        """Test getting a specific dataset."""
        # Create a dataset
        create_response = client.post(
            "/datasets/", json={"name": "获取测试", "description": "测试获取功能"}
        )
        dataset_id = create_response.json()["id"]

        # Get the dataset
        response = client.get(f"/datasets/{dataset_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == dataset_id
        assert data["name"] == "获取测试"
        assert "images" in data

    def test_update_dataset(self, client):
        """Test updating a dataset."""
        # Create a dataset
        create_response = client.post(
            "/datasets/", json={"name": "更新前", "description": "更新前描述"}
        )
        dataset_id = create_response.json()["id"]

        # Update the dataset
        response = client.put(
            f"/datasets/{dataset_id}", json={"name": "更新后", "description": "更新后描述"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "更新后"
        assert data["description"] == "更新后描述"

    def test_delete_dataset(self, client):
        """Test deleting a dataset."""
        # Create a dataset
        create_response = client.post(
            "/datasets/", json={"name": "待删除", "description": "将被删除"}
        )
        dataset_id = create_response.json()["id"]

        # Delete the dataset
        response = client.delete(f"/datasets/{dataset_id}")
        assert response.status_code == 204

        # Verify deletion
        get_response = client.get(f"/datasets/{dataset_id}")
        assert get_response.status_code == 404

    def test_get_nonexistent_dataset(self, client):
        """Test getting a non-existent dataset."""
        response = client.get("/datasets/99999")
        assert response.status_code == 404
