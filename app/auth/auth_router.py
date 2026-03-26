from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db

from .schema import (
    RegisterRequest,
    RegisterResponse,
    LoginRequest,
    LoginResponse
)
from .auth_service import AuthService

router = APIRouter()
service = AuthService()


@router.post("/register", response_model=RegisterResponse)
def register(request: RegisterRequest, db: Session = Depends(get_db)):
    return service.register(db, request.username, request.password)


@router.post("/login", response_model=LoginResponse)
def login(request: LoginRequest, db: Session = Depends(get_db)):
    return service.login(db, request.username, request.password)
# # app/auth/auth_router.py

# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
# from app.database import get_db

# from .schema import LoginRequest, LoginResponse
# from .auth_service import AuthService

# router = APIRouter()
# service = AuthService()


# @router.post("/login", response_model=LoginResponse)
# def login(request: LoginRequest, db: Session = Depends(get_db)):
#     return service.login(db, request.username, request.password)
