from sqlalchemy.orm import Session
from fastapi import HTTPException
from repository.vehiculo_repository import VehiculoRepository
from schemas.vehiculo_schema import VehiculoCrear

class VehiculoService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = VehiculoRepository(db)

    def validar_placa(self, placa: str):
        # La placa debe contener un guion en la cuarta posicion
        if len(placa) < 4 or placa[3] != '-':
            raise HTTPException(status_code=400, detail="La placa debe contener un guion en la cuarta posicion")

    def calcular_impuesto(self, valor_comercial: float, fabricacion: int, marca: str) -> float:
        # Base: 2.5% del valor_comercial
        base = valor_comercial * 0.025
        
        # Recargo: Si fabricacion es anterior a 2010, sumar 10% adicional sobre el base
        if fabricacion < 2010:
            base = base + (base * 0.10)
        
        # Beneficio: Si la marca inicia con vocal, restar $30.00
        vocales = ['A', 'E', 'I', 'O', 'U', 'a', 'e', 'i', 'o', 'u']
        if marca and marca[0] in vocales:
            base = base - 30.00
        
        # Resultado minimo: $0
        if base < 0:
            base = 0.0
        
        return round(base, 2)

    def generar_codigo_revision(self, placa: str, propietario: str, fabricacion: int) -> str:
        # 3 primeros caracteres de placa + longitud del nombre de propietario + ultimo digito de fabricacion
        primeros_tres = placa[:3]
        longitud_propietario = len(propietario)
        ultimo_digito = str(fabricacion)[-1]
        
        codigo = primeros_tres + str(longitud_propietario) + ultimo_digito
        return codigo

    def crear_vehiculo(self, vehiculo_data: VehiculoCrear):
        # Validar placa
        self.validar_placa(vehiculo_data.placa)
        
        # Calcula impuesto
        impuesto = self.calcular_impuesto(
            vehiculo_data.valor_comercial,
            vehiculo_data.fabricacion,
            vehiculo_data.marca
        )
        
        # se genera codigo de revision
        codigo_revision = self.generar_codigo_revision(
            vehiculo_data.placa,
            vehiculo_data.propietario,
            vehiculo_data.fabricacion
        )
        
        # Crear vehiculo con atributos calculados
        vehiculo_dict = vehiculo_data.dict()
        vehiculo_dict['impuesto'] = impuesto
        vehiculo_dict['codigo_revision'] = codigo_revision
        
        # Crear schema con todos los datos
        from schemas.vehiculo_schema import Vehiculo as VehiculoSchema
        vehiculo_completo = VehiculoCrear(**vehiculo_data.dict())
        
        # Guardar en repositorio
        return self.repository.create_vehiculo_con_calculos(vehiculo_dict)

    def obtener_todos_vehiculos(self):
        return self.repository.get_all_vehiculos()
