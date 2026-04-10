from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.models import License
from backend.routers.deps import require_roles
from backend.schemas.schemas import LicenseCreate, LicenseOut
from backend.services.license_service import check_license

router = APIRouter(prefix="/api/licenses", tags=["Licencias"])


@router.post("/", response_model=LicenseOut)
def create_license(payload: LicenseCreate, db: Session = Depends(get_db), _=Depends(require_roles("Administrador"))):
    current = db.query(License).filter(License.clave == payload.clave).first()
    if current:
        raise HTTPException(status_code=400, detail="La clave ya existe")
    row = License(**payload.model_dump())
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


@router.get("/active", response_model=LicenseOut)
def active_license(db: Session = Depends(get_db), _=Depends(require_roles("Administrador", "Supervisor"))):
    return check_license(db)
