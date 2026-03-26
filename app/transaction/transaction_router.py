from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db

from .schema import (
    DepositRequest,
    WithdrawRequest,
    TransferRequest,
    TransactionResponse
)
from .transaction_service import TransactionService

router = APIRouter()
service = TransactionService()


@router.post("/deposit", response_model=TransactionResponse)
def deposit(req: DepositRequest, db: Session = Depends(get_db)):
    return service.deposit(db, req.account_id, req.amount)


@router.post("/withdraw", response_model=TransactionResponse)
def withdraw(req: WithdrawRequest, db: Session = Depends(get_db)):
    return service.withdraw(db, req.account_id, req.amount)


@router.post("/transfer", response_model=TransactionResponse)
def transfer(req: TransferRequest, db: Session = Depends(get_db)):
    return service.transfer(
        db,
        from_id=req.from_account_id,
        to_id=req.to_account_id,
        amount=req.amount
    )