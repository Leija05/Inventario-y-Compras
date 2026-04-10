from datetime import datetime

from sqlalchemy.orm import Session

from backend.models.models import Consumption, Ingredient, InventoryMovement, Purchase, PurchaseDetail, Recipe


def add_movement(db: Session, ingrediente_id: int, tipo: str, cantidad: float, referencia: str):
    movement = InventoryMovement(
        ingrediente_id=ingrediente_id,
        tipo=tipo,
        cantidad=cantidad,
        referencia=referencia,
        fecha=datetime.utcnow(),
    )
    db.add(movement)


def apply_purchase(db: Session, purchase_data):
    purchase = Purchase(
        proveedor_id=purchase_data.proveedor_id,
        usuario_id=purchase_data.usuario_id,
        factura=purchase_data.factura,
        fecha=datetime.utcnow(),
        total=0,
    )
    db.add(purchase)
    db.flush()

    total = 0.0
    for item in purchase_data.detalles:
        subtotal = item.cantidad * item.precio_unitario
        detail = PurchaseDetail(
            compra_id=purchase.id,
            ingrediente_id=item.ingrediente_id,
            cantidad=item.cantidad,
            precio_unitario=item.precio_unitario,
            subtotal=subtotal,
        )
        ingredient = db.get(Ingredient, item.ingrediente_id)
        ingredient.stock_actual += item.cantidad
        ingredient.costo_unitario = item.precio_unitario
        total += subtotal
        db.add(detail)
        add_movement(db, item.ingrediente_id, "entrada", item.cantidad, f"Compra #{purchase.id}")

    purchase.total = total
    db.commit()
    db.refresh(purchase)
    return purchase


def register_manual_consumption(db: Session, consumo_data):
    ingredient = db.get(Ingredient, consumo_data.ingrediente_id)
    ingredient.stock_actual -= consumo_data.cantidad
    consumo = Consumption(**consumo_data.model_dump())
    db.add(consumo)
    add_movement(db, consumo_data.ingrediente_id, "salida", consumo_data.cantidad, consumo_data.motivo or "Consumo manual")
    db.commit()
    db.refresh(consumo)
    return consumo


def register_sale_and_auto_consume(db: Session, sale_data):
    recipe = db.get(Recipe, sale_data.receta_id)
    for detail in recipe.detalles:
        total_qty = detail.cantidad * sale_data.cantidad_vendida
        detail.ingrediente.stock_actual -= total_qty
        consumo = Consumption(
            ingrediente_id=detail.ingrediente_id,
            cantidad=total_qty,
            tipo="automatico",
            motivo=f"Venta receta {recipe.nombre}",
            usuario_id=sale_data.usuario_id,
        )
        db.add(consumo)
        add_movement(db, detail.ingrediente_id, "salida", total_qty, f"Venta receta {recipe.nombre}")
    db.commit()
    return {"ok": True, "mensaje": "Consumo automático aplicado"}
