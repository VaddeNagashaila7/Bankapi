# app/account/account_service.py

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.account_model import Account
from app.models.customer_model import Customer
from .schema import AccountCreate


class AccountService:

    def create_account(self, db: Session, data: AccountCreate):
        customer = db.query(Customer).filter(Customer.id == data.customer_id).first()
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Customer not found"
            )

        account = Account(
            customer_id=data.customer_id,
            account_type=data.account_type,
            balance=data.initial_deposit
        )

        db.add(account)
        db.commit()
        db.refresh(account)

        return account

    def get_account(self, db: Session, account_id: int):
        account = db.query(Account).filter(Account.id == account_id).first()
        if not account:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Account not found"
            )
        return account