# Albumi arvostelut


* Käyttäjä pystyy luomaan tunnuksen ja kirjautumaan sisään sovellukseen.
* Käyttäjä pystyy lisäämään, muokkaamaan ja poistamaan arvosteluita.
* Käyttäjä pystyy lisäämään kuvia arvosteluun.
* Käyttäjä näkee sovellukseen lisätyt arvostelut.
* Käyttäjä pystyy etsimään arvosteluja hakusanalla.
* Sovelluksessa on käyttäjäsivut, jotka näyttävät tilastoja ja käyttäjän lisäämät arvostelut.
* Käyttäjä pystyy valitsemaan ilmoitukselle yhden tai useamman luokittelun (esim. musiikkigenre, vuosikymmen, albumityyppi).
* Käyttäjä pystyy jättämään kommentin arvosteluun.

## Sovelluksen asennus

Ohjeet toimivat macOS- ja Linux-ympäristöissä. Tarkista ensin, että Python ja
SQLite ovat käytettävissä:

```
python3 --version
sqlite3 --version
```

Kloonaa repositorio ja siirry sen hakemistoon:

```
git clone https://github.com/riicgz/albumiarvostelut.git
cd albumiarvostelut
```

Luo virtuaaliympäristö ja asenna Flask:

```
python3 -m venv venv
source venv/bin/activate
python3 -m pip install flask
```

Luo tietokannan taulut ja lisää luokittelujen vaihtoehdot:

```
sqlite3 database.db < schema.sql
sqlite3 database.db < init.sql
```

Käynnistä sovellus:

```
flask run
```

Sovellusta voi käyttää osoitteessa <http://127.0.0.1:5000>.
