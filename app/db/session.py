from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# Crea el motor (SQLAlchemy infiere el tipo por el prefix del DATABASE_URL)
engine = create_engine(settings.DATABASE_URL)

# Crea la clase SessionLocal para las sesiones de la base de datos
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
