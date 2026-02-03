from pydantic import BaseModel
from typing import Optional

class VehiculoBase(BaseModel):
    placa: str
    propietario: str
    marca: str
    fabricacion: int
    valor_comercial: float

class VehiculoCrear(VehiculoBase):
    pass

class Vehiculo(VehiculoBase):
    impuesto: float
    codigo_revision: str

    class Config:
        from_attributes = True 