from sqlalchemy.orm import Session
from app.models import User

def create_user(db: Session, name: str, email: str = None):
    db_user = User(name=name, email=email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_name(db: Session, name: str):
    return db.query(User).filter(User.name == name).first()

def get_users(db: Session):
    return db.query(User).all()
