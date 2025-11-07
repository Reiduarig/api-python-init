from fastapi import FastAPI 
from fastapi.middleware.cors import CORSMiddleware
from app.api.router import api_router

app = FastAPI(title="My API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Permite todos los orígenes, ajustar según sea necesario en producción
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def read_root():
    return {"Hello": "World"}