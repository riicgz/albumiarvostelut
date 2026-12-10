# Pylint-raportti

Pylint antaa seuraavan raportin sovelluksesta:

```
************* Module app
app.py:1:0: C0114: Missing module docstring (missing-module-docstring)
app.py:16:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:20:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:27:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:33:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:38:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:46:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:56:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:67:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:77:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:83:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:115:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:133:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:152:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:165:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:190:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:207:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:242:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:262:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:266:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:283:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:301:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module config
config.py:1:0: C0114: Missing module docstring (missing-module-docstring)
************* Module db
db.py:1:0: C0114: Missing module docstring (missing-module-docstring)
db.py:4:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:10:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:19:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:22:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module reviews
reviews.py:1:0: C0114: Missing module docstring (missing-module-docstring)
reviews.py:3:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:15:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:28:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:33:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:40:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:44:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:48:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:53:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:57:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:61:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:73:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:86:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:99:0: C0116: Missing function or method docstring (missing-function-docstring)
reviews.py:109:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module users
users.py:1:0: C0114: Missing module docstring (missing-module-docstring)
users.py:5:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:10:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:14:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:19:0: C0116: Missing function or method docstring (missing-function-docstring)

-----------------------------------------------------------------------------------------------------
Your code has been rated at 8.59/10 (previous run: 8.59/10, +0.00) -- below fail-under threshold (10)
```

Käydään seuraavaksi läpi tarkemmin raportin sisältö ja perustellaan, miksi kyseisiä asioita ei ole korjattu sovelluksessa.

## Docstring-ilmoitukset

Kaikki raportin ilmoituksista on seuraavan tyyppisiä ilmoituksia:

```
app.py:1:0: C0114: Missing module docstring (missing-module-docstring)
app.py:16:0: C0116: Missing function or method docstring (missing-function-docstring)
```

Nämä ilmoitukset tarkoittavat, että moduuleissa ja funktioissa ei ole docstring-kommentteja. Sovelluksen kehityksessä on tehty tietoisesti päätös, ettei käytetä docstring-kommentteja.