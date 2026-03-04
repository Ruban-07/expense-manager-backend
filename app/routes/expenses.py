from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from sqlalchemy import func
from ..database import get_db
from .. import models, schemas
from ..deps import get_current_user

router = APIRouter()

@router.post("/", response_model=schemas.Expense)
def create_expense(expense: schemas.ExpenseCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    # Check if category belongs to user
    category = db.query(models.Category).filter(models.Category.id == expense.category_id, models.Category.user_id == current_user.id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    db_expense = models.Expense(amount=expense.amount, note=expense.note, date=expense.date, category_id=expense.category_id, user_id=current_user.id)
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    # Add category name
    db_expense.category_name = category.name
    return db_expense

@router.get("/", response_model=List[schemas.Expense])
def read_expenses(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    expenses = db.query(models.Expense).join(models.Category).filter(models.Expense.user_id == current_user.id).all()
    for exp in expenses:
        exp.category_name = exp.category.name
    return expenses

@router.put("/{expense_id}", response_model=schemas.Expense)
def update_expense(expense_id: int, expense: schemas.ExpenseUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_expense = db.query(models.Expense).filter(models.Expense.id == expense_id, models.Expense.user_id == current_user.id).first()
    if not db_expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    # Check category if updating
    if expense.category_id:
        category = db.query(models.Category).filter(models.Category.id == expense.category_id, models.Category.user_id == current_user.id).first()
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
    for key, value in expense.dict(exclude_unset=True).items():
        setattr(db_expense, key, value)
    db.commit()
    db.refresh(db_expense)
    db_expense.category_name = db_expense.category.name
    return db_expense

@router.delete("/{expense_id}")
def delete_expense(expense_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_expense = db.query(models.Expense).filter(models.Expense.id == expense_id, models.Expense.user_id == current_user.id).first()
    if not db_expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    db.delete(db_expense)
    db.commit()
    return {"message": "Expense deleted"}

@router.get("/summary/monthly", response_model=schemas.MonthlySummary)
def get_monthly_summary(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    current_month = datetime.utcnow().month
    current_year = datetime.utcnow().year
    # Total expenses
    total = db.query(func.sum(models.Expense.amount)).filter(
        models.Expense.user_id == current_user.id,
        func.extract('month', models.Expense.date) == current_month,
        func.extract('year', models.Expense.date) == current_year
    ).scalar() or 0.0
    # Category totals
    category_totals = db.query(
        models.Category.name,
        func.sum(models.Expense.amount).label('total')
    ).join(models.Expense).filter(
        models.Expense.user_id == current_user.id,
        func.extract('month', models.Expense.date) == current_month,
        func.extract('year', models.Expense.date) == current_year
    ).group_by(models.Category.name).all()
    categories = [schemas.CategoryTotal(name=ct[0], total=ct[1] or 0.0) for ct in category_totals]
    return schemas.MonthlySummary(total=total, categories=categories)
