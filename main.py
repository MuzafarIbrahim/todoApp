from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

class Task(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    done: bool = False

tasks_db = [
    {"id": 1, "title": "Buy groceries", "description": "Milk, Bread, Cheese", "done": False},
    {"id": 2, "title": "Learn FastAPI", "description": "Read the official documentation", "done": False},
]

@app.get("/tasks", response_model=List[Task])
def get_tasks():
    """
    Retrieve all tasks.
    """
    return tasks_db

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    """
    Retrieve a single task by its ID.
    """
    task = next((task for task in tasks_db if task["id"] == task_id), None)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: Task):
    """
    Create a new task.
    """
    if any(t["id"] == task.id for t in tasks_db):
        raise HTTPException(status_code=400, detail="Task with this ID already exists")
    tasks_db.append(task.dict())
    return task

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: Task):
    """
    Update an existing task.
    """
    task_index = next((index for index, task in enumerate(tasks_db) if task["id"] == task_id), None)
    if task_index is None:
        raise HTTPException(status_code=404, detail="Task not found")
    if task_id != updated_task.id:
        raise HTTPException(status_code=400, detail="Task ID in the path and body do not match")

    tasks_db[task_index] = updated_task.dict()
    return updated_task

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    """
    Delete a task.
    """
    global tasks_db
    initial_len = len(tasks_db)
    tasks_db = [task for task in tasks_db if task["id"] != task_id]
    if len(tasks_db) == initial_len:
        raise HTTPException(status_code=404, detail="Task not found")
    return

@app.put("/tasks/{task_id}/done", response_model=Task)
def mark_task_as_done(task_id: int):
    """
    Mark a task as done.
    """
    task = next((task for task in tasks_db if task["id"] == task_id), None)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    task["done"] = True
    return task
