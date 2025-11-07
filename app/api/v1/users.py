from fastapi import APIRouter, Depends
from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.crud.user import get_users
from sqlalchemy.orm import Session

router = APIRouter()

@router.get("/")
def get_users(db: Session = Depends(get_db)):
    users = get_users(db)
    return users    


@router.get("/me")
def get_user(current_user: User = Depends(get_current_user)):
    # Aquí iría la lógica para obtener el usuario actual real
    return current_user
