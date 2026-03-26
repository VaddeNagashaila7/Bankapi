from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db

from .schema import CustomerCreate, CustomerResponse, CustomerUpdate
from .customer_service import CustomerService

router = APIRouter()
service = CustomerService()

@router.post("/", response_model=CustomerResponse)
def create_customer(data: CustomerCreate, db: Session = Depends(get_db)):
    return service.create_customer(db, data)

@router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    return service.get_customer(db, customer_id)

@router.put("/{customer_id}", response_model=CustomerResponse)
def update_customer(customer_id: int, data: CustomerUpdate, db: Session = Depends(get_db)):
    return service.update_customer(db, customer_id, data)

@router.delete("/{customer_id}")
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    return service.delete_customer(db, customer_id)
# # app/customer/customer_router.py

# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
# from app.database import get_db

# from .schema import (
#     CustomerCreate,
#     CustomerUpdate,
#     CustomerResponse
# )
# from .customer_service import CustomerService

# router = APIRouter()
# service = CustomerService()


# @router.post("/", response_model=CustomerResponse)
# def create_customer(data: CustomerCreate, db: Session = Depends(get_db)):
#     return service.create_customer(db, data)


# @router.get("/{customer_id}", response_model=CustomerResponse)
# def get_customer(customer_id: int, db: Session = Depends(get_db)):
#     return service.get_customer(db, customer_id)


# @router.put("/{customer_id}", response_model=CustomerResponse)
# def update_customer(customer_id: int, data: CustomerUpdate, db: Session = Depends(get_db)):
#     return service.update_customer(db, customer_id, data)


# @router.delete("/{customer_id}")
# def delete_customer(customer_id: int, db: Session = Depends(get_db)):
#     return service.delete_customer(db, customer_id)