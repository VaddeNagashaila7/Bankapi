# app/models/user.py

from sqlalchemy import Column, Integer, String
from app.models.base import BaseModel


class User(BaseModel):
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False)