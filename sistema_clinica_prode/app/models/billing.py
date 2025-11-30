from typing import Optional
from datetime import datetime
from enum import Enum
from sqlmodel import SQLModel, Field, Relationship

class MetodoPago(str, Enum):
    EFECTIVO = "efectivo"
    TARJETA_CREDITO = "tarjeta_credito"
    TARJETA_DEBITO = "tarjeta_debito"
    TRANSFERENCIA = "transferencia"
    OBRA_SOCIAL = "obra_social"

class EstadoFactura(str, Enum):
    PENDIENTE = "pendiente"
    PAGADA = "pagada"
    ANULADA = "anulada"

class FacturaBase(SQLModel):
    monto: float
    fecha_emision: datetime = Field(default_factory=datetime.utcnow)
    fecha_pago: Optional[datetime] = None
    metodo_pago: Optional[MetodoPago] = None
    estado: EstadoFactura = Field(default=EstadoFactura.PENDIENTE)
    detalles: Optional[str] = None

class Factura(FacturaBase, table=True):
    __tablename__ = "facturas"
    id: Optional[int] = Field(default=None, primary_key=True)
    turno_id: int = Field(foreign_key="turnos.id", unique=True)
    
    turno: "Turno" = Relationship(back_populates="factura")
