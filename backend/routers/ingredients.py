from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.models import Ingredient, InventoryMovement
from backend.routers.deps import get_current_user
from backend.schemas.schemas import IngredientCreate, IngredientOut, IngredientUpdate

router = APIRouter(prefix="/api/ingredients", tags=["Ingredientes"])


@router.post("/", response_model=IngredientOut)
def create_ingredient(payload: IngredientCreate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    ing = Ingredient(**payload.model_dump())
    db.add(ing)
    db.commit()
    db.refresh(ing)
    return ing


@router.get("/", response_model=list[IngredientOut])
def list_ingredients(search: str | None = Query(default=None), db: Session = Depends(get_db), _=Depends(get_current_user)):
    query = db.query(Ingredient)
    if search:
        query = query.filter(Ingredient.nombre.ilike(f"%{search}%"))
    return query.order_by(Ingredient.nombre).all()


@router.patch("/{ingredient_id}", response_model=IngredientOut)
def update_ingredient(ingredient_id: int, payload: IngredientUpdate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    ing = db.get(Ingredient, ingredient_id)
    if not ing:
        raise HTTPException(status_code=404, detail="Ingrediente no encontrado")
    for key, value in payload.model_dump(exclude_none=True).items():
        setattr(ing, key, value)
    db.commit()
    db.refresh(ing)
    return ing


@router.delete("/{ingredient_id}")
def delete_ingredient(ingredient_id: int, db: Session = Depends(get_db), _=Depends(get_current_user)):
    ing = db.get(Ingredient, ingredient_id)
    if not ing:
        raise HTTPException(status_code=404, detail="Ingrediente no encontrado")
    db.delete(ing)
    db.commit()
    return {"ok": True}


@router.get("/{ingredient_id}/movements")
def ingredient_movements(ingredient_id: int, db: Session = Depends(get_db), _=Depends(get_current_user)):
    rows = db.query(InventoryMovement).filter(InventoryMovement.ingrediente_id == ingredient_id).all()
    return rows
