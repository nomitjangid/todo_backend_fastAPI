# Todo App Backend

FastAPI backend for a Flutter to-do app with LLM-powered task extraction.

## Features

- ✅ Text-based task extraction using LLM (OpenAI)
- ✅ Audio file upload support (no backend STT)
- ✅ Full CRUD operations for tasks
- ✅ PostgreSQL database
- ✅ Docker containerization
- ✅ RESTful API with automatic documentation

## Quick Start

### 1. Clone and Setup

```bash
git clone <repository>
cd backend
cp .env.example .env
```

### 2. Configure Environment

Edit `.env` and add your OpenAI API key:

```bash
OPENAI_API_KEY=sk-your-key-here
```

### 3. Run with Docker

```bash
docker-compose up --build
```

### 4. Access the API

- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

## API Endpoints

### Task Management

- `POST /api/tasks/` - Create a task
- `GET /api/tasks/` - List all tasks
- `GET /api/tasks/{id}` - Get a specific task
- `PUT /api/tasks/{id}` - Update a task
- `DELETE /api/tasks/{id}` - Delete a task
- `POST /api/tasks/{id}/complete` - Mark task as completed

### Task Extraction

- `POST /api/extract/text` - Extract tasks from text (preview)
- `POST /api/extract/text/save` - Extract and save tasks
- `POST /api/extract/audio/upload` - Upload audio file

## Example Usage

### Extract and Save Tasks

```bash
curl -X POST "http://localhost:8000/api/extract/text/save" \
  -H "Content-Type: application/json" \
  -d '{"text": "Buy groceries tomorrow at 5pm and call mom next week"}'
```

### List Tasks

```bash
curl "http://localhost:8000/api/tasks/"
```

### Update Task

```bash
curl -X PUT "http://localhost:8000/api/tasks/1" \
  -H "Content-Type: application/json" \
  -d '{"status": "completed", "completed": true}'
```

## Development

### Run Locally (without Docker)

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Database Migrations

```bash
alembic init alembic
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

## Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration
│   ├── database.py          # Database connection
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── crud.py              # Database operations
│   ├── api/routes/          # API endpoints
│   └── services/            # Business logic
├── uploads/                 # Audio file storage
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

## License

MIT
```

## 14. Initialize Empty Files

```python:app/__init__.py
# Empty file
```

```python:app/api/__init__.py
# Empty file
```

```python:app/api/routes/__init__.py
# Empty file
```

```python:app/services/__init__.py
# Empty file
```

## Running the Project

```bash
cd backend
```

```bash
cp .env.example .env
```

```bash
docker-compose up --build