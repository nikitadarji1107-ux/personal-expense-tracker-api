from sqlalchemy.orm import Session
from app.models import Expense, User, Category, PaymentMethod
from datetime import date

def create_expense(db: Session, amount: float, description: str, date_val: date, user_id: int, category_id: int, payment_id: int):
    db_expense = Expense(
        amount=amount,
        description=description,
        date=date_val,
        user_id=user_id,
        category_id=category_id,
        payment_id=payment_id #payment method
    )
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense

def get_expenses_by_user(db: Session, user_name: str):
    return db.query(Expense).join(User).filter(User.name == user_name).all()

def get_all_expenses(db: Session):
    return db.query(Expense).all()

def delete_expense(db: Session, expense_id: int):
    db_expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if db_expense:
        db.delete(db_expense)
        db.commit()
        return True
    return False

def update_expense(db: Session, expense_id: int, amount: float = None, description: str = None, date_val: date = None, category_id: int = None, payment_id: int = None):
    db_expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if db_expense:
        if amount is not None:
            db_expense.amount = amount
        if description is not None:
            db_expense.description = description
        if date_val is not None:
            db_expense.date = date_val
        if category_id is not None:
            db_expense.category_id = category_id
        if payment_id is not None:
            db_expense.payment_id = payment_id
        
        db.commit()
        db.refresh(db_expense)
        return db_expense
    return None
