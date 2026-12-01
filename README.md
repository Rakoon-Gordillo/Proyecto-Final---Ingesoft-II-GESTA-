# Proyecto-Final---Ingesoft-II-GESTA-

## Ejecutar en desarrollo

### Backend

1. Inicia PostgreSQL desde la carpeta del proyecto:

   ```powershell
   docker compose up -d
   ```

2. Desde `GESTA`, instala dependencias y levanta Django:

   ```powershell
   cd GESTA
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r ..\requirements.txt
   py manage.py migrate
   py manage.py runserver 127.0.0.1:8000
   ```

### Frontend

En otra terminal, desde `frontend`:

```powershell
cd frontend
npm install
npm run dev
```

Abre <http://localhost:5173>. El frontend consulta la API en
`http://localhost:8000/api` y Django permite solicitudes locales desde Vite.

## Estado de integración

El frontend React/TypeScript está en `frontend`. El backend actual es un
proyecto Django inicial: solo tiene la ruta `/admin/` y aún no implementa las
rutas `/api/...` que necesita el frontend para iniciar sesión, cargar datos o
guardar cambios. Por eso se puede levantar y revisar la interfaz, pero esas
operaciones mostrarán errores hasta que se implemente la API.

Para comprobar la compilación del frontend:

```powershell
cd frontend
npm run build
npm run lint
```