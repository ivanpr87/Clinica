import asyncio
from app.core.database import init_db, get_session
from app.models.user import User, Role
from app.core.security import get_password_hash
from sqlmodel import select

async def create_initial_data():
    await init_db()
    
    # Manually get a session since we're not in a request context
    from app.core.database import engine
    from sqlmodel.ext.asyncio.session import AsyncSession
    from sqlalchemy.orm import sessionmaker
    
    async_session = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    
    async with async_session() as session:
        # Check if admin exists
        result = await session.exec(select(User).where(User.username == "admin"))
        user = result.first()
        
        if not user:
            print("Creando usuario administrador por defecto...")
            admin_user = User(
                username="admin",
                email="admin@clinica.com",
                hashed_password=get_password_hash("admin123"),
                role=Role.ADMIN,
                is_active=True
            )
            session.add(admin_user)
            await session.commit()
            print("Usuario 'admin' creado con contraseña 'admin123'")
        else:
            print("El usuario 'admin' ya existe.")

if __name__ == "__main__":
    asyncio.run(create_initial_data())
