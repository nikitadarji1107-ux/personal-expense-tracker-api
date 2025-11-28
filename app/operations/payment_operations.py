from sqlalchemy.orm import Session
from app.models import PaymentMethod

def create_payment_method(db: Session, name: str):
    db_payment = PaymentMethod(name=name)
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment

def get_payment_methods(db: Session):
    return db.query(PaymentMethod).all()

def get_payment_method_by_name(db: Session, name: str):
    return db.query(PaymentMethod).filter(PaymentMethod.name == name).first()
