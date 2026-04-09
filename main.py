from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
import database

app = FastAPI(title="MediTrack Radiologie-System")

# Erstellen der Datenbank beim Start
database.Base.metadata.create_all(bind=database.engine)

# Eingabe
class OrderCreate(BaseModel):
    patient_name: str
    modality: str
    priority: int
    clinical_question: str

# Datenbankverbindung
def get_db():
    db = database.SessionLocal()
    try: yield db
    finally: db.close()

@app.post("/orders/")
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    new_order = database.Order(**order.dict())
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order

@app.get("/orders/")
def list_orders(db: Session = Depends(get_db)):
    return db.query(database.Order).all()