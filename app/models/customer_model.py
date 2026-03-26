# app/models/customer_model.py

from sqlalchemy import Column, Integer, String
from app.models.base import BaseModel


class Customer(BaseModel):
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    phone = Column(String(20), unique=True, nullable=True)
    address = Column(String(200), nullable=True)