from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.account_model import Account
from .transaction_validator import TransactionValidator


class TransactionService:

    def deposit(self, db: Session, account_id: int, amount: float):
        account = db.query(Account).filter(Account.id == account_id).first()
        TransactionValidator.ensure_account_exists(account)

        account.balance += amount
        db.commit()
        db.refresh(account)

        return {
            "transaction_status": "Deposit successful",
            "new_balance": account.balance
        }

    def withdraw(self, db: Session, account_id: int, amount: float):
        account = db.query(Account).filter(Account.id == account_id).first()
        TransactionValidator.ensure_account_exists(account)
        TransactionValidator.ensure_sufficient_balance(account, amount)

        account.balance -= amount
        db.commit()
        db.refresh(account)

        return {
            "transaction_status": "Withdrawal successful",
            "new_balance": account.balance
        }

    def transfer(self, db: Session, from_id: int, to_id: int, amount: float):
        TransactionValidator.prevent_self_transfer(from_id, to_id)

        from_account = db.query(Account).filter(Account.id == from_id).first()
        to_account = db.query(Account).filter(Account.id == to_id).first()

        TransactionValidator.ensure_account_exists(from_account)
        TransactionValidator.ensure_account_exists(to_account)
        TransactionValidator.ensure_sufficient_balance(from_account, amount)

        from_account.balance -= amount
        to_account.balance += amount

        db.commit()
        db.refresh(from_account)
        db.refresh(to_account)

        return {
            "transaction_status": "Transfer successful",
            "new_balance": from_account.balance
        }