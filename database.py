from sqlalchemy import create_engine, Column, Integer, String, DateTime
from datetime import datetime, timezone
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Datenbank Datei erstellen
engine = create_engine("sqlite:///./meditrack.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# SQL für Untersuchungsauftrag
class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    patient_name = Column(String)
    modality = Column(String) # CT, MRT, Röntgen
    priority = Column(Integer) # 1=Notfall, 3=Normal
    clinical_question = Column(String)
    status = Column(String, default="Angemeldet")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))