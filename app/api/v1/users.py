from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_users():
    return [{"username": "user1"}, {"username": "user2"}]

@router.post("/")
def create_user(user: dict):
    return {"username": user.get("username"), "status": "created"}

@router.get("/me")
def get_current_user():
    # Aquí iría la lógica para obtener el usuario actual real
    return {"username": "admin", "role": "administrator"}