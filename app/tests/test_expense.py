from app.operations import expense_operations, user_operations, category_operations, payment_operations
from datetime import date

def test_create_expense(db_session):
    # Setup dependencies
    user = user_operations.create_user(db_session, "Nikita")
    category = category_operations.create_category(db_session, "Food")
    payment = payment_operations.create_payment_method(db_session, "Card")
    
    # Create expense
    expense = expense_operations.create_expense(
        db=db_session,
        amount=50.0,
        description="Lunch",
        date_val=date(2023, 10, 27),
        user_id=user.id,
        category_id=category.id,
        payment_id=payment.id
    )
    
    assert expense.id is not None
    assert expense.amount == 50.0
    assert expense.description == "Lunch"
    assert expense.category.name == "Food"

def test_read_expenses(db_session):
    # Setup
    user = user_operations.create_user(db_session, "Nikita")
    category = category_operations.create_category(db_session, "Food")
    payment = payment_operations.create_payment_method(db_session, "Cash")
    
    expense_operations.create_expense(
        db=db_session,
        amount=20.0,
        description="Coffee",
        date_val=date(2023, 10, 28),
        user_id=user.id,
        category_id=category.id,
        payment_id=payment.id
    )
    
    expenses = expense_operations.get_all_expenses(db_session)
    assert len(expenses) == 1
    assert expenses[0].amount == 20.0
    assert expenses[0].category.name == "Food"

def test_update_expense(db_session):
    # Setup
    user = user_operations.create_user(db_session, "Nikita")
    category = category_operations.create_category(db_session, "Food")
    payment = payment_operations.create_payment_method(db_session, "Card")
    
    expense = expense_operations.create_expense(
        db=db_session,
        amount=100.0,
        description="Groceries",
        date_val=date(2023, 10, 29),
        user_id=user.id,
        category_id=category.id,
        payment_id=payment.id
    )
    
    # Update
    updated_expense = expense_operations.update_expense(
        db=db_session,
        expense_id=expense.id,
        amount=150.0,
        description="Big Groceries"
    )
    
    assert updated_expense.amount == 150.0
    assert updated_expense.description == "Big Groceries"
    
    # Verify via read
    expenses = expense_operations.get_all_expenses(db_session)
    assert expenses[0].amount == 150.0

def test_delete_expense(db_session):
    # Setup
    user = user_operations.create_user(db_session, "Nikita")
    category = category_operations.create_category(db_session, "Food")
    payment = payment_operations.create_payment_method(db_session, "Card")
    
    expense = expense_operations.create_expense(
        db=db_session,
        amount=100.0,
        description="Groceries",
        date_val=date(2023, 10, 29),
        user_id=user.id,
        category_id=category.id,
        payment_id=payment.id
    )
    
    # Delete
    success = expense_operations.delete_expense(db_session, expense.id)
    assert success is True
    
    # Verify gone
    expenses = expense_operations.get_all_expenses(db_session)
    assert len(expenses) == 0
