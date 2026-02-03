from sqlalchemy import Column, Integer, String, Float
from app.database.database import Base

class Vehiculo(Base):

    __tablename__ = "vehiculos"
    placa = Column(String(50), primary_key=True, index=True)
    propietario = Column(String(50), index=True)
    marca = Column(String(50), index=True)
    fabricacion = Column(Integer, index=True)
    valor_comercial = Column(Float, index=True)
    impuesto = Column(Float, index=True)
    codigo_revision = Column(String(50), index=True)
