Bookjourney API on FastAPI:lla toteutettu REST-rajapinta kirjojen lukemisen seurantaa varten. Sovelluksen avulla voi hallita omaa "kirjastoa" ja etsiä uutta luettavaa, seurata lukemisen edistämistä ja tehdä tavoitteita, kirjoittaa arvosteluja kirjoista (tällä hetkellä eivät näy muille) ja tehdä omia muistiinpanoja.

Teknologiat:
Python, FastAPI, SQLAlchemy, PostgreSQL, Alembic, Docker, JWT, Ruff, unittest

Käyttöönotto:
- kloonaa projekti ja luo projektin juureen .env tiedosto
- käynnistä sovelllus Dockerilla: docker compose up --build 
- aja migraatiot: docker compose exec api alembic upgrade head
- avaa swagger. Osa rajapinnoista vaatii JWT-autentikoinnin, joten luo käyttäjä, kirjaudu sisään, kopioi token ja authorize
- testien ajamista varten tms. aktivoi virtuaaliympäristö:  .\venv\Scripts\Activate
- testien suorittaminen: python -m unittest discover
- koodin tarkistus: python -m ruff check .
