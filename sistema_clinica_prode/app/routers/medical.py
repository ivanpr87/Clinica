from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.core.database import get_session
from app.core import deps
from app.models.medical import HistoriaClinica, HistoriaClinicaBase
from app.models.user import User

router = APIRouter()

class HistoriaClinicaCreate(HistoriaClinicaBase):
    paciente_id: int
    medico_id: int

class HistoriaClinicaRead(HistoriaClinicaBase):
    id: int
    paciente_id: int
    medico_id: int

class HistoriaClinicaUpdate(HistoriaClinicaBase):
    pass

@router.post("/", response_model=HistoriaClinicaRead)
async def create_historia_clinica(
    historia: HistoriaClinicaCreate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    db_historia = HistoriaClinica.from_orm(historia)
    session.add(db_historia)
    await session.commit()
    await session.refresh(db_historia)
    return db_historia

@router.get("/", response_model=List[HistoriaClinicaRead])
async def read_historias_clinicas(
    skip: int = 0,
    limit: int = 100,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    result = await session.exec(select(HistoriaClinica).offset(skip).limit(limit))
    historias = result.all()
    return historias

@router.get("/{historia_id}", response_model=HistoriaClinicaRead)
async def read_historia_clinica(
    historia_id: int,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    historia = await session.get(HistoriaClinica, historia_id)
    if not historia:
        raise HTTPException(status_code=404, detail="Historia Clinica not found")
    return historia

@router.patch("/{historia_id}", response_model=HistoriaClinicaRead)
async def update_historia_clinica(
    historia_id: int,
    historia_in: HistoriaClinicaUpdate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    db_historia = await session.get(HistoriaClinica, historia_id)
    if not db_historia:
        raise HTTPException(status_code=404, detail="Historia Clinica not found")
    
    historia_data = historia_in.dict(exclude_unset=True)
    for key, value in historia_data.items():
        setattr(db_historia, key, value)
        
    session.add(db_historia)
    await session.commit()
    await session.refresh(db_historia)
    return db_historia

@router.delete("/{historia_id}")
async def delete_historia_clinica(
    historia_id: int,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    historia = await session.get(HistoriaClinica, historia_id)
    if not historia:
        raise HTTPException(status_code=404, detail="Historia Clinica not found")
    await session.delete(historia)
    await session.commit()
    return {"ok": True}
