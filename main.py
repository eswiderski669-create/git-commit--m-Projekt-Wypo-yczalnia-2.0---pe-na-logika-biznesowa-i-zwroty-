from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel
from passlib.context import CryptContext
import baza

app = FastAPI()
baza.stworz_baze()

# Konfiguracja bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = baza.SessionLocal()
    try: yield db
    finally: db.close()

class SamochodInput(BaseModel):
    marka: str; model: str; rocznik: int

class KlientInput(BaseModel):
    imie_nazwisko: str
    email: str
    password: str = "123"

@app.get("/samochody/")
def pobierz_auta(db: Session = Depends(get_db)):
    return db.query(baza.Samochod).all()

@app.post("/samochody/")
def dodaj_auto(auto: SamochodInput, db: Session = Depends(get_db)):
    nowy = baza.Samochod(marka=auto.marka, model=auto.model, rocznik=auto.rocznik)
    db.add(nowy); db.commit(); db.refresh(nowy)
    return nowy

@app.get("/klienci/")
def pobierz_klientow(db: Session = Depends(get_db)):
    return db.query(baza.Klient).all()

@app.post("/klienci/")
def dodaj_klienta(klient: KlientInput, db: Session = Depends(get_db)):
    # Sprawdzamy czy email już istnieje
    istniejacy = db.query(baza.Klient).filter(baza.Klient.email == klient.email).first()
    if istniejacy:
        raise HTTPException(status_code=400, detail="Email zajęty")

    # TYMCZASOWO: Zapisujemy hasło jako zwykły tekst, żeby ominąć błąd 72 bajtów
    # To pozwoli Ci uruchomić tabelę i wypożyczanie
    nowy_klient = baza.Klient(
        imie_nazwisko=klient.imie_nazwisko,
        email=klient.email,
        hashed_password=str(klient.password) # Tu nie używamy pwd_context.hash()
    )
    
    db.add(nowy_klient)
    db.commit()
    db.refresh(nowy_klient)
    return nowy_klient

@app.put("/samochody/{aid}/wypozycz/{kid}")
def wypozycz(aid: int, kid: int, db: Session = Depends(get_db)):
    auto = db.query(baza.Samochod).filter(baza.Samochod.id == aid).first()
    if not auto or not auto.dostepny: return {"status": "error"}
    auto.dostepny = False; auto.klient_id = kid
    db.commit(); return {"status": "ok"}

@app.put("/samochody/{aid}/zwrot")
def zwrot(aid: int, db: Session = Depends(get_db)):
    auto = db.query(baza.Samochod).filter(baza.Samochod.id == aid).first()
    if not auto: return {"status": "error"}
    auto.dostepny = True; auto.klient_id = None
    db.commit(); return {"status": "ok"}