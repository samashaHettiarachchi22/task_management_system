from fastapi.testclient import TestClient
from app.main import app
import pytest
from datetime import date

client = TestClient(app)


def test_root_endpoint():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Task Management API is running"}


def test_health_check():
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_task():
    """Test creating a new task"""
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "task_date": str(date.today()),
        "priority": 1
    }
    response = client.post("/api/tasks", json=task_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == task_data["title"]
    assert data["description"] == task_data["description"]
    assert "id" in data


def test_get_all_tasks():
    """Test getting all tasks"""
    response = client.get("/api/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_search_tasks_by_date_invalid_format():
    """Test searching tasks with invalid date format"""
    response = client.get("/api/tasks/date/invalid-date")
    assert response.status_code == 400
    assert "Invalid date format" in response.json()["detail"]


def test_update_nonexistent_task():
    """Test updating a task that doesn't exist"""
    task_data = {
        "title": "Updated Task",
        "description": "Updated description",
        "task_date": str(date.today()),
        "priority": 2
    }
    fake_id = "00000000-0000-0000-0000-000000000000"
    response = client.put(f"/api/tasks/{fake_id}", json=task_data)
    assert response.status_code == 404


def test_delete_nonexistent_task():
    """Test deleting a task that doesn't exist"""
    fake_id = "00000000-0000-0000-0000-000000000000"
    response = client.delete(f"/api/tasks/{fake_id}")
    assert response.status_code == 404
