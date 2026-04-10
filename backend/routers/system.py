from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.routers.deps import get_current_user, require_roles
from backend.services.backup_service import create_backup, restore_backup

router = APIRouter(prefix="/api/system", tags=["Sistema"])


@router.post("/backup")
def backup(_: dict = Depends(require_roles("Administrador", "Supervisor"))):
    path = create_backup()
    if not path:
        raise HTTPException(status_code=404, detail="No existe base de datos para respaldar")
    return {"backup": path}


@router.post("/restore")
def restore(path: str, db: Session = Depends(get_db), _: dict = Depends(require_roles("Administrador"))):
    db.close()
    ok = restore_backup(path)
    if not ok:
        raise HTTPException(status_code=404, detail="Archivo de respaldo no encontrado")
    return {"ok": True}
