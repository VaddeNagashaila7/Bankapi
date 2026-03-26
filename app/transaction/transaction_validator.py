from fastapi import HTTPException, status


class TransactionValidator:

    @staticmethod
    def ensure_account_exists(account):
        if account is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Account not found"
            )

    @staticmethod
    def ensure_sufficient_balance(account, amount: float):
        if account.balance < amount:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Insufficient balance"
            )

    @staticmethod
    def prevent_self_transfer(from_account_id: int, to_account_id: int):
        if from_account_id == to_account_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot transfer to same account"
            )