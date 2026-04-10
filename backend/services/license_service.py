from datetime import date

from fastapi import HTTPException
from sqlalchemy.orm import Session

from backend.models.models import License


def check_license(db: Session):
    license_row = db.query(License).filter(License.activa == True).order_by(License.id.desc()).first()
    if not license_row:
        raise HTTPException(status_code=403, detail="No existe licencia activa")
    if date.today() > license_row.fecha_expiracion:
        raise HTTPException(status_code=403, detail="Licencia expirada")
    return license_row
