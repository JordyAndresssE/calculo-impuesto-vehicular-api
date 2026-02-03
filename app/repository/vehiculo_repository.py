from sqlalchemy.orm import Session
from models.vehiculo_model import Vehiculo
from schemas.vehiculo_schema import VehiculoCrear

class VehiculoRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_vehiculo(self, vehiculo: VehiculoCrear):
        db_vehiculo = Vehiculo(**vehiculo.dict())
        self.db.add(db_vehiculo)
        self.db.commit()
        self.db.refresh(db_vehiculo)
        return db_vehiculo

    def create_vehiculo_con_calculos(self, vehiculo_dict: dict):
        db_vehiculo = Vehiculo(**vehiculo_dict)
        self.db.add(db_vehiculo)
        self.db.commit()
        self.db.refresh(db_vehiculo)
        return db_vehiculo

    def get_all_vehiculos(self):
        return self.db.query(Vehiculo).all()


