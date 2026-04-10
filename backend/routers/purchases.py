from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.models import Purchase
from backend.routers.deps import get_current_user, require_roles
from backend.schemas.schemas import PurchaseCreate
from backend.services.inventory_service import apply_purchase

router = APIRouter(prefix="/api/purchases", tags=["Compras"])


@router.post("/")
def create_purchase(payload: PurchaseCreate, db: Session = Depends(get_db), _=Depends(require_roles("Administrador", "Comprador", "Supervisor"))):
    return apply_purchase(db, payload)


@router.get("/")
def list_purchases(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return db.query(Purchase).order_by(Purchase.fecha.desc()).all()


@router.delete("/{purchase_id}")
def delete_purchase(purchase_id: int, db: Session = Depends(get_db), _=Depends(require_roles("Administrador"))):
    purchase = db.get(Purchase, purchase_id)
    if purchase:
        db.delete(purchase)
        db.commit()
    return {"ok": True}
