# FastAPI Task Manager API

A simple REST API built with FastAPI for managing tasks. This project was created as a learning exercise to understand CRUD (Create, Read, Update, Delete) operations, routing, request validation, and HTTP status codes.

## Features

- View all tasks
- View a single task by ID
- Create a new task
- Update an existing task
- Delete a task
- Input validation
- Proper HTTP status codes

## Technologies

- Python 3
- FastAPI
- Uvicorn
- Pydantic

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd <project-folder>
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### macOS/Linux

```bash
source venv/bin/activate
```

4. Install dependencies:

```bash
pip install fastapi uvicorn
```

## Run the Application

```bash
uvicorn main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Interactive API documentation:

```
http://127.0.0.1:8000/docs
```

Alternative documentation:

```
http://127.0.0.1:8000/redoc
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{id}` | Get a task by ID |
| POST | `/tasks` | Create a new task |
| PUT | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

## Example Task

```json
{
  "id": 1,
  "title": "Learn FastAPI",
  "done": false
}
```

## HTTP Status Codes

- `200 OK` – Successful GET or PUT request
- `201 Created` – Task created successfully
- `204 No Content` – Task deleted successfully
- `400 Bad Request` – Invalid input
- `404 Not Found` – Task not found

## Notes

- Tasks are stored in memory using a Python list.
- Data is not persisted; restarting the application resets the task list.

## License

This project is intended for learning and educational purposes.