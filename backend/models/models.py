from datetime import datetime, date
from sqlalchemy import (
    Boolean,
    Column,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship

from backend.database.session import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    rol = Column(String(30), nullable=False)
    activo = Column(Boolean, default=True)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)


class Supplier(Base):
    __tablename__ = "suppliers"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(120), nullable=False)
    telefono = Column(String(30))
    direccion = Column(String(255))
    correo = Column(String(120))
    activo = Column(Boolean, default=True)

    ingredientes = relationship("Ingredient", back_populates="proveedor")
    compras = relationship("Purchase", back_populates="proveedor")


class Ingredient(Base):
    __tablename__ = "ingredients"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(120), nullable=False, unique=True)
    categoria = Column(String(80), nullable=False)
    unidad = Column(String(30), nullable=False)
    stock_actual = Column(Float, default=0)
    stock_minimo = Column(Float, default=0)
    costo_unitario = Column(Float, default=0)
    fecha_caducidad = Column(Date)
    proveedor_id = Column(Integer, ForeignKey("suppliers.id"))
    activo = Column(Boolean, default=True)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)

    proveedor = relationship("Supplier", back_populates="ingredientes")
    compras = relationship("PurchaseDetail", back_populates="ingrediente")
    receta_detalles = relationship("RecipeDetail", back_populates="ingrediente")
    consumos = relationship("Consumption", back_populates="ingrediente")
    movimientos = relationship("InventoryMovement", back_populates="ingrediente")


class Purchase(Base):
    __tablename__ = "purchases"

    id = Column(Integer, primary_key=True, index=True)
    proveedor_id = Column(Integer, ForeignKey("suppliers.id"), nullable=False)
    fecha = Column(DateTime, default=datetime.utcnow)
    total = Column(Float, default=0)
    usuario_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    factura = Column(String(80))

    proveedor = relationship("Supplier", back_populates="compras")
    detalles = relationship("PurchaseDetail", back_populates="compra", cascade="all, delete-orphan")


class PurchaseDetail(Base):
    __tablename__ = "purchase_details"

    id = Column(Integer, primary_key=True)
    compra_id = Column(Integer, ForeignKey("purchases.id"), nullable=False)
    ingrediente_id = Column(Integer, ForeignKey("ingredients.id"), nullable=False)
    cantidad = Column(Float, nullable=False)
    precio_unitario = Column(Float, nullable=False)
    subtotal = Column(Float, nullable=False)

    compra = relationship("Purchase", back_populates="detalles")
    ingrediente = relationship("Ingredient", back_populates="compras")


class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(120), unique=True, nullable=False)
    descripcion = Column(Text)
    precio_venta = Column(Float, nullable=False)
    activo = Column(Boolean, default=True)

    detalles = relationship("RecipeDetail", back_populates="receta", cascade="all, delete-orphan")


class RecipeDetail(Base):
    __tablename__ = "recipe_details"

    id = Column(Integer, primary_key=True)
    receta_id = Column(Integer, ForeignKey("recipes.id"), nullable=False)
    ingrediente_id = Column(Integer, ForeignKey("ingredients.id"), nullable=False)
    cantidad = Column(Float, nullable=False)

    receta = relationship("Recipe", back_populates="detalles")
    ingrediente = relationship("Ingredient", back_populates="receta_detalles")


class Consumption(Base):
    __tablename__ = "consumptions"

    id = Column(Integer, primary_key=True)
    ingrediente_id = Column(Integer, ForeignKey("ingredients.id"), nullable=False)
    cantidad = Column(Float, nullable=False)
    fecha = Column(DateTime, default=datetime.utcnow)
    tipo = Column(String(20), nullable=False)  # manual / automatico
    motivo = Column(String(200), default="")
    usuario_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    ingrediente = relationship("Ingredient", back_populates="consumos")


class InventoryMovement(Base):
    __tablename__ = "inventory_movements"

    id = Column(Integer, primary_key=True)
    ingrediente_id = Column(Integer, ForeignKey("ingredients.id"), nullable=False)
    tipo = Column(String(20), nullable=False)  # entrada/salida
    cantidad = Column(Float, nullable=False)
    referencia = Column(String(120), default="")
    fecha = Column(DateTime, default=datetime.utcnow)

    ingrediente = relationship("Ingredient", back_populates="movimientos")


class DailyExpense(Base):
    __tablename__ = "daily_expenses"

    id = Column(Integer, primary_key=True)
    descripcion = Column(String(200), nullable=False)
    monto = Column(Float, nullable=False)
    fecha = Column(Date, default=date.today)
    usuario_id = Column(Integer, ForeignKey("users.id"), nullable=False)


class License(Base):
    __tablename__ = "licenses"

    id = Column(Integer, primary_key=True)
    clave = Column(String(120), nullable=False, unique=True)
    fecha_inicio = Column(Date, nullable=False)
    fecha_expiracion = Column(Date, nullable=False)
    activa = Column(Boolean, default=True)
