from sqlalchemy import Column, Integer, Float, String, Text, ForeignKey, TIMESTAMP
from sqlalchemy.sql import func
from database import Base

class Sector(Base):
    __tablename__ = "Sector"

    id_sector = Column(Integer, primary_key=True, index=True)
    nombre_sector = Column(String(50))
    distancia_sensor_m = Column(Float)
    descripcion = Column(Text)


class MetricasRT(Base):
    __tablename__ = "Metricas_RT"

    id_rt = Column(Integer, primary_key=True, index=True)
    id_sector = Column(Integer, ForeignKey("Sector.id_sector"))
    ultima_actualizacion = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    temp_actual = Column(Float)
    hum_aire_actual = Column(Float)
    hum_suelo_actual = Column(Float)
    luz_actual = Column(Integer)


class HistorialNormal(Base):
    __tablename__ = "Historial_Normal"

    id_historial = Column(Integer, primary_key=True, index=True)
    id_sector = Column(Integer, ForeignKey("Sector.id_sector"))
    timestamp_registro = Column(TIMESTAMP)
    temperatura = Column(Float)
    humedad_aire = Column(Float)
    humedad_suelo = Column(Float)
    luz = Column(Integer)