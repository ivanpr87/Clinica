from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.core.database import get_session
from app.core import deps
from app.models.patient import Paciente, PacienteCreate, PacienteRead, PacienteUpdate
from app.models.user import User

router = APIRouter()

@router.post("/", response_model=PacienteRead)
async def create_paciente(
    paciente: PacienteCreate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    db_paciente = Paciente.from_orm(paciente)
    session.add(db_paciente)
    await session.commit()
    await session.refresh(db_paciente)
    return db_paciente

@router.get("/", response_model=List[PacienteRead])
async def read_pacientes(
    skip: int = 0,
    limit: int = 100,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    result = await session.exec(select(Paciente).offset(skip).limit(limit))
    pacientes = result.all()
    return pacientes

@router.get("/{paciente_id}", response_model=PacienteRead)
async def read_paciente(
    paciente_id: int,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    paciente = await session.get(Paciente, paciente_id)
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente not found")
    return paciente

@router.patch("/{paciente_id}", response_model=PacienteRead)
async def update_paciente(
    paciente_id: int,
    paciente_in: PacienteUpdate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    db_paciente = await session.get(Paciente, paciente_id)
    if not db_paciente:
        raise HTTPException(status_code=404, detail="Paciente not found")
    
    paciente_data = paciente_in.dict(exclude_unset=True)
    for key, value in paciente_data.items():
        setattr(db_paciente, key, value)
        
    session.add(db_paciente)
    await session.commit()
    await session.refresh(db_paciente)
    return db_paciente

@router.delete("/{paciente_id}")
async def delete_paciente(
    paciente_id: int,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    paciente = await session.get(Paciente, paciente_id)
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente not found")
    await session.delete(paciente)
    await session.commit()
    return {"ok": True}
