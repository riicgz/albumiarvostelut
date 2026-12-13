# Albumi-arvostelut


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

## Sovelluksen testaus suurella tietomäärällä
Sovelluksen suorituskykyä testattiin keinotekoisella testiaineistolla, jonka avulla selvitettiin, miten tietokannan rivimäärien merkittävä kasvaminen vaikuttaa sovelluksen tehokkuuteen.

Tietokanta täytettiin `seed.py`-skriptillä seuraavilla määrillä:

| Entiteetti | Määrä |
| :--- | :--- |
| **Käyttäjät** | 1 000 |
| **Arvostelut** | 100 000 |
| **Kommentit** | 1 000 000 |

### Testitulokset ja havainnot
Testauksessa mitattiin etusivun viiden ensimmäisen sivun käsittelyajat. Jokaisella sivulla näytettiin kymmenen arvostelua sekä niihin liittyvien kommenttien lukumäärät.

Mittaukset suoritettiin ensin ilman kommenttitaulun `review_id`-sarakkeen indeksiä ja sen jälkeen indeksin kanssa.

| Sivu | Ilman indeksia (s) | Indeksin kanssa (s) |
| :--- | :--- | :--- |
| **1** | 2.44 | 0.01 |
| **2** | 2.25 | 0.01 |
| **3** | 2.29 | 0.01 |
| **4** | 2.22 | 0.01 |
| **5** | 2.22 | 0.01 |

#### Tietokantaindeksin vaikutus
Tietokantaan lisättiin indeksi `idx_comments_review_id`, joka kohdistuu `comments`-taulun `review_id`-sarakkeeseen. Indeksin avulla tietokanta pystyy löytämään tiettyyn arvosteluun liittyvät kommentit tehokkaammin.

Ilman indeksiä sivupyynnön käsittely kesti keskimäärin 2,284 sekuntia. Indeksin lisäämisen jälkeen keskimääräinen käsittelyaika oli 0,01 sekuntia.

#### Johtopäätökset
Mittaustulosten perusteella indeksin lisääminen paransi sovelluksen suorituskykyä huomattavasti. Keskimääräinen käsittelyaika lyheni noin 99,56 prosenttia, eli käsittely oli mittaustulosten perusteella noin 228 kertaa nopeampaa.

Testaus osoittaa, että sivutuksen ja tietokantaindeksien avulla sovellus pystyy käsittelemään suuria tietomääriä tehokkaasti ilman merkittävää viivettä etusivulla.

