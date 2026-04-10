from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.models import Consumption
from backend.routers.deps import get_current_user
from backend.schemas.schemas import ConsumptionCreate, SaleCreate
from backend.services.inventory_service import register_manual_consumption, register_sale_and_auto_consume

router = APIRouter(prefix="/api/consumption", tags=["Consumo"])


@router.post("/manual")
def create_manual_consumption(payload: ConsumptionCreate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    return register_manual_consumption(db, payload)


@router.post("/sale")
def register_sale(payload: SaleCreate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    return register_sale_and_auto_consume(db, payload)


@router.get("/")
def list_consumption(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return db.query(Consumption).order_by(Consumption.fecha.desc()).all()
