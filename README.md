Bookjourney API on FastAPI:lla toteutettu REST-rajapinta kirjojen lukemisen seurantaa varten. Sovelluksen avulla voi hallita omaa "kirjastoa" ja etsiä uutta luettavaa, seurata lukemisen edistämistä ja tehdä tavoitteita, kirjoittaa arvosteluja kirjoista (tällä hetkellä eivät näy muille) ja tehdä omia muistiinpanoja.

Teknologiat:
Python, FastAPI, SQLAlchemy, PostgreSQL, Alembic, Pydantic, JWT, Ruff, unittest

Käyttöönotto:
- luo virtuaaliympäristö: python -m venv venv
- aktivoi se: .\venv\Scripts\Activate
- asenna riippuvuudet: pip install -r requirements.txt
- luo projektin juureen .env tiedosto
- suorita migraatiot: alembic upgrade head
- käynnistä API: uvicorn main:app --reload ja avaa Swagger
- Osa rajapinnoista on suojattu JWT-autentikoinnilla, joten luo käyttäjä ja kirjaudu sisään: kopioi JWT-token, paina yläkulmasta Authorize ja syötä token.
