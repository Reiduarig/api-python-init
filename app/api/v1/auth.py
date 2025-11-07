from fastapi import APIRouter

router = APIRouter()

@router.post('/register')
def register(user: dict):
    return {"username": user.get("username"), "status": "registered"}

@router.post("/login")
def login(credentials: dict):
    username = credentials.get("username")
    password = credentials.get("password")
    # Aquí iría la lógica de autenticación real
    if username == "admin" and password == "secret":
        return {"token": "fake-jwt-token-for-admin"}
    return {"error": "Invalid credentials"}, 401

@router.post("/logout/")
def logout():
    # Aquí iría la lógica de cierre de sesión real
    return {"message": "Successfully logged out"}