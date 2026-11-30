# API de Matriculación Vehicular

Evaluación de la materia de Programación Web (backend). API REST en FastAPI que registra vehículos y calcula su impuesto de matriculación y su código de revisión. El frontend correspondiente está en el repositorio `matriculacion-vehicular-frontend-angular`.

## Endpoints

| Método | Ruta | Descripción |
| --- | --- | --- |
| GET | `/` | Comprueba que el servicio responde. |
| GET | `/vehiculos` | Lista los vehículos registrados. |
| POST | `/vehiculos` | Registra un vehículo con placa, propietario, marca, año de fabricación y valor comercial. |

## Reglas de negocio

- La placa debe tener un guion en la cuarta posición.
- El impuesto base es el 2,5 % del valor comercial.
- Si el vehículo se fabricó antes de 2010, se suma un recargo del 10 % sobre la base.
- Si la marca empieza por vocal, se restan 30 dólares. El impuesto nunca es negativo.
- El código de revisión combina los tres primeros caracteres de la placa, la longitud del nombre del propietario y el último dígito del año de fabricación.

## Tecnologías

- Python 3, FastAPI y Uvicorn
- SQLAlchemy con SQLite (`personas_db.db`)
- Arquitectura por capas: controlador, servicio, repositorio, esquemas y modelos

## Ejecución

El repositorio no incluye un archivo de dependencias. Instálalas y arranca el servidor desde la carpeta `app`, porque los módulos se importan de forma relativa a ella:

```bash
pip install fastapi uvicorn sqlalchemy
cd app
uvicorn main:app --reload
```

La API queda en `http://localhost:8000` y acepta peticiones CORS desde `http://localhost:4200`.
