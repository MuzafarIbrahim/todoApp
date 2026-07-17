from fastapi import FastAPI

app = FastAPI()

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
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"],
    }