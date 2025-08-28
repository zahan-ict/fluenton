from fastapi import FastAPI
from app.api.v1 import user

app = FastAPI(title="Learning Platform API")
app.include_router(user.router, prefix="/api/v1/user", tags=["user"])