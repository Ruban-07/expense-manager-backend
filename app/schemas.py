from pydantic import BaseModel
from typing import List, Optional
from datetime import date

# Auth schemas
class UserCreate(BaseModel):
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

# Category schemas
class CategoryBase(BaseModel):
    name: str

class CategoryCreate(CategoryBase):
    pass

class Category(CategoryBase):
    id: int

    class Config:
        from_attributes = True

class CategoryUpdate(CategoryBase):
    pass

# Expense schemas
class ExpenseBase(BaseModel):
    amount: float
    note: Optional[str] = None
    date: date
    category_id: int

class ExpenseCreate(ExpenseBase):
    pass

class Expense(ExpenseBase):
    id: int
    category_name: Optional[str] = None

    class Config:
        from_attributes = True

class ExpenseUpdate(BaseModel):
    amount: Optional[float] = None
    note: Optional[str] = None
    date: Optional[date] = None
    category_id: Optional[int] = None

# Summary schemas
class CategoryTotal(BaseModel):
    name: str
    total: float

class MonthlySummary(BaseModel):
    total: float
    categories: List[CategoryTotal]
