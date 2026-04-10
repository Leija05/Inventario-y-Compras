# Migraciones (Alembic)

Este proyecto incluye `alembic` como dependencia para versionar cambios de esquema.

Comandos sugeridos:

```bash
cd backend
alembic init database/migrations
alembic revision --autogenerate -m "init"
alembic upgrade head
```

Para entornos locales pequeños también se soporta `Base.metadata.create_all` en el startup.
