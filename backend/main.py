from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas
from datetime import datetime

app = FastAPI()

# 🔥 CORS (OBLIGATORIO)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"msg": "API funcionando 🚀"}

# ================= RT =================
@app.get("/rt/{sector_id}")
def get_rt(sector_id: int, db: Session = Depends(get_db)):
    rt = db.query(models.MetricasRT).filter(
        models.MetricasRT.id_sector == sector_id
    ).first()

    if not rt:
        return {
            "id_sector": sector_id,
            "temp_actual": 0,
            "hum_aire_actual": 0,
            "hum_suelo_actual": 0,
            "luz_actual": 0
        }

    return rt


@app.post("/rt/{sector_id}")
def update_rt(sector_id: int, data: schemas.MetricasRTBase, db: Session = Depends(get_db)):
    
    rt = db.query(models.MetricasRT).filter(
        models.MetricasRT.id_sector == sector_id
    ).first()

    if not rt:
        rt = models.MetricasRT(id_sector=sector_id)
        db.add(rt)

    rt.temp_actual = data.temp_actual
    rt.hum_aire_actual = data.hum_aire_actual
    rt.hum_suelo_actual = data.hum_suelo_actual
    rt.luz_actual = data.luz_actual

    db.commit()
    db.refresh(rt)

    return {"msg": "RT actualizado"}


# ================= HISTORIAL =================
@app.post("/historial")
def save_historial(data: schemas.HistorialCreate, db: Session = Depends(get_db)):
    
    nuevo = models.HistorialNormal(
        id_sector=data.id_sector,
        timestamp_registro=datetime.now(),
        temperatura=data.temperatura,
        humedad_aire=data.humedad_aire,
        humedad_suelo=data.humedad_suelo,
        luz=data.luz
    )

    db.add(nuevo)
    db.commit()

    return {"msg": "Guardado"}


@app.get("/historial/{sector_id}")
def get_historial(sector_id: int, db: Session = Depends(get_db)):
    return db.query(models.HistorialNormal).filter(
        models.HistorialNormal.id_sector == sector_id
    ).order_by(models.HistorialNormal.timestamp_registro.desc()).all()