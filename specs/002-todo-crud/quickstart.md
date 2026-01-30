# Quickstart Guide: Todo CRUD Operations

## Prerequisites

- Node.js 18+ for frontend development
- Python 3.11+ for backend development
- Neon PostgreSQL account and database setup
- JWT authentication system from Spec 1

## Environment Setup

Create a `.env` file in the backend directory with the following variables:

### Backend (.env)
```bash
# Database
NEON_DATABASE_URL="postgresql://username:password@ep-xxxxxx.us-east-1.aws.neon.tech/dbname?sslmode=require"

# JWT Configuration (from Spec 1)
BETTER_AUTH_SECRET=your-super-secret-key-here
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15

# Environment (development, testing, production)
ENVIRONMENT=development
```

## Installation

### Backend Setup
```bash
cd backend
pip install fastapi uvicorn sqlmodel psycopg2-binary python-jose[cryptography] python-multipart python-redis
```

### Frontend Setup
```bash
cd frontend
npm install next react react-dom
npm install axios  # For API requests with JWT
```

## Running the Application

### Backend
```bash
cd backend
uvicorn src.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm run dev
```

## Key Components

### Backend
- Todo model and schema in `src/models/todo.py` and `src/schemas/todo.py`
- Todo CRUD endpoints in `src/api/v1/todo.py`
- Database session management in `src/database/session.py`
- JWT verification utilities in `src/core/security.py`

### Frontend
- Todo list page in `src/app/todos/page.js`
- Add todo form in `src/app/todos/add/page.js`
- Todo API service in `src/services/todo-api.js`
- Todo components in `src/components/todo/`

## API Endpoints

### Todo Operations
- `GET /api/v1/todos` - List all todos for the authenticated user
- `POST /api/v1/todos` - Create a new todo
- `GET /api/v1/todos/{id}` - Get a specific todo
- `PATCH /api/v1/todos/{id}` - Update a todo partially
- `DELETE /api/v1/todos/{id}` - Delete a todo

## Testing the Todo Operations

1. Authenticate and obtain a JWT token (from Spec 1)
2. Create a new todo using POST /api/v1/todos
3. Verify the todo is created and accessible only to the owner
4. Update the todo using PATCH /api/v1/todos/{id}
5. Toggle completion status
6. Delete the todo using DELETE /api/v1/todos/{id}

## Troubleshooting

- **Authentication errors**: Ensure JWT token is properly set in Authorization header
- **Database connection errors**: Verify NEON_DATABASE_URL is correctly configured
- **Cross-user access**: Check that JWT token user ID matches todo owner ID
- **Permission errors**: Verify that JWT middleware is applied to all endpoints