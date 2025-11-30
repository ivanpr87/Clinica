# Sistema de Gestión Clínica Prode

Sistema integral para la gestión de clínicas médicas, desarrollado con **FastAPI**, **MySQL**, **Tailwind CSS** y **Alpine.js**. Incluye un asistente de IA para consultas en lenguaje natural.

## Características

- **Autenticación Segura**: Login con JWT y roles (Admin, Médico, Recepcionista).
- **Gestión Completa (CRUD)**:
    - Pacientes
    - Médicos
    - Turnos (Citas)
    - Historias Clínicas
    - Facturación
- **Dashboard Interactivo**: Estadísticas en tiempo real.
- **Chat con IA**: Asistente virtual capaz de responder preguntas sobre la base de datos (ej: "¿Cuántos turnos hay mañana?").
- **Interfaz Moderna**: Diseño limpio y responsivo con Tailwind CSS.

## Requisitos Previos

- Python 3.9+
- MySQL Server

## Instalación

1.  **Clonar el repositorio** (o descargar el código).
2.  **Crear un entorno virtual**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # Linux/Mac
    venv\Scripts\activate     # Windows
    ```
3.  **Instalar dependencias**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Configurar Variables de Entorno**:
    - Renombrar `.env.example` a `.env` (si existe) o crear uno nuevo.
    - Asegurarse de que los datos de conexión a la base de datos en `.env` sean correctos.
    - Colocar tu `OPENAI_API_KEY` en el archivo `.env`.

## Ejecución

Para iniciar el servidor de desarrollo:

```bash
python run.py
```

El sistema estará disponible en: `http://localhost:8000`

## Uso

1.  **Login**: Ingresa con un usuario registrado (debes crear uno manualmente en la DB o usar el script de inicialización si se provee).
2.  **Navegación**: Usa el menú superior para acceder a las distintas secciones.
3.  **Chat IA**: Haz clic en el botón flotante en la esquina inferior derecha para interactuar con el asistente.

## Estructura del Proyecto

- `app/main.py`: Punto de entrada de la aplicación.
- `app/models/`: Modelos de base de datos (SQLModel).
- `app/routers/`: Endpoints de la API y vistas del frontend.
- `app/templates/`: Plantillas HTML (Jinja2).
- `app/services/`: Lógica de negocio y agente de IA.
