from fastapi import FastAPI, Depends, HTTPException, status, Body
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from app.database import engine, Base, get_db
from app.operations import expense_operations, user_operations, category_operations, payment_operations

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Personal Expense Tracker API")

@app.get("/", include_in_schema=False)
def read_root():
    return {"message": "Welcome to the Expense Tracker API. Go to /docs for Swagger UI."}

@app.post("/add", status_code=status.HTTP_201_CREATED)
def add_expense(
     data: dict = Body(...),
    db: Session = Depends(get_db)
):
    amount = data["amount"]
    description = data.get("description")
    date_str = data["date"]
    date_val = date.fromisoformat(date_str) if isinstance(date_str, str) else date_str
    category_name = data["category_name"]
    payment_name = data["payment_name"]
    user_name = data.get("user_name", "Nikita")

    # Find or create User
    user = user_operations.get_user_by_name(db, user_name)
    if not user:
        user = user_operations.create_user(db, user_name)
    
    # Find or create Category
    category = category_operations.get_category_by_name(db, category_name)
    if not category:
        category = category_operations.create_category(db, category_name)

    # Find or create Payment Method
    payment = payment_operations.get_payment_method_by_name(db, payment_name)
    if not payment:
        payment = payment_operations.create_payment_method(db, payment_name)
    
    new_expense = expense_operations.create_expense(
        db=db,
        amount=amount,
        description=description,
        date_val=date_val,
        user_id=user.id,
        category_id=category.id,
        payment_id=payment.id
    )
    if not new_expense:
        raise HTTPException(status_code=500, detail="Expense not created")
        


    # Return simple dict
    return {
        "id": new_expense.id,
        "amount": new_expense.amount,
        "description": new_expense.description,
        "date": new_expense.date,
        "category_name": category.name,
        "payment_name": payment.name,
        "user_name": user.name
    }

@app.get("/search")
def search_expenses(db: Session = Depends(get_db)):
    expenses = expense_operations.get_all_expenses(db)
    
    return [
        {
            "id": e.id,
            "amount": e.amount,
            "description": e.description,
            "date": e.date,
            "category_name": e.category.name if e.category else None,
            "payment_name": e.payment_method.name if e.payment_method else None,
            "user_name": e.user.name if e.user else None
        }
        for e in expenses
    ]

@app.get("/report")
def show_report(db: Session = Depends(get_db)):
    expenses = expense_operations.get_all_expenses(db)
    
    monthly_totals = {}
    category_totals = {}
    
    for expense in expenses:
        # Monthly total
        month_key = expense.date.strftime("%Y-%m")
        monthly_totals[month_key] = monthly_totals.get(month_key, 0.0) + expense.amount
        
        # Category total
        cat_name = expense.category.name if expense.category else "Unknown"
        category_totals[cat_name] = category_totals.get(cat_name, 0.0) + expense.amount
    
    # Format with Euro sign
    monthly_spending = {k: f"{v} €" for k, v in monthly_totals.items()}
    category_spending = {k: f"{v} €" for k, v in category_totals.items()}
        
    return {
        "monthly_spending": monthly_spending,
        "category_spending": category_spending
    }

@app.put("/update/{expense_id}")
def update_expense(
    expense_id: int,
    data: dict = Body(...),
    db: Session = Depends(get_db)
):
    amount = data.get("amount")
    description = data.get("description")
    date_str = data.get("date")
    date_val = date.fromisoformat(date_str) if isinstance(date_str, str) else date_str
    category_name = data.get("category_name")
    payment_name = data.get("payment_name")
    
    category_id = None
    if category_name:
        category = category_operations.get_category_by_name(db, category_name)
        if not category:
            category = category_operations.create_category(db, category_name)
        category_id = category.id

    payment_id = None
    if payment_name:
        payment = payment_operations.get_payment_method_by_name(db, payment_name)
        if not payment:
            payment = payment_operations.create_payment_method(db, payment_name)
        payment_id = payment.id

    updated_expense = expense_operations.update_expense(
        db=db,
        expense_id=expense_id,
        amount=amount,
        description=description,
        date_val=date_val,
        category_id=category_id,
        payment_id=payment_id
    )
    
    if not updated_expense:
        raise HTTPException(status_code=404, detail="Expense not found")
        
    return {
        "id": updated_expense.id,
        "amount": updated_expense.amount,
        "description": updated_expense.description,
        "date": updated_expense.date,
        "category_name": updated_expense.category.name if updated_expense.category else None,
        "payment_name": updated_expense.payment_method.name if updated_expense.payment_method else None,
        "user_name": updated_expense.user.name if updated_expense.user else None
    }

@app.delete("/delete/{expense_id}")
def delete_expense(expense_id: int, db: Session = Depends(get_db)):
    success = expense_operations.delete_expense(db, expense_id)
    if not success:
        raise HTTPException(status_code=404, detail="Expense not found")
    return {"message": "Expense deleted successfully"}

