from fastapi import FastAPI, HTTPException

app = FastAPI()

tasks = [
    {
        "id": 1,
        "message": "Learn FastAPI with FlyRank",
        "done": False
    }, 
    {
        "id": 2,
        "message": "Build a Todo App with CRUD.",
        "done": False
    }, 
    {
        "id": 3,
        "message": "Commit to Git for history and tracking",
        "done": False
    }
]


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

