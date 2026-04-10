from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.models import User
from backend.services.security import decode_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    payload = decode_token(token)
    if not payload or "sub" not in payload:
        raise HTTPException(status_code=401, detail="Token inválido")
    user = db.query(User).filter(User.username == payload["sub"], User.activo == True).first()
    if not user:
        raise HTTPException(status_code=401, detail="Usuario no autorizado")
    return user


def require_roles(*roles):
    def role_checker(user=Depends(get_current_user)):
        if user.rol not in roles:
            raise HTTPException(status_code=403, detail="Permisos insuficientes")
        return user

    return role_checker
