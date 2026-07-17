from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

tasks = [
    {
        "id": 1,
        "title": "Learn FastAPI with FlyRank",
        "done": False
    }, 
    {
        "id": 2,
        "title": "Build a Todo App with CRUD.",
        "done": False
    }, 
    {
        "id": 3,
        "title": "Commit to Git for history and tracking",
        "done": False
    }
]

class TaskCreate(BaseModel):
    title: str

class TaskUpdate(BaseModel):
    title:  str
    done: bool

@app.get("/")
def home():
    return {"message": "Hello World!"}

@app.get("/health")
def get_health():
    return {
        "status": "OK"
    }

@app.get("/tasks")
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "done": False
    }

    tasks.append(new_task)
    return new_task
    
    
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: TaskUpdate):
    for task in tasks:
        if task["id"] == task_id:
            if not updated_task.title.strip():
                raise HTTPException(status_code=400, detail="Title cannot be empty")
            task["title"] = updated_task.title
            task["done"]=updated_task.done
            return task
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found.")

@app.delete("/tasks/{task_id}", status_code =204)
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")