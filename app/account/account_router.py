# app/account/account_router.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db

from .schema import AccountCreate, AccountResponse
from .account_service import AccountService

router = APIRouter()
service = AccountService()


@router.post("/create", response_model=AccountResponse)
def create_account(data: AccountCreate, db: Session = Depends(get_db)):
    return service.create_account(db, data)


@router.get("/{account_id}", response_model=AccountResponse)
def get_account(account_id: int, db: Session = Depends(get_db)):
    return service.get_account(db, account_id)
