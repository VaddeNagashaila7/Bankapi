# app/models/base.py

from app.database import Base
from sqlalchemy.orm import declared_attr


class BaseModel(Base):
    __abstract__ = True

    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()
