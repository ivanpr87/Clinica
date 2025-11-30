from datetime import timedelta
from typing import Any
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select

from app.core import security, deps
from app.core.config import get_settings
from app.core.database import get_session
from app.models.user import User, UserCreate, UserRead, Role

router = APIRouter()
settings = get_settings()

@router.post("/login")
async def login_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: AsyncSession = Depends(get_session),
) -> Any:
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    result = await session.exec(select(User).where(User.username == form_data.username))
    user = result.first()
    
    if not user or not security.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    elif not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
        
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = security.create_access_token(
        data={"sub": user.username, "role": user.role.value}, expires_delta=access_token_expires
    )
    return {
        "access_token": access_token,
        "token_type": "bearer",
    }

@router.post("/register", response_model=UserRead)
async def register_user(
    user_in: UserCreate,
    session: AsyncSession = Depends(get_session),
    # current_user: User = Depends(deps.get_current_active_superuser), # Uncomment to restrict registration to admins
) -> Any:
    """
    Create new user.
    """
    result = await session.exec(select(User).where(User.username == user_in.username))
    user = result.first()
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this username already exists in the system",
        )
    
    user = User.from_orm(user_in)
    user.hashed_password = security.get_password_hash(user_in.password)
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user
