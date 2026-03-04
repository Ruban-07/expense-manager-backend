from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import auth, categories, expenses
from app.database import engine
from app import models

# Create DB tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ExpenseFlow",
    description="Personal Expense Manager Backend",
    version="1.0.0"
)

# ✅ CORS MUST COME BEFORE ROUTERS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(categories.router, prefix="/categories", tags=["categories"])
app.include_router(expenses.router, prefix="/expenses", tags=["expenses"])

@app.get("/")
def read_root():
    return {"message": "Welcome to ExpenseFlow API"}