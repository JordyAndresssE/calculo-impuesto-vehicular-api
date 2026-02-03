from sqlalchemy.orm import Session
from app.models.vehiculo_model import Vehiculo
from app.schemas.vehiculo_schema import VehiculoCrear

class VehiculoRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_vehiculo(self, vehiculo: VehiculoCrear):
        db_vehiculo = Vehiculo(**vehiculo.dict())
        self.db.add(db_vehiculo)
        self.db.commit()
        self.db.refresh(db_vehiculo)
        return db_vehiculo

    def get_vehiculo(self, placa: str):
        return self.db.query(Vehiculo).filter(Vehiculo.placa == placa).first()


