from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database.database import engine_db, Base
from api.vehiculo_controller import router as vehiculo_router

Base.metadata.create_all(bind=engine_db)

app = FastAPI()

# Configuración de CORS para permitir conexiones desde Angular
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # Frontend Angular
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos HTTP (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Permite todos los headers
)

app.include_router(vehiculo_router)

@app.get("/")
def root_path():
    return {"mensaje": "Matriculacion Veicular"}
