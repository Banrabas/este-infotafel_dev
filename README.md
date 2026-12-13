# Digitaler Informationspfad Este

Statische Website (HTML, CSS, JavaScript) für einen Naturlehrpfad an der Este. Sie kommt ohne Datenbank, Frameworks, externe Schriften, Cookies und Tracking aus.

## Dateien

| Datei | Inhalt |
|---|---|
| `index.html` | Startseite mit Pfaderklärung, Übersichtskarte, Stationen, Bilanz von FUN e.V. und Themen |
| `station-1.html` … `station-4.html` | **Stationen** = die vier Orte mit Maßnahmen von FUN e.V. (Ziel der QR-Codes) |
| `kiesbett.html`, `forelle.html`, `fischotter.html`, `eisvogel.html`, `totholz.html`, `springkraut.html` | **Themenseiten** mit allgemeinen Infos, von den Stationen verlinkt |
| `laichplatz-forelle.html`, `renaturierung.html` | Weiterleitungen von alten Adressen auf `forelle.html` bzw. `station-3.html` |
| `impressum.html`, `datenschutz.html` | Platzhalter, vor Veröffentlichung ausfüllen |
| `404.html` | Fehlerseite für GitHub Pages |
| `css/style.css`, `js/main.js` | gemeinsames Design und Funktionen (Schriftgröße, Bildbetrachter) |
| `assets/` | Logo, Icons und `fotos/` (freie Fotos von Wikimedia Commons) |
| `tiere.html` | Tiere an der Este: Steckbriefe, jede Angabe mit Quellennummer (Daten in `build.py` unter `ANIMALS`/`SOURCES`) |
| `quellen.html` | Quellenverzeichnis aller Fachquellen |
| `docs/faktencheck-tiere.md` | Prüfprotokoll der gelieferten Inhalte, offene Fragen an FuN e. V. |
| `bildnachweise.html` | Liste aller Fotos mit Urheber, Lizenz und Link zum Original |
| `tools/` | `bilder.json` (Fotoauswahl) und `bilder_laden.py` (lädt Fotos und Lizenzdaten) |
| `build.py` | erzeugt alle Seiten aus einer zentralen Datenliste |

## Texte ändern

Die einfachste Variante: Texte in `build.py` bearbeiten und danach Folgendes ausführen:

- `STATIONS`: die vier Orte (Name, Jahr, Mengen `amounts` = Lesesteine/Kies/Feldsteine in t, Besonderheit, Koordinaten, passende Themen `topics`)
- `MEASURES` und `TOTALS`: Tabelle und Gesamtmengen auf der Kiesbett-Seite (Aufstellung FUN e.V., Stand 2025)
- `TOPICS`: die Themenseiten; `stations` = Nummern der Stationen, die auf der Karte orange markiert werden

```
python3 build.py
```

Die HTML-Dateien lassen sich auch direkt bearbeiten. Ein erneuter Lauf von `build.py` überschreibt diese Änderungen aber.

## Fotos und Bildnachweise

Alle Fotos stammen von **Wikimedia Commons** und stehen unter Public Domain, CC0, CC BY oder CC BY-SA. Andere Lizenzen lehnt das Ladeskript ab.

1. In `tools/bilder.json` steht für jeden Bildnamen die Commons-Datei, z. B. `"eisvogel-ast": "File:Eisvogel kingfisher.jpg"`.
2. `python3 tools/bilder_laden.py` liest Urheber und Lizenz über die Commons-API aus, lädt das Foto, verkleinert es auf höchstens 1600 px und speichert es als `assets/fotos/<name>.jpg`. Die Lizenzdaten landen in `assets/fotos/bildnachweise.json`. Nichts davon wird von Hand eingetragen.
3. In `build.py` legt `PAGE_PHOTOS` fest, welche Fotos auf welcher Seite erscheinen (erstes Foto = Titelbild) und mit welcher Bildunterschrift.
4. `python3 build.py` erzeugt die Seiten. Jede Seite bekommt unten eine nummerierte Liste „Bildnachweis“ (Titel, Quelle, Urheber, Lizenz, Link zum Original), dazu gibt es die Gesamtliste `bildnachweise.html`.

Eigene Fotos (z. B. vom Seminarfach) sind ebenso möglich: Datei nach `assets/fotos/` legen und in `bildnachweise.json` einen Eintrag mit Urheber und Lizenz ergänzen.

Hinweis: Bei CC BY-SA muss die Lizenz genannt und verlinkt werden. Das Verkleinern ist als Änderung vermerkt.

## Interaktive Karte (OpenStreetMap)

- Die Karte nutzt **Leaflet 1.9.4**. Es liegt im Repo unter `vendor/leaflet/` (BSD-Lizenz), ein CDN ist nicht nötig. Die Steuerung steckt in `js/map.js`.
- Leaflet und die Kartenkacheln von `tile.openstreetmap.org` laden erst, wenn man zur Karte scrollt. Bis dahin und ohne JavaScript ist die schematische Karte zu sehen.
- Die Koordinaten stehen in `build.py` bei jeder Station (`lat`/`lon`, Dezimalgrad). Danach `python3 build.py` ausführen.
- Die Nummer einer Station ergibt sich aus ihrer Reihenfolge in `STATIONS` (1 = Kakenstorf West im Süden … 4 = Steinwehr im Norden) und steckt auch in der Adresse `station-N.html`. Die Reihenfolge deshalb nach dem Druck der QR-Codes nicht mehr ändern.
- Funktionen:
  - nummerierte Stationsmarker mit Links
  - „Sie sind hier“ auf jeder Stationsseite
  - gestrichelte, vereinfachte Verbindungslinie
  - Button „Mein Standort“ (nur nach Antippen)
  - Links „In OpenStreetMap öffnen“ und „Route hierher“
- Auf Smartphones lässt sich die Karte erst nach einem Antippen verschieben, damit die Seite normal scrollt.
- Die schematische Karte im Fallback wird automatisch aus den Koordinaten gezeichnet.
- **Themen an mehreren Orten:** Auf jeder Themenseite werden die Stationen aus `stations` orange hervorgehoben (z. B. Totholz → 1 und 3, Kiesbetten → alle vier). Darunter stehen Links zu diesen Stationen. Im Popup jedes Markers stehen die Themen der Station.

## Offline-Modus

Der Pfad funktioniert nach dem ersten Besuch auch ohne Handyempfang. Möglich macht das ein Service Worker.

- Beim ersten Besuch werden automatisch gespeichert: alle Seiten, CSS/JS, Leaflet und das Titelbild der Startseite.
- Die Galeriebilder speichert der Button „Alle Bilder speichern“ auf der Startseite. Bereits angesehene Bilder werden ohnehin gespeichert.
- Seiten, CSS und JS kommen zuerst aus dem Netz (maximal 3 s), sonst aus dem Speicher. Mit Netz ist also immer die aktuelle Version zu sehen.
- OSM-Kartenkacheln werden nur gespeichert, wenn sie schon einmal angezeigt wurden (maximal 300). Ein Vorab-Download ist laut OSM-Nutzungsrichtlinie nicht erlaubt.
- `sw.js` wird von `build.py` aus `sw-template.js` **erzeugt**, samt Dateiliste und Versionsnummer. Bitte nur `sw-template.js` bearbeiten. Nach jeder Änderung `python3 build.py` ausführen, dann bekommt der Speicher eine neue Version und alte Daten werden gelöscht.
- `manifest.webmanifest` und die Icons in `assets/` ermöglichen „Zum Startbildschirm hinzufügen“.
- Lokal testen lässt sich das nur über einen Webserver, zum Beispiel `python3 -m http.server`, nicht durch Doppelklick auf die HTML-Datei.

## Gestaltung

- Ruhiges, redaktionelles Layout: Abschnitte werden durch Abstand und feine Linien getrennt, nicht durch Kästen mit Schatten. Farbige Tafeln gibt es nur für Hervorhebungen (Besonderheit, „Warum ist das wichtig?“, Bilanz, Warnhinweis).
- Naturfarben: Papier, Tannengrün, Flussblau, Moos und Lehm als Akzent. Alle Text-/Hintergrund-Paare erfüllen WCAG AA (mind. 4,5:1), hell und dunkel.
- Schriften, lokal in `vendor/fonts/` (SIL Open Font License, keine Verbindung zu Google): **Newsreader** für Überschriften, **Atkinson Hyperlegible Next** für Text. Letztere wurde für gute Lesbarkeit bei Sehschwäche entwickelt; die Null mit Schrägstrich ist dabei Absicht.
- Farben und Abstände stehen als Variablen am Anfang von `css/style.css`.

## Hell / Dunkel

Die Seite folgt der Systemeinstellung des Geräts (`prefers-color-scheme`). Der Mond- bzw. Sonnen-Button in der Kopfleiste schaltet manuell um, die Wahl merkt sich der Browser. Alle Farben sind als CSS-Variablen in `css/style.css` definiert. Die Werte für den Dunkelmodus stehen im Abschnitt „Dunkelmodus“.

## Projekt

Diese Website wurde vom Seminarfach SF3 des Abiturjahrgangs 2027 am Gymnasium Tostedt unter der Leitung von Herrn Tibke erstellt. Die Texte dazu stehen in `build.py` (`CREDIT_SHORT`, `CREDIT_LONG`).

## Veröffentlichen auf GitHub Pages

1. Neues Repository anlegen und den gesamten Ordnerinhalt hochladen. `.nojekyll` muss dabei sein.
2. *Settings → Pages → Deploy from a branch*: Branch `main` und Ordner `/ (root)` wählen.
3. Die QR-Codes zeigen auf `https://banrabas.github.io/este-infotafel_dev/station-1.html` bis `station-4.html`.

## Vor dem Livegang

- Texte fachlich prüfen lassen (alle Inhalte sind Platzhalter).
- Impressum und Datenschutz ausfüllen.
- Koordinaten eintragen.
- Eigene Fotos der Stationen ergänzen (bisher gibt es nur von der Butterbergbrücke ein echtes Foto der Stelle).
