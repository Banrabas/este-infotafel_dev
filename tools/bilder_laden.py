# -*- coding: utf-8 -*-
"""
Lädt die Fotos der Website von Wikimedia Commons und schreibt die Bildnachweise.

    python3 tools/bilder_laden.py

- Welche Dateien geladen werden, steht in tools/bilder.json (Commons-Dateiname → lokaler Name).
- Urheber, Lizenz und Links werden NICHT von Hand eingetragen, sondern über die offizielle
  Commons-Schnittstelle (API) abgefragt und in assets/fotos/bildnachweise.json gespeichert.
- Erlaubt sind nur freie Lizenzen (Public Domain, CC0, CC BY, CC BY-SA). Alles andere bricht ab.
- Die Bilder werden verkleinert (max. 1600 px Breite) und als JPEG gespeichert. Diese Änderung
  wird im Bildnachweis vermerkt, wie es die CC-Lizenzen verlangen.

Danach `python3 build.py` ausführen.
"""
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIST = os.path.join(ROOT, "tools", "bilder.json")
OUT = os.path.join(ROOT, "assets", "fotos")
API = "https://commons.wikimedia.org/w/api.php"
UA = "EsteInfopfadBuild/1.0 (educational static website)"
MAX_W = 1600
ALLOWED = re.compile(r"^(public domain|pd\b|cc0|cc by(-sa)? \d\.\d)", re.I)


def get(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for i in range(8):
        try:
            data = urllib.request.urlopen(req, timeout=60).read()
            time.sleep(2)
            return data if binary else json.loads(data)
        except urllib.error.HTTPError as ex:
            if ex.code != 429:
                raise
            wait = int(ex.headers.get("Retry-After") or 0) or 20 * (i + 1)
            print(f"   Commons bittet um Pause ({wait} s) …")
            time.sleep(wait)
    raise SystemExit("Commons antwortet nicht (zu viele Anfragen). Später erneut versuchen.")


def clean(html_text):
    t = re.sub(r"<[^>]+>", "", html_text or "")
    return re.sub(r"\s+", " ", t).strip()


def info(title):
    p = dict(action="query", titles=title, prop="imageinfo", format="json", formatversion=2,
             iiprop="url|size|mime|extmetadata",
             iiextmetadatafilter="LicenseShortName|LicenseUrl|Artist|Credit|AttributionRequired|UsageTerms|ObjectName")
    page = get(API + "?" + urllib.parse.urlencode(p))["query"]["pages"][0]
    if "missing" in page:
        raise SystemExit(f"Datei nicht gefunden: {title}")
    ii = page["imageinfo"][0]
    m = {k: v.get("value") for k, v in ii.get("extmetadata", {}).items()}
    return ii, m


def main():
    wanted = json.load(open(LIST, encoding="utf-8"))
    os.makedirs(OUT, exist_ok=True)
    path_json = os.path.join(OUT, "bildnachweise.json")
    credits = json.load(open(path_json, encoding="utf-8")) if os.path.exists(path_json) else {}
    for name, title in wanted.items():
        path = os.path.join(OUT, name + ".jpg")
        if name in credits and credits[name].get("file") == title and os.path.exists(path):
            print(f"✓ {name}: schon vorhanden")
            continue
        print(f"→ {name}: {title}")
        ii, m = info(title)
        lic = clean(m.get("LicenseShortName"))
        if not ALLOWED.match(lic):
            raise SystemExit(f"   Lizenz „{lic}“ ist nicht erlaubt – Bild bitte austauschen.")
        if os.path.exists(path):
            # Datei wurde von Hand heruntergeladen (siehe tools/bildliste.md): nur noch verkleinern
            img = Image.open(path).convert("RGB")
        else:
            # Original oder Standard-Vorschaugröße 1920 px von upload.wikimedia.org
            orig = ii["url"].split("?")[0]
            src = orig if ii["width"] <= 1920 else (
                orig.replace("/commons/", "/commons/thumb/", 1) + "/1920px-" + orig.rsplit("/", 1)[1])
            img = Image.open(io.BytesIO(get(src, binary=True))).convert("RGB")
        if img.width > MAX_W:
            img = img.resize((MAX_W, round(img.height * MAX_W / img.width)), Image.LANCZOS)
        img.save(path, "JPEG", quality=74, optimize=True, progressive=True)
        credits[name] = dict(
            file=title,
            object=clean(m.get("ObjectName")) or title.replace("File:", "").rsplit(".", 1)[0],
            source="Wikimedia Commons",
            page=ii["descriptionurl"],
            author=clean(m.get("Artist")) or "unbekannt",
            license=lic,
            license_url=m.get("LicenseUrl") or "",
            attribution_required=str(m.get("AttributionRequired", "")).lower() == "true",
            changes=f"verkleinert auf {img.width} × {img.height} px, als JPEG gespeichert",
            width=img.width, height=img.height,
        )
        print(f"   {lic} · {credits[name]['author']} · {os.path.getsize(path) // 1024} KB")
        with open(path_json, "w", encoding="utf-8") as f:  # nach jedem Bild sichern
            json.dump(credits, f, ensure_ascii=False, indent=2)
    print(f"Fertig: {len(credits)} Bilder.")


if __name__ == "__main__":
    sys.exit(main())
