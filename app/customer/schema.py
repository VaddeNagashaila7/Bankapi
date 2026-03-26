from pydantic import BaseModel, EmailStr
from typing import Optional

class CustomerCreate(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    address: Optional[str] = None

class CustomerUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    address: Optional[str] = None

class CustomerResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    phone: Optional[str]
    address: Optional[str]

    model_config = {"from_attributes": True}
# # app/customer/schema.py

# from pydantic import BaseModel, EmailStr
# from typing import Optional


# class CustomerCreate(BaseModel):
#     full_name: str
#     email: EmailStr
#     phone: Optional[str] = None
#     address: Optional[str] = None


# class CustomerUpdate(BaseModel):
#     full_name: Optional[str] = None
#     email: Optional[EmailStr] = None
#     phone: Optional[str] = None
#     address: Optional[str] = None


# class CustomerResponse(BaseModel):
#     id: int
#     full_name: str
#     email: EmailStr
#     phone: Optional[str]
#     address: Optional[str]

#     class Config:
#         orm_mode = True