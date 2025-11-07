from pydantic import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str 
    DEBUG: bool 
    DATABASE_URL: str
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    ALGORITHM: str
    
    # Configuracion SMTP
    MAIL_SENDER: str
    SMTP_SERVER: str
    SMTP_PORT: int
    SMTP_USERNAME: str
    SMTP_PASSWORD: str
    
    class Config:
        env_file = ".env"
        
settings = Settings()
    
    