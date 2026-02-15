# 🏎️ Fleet Manager Pro v2.0

Zaawansowany system zarządzania flotą wypożyczalni samochodów z pełnym modułem relacyjnym i panelem administracyjnym. Projekt demonstruje umiejętności budowania aplikacji typu Fullstack z wykorzystaniem nowoczesnych frameworków Pythonowych.

## 🌟 Kluczowe Funkcje

* **Relacyjne Powiązania (One-to-Many):** Dynamiczne przypisywanie pojazdów do konkretnych klientów w bazie danych.
* **System Rezygnacji (Zwrotów):** Funkcjonalność "jednego kliknięcia" do zwalniania pojazdu i aktualizacji jego statusu na "Dostępny".
* **Dynamiczny Panel Sterowania:** Interfejs wykonany w Vanilla JS, który komunikuje się z API bez odświeżania strony.
* **Automatyczna Dokumentacja:** Pełna dokumentacja API dostępna pod adresem `/docs` (Swagger UI).
* **Zarządzanie Stanem:** Wykorzystanie `localStorage` do utrzymywania sesji użytkownika w przeglądarce.

## 🛠️ Stack Technologiczny

* **Backend:** Python 3.12, FastAPI
* **Baza Danych:** SQLite + SQLAlchemy (ORM)
* **Frontend:** HTML5, CSS3 Grid/Flexbox, JavaScript (Fetch API)
* **Serwer:** Uvicorn

## 🚀 Jak uruchomić projekt lokalnie?

1. **Sklonuj repozytorium:**
   ```bash
   git clone 
Zainstaluj wymagane biblioteki:

Bash

pip install fastapi uvicorn sqlalchemy passlib[bcrypt]
Uruchom serwer API:

Bash

python -m uvicorn main:app --reload
Otwórz interfejs:
Po prostu otwórz plik index.html w swojej przeglądarce.