from typing import Optional, List
from datetime import date
from sqlmodel import SQLModel, Field, Relationship

class PacienteBase(SQLModel):
    nombre: str
    apellido: str
    dni: str = Field(unique=True, index=True)
    fecha_nacimiento: Optional[date] = None
    telefono: Optional[str] = None
    email: Optional[str] = None
    direccion: Optional[str] = None
    obra_social: Optional[str] = None
    numero_afiliado: Optional[str] = None
    antecedentes_medicos: Optional[str] = None

class Paciente(PacienteBase, table=True):
    __tablename__ = "pacientes"
    id: Optional[int] = Field(default=None, primary_key=True)
    
    turnos: List["Turno"] = Relationship(back_populates="paciente")
    historias_clinicas: List["HistoriaClinica"] = Relationship(back_populates="paciente")

class PacienteCreate(PacienteBase):
    pass

class PacienteRead(PacienteBase):
    id: int

class PacienteUpdate(SQLModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    dni: Optional[str] = None
    fecha_nacimiento: Optional[date] = None
    telefono: Optional[str] = None
    email: Optional[str] = None
    direccion: Optional[str] = None
    obra_social: Optional[str] = None
    numero_afiliado: Optional[str] = None
    antecedentes_medicos: Optional[str] = None
