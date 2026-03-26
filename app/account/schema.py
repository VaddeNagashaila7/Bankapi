# app/account/schema.py

from pydantic import BaseModel
from typing import Optional


class AccountCreate(BaseModel):
    customer_id: int
    account_type: str
    initial_deposit: float = 0.0


class AccountResponse(BaseModel):
    id: int
    customer_id: int
    account_type: str
    balance: float

    class Config:
        orm_mode = True
        
