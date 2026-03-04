# ExpenseFlow - Personal Expense Manager Backend

A production-ready REST API backend for managing personal expenses, built with FastAPI, PostgreSQL, and JWT authentication.

## Features

- User registration and login with JWT authentication
- CRUD operations for expense categories
- CRUD operations for expenses
- Monthly expense summaries with category breakdowns
- Secure access control (users can only access their own data)

## Tech Stack

- **Python 3.10+**
- **FastAPI** - Modern, fast web framework for building APIs
- **PostgreSQL** - Robust relational database
- **SQLAlchemy** - SQL toolkit and ORM
- **JWT** - Secure token-based authentication
- **Pydantic** - Data validation and serialization

## Project Structure

```
expense-manager-backend/
│── app/
│   ├── main.py                 # FastAPI application entry point
│   ├── database.py             # Database configuration and session
│   ├── models.py               # SQLAlchemy database models
│   ├── schemas.py              # Pydantic request/response schemas
│   ├── auth.py                 # JWT token creation and verification
│   ├── deps.py                 # Dependency injection for authentication
│   ├── routes/
│   │   ├── auth.py             # Authentication endpoints
│   │   ├── categories.py       # Category management endpoints
│   │   ├── expenses.py         # Expense management and summary endpoints
│   ├── utils/
│   │   ├── security.py         # Password hashing utilities
│── requirements.txt            # Python dependencies
│── .env                        # Environment variables
│── README.md                   # This file
```

## Setup Instructions

### Prerequisites

- Python 3.10 or higher
- PostgreSQL installed and running locally
- Virtualenv (recommended)

### 1. Clone or Download the Project

Navigate to your desired directory and create the project folder:

```bash
cd /home/ruban/CascadeProjects
# The project is already set up in expense-manager-backend/
```

### 2. Create and Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up PostgreSQL Database

1. Create a PostgreSQL database named `expense_manager`:
   ```sql
   CREATE DATABASE expense_manager;
   ```

2. Update the `.env` file with your PostgreSQL credentials:
   ```
   DATABASE_URL=postgresql://your_username:your_password@localhost:5432/expense_manager
   SECRET_KEY=your_very_secure_secret_key_here
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=60
   ```

   **Important:** Replace `your_username`, `your_password`, and `your_very_secure_secret_key_here` with actual values.

### 5. Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

## API Documentation

Once the server is running, visit `http://127.0.0.1:8000/docs` for interactive API documentation powered by Swagger UI.

## API Endpoints

### Authentication

- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login and get JWT token

### Categories (Protected)

- `POST /categories` - Create a new category
- `GET /categories` - Get all user's categories
- `PUT /categories/{id}` - Update a category
- `DELETE /categories/{id}` - Delete a category

### Expenses (Protected)

- `POST /expenses` - Create a new expense
- `GET /expenses` - Get all user's expenses
- `PUT /expenses/{id}` - Update an expense
- `DELETE /expenses/{id}` - Delete an expense
- `GET /expenses/summary/monthly` - Get monthly expense summary

## Example API Usage

### 1. Register a User

```bash
curl -X POST "http://127.0.0.1:8000/auth/register" \
-H "Content-Type: application/json" \
-d '{"email": "user@example.com", "password": "securepassword"}'
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 2. Login

```bash
curl -X POST "http://127.0.0.1:8000/auth/login" \
-H "Content-Type: application/json" \
-d '{"email": "user@example.com", "password": "securepassword"}'
```

### 3. Create a Category (Use token from login)

```bash
curl -X POST "http://127.0.0.1:8000/categories" \
-H "Content-Type: application/json" \
-H "Authorization: Bearer YOUR_JWT_TOKEN" \
-d '{"name": "Food"}'
```

### 4. Add an Expense

```bash
curl -X POST "http://127.0.0.1:8000/expenses" \
-H "Content-Type: application/json" \
-H "Authorization: Bearer YOUR_JWT_TOKEN" \
-d '{
  "amount": 25.50,
  "note": "Lunch at restaurant",
  "date": "2023-10-15",
  "category_id": 1
}'
```

### 5. Get Monthly Summary

```bash
curl -X GET "http://127.0.0.1:8000/expenses/summary/monthly" \
-H "Authorization: Bearer YOUR_JWT_TOKEN"
```

Response:
```json
{
  "total": 125.75,
  "categories": [
    {
      "name": "Food",
      "total": 75.25
    },
    {
      "name": "Transportation",
      "total": 50.50
    }
  ]
}
```

## Database Schema

### Users Table
- `id` (Primary Key)
- `email` (Unique)
- `hashed_password`

### Categories Table
- `id` (Primary Key)
- `name`
- `user_id` (Foreign Key to users.id)

### Expenses Table
- `id` (Primary Key)
- `amount` (Float)
- `note` (String, Optional)
- `date` (Date)
- `category_id` (Foreign Key to categories.id)
- `user_id` (Foreign Key to users.id)

## Security Features

- Passwords are hashed using bcrypt
- JWT tokens expire after 60 minutes
- Users can only access their own data
- Input validation with Pydantic
- SQL injection prevention with SQLAlchemy ORM

## Development Notes

- The application automatically creates database tables on startup
- All protected routes require a valid JWT token in the Authorization header
- Error responses follow standard HTTP status codes
- The monthly summary calculates totals for the current month only

## Testing

To test the API, you can use tools like:
- Postman
- curl (as shown in examples)
- Swagger UI at `/docs`

Ensure PostgreSQL is running and the database is created before starting the application.
