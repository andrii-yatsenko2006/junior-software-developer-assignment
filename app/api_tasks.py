from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

# Router for task-related endpoints with a specific tag for documentation
router = APIRouter(prefix="/tasks", tags=["Tasks Management"])

# In-memory database for storing tasks during the session
tasks_db = []

# Data model for a Task with type validation
class Task(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    priority: str = "low"

@router.get("", response_model=List[Task])
def get_all_tasks():
    """Retrieve all tasks from the list."""
    return tasks_db

@router.post("", response_model=Task)
def create_task(task: Task):
    """Create a new task and add it to the list."""
    if any(t.id == task.id for t in tasks_db):
        raise HTTPException(status_code=400, detail="Task with this ID already exists")
    tasks_db.append(task)
    return task

@router.put("/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: Task):
    """Update an existing task by searching for its ID."""
    for i, task in enumerate(tasks_db):
        if task.id == task_id:
            tasks_db[i] = updated_task
            return updated_task
    raise HTTPException(status_code=404, detail="Task not found")

@router.delete("/{task_id}")
def delete_task(task_id: int):
    """Remove a task from the list by its ID."""
    for i, task in enumerate(tasks_db):
        if task.id == task_id:
            tasks_db.pop(i)
            return {"status": "success", "message": f"Task {task_id} deleted"}
    raise HTTPException(status_code=404, detail="Task not found")