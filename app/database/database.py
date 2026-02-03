# conexiion a la base de datos con SQLAlchemy = H2

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# creo la url de la base de datos sqlite (como h2 es embebida)
DATABASE_URL = "sqlite:///./personas_db.db"

# creo el engine de la base de datos
engine_db = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# creo el SessionLocal para hacer consultas
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine_db)

# Base para los modelos
Base = declarative_base()

# funcion para obtener la sesion de base de datos
def get_db():
    db_session = SessionLocal()
    try:
        yield db_session
    finally:
        db_session.close()