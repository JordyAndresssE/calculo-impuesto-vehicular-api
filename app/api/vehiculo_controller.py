from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database.database import get_db
from services.vehiculo_service import VehiculoService
from schemas.vehiculo_schema import VehiculoCrear

router = APIRouter()

#endpoint para crear un vehiculo POST
@router.post("/vehiculos", status_code=status.HTTP_201_CREATED)
def crear_vehiculo(p_data: VehiculoCrear, db: Session = Depends(get_db)):
    svc = VehiculoService(db)
    vehiculo_nuevo = svc.crear_vehiculo(p_data)

    return {"mensaje": "Vehiculo creado", "vehiculo": vehiculo_nuevo}

#endopoint para consultar todos los vehiculos GET
@router.get("/vehiculos", status_code=status.HTTP_200_OK)
def obtener_vehiculos(db: Session = Depends(get_db)):
    svc = VehiculoService(db)
    vehiculos = svc.obtener_todos_vehiculos()
    return {"vehiculos": vehiculos}

