from datetime import date, datetime

from sqlalchemy import func
from sqlalchemy.orm import Session

from backend.models.models import Consumption, DailyExpense, Ingredient, InventoryMovement, Purchase, PurchaseDetail, Recipe


def dashboard_metrics(db: Session):
    today = date.today()
    compras_hoy = db.query(func.coalesce(func.sum(Purchase.total), 0)).filter(func.date(Purchase.fecha) == today).scalar()
    consumo_hoy = db.query(func.coalesce(func.sum(Consumption.cantidad), 0)).filter(func.date(Consumption.fecha) == today).scalar()
    gastos_hoy = db.query(func.coalesce(func.sum(DailyExpense.monto), 0)).filter(DailyExpense.fecha == today).scalar()
    ingredientes_total = db.query(func.count(Ingredient.id)).scalar()
    agotarse = db.query(Ingredient).filter(Ingredient.stock_actual <= Ingredient.stock_minimo, Ingredient.activo == True).count()

    return {
        "ingredientes_total": ingredientes_total,
        "compras_hoy": compras_hoy,
        "consumo_hoy": consumo_hoy,
        "gastos_hoy": gastos_hoy,
        "ingredientes_por_agotarse": agotarse,
    }


def active_alerts(db: Session):
    alerts = []
    today = date.today()
    for ing in db.query(Ingredient).filter(Ingredient.activo == True).all():
        if ing.stock_actual <= 0:
            alerts.append({"tipo": "agotado", "mensaje": f"{ing.nombre} se agotó."})
        elif ing.stock_actual <= ing.stock_minimo:
            alerts.append({"tipo": "stock_bajo", "mensaje": f"{ing.nombre} está bajo mínimo."})
        if ing.fecha_caducidad and (ing.fecha_caducidad - today).days <= 5:
            alerts.append({"tipo": "caducidad", "mensaje": f"{ing.nombre} está por caducar."})
    return alerts


def recipe_profitability(db: Session):
    data = []
    recipes = db.query(Recipe).all()
    for recipe in recipes:
        costo = 0.0
        for d in recipe.detalles:
            costo += d.cantidad * d.ingrediente.costo_unitario
        data.append(
            {
                "receta": recipe.nombre,
                "costo": round(costo, 2),
                "precio_venta": recipe.precio_venta,
                "utilidad": round(recipe.precio_venta - costo, 2),
            }
        )
    return data


def costs_summary(db: Session):
    now = datetime.utcnow()
    costo_diario = db.query(func.coalesce(func.sum(Purchase.total), 0)).filter(func.date(Purchase.fecha) == date.today()).scalar()
    costo_mensual = (
        db.query(func.coalesce(func.sum(Purchase.total), 0))
        .filter(func.extract("year", Purchase.fecha) == now.year, func.extract("month", Purchase.fecha) == now.month)
        .scalar()
    )
    inventario_total = db.query(func.coalesce(func.sum(Ingredient.stock_actual * Ingredient.costo_unitario), 0)).scalar()
    return {
        "costo_diario": round(costo_diario, 2),
        "costo_mensual": round(costo_mensual, 2),
        "costo_total_inventario": round(inventario_total, 2),
    }


def inventory_movements(db: Session, desde=None, hasta=None):
    query = db.query(InventoryMovement)
    if desde:
        query = query.filter(InventoryMovement.fecha >= desde)
    if hasta:
        query = query.filter(InventoryMovement.fecha <= hasta)
    return query.order_by(InventoryMovement.fecha.desc()).all()
