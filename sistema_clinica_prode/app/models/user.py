from typing import Optional
from enum import Enum
from sqlmodel import SQLModel, Field

class Role(str, Enum):
    ADMIN = "admin"
    MEDICO = "medico"
    RECEPCIONISTA = "recepcionista"

class UserBase(SQLModel):
    username: str = Field(index=True, unique=True)
    email: Optional[str] = None
    role: Role = Field(default=Role.RECEPCIONISTA)
    is_active: bool = True

class User(UserBase, table=True):
    __tablename__ = "users"
    id: Optional[int] = Field(default=None, primary_key=True)
    hashed_password: str

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: int
