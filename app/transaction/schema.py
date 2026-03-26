from pydantic import BaseModel, Field


class DepositRequest(BaseModel):
    account_id: int = Field(..., gt=0)
    amount: float = Field(..., gt=0)


class WithdrawRequest(BaseModel):
    account_id: int = Field(..., gt=0)
    amount: float = Field(..., gt=0)


class TransferRequest(BaseModel):
    from_account_id: int = Field(..., gt=0)
    to_account_id: int = Field(..., gt=0)
    amount: float = Field(..., gt=0)


class TransactionResponse(BaseModel):
    transaction_status: str
    new_balance: float | None = None