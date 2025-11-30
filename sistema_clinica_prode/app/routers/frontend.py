from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@router.get("/ui/pacientes", response_class=HTMLResponse)
async def patients_page(request: Request):
    return templates.TemplateResponse("patients.html", {"request": request})

@router.get("/ui/medicos", response_class=HTMLResponse)
async def doctors_page(request: Request):
    return templates.TemplateResponse("doctors.html", {"request": request})

@router.get("/ui/turnos", response_class=HTMLResponse)
async def appointments_page(request: Request):
    return templates.TemplateResponse("appointments.html", {"request": request})
