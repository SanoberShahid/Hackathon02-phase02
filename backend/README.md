# Todo API Backend

This is the backend for the Todo Full-Stack Web Application built with FastAPI, SQLModel, and PostgreSQL.

## Tech Stack

- FastAPI
- SQLModel
- PostgreSQL (Neon)
- JWT Authentication
- Pydantic for data validation

## Setup Instructions

1. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   The `.env` file is already configured with the required environment variables:
   ```env
   NEON_DB_URL=postgresql://neondb_owner:npg_u1VNC0HQoFbz@ep-patient-butterfly-a7ca6qnu-pooler.ap-southeast-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require
   BETTER_AUTH_SECRET=E9szQiUOkKTjnKg8MhDqbGYcbhCYuCqq
   BETTER_AUTH_URL=http://localhost:3000/
   ```

4. **Run the application:**
   ```bash
   python -m uvicorn src.api.main:app --host 127.0.0.1 --port 8000 --reload
   ```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get JWT token
- `GET /api/auth/me` - Get current user info

### Tasks
- `GET /api/tasks` - Get all tasks for authenticated user
- `POST /api/tasks` - Create a new task
- `GET /api/tasks/{id}` - Get a specific task
- `PUT /api/tasks/{id}` - Update a specific task
- `PATCH /api/tasks/{id}/complete` - Toggle task completion status
- `DELETE /api/tasks/{id}` - Delete a specific task

### Health Check
- `GET /api/health` - Check API health status

## Authentication

All task-related endpoints require a valid JWT token in the Authorization header:

```
Authorization: Bearer <token>
```

## Security Features

- JWT-based authentication
- Task ownership verification
- Password hashing with bcrypt
- Input validation with Pydantic
- SQL injection prevention via SQLModel