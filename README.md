# Sistema de Control de Inventario y Compras para Restaurantes

Aplicación fullstack offline/local para administrar inventario, compras, consumo, costos y reportes financieros en restaurantes.

## Arquitectura

- `backend/` API REST con FastAPI + SQLAlchemy + SQLite.
- `frontend/` interfaz React + Vite.
- Operación completamente local en localhost o red LAN.

## Módulos incluidos

- Autenticación JWT con roles (`Administrador`, `Supervisor`, `Comprador`, `Cocina`).
- Ingredientes con control de stock, stock mínimo, costo y caducidad.
- Proveedores con historial de compras.
- Compras con múltiples ítems y actualización automática de inventario.
- Recetas con cálculo de costo estimado.
- Consumo manual y automático por venta.
- Reportes de dashboard, costos, rentabilidad, movimientos.
- Exportación a Excel/PDF.
- Sistema de alertas (stock bajo, agotado, caducidad).
- Gastos diarios (modelo incluido para ampliación).
- Backup y restauración de base de datos local.
- Sistema de licencias con expiración y bloqueo.
- Swagger/OpenAPI disponible en `/docs`.

## Backend (FastAPI)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

Usuario inicial:

- Usuario: `admin`
- Contraseña: `admin123`

## Frontend (React + Vite)

```bash
cd frontend
npm install
npm run dev -- --host 0.0.0.0 --port 5173
```

## Red local

- Backend: `http://IP_DEL_SERVIDOR:8000`
- Frontend: `http://IP_DEL_SERVIDOR:5173`

Configura firewall para permitir puertos LAN.

## Respaldo y restauración

- `POST /api/system/backup`
- `POST /api/system/restore?path=backups/archivo.db`

## Licencias

- Crear licencia: `POST /api/licenses/`
- Consultar licencia activa: `GET /api/licenses/active`

Si la fecha actual supera `fecha_expiracion`, el sistema debe bloquear funciones protegidas.

## Notas

- Proyecto preparado para crecer con migraciones Alembic.
- Para producción local, cambiar `SECRET_KEY`, endurecer CORS y manejar HTTPS interno.
