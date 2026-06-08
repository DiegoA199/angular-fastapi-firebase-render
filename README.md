# Angular + FastAPI + Firebase Firestore + Render

Proyecto base listo para desplegar en Render.

## Tecnologías

- Frontend: Angular
- Backend: FastAPI
- Base de datos: Firebase Firestore
- Despliegue: Render

## Estructura

```text
backend/     API FastAPI conectada a Firestore
frontend/    Aplicación Angular
scripts/     Scripts PowerShell para crear .env y copiar JSON para Render
render.yaml  Configuración Blueprint opcional para Render
```

## Seguridad

No subas claves de Firebase al repositorio.

El archivo real `backend/.env` no se incluye en Git y debe crearse localmente.

## Crear .env local desde la clave Firebase

1. Guarda la clave de Firebase Admin SDK como:

```text
C:\Users\Alumno\Downloads\firebase-key.json
```

2. Desde la raíz del proyecto ejecuta:

```powershell
.\scripts\create-backend-env.ps1
```

Eso crea:

```text
backend/.env
```

## Ejecutar backend local

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API local:

```text
http://127.0.0.1:8000/docs
```

## Ejecutar frontend local

En otra terminal:

```powershell
cd frontend
npm install
npm start
```

Frontend local:

```text
http://localhost:4200
```

## Endpoints principales

```text
GET    /health
GET    /api/tasks
POST   /api/tasks
GET    /api/tasks/{task_id}
PUT    /api/tasks/{task_id}
DELETE /api/tasks/{task_id}
```

Ejemplo para crear una tarea:

```json
{
  "title": "Primera tarea",
  "description": "Probando Firestore desde FastAPI",
  "completed": false
}
```

## Variables de entorno para Render Backend

```env
APP_ENV=production
CORS_ORIGINS=*
FIREBASE_CREDENTIALS_JSON=JSON_COMPLETO_FIREBASE_EN_UNA_SOLA_LINEA
```

Para copiar el JSON compacto al portapapeles:

```powershell
.\scripts\copy-firebase-json-for-render.ps1
```

## Variables de entorno para Render Frontend

```env
NG_APP_API_URL=https://TU-BACKEND.onrender.com
```


## Nota de compatibilidad Render

Este proyecto fija Python en `3.11.9` usando `.python-version` y la variable `PYTHON_VERSION=3.11.9` para evitar que Render use Python 3.14 y falle al instalar `pydantic-core`.
