# Proyecto Backend - Issue Tracker (Python)

## Requisitos

- Python >= 3.13
- pip
- (Opcional) Virtualenv o Poetry
- (Opcional) Node.js si se comunica con microservicio Node.js

## Instalación

1. Clonar el repositorio:

```bash
git clone <repo-url>
cd api-python
```

2. Instalar dependencias:
```bash
poetry install
```

3. Crear archivo .env en la raíz con la URL del backend:
```bash
API_KEY="my-scret-api-key"
```

4. Ejecutar en modo desarrollo:
```bash
poetry run uvicorn main:app --reload
```

5. Abrir en el navegador:
```bash
http://localhost:3000
```

# Estructura de carpetas
```bash
app/
 ├─ config/                  # Configuración general de la app (variables de entorno, constantes)
 ├─ middlewares/             # Middlewares de FastAPI (auth, logging, etc.)
 ├─ models/                  # Entidades del dominio (Issue)
 ├─ routes/                  # Routers de FastAPI (endpoints)
 ├─ schemas/                 # Schemas Pydantic para validación y tipado
 ├─ utils/                   # Funciones auxiliares, helpers, servicios (JWT, hashing)
 └─ main.py                  # Entrada de la aplicación (FastAPI app)

```