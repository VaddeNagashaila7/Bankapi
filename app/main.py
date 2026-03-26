# app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.core.exceptions import http_exception_handler, validation_exception_handler
from app.routers.main import register_routes


# ✅ Create all DB tables
Base.metadata.create_all(bind=engine)

# ✅ Initialize FastAPI application
app = FastAPI(
    title="Bank API",
    description="A scalable banking system built with FastAPI",
    version="1.0.0"
)

# ✅ CORS (Allow Frontend Access)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # update specific domains in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Register global exception handlers
app.add_exception_handler(Exception, http_exception_handler)
app.add_exception_handler(ValueError, validation_exception_handler)

# ✅ Register all routers via registry
register_routes(app)


@app.get("/")
def home():
    return {"message": "Bank API is running successfully ✅"}# from fastapi import FastAPI














# from app.database import Base, engine
# from app.auth.auth_router import router as auth_router
# from app.customer.customer_router import router as customer_router
# from app.account.account_router import router as account_router
# from app.transaction.transaction_router import router as transaction_router

# # ✅ Create all tables (SQLAlchemy)
# Base.metadata.create_all(bind=engine)

# app = FastAPI(
#     title="Bank API",
#     description="A full banking API built with FastAPI",
#     version="1.0.0"
# )


# @app.get("/")
# def root():
#     return {"message": "Bank API is running successfully ✅"}


# # ✅ Register routers
# app.include_router(auth_router, prefix="/auth", tags=["Auth"])
# app.include_router(customer_router, prefix="/customers", tags=["Customers"])
# app.include_router(account_router, prefix="/accounts", tags=["Accounts"])
# app.include_router(transaction_router, prefix="/transactions", tags=["Transactions"])
# from fastapi import FastAPI
# from app.database import Base, engine
# from app.routers.main import register_routes

# app = FastAPI(title="Bank API")

# Base.metadata.create_all(bind=engine)

# register_routes(app)

# @app.get("/")
# def home():
#     return {"message": "Bank API running ✅"}