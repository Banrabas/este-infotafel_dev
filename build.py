# -*- coding: utf-8 -*-
# Erzeugt die statische Website. Ausführen: python3 build.py
import os, html
os.makedirs("assets", exist_ok=True)
S = [
 dict(slug="kiesbett", title="Kiesbett", short="Kinderstube der Bachforelle", c=("#CFC3A8","#8A7B63","#2E6F8E"),
  intro="Wo die Este über sauberen Kies fließt, wird das Wasser hörbar lebendig. Das Kiesbett ist mehr als Flussboden: Es ist Filter, Versteck und Kinderstube zugleich.",
  main=[("Was ist ein Kiesbett?","Ein Kiesbett besteht aus Steinen von etwa zwei bis 60 Millimetern Größe. Das Wasser strömt zwischen den Steinen hindurch und bringt Sauerstoff bis tief in den Untergrund."),
        ("Wie entsteht es?","Strömung sortiert Material nach Größe. Feiner Sand wird weggetragen, gröberer Kies bleibt liegen. Nach Hochwassern wird das Bett umgelagert und bleibt dadurch locker.")],
  why="Viele Fischarten und Kleinstlebewesen sind auf lockeren, sauerstoffreichen Kies angewiesen. Wird er durch Sand und Schlamm verstopft, ersticken Eier und Larven. Naturnahe Gewässer brauchen deshalb Kiesbänke.",
  species=["Bachforelle","Bachneunauge","Eintagsfliegenlarven","Steinfliegenlarven","Flohkrebse","Flutender Hahnenfuß"],
  fact="Eine einzelne Handvoll Flusskies kann über hundert winzige Wirbellose beherbergen."),
 dict(slug="laichplatz-forelle", title="Haupt-Laichplatzgebiet der Forelle", short="Hier beginnt neues Leben", c=("#9CC3C9","#3F7F8C","#1F4D3A"),
  intro="Im Herbst und Winter zieht es Forellen an diese Stelle der Este. Hier finden sie klares, kühles Wasser und Kies in genau der richtigen Körnung.",
  main=[("Die Laichzeit","Von Oktober bis Januar schlagen die Weibchen mit der Schwanzflosse flache Mulden in den Kies, sogenannte Laichgruben. Dort legen sie mehrere hundert Eier ab."),
        ("Bitte Abstand halten","Die Gelege liegen dicht unter der Kiesoberfläche. Schon ein Tritt kann sie zerstören. Bleiben Sie in dieser Zeit am Ufer und lassen Sie Hunde nicht ins Wasser.")],
  why="Der Bestand der Bachforelle hängt davon ab, dass sie sich ungestört fortpflanzen kann. Dieses Laichplatzgebiet ist für die Este ein zentraler Ort der Nachwuchssicherung.",
  species=["Bachforelle","Elritze","Groppe","Bachneunauge","Wasserstern","Brunnenkresse"],
  fact="Forellen kehren oft genau an den Bach zurück, in dem sie selbst geschlüpft sind."),
 dict(slug="totholz", title="Totholz", short="Abgestorben und voller Leben", c=("#B8C99A","#6B4E37","#2E5E4E"),
  intro="Umgestürzte Bäume und Äste im Wasser sehen unordentlich aus. Tatsächlich sind sie ein Hotspot der Artenvielfalt und gewollt.",
  main=[("Struktur im Fluss","Totholz bremst die Strömung, bildet Kolke und lenkt das Wasser. So entstehen tiefe Gumpen, flache Kiesbänke und Uferabbrüche nebeneinander."),
        ("Nahrung und Versteck","Auf dem nassen Holz wachsen Pilze und Algen, die Insektenlarven fressen. Fische finden unter Wurzeln und Ästen Schutz vor Fressfeinden.")],
  why="Naturnahe Fließgewässer brauchen Totholz. Ohne die Vielfalt an Strömung und Verstecken verarmt der Lebensraum. Deshalb bleibt Holz an dieser Stelle bewusst liegen.",
  species=["Bachforelle","Eisvogel","Köcherfliegenlarven","Holzbohrende Käfer","Moose","Baumpilze"],
  fact="Ein einziger Baumstamm im Wasser kann mehrere Jahrzehnte lang Lebensraum bieten."),
 dict(slug="eisvogel", title="Eisvogel an der Este", short="Der blaue Juwel am Ufer", c=("#7FB3D5","#1F6F8B","#E0883A"),
  intro="Ein blauer Blitz über dem Wasser: Der Eisvogel ist selten zu sehen, aber an der Este zu Hause. Mit etwas Geduld und Ruhe haben Sie Chancen auf eine Begegnung.",
  main=[("Jäger mit Sturzflug","Vom Ansitz aus beobachtet der Eisvogel das Wasser. Dann stürzt er hinein und fängt kleine Fische bis etwa acht Zentimeter Länge."),
        ("Brutröhre in der Uferwand","Zum Brüten gräbt er eine bis zu einem Meter lange Röhre in steile Lehm- oder Sandwände. Abbruchkanten sind für ihn daher wertvoll.")],
  why="Der Eisvogel zeigt an, dass ein Gewässer sauber, fischreich und strukturreich ist. Er braucht Ansitzwarten, klares Wasser und steile Ufer.",
  species=["Eisvogel","Wasseramsel","Gebirgsstelze","Stichling","Elritze","Erlen und Weiden"],
  fact="Das Blau seines Gefieders entsteht nicht durch Farbstoffe, sondern durch die Struktur der Federn."),
 dict(slug="springkraut", title="Das Problem des Japanischen Springkrauts", short="Ein Neophyt verdrängt Vielfalt", c=("#C9A9C4","#4F7A3C","#8C4F7E"),
  intro="Hohe Bestände mit rosa Blüten wirken hübsch, sind aber ein Problem. Das Drüsige Springkraut aus dem Himalaya breitet sich an der Este stark aus.",
  main=[("Wie es sich ausbreitet","Eine Pflanze bildet Hunderte Samen, die bei Berührung bis zu mehreren Metern weit geschleudert werden. Das Wasser trägt sie flussabwärts weiter."),
        ("Was dagegen hilft","Wirksam ist wiederholtes Mähen oder Ausreißen vor der Samenreife, meist im Juni und Juli. Das Material gehört nicht in den Gartenkompost am Gewässer.")],
  why="Das Springkraut bildet dichte Teppiche und verdrängt heimische Ufervegetation. Im Winter liegt der Boden dann kahl, und die Ufer erodieren schneller.",
  species=["Drüsiges Springkraut","Brennnessel","Mädesüß","Wilde Biene","Hummeln","Uferbewohnende Käfer"],
  fact="Die Samenkapseln schnellen bei der kleinsten Berührung auf, daher der Name."),
]
def svg(c, seed, label):
    a,b,d=c; o=seed*37
    def hill(y,amp,col,op):
        pts=" ".join(f"{x*100+o%50-25},{y-amp*((x*7+seed)%3)/2}" for x in range(0,13))
        return f'<path d="M-50,{y} Q 200,{y-amp} 400,{y} T 800,{y} T 1250,{y} V 600 H -50Z" fill="{col}" opacity="{op}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" role="img" aria-label="{label}">'
      f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EAF3F1"/><stop offset="1" stop-color="{a}"/></linearGradient></defs>'
      f'<rect width="1200" height="600" fill="url(#g)"/><circle cx="{200+seed*180}" cy="130" r="55" fill="#fff" opacity=".6"/>'
      + hill(330+seed*8,60,b,.55)+hill(400,50,d,.7)+hill(470+seed*6,40,"#1F4D3A",.85)
      + f'<path d="M-50,540 Q 300,{500+seed*10} 650,540 T 1250,530 V 600 H -50Z" fill="{c[2]}" opacity=".9"/></svg>')
for s in S:
    for i in range(4): open(f"assets/{s['slug']}-{i}.svg","w",encoding="utf-8").write(svg(s["c"],i,s["title"]+" Platzhalterbild"))
open("assets/hero.svg","w",encoding="utf-8").write(svg(("#9CC3C9","#3F7F8C","#1F4D3A"),1,"Die Este"))

HEAD='''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t} – Infopfad Este</title><meta name="description" content="{d}">
<meta name="theme-color" content="#1F4D3A"><link rel="stylesheet" href="css/style.css"><link rel="icon" href="assets/hero.svg"></head><body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="bar"><a class="brand" href="index.html" aria-label="Infopfad Este, Startseite"><svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 15c3-4 6 4 10 0s7 4 10 0v5H2z" fill="#9CC3C9"/><path d="M12 2c4 4 4 9 0 12-4-3-4-8 0-12z" fill="#fff"/></svg><span>Infopfad Este</span></a>
<button id="fs" class="btn-s" aria-label="Schrift vergrößern">A+</button></header>
<main id="inhalt">'''
FOOT='''</main><footer class="foot"><p><strong>Digitaler Informationspfad Este</strong><br>Ein Angebot zur Umweltbildung in Niedersachsen.</p>
<p><a href="index.html">Startseite</a> · <a href="#">Impressum</a> · <a href="#">Datenschutz</a></p></footer>
<script src="js/main.js"></script></body></html>'''

def card(s): return (f'<li><a class="card" href="{s["slug"]}.html"><img src="assets/{s["slug"]}-0.svg" alt="" loading="lazy" width="120" height="80">'
  f'<span><strong>{s["title"]}</strong><small>{s["short"]}</small></span></a></li>')

def station(i,s):
    e=html.escape
    main="".join(f"<h3>{e(h)}</h3><p>{e(p)}</p>" for h,p in s["main"])
    sp="".join(f"<li>{e(x)}</li>" for x in s["species"])
    gal="".join(f'<li><button class="g" data-src="assets/{s["slug"]}-{k}.svg" data-alt="{e(s["title"])} Bild {k}"><img src="assets/{s["slug"]}-{k}.svg" alt="{e(s["title"])}, Platzhalterbild {k}" loading="lazy"></button></li>' for k in (1,2,3))
    others="".join(f'<li><a href="{o["slug"]}.html">{o["title"]}</a></li>' for o in S if o is not s)
    return (HEAD.format(t=e(s["title"]),d=e(s["intro"][:150]))+f'''
<section class="hero"><img src="assets/{s["slug"]}-0.svg" alt="Titelbild: {e(s["title"])}" fetchpriority="high"><div class="hero-t"><p class="kicker">Station {i+1} von {len(S)}</p><h1>{e(s["title"])}</h1></div></section>
<div class="wrap">
<p class="lead">{e(s["intro"])}</p>
<section class="blk"><h2>Das sollten Sie wissen</h2>{main}</section>
<section class="blk why"><h2>Warum ist das wichtig?</h2><p>{e(s["why"])}</p></section>
<section class="blk"><h2>Tiere und Pflanzen in diesem Lebensraum</h2><ul class="chips">{sp}</ul></section>
<aside class="blk fact"><h2>Wussten Sie schon?</h2><p>{e(s["fact"])}</p></aside>
<section class="blk"><h2>Bildergalerie</h2><ul class="gal">{gal}</ul><p class="hint">Tippen zum Vergrößern. Platzhalterbilder: Fotos in <code>assets/</code> ersetzen.</p></section>
<section class="blk"><h2>Standort dieser Station</h2><div class="map" role="img" aria-label="Platzhalter für Standortkarte"><svg width="40" height="40" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z" fill="#1F4D3A"/></svg><p><strong>Kartenplatzhalter</strong><br>Koordinaten: 53,XXXX° N, 9,XXXX° O<br>Hier später eine OpenStreetMap-Karte einbinden.</p></div></section>
<nav class="blk" aria-label="Weitere Stationen"><a class="btn" href="index.html">Zurück zur Startseite</a><h2 class="h-s">Weitere Stationen</h2><ul class="more">{others}</ul></nav>
</div>'''+FOOT)

home=HEAD.format(t="Startseite",d="Digitaler Naturlehrpfad an der Este in Niedersachsen: Stationen zu Kiesbett, Forellen-Laichplatz, Totholz, Eisvogel und Springkraut.")+f'''
<section class="hero big"><img src="assets/hero.svg" alt="Landschaft an der Este" fetchpriority="high"><div class="hero-t"><p class="kicker">Digitaler Naturlehrpfad</p><h1>Die Este entdecken</h1><p>Fünf Stationen. Ein lebendiger Fluss.</p></div></section>
<div class="wrap"><p class="lead">Willkommen an der Este. Entlang des Flusses erfahren Sie, wie Kies, Totholz, Tiere und Pflanzen zusammenspielen und warum der Schutz dieses Lebensraums wichtig ist.</p>
<section class="blk"><h2>So funktioniert der Pfad</h2><ol class="steps"><li>QR-Code an einer Station scannen.</li><li>Die Seite öffnet sich direkt, ohne App und Anmeldung.</li><li>Lesen, schauen und die Umgebung beobachten.</li></ol><p>Jede Station ist eigenständig. Sie können den Pfad in beliebiger Reihenfolge erkunden.</p></section>
<section class="blk"><h2>Alle Stationen</h2><ul class="cards">{"".join(card(s) for s in S)}</ul></section>
<section class="blk why"><h2>Bitte beachten</h2><ul class="rules"><li>Bleiben Sie auf den Wegen.</li><li>Hunde bitte anleinen, besonders zur Laichzeit der Forellen.</li><li>Nehmen Sie keine Pflanzen oder Tiere mit.</li><li>Nehmen Sie Ihren Müll wieder mit.</li></ul></section></div>'''+FOOT
open("index.html","w",encoding="utf-8").write(home)
for i,s in enumerate(S): open(f"{s['slug']}.html","w",encoding="utf-8").write(station(i,s))
open(".nojekyll","w").close()
print("ok")
