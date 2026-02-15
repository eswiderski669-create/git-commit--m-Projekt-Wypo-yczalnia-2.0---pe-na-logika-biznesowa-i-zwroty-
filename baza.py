from sqlalchemy import create_engine, Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

DATABASE_URL = "sqlite:///wypozyczalnia.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Klient(Base):
    __tablename__ = "klienci"
    id = Column(Integer, primary_key=True, index=True)
    imie_nazwisko = Column(String)
    email = Column(String, unique=True)
    hashed_password = Column(String)
    samochody = relationship("Samochod", back_populates="wypozyczajacy")

class Samochod(Base):
    __tablename__ = "samochody"
    id = Column(Integer, primary_key=True, index=True)
    marka = Column(String)
    model = Column(String)
    rocznik = Column(Integer)
    dostepny = Column(Boolean, default=True)
    klient_id = Column(Integer, ForeignKey("klienci.id"), nullable=True)
    wypozyczajacy = relationship("Klient", back_populates="samochody")

def stworz_baze():
    Base.metadata.create_all(bind=engine)