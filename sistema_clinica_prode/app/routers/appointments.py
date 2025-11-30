from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.core.database import get_session
from app.core import deps
from app.models.appointment import Turno, TurnoBase, EstadoTurno
from app.models.user import User

router = APIRouter()

class TurnoCreate(TurnoBase):
    medico_id: int
    paciente_id: int

class TurnoRead(TurnoBase):
    id: int
    medico_id: int
    paciente_id: int

class TurnoUpdate(TurnoBase):
    pass

@router.post("/", response_model=TurnoRead)
async def create_turno(
    turno: TurnoCreate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    db_turno = Turno.from_orm(turno)
    session.add(db_turno)
    await session.commit()
    await session.refresh(db_turno)
    return db_turno

@router.get("/", response_model=List[TurnoRead])
async def read_turnos(
    skip: int = 0,
    limit: int = 100,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    result = await session.exec(select(Turno).offset(skip).limit(limit))
    turnos = result.all()
    return turnos

@router.get("/{turno_id}", response_model=TurnoRead)
async def read_turno(
    turno_id: int,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    turno = await session.get(Turno, turno_id)
    if not turno:
        raise HTTPException(status_code=404, detail="Turno not found")
    return turno

@router.patch("/{turno_id}", response_model=TurnoRead)
async def update_turno(
    turno_id: int,
    turno_in: TurnoUpdate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    db_turno = await session.get(Turno, turno_id)
    if not db_turno:
        raise HTTPException(status_code=404, detail="Turno not found")
    
    turno_data = turno_in.dict(exclude_unset=True)
    for key, value in turno_data.items():
        setattr(db_turno, key, value)
        
    session.add(db_turno)
    await session.commit()
    await session.refresh(db_turno)
    return db_turno

@router.delete("/{turno_id}")
async def delete_turno(
    turno_id: int,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    turno = await session.get(Turno, turno_id)
    if not turno:
        raise HTTPException(status_code=404, detail="Turno not found")
    await session.delete(turno)
    await session.commit()
    return {"ok": True}
