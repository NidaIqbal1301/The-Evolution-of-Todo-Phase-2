# Quickstart Guide: User Authentication & JWT Authorization

## Prerequisites

- Node.js 18+ for frontend development
- Python 3.11+ for backend development
- Better Auth compatible environment
- FastAPI-compatible Python environment
- Environment variables configured (see below)

## Environment Setup

Create a `.env` file in both frontend and backend directories with the following variables:

### Frontend (.env.local)
```bash
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
BETTER_AUTH_SECRET=your-secret-key-here
NEXT_PUBLIC_JWT_EXPIRATION_TIME=900  # 15 minutes in seconds
```

### Backend (.env)
```bash
BETTER_AUTH_SECRET=your-secret-key-here
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
```

**Important**: Use the same `BETTER_AUTH_SECRET` value in both frontend and backend environments.

## Installation

### Frontend Setup
```bash
cd frontend
npm install @better-auth/react @better-auth/client
npm install axios  # For API requests with JWT
```

### Backend Setup
```bash
cd backend
pip install fastapi uvicorn python-jose[cryptography] python-multipart python-redis
pip install better-auth  # Python bindings if available
```

## Running the Application

### Frontend
```bash
cd frontend
npm run dev
```

### Backend
```bash
cd backend
uvicorn src.main:app --reload --port 8000
```

## Key Components

### Frontend
- Better Auth configuration in `src/lib/auth.js`
- Authentication components in `src/components/auth/`
- API service with JWT attachment in `src/services/api.js`

### Backend
- JWT verification middleware in `src/auth/middleware.py`
- Token validation utilities in `src/auth/utils.py`
- User identification dependencies in `src/auth/dependencies.py`

## Testing the Authentication Flow

1. Navigate to the signup page and create a new account
2. Verify successful login and JWT token retrieval
3. Make an authenticated API request to test JWT attachment and verification
4. Verify that unauthorized requests return 401 status

## Troubleshooting

- **Token validation errors**: Ensure `BETTER_AUTH_SECRET` matches between frontend and backend
- **Expired tokens**: Check that system clocks are synchronized and token expiration is properly handled
- **Cross-origin issues**: Configure CORS appropriately between frontend and backend