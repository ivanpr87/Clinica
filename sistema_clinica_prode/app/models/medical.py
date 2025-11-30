from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship

class HistoriaClinicaBase(SQLModel):
    fecha: datetime = Field(default_factory=datetime.utcnow)
    diagnostico: str
    tratamiento: str
    notas: Optional[str] = None
    archivos_adjuntos: Optional[str] = None # JSON or path

class HistoriaClinica(HistoriaClinicaBase, table=True):
    __tablename__ = "historias_clinicas"
    id: Optional[int] = Field(default=None, primary_key=True)
    paciente_id: int = Field(foreign_key="pacientes.id")
    medico_id: int = Field(foreign_key="medicos.id")
    
    paciente: "Paciente" = Relationship(back_populates="historias_clinicas")
    # medico: "Medico" = Relationship() # Optional link to doctor who created it
