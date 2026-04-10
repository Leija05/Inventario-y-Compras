from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.models import Recipe, RecipeDetail
from backend.routers.deps import get_current_user
from backend.schemas.schemas import RecipeCreate

router = APIRouter(prefix="/api/recipes", tags=["Recetas"])


@router.post("/")
def create_recipe(payload: RecipeCreate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    recipe = Recipe(
        nombre=payload.nombre,
        descripcion=payload.descripcion,
        precio_venta=payload.precio_venta,
        activo=payload.activo,
    )
    db.add(recipe)
    db.flush()
    for item in payload.detalles:
        db.add(RecipeDetail(receta_id=recipe.id, ingrediente_id=item.ingrediente_id, cantidad=item.cantidad))
    db.commit()
    db.refresh(recipe)
    return recipe


@router.get("/")
def list_recipes(db: Session = Depends(get_db), _=Depends(get_current_user)):
    data = []
    for recipe in db.query(Recipe).all():
        costo = sum(d.cantidad * d.ingrediente.costo_unitario for d in recipe.detalles)
        data.append(
            {
                "id": recipe.id,
                "nombre": recipe.nombre,
                "descripcion": recipe.descripcion,
                "precio_venta": recipe.precio_venta,
                "costo_calculado": round(costo, 2),
            }
        )
    return data


@router.delete("/{recipe_id}")
def delete_recipe(recipe_id: int, db: Session = Depends(get_db), _=Depends(get_current_user)):
    recipe = db.get(Recipe, recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Receta no encontrada")
    db.delete(recipe)
    db.commit()
    return {"ok": True}
