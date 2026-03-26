The Bank API is a modular, secure, and scalable backend application built using FastAPI. It simulates real‑world banking operations, including authentication, customer onboarding, account management, and financial transactions. The project follows clean architecture principles, separating concerns across routers, services, models, utilities, and core configuration.
This API is ideal for backend learning, banking simulations, enterprise‑level backend architecture practice, or as a foundation for a full banking platform.

****Features
Authentication: JWT‑based login
Secure password hashing using Passlib + bcrypt/argon2
Token validation middleware

Customer Management:Create, update, delete customers
Retrieve one or many customers
Pagination support

Account Management:Open new accounts
Check balances
Link accounts to customers

Transaction Module:Deposit
Withdraw
Transfer between accounts with validations
Automatic transaction logging

Scalable Architecture Clean separation of routers, services, models, and schemas
Centralized config and logging
Easy to extend (Loans, Cards, Branches, etc.)


########Project Structure
BANKAPI/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── __init__.py
│
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   ├── logging.py
│   │   ├── exceptions.py
│   │   └── __init__.py
│
│   ├── models/
│   │   ├── user.py
│   │   ├── base.py
│   │   ├── customer_model.py
│   │   ├── account_model.py
│   │   ├── transaction_model.py
│   │   └── __init__.py
│
│   ├── utils/
│   │   ├── hashing.py
│   │   ├── jwt_handler.py
│   │   ├── helpers.py
│   │   ├── pagination.py
│   │   └── __init__.py
│
│   ├── auth/
│   │   ├── auth_router.py
│   │   ├── auth_service.py
│   │   ├── schema.py
│   │   └── __init__.py
│
│   ├── customer/
│   │   ├── customer_router.py
│   │   ├── customer_service.py
│   │   ├── schema.py
│   │   └── __init__.py
│
│   ├── account/
│   │   ├── account_router.py
│   │   ├── account_service.py
│   │   ├── schema.py
│   │   └── __init__.py
│
│   ├── transaction/
│   │   ├── transaction_router.py
│   │   ├── transaction_service.py
│   │   ├── transaction_validator.py
│   │   ├── schema.py
│   │   └── __init__.py
│
│   ├── routers/
│   │   ├── router_registry.py
│   │   ├── main.py
│   │   └── __init__.py
│
├── tests/
│   ├── test_auth.py
│   ├── test_customer.py
│   ├── test_account.py
│   └── test_transaction.py
│
├── bank.db
├── database.db
├── .env
└── requirements.txt

main.py
Application entry point → loads routers & starts FastAPI app.
routers/
All API route definitions grouped by modules.
models/
SQLAlchemy ORM models representing database tables.
schemas/
Pydantic models for request validation & response formatting.
services/
Business logic layer (auth, customer, account, transaction).
utils/
Helper functions: hashing, JWT, paging, common helpers.
core/
Configuration, custom exceptions, security, logging.
database.py
Database engine + session generator.

***************INSTALLATION*********************
Create Project Folder
mkdir bankapi
cd bankapi

Create Virtual Environment
python -m venv bankapienv
bankapienv\scripts\activate.bat   # Windows

Install Dependencies
pip install fastapi
pip install "uvicorn[standard]"
pip install sqlalchemy
pip install PyJWT
pip install pydantic-settings==2.2.1
pip install alembic
pip install passlib[argon2]
pip install -r requirements.txt

**********************Running the Project**************
uvicorn app.main:app --reload

The server will start at:http://127.0.0.1:8000

Swagger UI (API docs):http://127.0.0.1:8000/docs

**Environment Variables:(.env)
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./bank.db

*****************API Documentation*****************
provides a complete description of all API endpoints included in the Bank API backend system.
All responses follow the structure:
{
  "status": "success / error",
  "message": "Description",
  "data": {},
  "errors": {}
}

Base url:http://localhost:8000
swagger ui:http://localhost:8000/docs

*Authentication API*
Authentication is JWT-based.
Every protected endpoint requires the header:Authorization: Bearer <access_token>
 1. User Registration
POST /auth/register:Request Body
{
  "username": "Shaila",
  "password": "Shaila123",
  "email": "shaila@gmail.com"
}
Successful Response (201)
{
  "status": "success",
  "message": "User registered successfully"
}
Error response(400)
{
  "status": "success",
  "message": "User registered successfully"
}
2. User Login
POST /auth/login :Request Body
{
  "username": "Shaila",
  "password": "Shaila123"
}
Successful Response (200):{
  "access_token": "jwt_token_here",
  "token_type": "bearer"
}
Error Response (401):{
  "detail": "Invalid username or password"
}
***Customer API***
1. Create Customer
POST /customers/Requires Auth:Request Body
{
  "name": "Shaila",
  "email": "Shaila123",
  "phone": "9876543210",
  "address": "Bangalore"
}
Successful Response (201):{
  "customer_id": 1,
  "name": "Shaila",
  "email": "Shaila123",
  "phone": "9876543210",
  "address": "Bangalore"
}
2.Get Customer by ID
GET /customers/{customer_id}
Requires Auth Successful Response (200):{
  "customer_id": 1,
  "name": "Shaila",
  "email": "Shaila@gamil.com",
  "phone": "9876543210",
  "address": "Bangalore"
}
Error Response (404):{
  "detail": "Customer not found"
}
3. Update Customer
PUT /customers/{customer_id} Requires Auth Request Body:{
  "name": "Shailavadde Updated",
  "email": "shailavaddenew@example.com",
  "phone": "9876543210",
  "address": "Chennai"
}
Successful Response (200):{
  "message": "Customer updated"
}
4. Delete Customer
DELETE /customers/{customer_id} Requires Auth Successful Response (200):{
  "message": "Customer deleted"
}
**********Account API*********
1. Open Account
POST /accounts/ Requires Auth Request Body:{
  "customer_id": 1,
  "account_type": "savings",
  "initial_balance": 5000
}
 Successful Response (201):{
  "account_id": 101,
  "customer_id": 1,
  "account_type": "savings",
  "balance": 5000
}
2. Get Account Details
GET /accounts/{account_id} Requires Auth Successful Response (200):{
  "account_id": 101,
  "customer_id": 1,
  "account_type": "savings",
  "balance": 5000
}
******Transaction API**********
1. Deposit Money
POST /transactions/deposit Requires Auth Request Body:{
  "account_id": 101,
  "amount": 1000
}
 Successful Response (200):{
  "message": "Deposit successful",
  "new_balance": 6000
}
2. Withdraw Money
POST /transactions/withdraw Requires Auth Request Body:{
  "account_id": 101,
  "amount": 500
}
Successful Response (200):{
  "message": "Withdrawal successful",
  "remaining_balance": 5500
}
Insufficient Balance:{
  "detail": "Insufficient balance"
}
3. Transfer Money
POST /transactions/transfer Requires Auth Request Body:{
  "from_account": 101,
  "to_account": 202,
  "amount": 2000
}
Successful Response (200):{
  "message": "Transfer successful",
  "from_account_balance": 3500,
  "to_account_balance": 7000
}
******Error Handling Structure*****************
Common error responses: 400 – Bad Request:{
  "detail": "Invalid input data"
}
401 – Unauthorized:{
  "detail": "Not authenticated"
}
404 – Not Found:{
  "detail": "Record not found"
}
 500 – Server Error:{
  "detail": "Internal server error"
}
***Validation Rules**********
Customer:Email must be unique
Phone must be 10 digits
Name ≥ 3 characters

Account:Only allowed types: savings, current
Initial balance ≥ 0

Transaction:Amount > 0
Sender must have enough balance
Cannot transfer to same account


*********Authentication Flow Summary******
1️.User logs in → receives JWT
2️.Client sends JWT in headers
3️.Protected routes validate token
4️ User is authorized
