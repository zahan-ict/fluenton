from fastapi import APIRouter,Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.model import user_model

from app.service import user_service
router = APIRouter()

@router.get("/")
def read_root():
    return {"Hello": "World"}

@router.post("/", response_model=user_model.UserResponse)
def register(user: user_model.UserCreate, db: Session = Depends(get_db)):
    db_user = user_service.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return user_service.create_user(db, user)

@router.get("/{user_id}", response_model=user_model.UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = user_service.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user