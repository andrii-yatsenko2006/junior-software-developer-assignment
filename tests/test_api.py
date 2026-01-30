from fastapi.testclient import TestClient
from app.main import app

# Create a TestClient to simulate API requests
client = TestClient(app)

def test_create_task():
    """Test creating a new task and check for success."""
    payload = {"id": 1, "title": "Test Task", "priority": "high"}
    response = client.post("/tasks", json=payload)
    assert response.status_code == 200
    assert response.json()["title"] == "Test Task"

def test_create_duplicate_task():
    """Test that creating a task with an existing ID returns a 400 error."""
    payload = {"id": 1, "title": "Duplicate Task"}
    response = client.post("/tasks", json=payload)
    assert response.status_code == 400
    assert "already exists" in response.json()["detail"]

def test_get_tasks():
    """Test retrieving the list of tasks."""
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_update_task():
    """Test updating an existing task."""
    payload = {"id": 1, "title": "Updated Task", "priority": "low"}
    response = client.put("/tasks/1", json=payload)
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Task"

def test_delete_task():
    """Test removing a task by its ID."""
    response = client.delete("/tasks/1")
    assert response.status_code == 200
    assert response.json()["status"] == "success"

def test_delete_non_existent_task():
    """Test deleting a task that does not exist returns a 404 error."""
    response = client.delete("/tasks/999")
    assert response.status_code == 404