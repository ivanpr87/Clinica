from typing import Optional
from datetime import datetime
from enum import Enum
from sqlmodel import SQLModel, Field, Relationship

class EstadoTurno(str, Enum):
    PENDIENTE = "pendiente"
    CONFIRMADO = "confirmado"
    CANCELADO = "cancelado"
    REALIZADO = "realizado"

class TurnoBase(SQLModel):
    fecha_hora: datetime
    motivo: Optional[str] = None
    estado: EstadoTurno = Field(default=EstadoTurno.PENDIENTE)
    costo: Optional[float] = None
    duracion_minutos: int = 30

class Turno(TurnoBase, table=True):
    __tablename__ = "turnos"
    id: Optional[int] = Field(default=None, primary_key=True)
    medico_id: int = Field(foreign_key="medicos.id")
    paciente_id: int = Field(foreign_key="pacientes.id")
    
    medico: "Medico" = Relationship(back_populates="turnos")
    paciente: "Paciente" = Relationship(back_populates="turnos")
    factura: Optional["Factura"] = Relationship(back_populates="turno")
