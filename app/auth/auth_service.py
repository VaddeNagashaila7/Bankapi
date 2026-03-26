from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.core.security import hash_password, verify_password, create_access_token


class AuthService:

    def register(self, db: Session, username: str, password: str):
        existing = db.query(User).filter(User.username == username).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already exists"
            )

        user = User(
            username=username,
            hashed_password=hash_password(password),
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    def login(self, db: Session, username: str, password: str):
        user = db.query(User).filter(User.username == username).first()

        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password"
            )

        access_token = create_access_token({"sub": username})
        return {
            "access_token": access_token,
            "token_type": "bearer"
        }
# from sqlalchemy.orm import Session
# from app.models.user import User
# from app.utils.hashing import hash_password, verify_password
# from app.utils.jwt_handler import create_token
# from app.core.exceptions import not_found, bad_request

# class AuthService:
#     def register(self, db: Session, username: str, password: str):
#         if db.query(User).filter(User.username == username).first():
#             bad_request("User already exists")

#         new_user = User(username=username, password=hash_password(password))
#         db.add(new_user)
#         db.commit()
#         return "User registered successfully"

#     def login(self, db: Session, username: str, password: str):
#         user = db.query(User).filter(User.username == username).first()

#         if not user or not verify_password(password, user.password):
#             not_found("Invalid username or password")

#         token = create_token({"sub": user.username})
#         return token