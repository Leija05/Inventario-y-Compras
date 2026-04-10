from datetime import date, datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserBase(BaseModel):
    username: str
    rol: str
    activo: bool = True


class UserCreate(UserBase):
    password: str = Field(min_length=6)


class UserOut(UserBase):
    id: int
    fecha_creacion: datetime

    class Config:
        from_attributes = True


class SupplierBase(BaseModel):
    nombre: str
    telefono: Optional[str] = None
    direccion: Optional[str] = None
    correo: Optional[str] = None
    activo: bool = True


class SupplierCreate(SupplierBase):
    pass


class SupplierOut(SupplierBase):
    id: int

    class Config:
        from_attributes = True


class IngredientBase(BaseModel):
    nombre: str
    categoria: str
    unidad: str
    stock_actual: float = 0
    stock_minimo: float = 0
    costo_unitario: float = 0
    fecha_caducidad: Optional[date] = None
    proveedor_id: Optional[int] = None
    activo: bool = True


class IngredientCreate(IngredientBase):
    pass


class IngredientUpdate(BaseModel):
    categoria: Optional[str] = None
    unidad: Optional[str] = None
    stock_actual: Optional[float] = None
    stock_minimo: Optional[float] = None
    costo_unitario: Optional[float] = None
    fecha_caducidad: Optional[date] = None
    proveedor_id: Optional[int] = None
    activo: Optional[bool] = None


class IngredientOut(IngredientBase):
    id: int
    fecha_creacion: datetime

    class Config:
        from_attributes = True


class PurchaseDetailIn(BaseModel):
    ingrediente_id: int
    cantidad: float
    precio_unitario: float


class PurchaseCreate(BaseModel):
    proveedor_id: int
    usuario_id: int
    factura: Optional[str] = None
    detalles: List[PurchaseDetailIn]


class RecipeDetailIn(BaseModel):
    ingrediente_id: int
    cantidad: float


class RecipeCreate(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    precio_venta: float
    activo: bool = True
    detalles: List[RecipeDetailIn]


class ConsumptionCreate(BaseModel):
    ingrediente_id: int
    cantidad: float
    tipo: str
    motivo: Optional[str] = ""
    usuario_id: int


class SaleCreate(BaseModel):
    receta_id: int
    cantidad_vendida: int
    usuario_id: int


class DailyExpenseCreate(BaseModel):
    descripcion: str
    monto: float
    usuario_id: int


class LicenseCreate(BaseModel):
    clave: str
    fecha_inicio: date
    fecha_expiracion: date
    activa: bool = True


class LicenseOut(LicenseCreate):
    id: int

    class Config:
        from_attributes = True
