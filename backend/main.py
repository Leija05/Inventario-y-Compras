from fastapi import FastAPI
from datetime import date

from fastapi.middleware.cors import CORSMiddleware

from backend.database.session import Base, SessionLocal, engine
from backend.models.models import License, User
from backend.routers import auth, consumption, ingredients, licenses, purchases, recipes, reports, suppliers, system
from backend.services.security import hash_password

app = FastAPI(title="Sistema de Control de Inventario y Compras", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    if not db.query(User).filter(User.username == "admin").first():
        db.add(User(username="admin", password_hash=hash_password("admin123"), rol="Administrador", activo=True))
    if not db.query(License).first():
        db.add(License(clave="LOCAL-DEMO-001", fecha_inicio=date(2026, 1, 1), fecha_expiracion=date(2030, 1, 1), activa=True))
    db.commit()
    db.close()


@app.get("/")
def health_check():
    return {"status": "ok", "app": "Inventario y Compras Restaurante"}


app.include_router(auth.router)
app.include_router(suppliers.router)
app.include_router(ingredients.router)
app.include_router(purchases.router)
app.include_router(recipes.router)
app.include_router(consumption.router)
app.include_router(reports.router)
app.include_router(system.router)
app.include_router(licenses.router)
