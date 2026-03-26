# app/models/transaction_model.py

from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.base import BaseModel


class Transaction(BaseModel):
    id = Column(Integer, primary_key=True, index=True)

    account_id = Column(Integer, ForeignKey("account.id"), nullable=False)
    amount = Column(Float, nullable=False)

    transaction_type = Column(
        String(20), nullable=False
    )   # "deposit", "withdraw", "transfer"

    timestamp = Column(DateTime, default=datetime.utcnow)

    account = relationship("Account", backref="transactions")