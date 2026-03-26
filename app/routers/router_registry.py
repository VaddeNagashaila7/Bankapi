# app/routers/router_registry.py

from app.auth.auth_router import router as auth_router
from app.customer.customer_router import router as customer_router
from app.account.account_router import router as account_router
from app.transaction.transaction_router import router as transaction_router


class RouterRegistry:
    """
    Registers all routers in one place.
    Makes main.py clean and maintainable.
    """

    @staticmethod
    def get_all_routes():
        return [
            {"router": auth_router, "prefix": "/auth", "tags": ["Auth"]},
            {"router": customer_router, "prefix": "/customers", "tags": ["Customers"]},
            {"router": account_router, "prefix": "/accounts", "tags": ["Accounts"]},
            {"router": transaction_router, "prefix": "/transactions", "tags": ["Transactions"]},
        ]