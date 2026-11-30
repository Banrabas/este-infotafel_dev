# Digitaler Informationspfad Este

Statische Website (HTML, CSS, JavaScript) für einen Naturlehrpfad an der Este. Sie kommt ohne Datenbank, Frameworks, externe Schriften, Cookies und Tracking aus.

## Dateien

| Datei | Inhalt |
|---|---|
| `index.html` | Startseite mit Pfaderklärung, Übersichtskarte und allen Stationen |
| `kiesbett.html`, `laichplatz-forelle.html`, `totholz.html`, `eisvogel.html`, `springkraut.html` | Stationsseiten (Ziel der QR-Codes) |
| `impressum.html`, `datenschutz.html` | Platzhalter, vor Veröffentlichung ausfüllen |
| `404.html` | Fehlerseite für GitHub Pages |
| `css/style.css`, `js/main.js` | gemeinsames Design und Funktionen (Schriftgröße, Bildbetrachter) |
| `assets/` | Logo und gezeichnete Platzhalterbilder |
| `build.py` | erzeugt alle Seiten aus einer zentralen Datenliste |

## Texte ändern

Die einfachste Variante: Texte in `build.py` (Liste `STATIONS`) bearbeiten und danach Folgendes ausführen:

```
python3 build.py
```

Die HTML-Dateien lassen sich auch direkt bearbeiten. Ein erneuter Lauf von `build.py` überschreibt diese Änderungen aber.

## Eigene Fotos einsetzen

1. Fotos im Querformat 3:2 vorbereiten, zum Beispiel 1600 × 1067 px. Als JPG mit etwa 200 KB laden sie auch bei schwachem Netz am Fluss schnell.
2. Die Dateinamen behalten. Pro Station gibt es vier Bilder: `<station>-0` ist das Titelbild, `-1` bis `-3` sind die Galeriebilder. Für die Startseite kommt `hero` hinzu.
3. In `build.py` `IMG_EXT = "jpg"` und `MAKE_PLACEHOLDERS = False` setzen und `python3 build.py` ausführen.

## Standort / Karte

In `build.py` bei jeder Station `lat` und `lon` eintragen, zum Beispiel `lat="53.4123", lon="9.6789"`. Danach erscheinen die echten Koordinaten und ein Button „In OpenStreetMap öffnen“. Die schematische Pfadkarte bleibt ein Platzhalter. Die Positionen der Punkte stehen in `MAP_POS`.

## Veröffentlichen auf GitHub Pages

1. Neues Repository anlegen und den gesamten Ordnerinhalt hochladen. `.nojekyll` muss dabei sein.
2. *Settings → Pages → Deploy from a branch*: Branch `main` und Ordner `/ (root)` wählen.
3. Die QR-Codes zeigen auf `https://<name>.github.io/<repo>/<station>.html`.

## Vor dem Livegang

- Texte fachlich prüfen lassen (alle Inhalte sind Platzhalter).
- Impressum und Datenschutz ausfüllen.
- Koordinaten eintragen und echte Fotos einsetzen.
