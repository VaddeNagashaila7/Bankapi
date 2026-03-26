# app/models/account_model.py

from sqlalchemy import Column, Integer, Float, String, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import BaseModel


class Account(BaseModel):
    id = Column(Integer, primary_key=True, index=True)
    
    customer_id = Column(Integer, ForeignKey("customer.id"), nullable=False)
    account_type = Column(String(20), nullable=False)      # "savings", "current"
    balance = Column(Float, default=0.0)

    customer = relationship("Customer", backref="accounts")