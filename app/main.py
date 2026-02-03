from fastapi import FastAPI
from database.database import engine_db, Base
from api.vehiculo_controller import router as vehiculo_router

Base.metadata.create_all(bind=engine_db)

app = FastAPI()

app.include_router(vehiculo_router)

@app.get("/")
def root_path():
    return {"mensaje": "Matriculacion Veicular"}
