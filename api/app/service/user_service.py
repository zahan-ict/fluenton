from sqlalchemy.orm import Session
from passlib.hash import bcrypt
from app.model.user_model import User, UserCreate

def create_user(db: Session, user: UserCreate):
    # hash password
    hashed_pw = bcrypt.hash(user.password)
    db_user = User(username=user.username, email=user.email, hashed_password=hashed_pw)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()
