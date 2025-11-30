from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.core.database import get_session
from app.core import deps
from app.models.staff import Medico, MedicoCreate, MedicoRead, MedicoUpdate
from app.models.user import User

router = APIRouter()

@router.post("/", response_model=MedicoRead)
async def create_medico(
    medico: MedicoCreate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    db_medico = Medico.from_orm(medico)
    session.add(db_medico)
    await session.commit()
    await session.refresh(db_medico)
    return db_medico

@router.get("/", response_model=List[MedicoRead])
async def read_medicos(
    skip: int = 0,
    limit: int = 100,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    result = await session.exec(select(Medico).offset(skip).limit(limit))
    medicos = result.all()
    return medicos

@router.get("/{medico_id}", response_model=MedicoRead)
async def read_medico(
    medico_id: int,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    medico = await session.get(Medico, medico_id)
    if not medico:
        raise HTTPException(status_code=404, detail="Medico not found")
    return medico

@router.patch("/{medico_id}", response_model=MedicoRead)
async def update_medico(
    medico_id: int,
    medico_in: MedicoUpdate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    db_medico = await session.get(Medico, medico_id)
    if not db_medico:
        raise HTTPException(status_code=404, detail="Medico not found")
    
    medico_data = medico_in.dict(exclude_unset=True)
    for key, value in medico_data.items():
        setattr(db_medico, key, value)
        
    session.add(db_medico)
    await session.commit()
    await session.refresh(db_medico)
    return db_medico

@router.delete("/{medico_id}")
async def delete_medico(
    medico_id: int,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    medico = await session.get(Medico, medico_id)
    if not medico:
        raise HTTPException(status_code=404, detail="Medico not found")
    await session.delete(medico)
    await session.commit()
    return {"ok": True}
