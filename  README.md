
# FastAPI Course Management API

A simple REST API built with FastAPI for managing online courses.

## Features

- Create a new course
- Retrieve all courses
- Retrieve a course by ID
- Delete a course
- Automatic API documentation
- Request validation using Pydantic

## Technologies

- Python
- FastAPI
- Pydantic
- Uvicorn

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/fastapi-assignment.git
cd fastapi-assignment
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the application

```bash
uvicorn main:app --reload
```

## API Documentation

After starting the server, visit:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/courses` | Get all courses |
| POST | `/courses` | Create a course |

## Example Request

POST `/courses`

```json
{
    "name": "Python Backend Development",
    "instructor": "John Doe",
    "duration": 40,
    "website": "https://example.com"
}
```

## License

This project is created for educational and assignment purposes.
