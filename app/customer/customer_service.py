from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.customer_model import Customer
from .schema import CustomerCreate, CustomerUpdate

class CustomerService:

    def create_customer(self, db: Session, data: CustomerCreate):
        existing = db.query(Customer).filter(Customer.email == data.email).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Customer with this email already exists"
            )

        customer = Customer(
            full_name=data.full_name,
            email=data.email,
            phone=data.phone,
            address=data.address
        )

        db.add(customer)
        db.commit()
        db.refresh(customer)
        return customer

    def get_customer(self, db: Session, customer_id: int):
        customer = db.query(Customer).filter(Customer.id == customer_id).first()
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Customer not found"
            )
        return customer

    def update_customer(self, db: Session, customer_id: int, data: CustomerUpdate):
        customer = self.get_customer(db, customer_id)

        for field, value in data.dict(exclude_unset=True).items():
            setattr(customer, field, value)

        db.commit()
        db.refresh(customer)
        return customer

    def delete_customer(self, db: Session, customer_id: int):
        customer = self.get_customer(db, customer_id)
        db.delete(customer)
        db.commit()
        return {"message": "Customer deleted successfully"}
# # app/customer/customer_service.py

# from sqlalchemy.orm import Session
# from fastapi import HTTPException, status
# from app.models.customer_model import Customer
# from .schema import CustomerCreate, CustomerUpdate


# class CustomerService:

#     def create_customer(self, db: Session, data: CustomerCreate):
#         existing = db.query(Customer).filter(Customer.email == data.email).first()
#         if existing:
#             raise HTTPException(
#                 status_code=status.HTTP_400_BAD_REQUEST,
#                 detail="Customer with this email already exists"
#             )

#         customer = Customer(
#             full_name=data.full_name,
#             email=data.email,
#             phone=data.phone,
#             address=data.address
#         )

#         db.add(customer)
#         db.commit()
#         db.refresh(customer)
#         return customer

#     def get_customer(self, db: Session, customer_id: int):
#         customer = db.query(Customer).filter(Customer.id == customer_id).first()
#         if not customer:
#             raise HTTPException(
#                 status_code=status.HTTP_404_NOT_FOUND,
#                 detail="Customer not found"
#             )
#         return customer

#     def update_customer(self, db: Session, customer_id: int, data: CustomerUpdate):
#         customer = self.get_customer(db, customer_id)

#         if data.full_name is not None:
#             customer.full_name = data.full_name
#         if data.email is not None:
#             customer.email = data.email
#         if data.phone is not None:
#             customer.phone = data.phone
#         if data.address is not None:
#             customer.address = data.address

#         db.commit()
#         db.refresh(customer)
#         return customer

#     def delete_customer(self, db: Session, customer_id: int):
#         customer = self.get_customer(db, customer_id)

#         db.delete(customer)
#         db.commit()

#         return {"message": "Customer deleted successfully"}