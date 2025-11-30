from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.core.database import get_session
from app.core import deps
from app.models.billing import Factura, FacturaBase, EstadoFactura, MetodoPago
from app.models.user import User

router = APIRouter()

class FacturaCreate(FacturaBase):
    turno_id: int

class FacturaRead(FacturaBase):
    id: int
    turno_id: int

class FacturaUpdate(FacturaBase):
    pass

@router.post("/", response_model=FacturaRead)
async def create_factura(
    factura: FacturaCreate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    db_factura = Factura.from_orm(factura)
    session.add(db_factura)
    await session.commit()
    await session.refresh(db_factura)
    return db_factura

@router.get("/", response_model=List[FacturaRead])
async def read_facturas(
    skip: int = 0,
    limit: int = 100,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    result = await session.exec(select(Factura).offset(skip).limit(limit))
    facturas = result.all()
    return facturas

@router.get("/{factura_id}", response_model=FacturaRead)
async def read_factura(
    factura_id: int,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    factura = await session.get(Factura, factura_id)
    if not factura:
        raise HTTPException(status_code=404, detail="Factura not found")
    return factura

@router.patch("/{factura_id}", response_model=FacturaRead)
async def update_factura(
    factura_id: int,
    factura_in: FacturaUpdate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    db_factura = await session.get(Factura, factura_id)
    if not db_factura:
        raise HTTPException(status_code=404, detail="Factura not found")
    
    factura_data = factura_in.dict(exclude_unset=True)
    for key, value in factura_data.items():
        setattr(db_factura, key, value)
        
    session.add(db_factura)
    await session.commit()
    await session.refresh(db_factura)
    return db_factura

@router.delete("/{factura_id}")
async def delete_factura(
    factura_id: int,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    factura = await session.get(Factura, factura_id)
    if not factura:
        raise HTTPException(status_code=404, detail="Factura not found")
    await session.delete(factura)
    await session.commit()
    return {"ok": True}
