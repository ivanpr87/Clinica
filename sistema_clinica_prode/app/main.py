from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.core.database import init_db
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(
    title="Sistema Clínica Prode",
    description="Sistema de gestión clínica con IA integrada",
    version="1.0.0",
    lifespan=lifespan
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

from app.routers import auth, patients, doctors, appointments, medical, billing
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(patients.router, prefix="/pacientes", tags=["pacientes"])
app.include_router(doctors.router, prefix="/medicos", tags=["medicos"])
app.include_router(appointments.router, prefix="/turnos", tags=["turnos"])
app.include_router(medical.router, prefix="/historias-clinicas", tags=["historias-clinicas"])
app.include_router(billing.router, prefix="/facturacion", tags=["facturacion"])

from app.routers import frontend, chat
app.include_router(frontend.router, tags=["frontend"])
app.include_router(chat.router, prefix="/chat", tags=["chat"])

@app.get("/")
async def root():
    return {"message": "Sistema Clínica Prode API is running"}
