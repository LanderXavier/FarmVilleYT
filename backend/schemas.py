from pydantic import BaseModel
from datetime import datetime

class MetricasRTBase(BaseModel):
    temp_actual: float
    hum_aire_actual: float
    hum_suelo_actual: float
    luz_actual: int

class MetricasRTResponse(MetricasRTBase):
    id_rt: int
    ultima_actualizacion: datetime

    class Config:
        from_attributes = True


class HistorialCreate(BaseModel):
    id_sector: int
    temperatura: float
    humedad_aire: float
    humedad_suelo: float
    luz: int