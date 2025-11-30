from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship
from app.models.user import User

class MedicoBase(SQLModel):
    nombre: str
    apellido: str
    especialidad: str
    matricula: str
    telefono: Optional[str] = None
    email: Optional[str] = None
    horario_atencion: Optional[str] = None
    salario: Optional[float] = None

class Medico(MedicoBase, table=True):
    __tablename__ = "medicos"
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: Optional[int] = Field(default=None, foreign_key="users.id")
    
    user: Optional[User] = Relationship()
    turnos: List["Turno"] = Relationship(back_populates="medico")

class MedicoCreate(MedicoBase):
    user_id: Optional[int] = None

class MedicoRead(MedicoBase):
    id: int
    user_id: Optional[int] = None

class MedicoUpdate(SQLModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    especialidad: Optional[str] = None
    matricula: Optional[str] = None
    telefono: Optional[str] = None
    email: Optional[str] = None
    horario_atencion: Optional[str] = None
    salario: Optional[float] = None

class RecepcionistaBase(SQLModel):
    nombre: str
    apellido: str
    sector: str
    telefono: Optional[str] = None
    email: Optional[str] = None

class Recepcionista(RecepcionistaBase, table=True):
    __tablename__ = "recepcionistas"
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: Optional[int] = Field(default=None, foreign_key="users.id")
    
    user: Optional[User] = Relationship()

class RecepcionistaCreate(RecepcionistaBase):
    user_id: Optional[int] = None

class RecepcionistaRead(RecepcionistaBase):
    id: int
    user_id: Optional[int] = None

class RecepcionistaUpdate(SQLModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    sector: Optional[str] = None
    telefono: Optional[str] = None
    email: Optional[str] = None
