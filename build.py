# -*- coding: utf-8 -*-
"""
Erzeugt die komplette statische Website „Digitaler Informationspfad Este“.

    python3 build.py

Alle Texte stehen in den Listen STATIONS (Orte) und TOPICS (Themen) weiter unten. Nach einer Änderung
das Skript erneut ausführen – alle HTML-Seiten werden neu geschrieben.
Die HTML-Dateien können aber auch direkt bearbeitet werden.

Fotos: stammen ausschließlich aus freien Quellen (Wikimedia Commons) und werden mit
tools/bilder_laden.py geladen. Urheber und Lizenz stehen in assets/fotos/bildnachweise.json
und werden auf jeder Seite automatisch als Bildnachweis ausgegeben. Welches Foto auf
welcher Seite erscheint, steht in PAGE_PHOTOS weiter unten.
"""
import hashlib
import html
import json
import os
import random

os.chdir(os.path.dirname(os.path.abspath(__file__)))

SITE = "Infopfad Este"
PARTNER = "Fliegenfischer und Naturschutzgemeinschaft Nordheide e.V."
PARTNER_SHORT = "FUN e.V."
CREDIT_SHORT = ("Ein Projekt des Seminarfachs SF3 (Abiturjahrgang 2027) des Gymnasiums Tostedt (Herr Tibke) "
                "in Zusammenarbeit mit FUN e.V.")
CREDIT_LONG = ("Diese Website wurde vom Seminarfach SF3 des Abiturjahrgangs 2027 am Gymnasium Tostedt unter der Leitung "
               "von Herrn Tibke in Zusammenarbeit mit der Fliegenfischer und "
               "Naturschutzgemeinschaft Nordheide e.V. (FUN e.V.) erstellt.")

# Hinweis zur Laichzeit (erscheint gut sichtbar auf allen Stationen und der Startseite).
# Monate 1–12; Standard: Oktober bis April (Laichzeit + Entwicklung der Eier im Kies).
SPAWN_TEXT = "Oktober bis April"
SPAWN_MONTHS = [10, 11, 12, 1, 2, 3, 4]

# Social-Media-Kanäle (einfache Links, keine eingebetteten Inhalte → kein Datenfluss vor dem Klick)
ORG = "FUN e.V. – Fliegenfischer und Naturschutzgemeinschaft Nordheide e.V."
SOCIAL = [
    ("instagram", "Instagram", "@fun_ev", "https://www.instagram.com/fun_ev/"),
    ("facebook", "Facebook", "FUN e.V. – Fliegenfischer und Naturschutzgemeinschaft Nordheide",
     "https://www.facebook.com/fliegenfischerundnaturschutznordheide"),
]

PHOTO_DIR = "assets/fotos"
MAKE_PLACEHOLDERS = False  # True = gezeichnete Platzhalter (assets/*.svg) zusätzlich erzeugen

# ---------------------------------------------------------------------------
# STATIONEN = Orte entlang der Este, an denen FUN e.V. Maßnahmen umgesetzt hat.
# Sie sind Ziel der QR-Codes (station-1.html … station-4.html) und stehen auf der Karte.
# Mengen in Tonnen laut Aufstellung FUN e.V. „Eingebrachtes Material in die Este“.
# Texte sind teilweise Platzhalter – vor Veröffentlichung fachlich prüfen lassen.
# Artengruppen: fisch, insekt, vogel, pflanze, krebs, pilz, saeuger, sonstige
# ---------------------------------------------------------------------------
STATIONS = [
    dict(
        slug="station-1", badge="Totholz", pic="totholz",
        title="Kakenstorf West",
        short="Kiesbett und Totholz",
        year=2020, amounts=(320, 155, 30),   # Lesesteine, Kies, Feldsteine (t)
        lat="53.308750", lon="9.752361",     # 53°18'31.5"N 9°45'08.5"E
        topics=["totholz", "kiesbett"],
        special_title="Besonderheit: Totholz",
        special="An diesem Abschnitt liegen Stämme und Äste im Wasser. Sie bremsen die Strömung, "
                "schaffen tiefe Kolke und bieten Fischen Verstecke. Gemeinsam mit dem neuen Kiesbett "
                "entsteht so ein besonders abwechslungsreicher Flussabschnitt.",
        intro="Westlich von Kakenstorf hat FUN e.V. im Jahr 2020 Steine und Kies in die Este "
              "eingebracht. Wo der Fluss vorher gleichförmig dahinfloss, wechseln sich heute "
              "schnelle und ruhige Bereiche ab.",
        main=[
            ("Die Maßnahme im Detail",
             "320 Tonnen gesiebte Lesesteine bilden die stabile Grundlage, 155 Tonnen Kies in der "
             "Körnung 8–32 mm dienen als Laichplatz, 30 Tonnen große Feldsteine lenken die "
             "Strömung. [Platzhalter: Details der Maßnahme ergänzen.]"),
            ("Was sich seitdem verändert hat",
             "Strömung, Kies und Totholz arbeiten zusammen: Das Wasser hält den Kies sauber, das "
             "Holz schafft Ruhezonen. Davon profitieren Forellen, Insektenlarven und Eisvogel. "
             "[Platzhalter: Beobachtungen seit 2020 ergänzen.]"),
        ],
        why="Solche Abschnitte sind für die Este besonders wertvoll, weil hier auf engem Raum "
            "viele Lebensräume nebeneinander liegen. Je vielfältiger ein Fluss ist, desto mehr "
            "Arten finden darin ihren Platz.",
        species=[("Bachforelle", "fisch"), ("Groppe", "fisch"), ("Köcherfliegenlarve", "insekt"),
                 ("Holzkäfer", "insekt"), ("Baumpilze", "pilz"), ("Schwarz-Erle", "pflanze")],
    ),
    dict(
        slug="station-2", badge="Eisvogel", pic="eisvogel",
        title="Butterbergbrücke",
        short="Hier brütet der Eisvogel",
        year=2017, amounts=(835, 85, 80),
        lat="53.329417", lon="9.739250",     # 53°19'45.9"N 9°44'21.3"E
        topics=["eisvogel", "kiesbett"],
        special_title="Besonderheit: Brutplatz des Eisvogels",
        special="In der Nähe brütet der Eisvogel in einer steilen Uferwand. Er ist streng geschützt "
                "und reagiert empfindlich auf Störungen. Bitte halten Sie Abstand zum Ufer, bleiben "
                "Sie auf dem Weg und beobachten Sie ihn leise aus der Entfernung.",
        intro="Oberhalb der Butterbergbrücke fand 2017 die bisher größte Maßnahme an diesem "
              "Abschnitt statt. Fast 1.000 Tonnen Steine und Kies geben der Este hier wieder "
              "Struktur – und der Eisvogel findet reichlich Nahrung.",
        main=[
            ("Die Maßnahme im Detail",
             "835 Tonnen gesiebte Lesesteine, 85 Tonnen Kies (8–32 mm) und 80 Tonnen große "
             "Feldsteine wurden oberhalb der Brücke eingebracht. [Platzhalter: Details ergänzen.]"),
            ("Warum der Eisvogel hier lebt",
             "Klares Wasser, viele kleine Fische und steile Ufer zum Graben seiner Brutröhre: "
             "Genau das findet der Eisvogel an diesem Abschnitt. Achten Sie auf einen hohen Pfiff "
             "und einen blauen Blitz dicht über dem Wasser."),
        ],
        why="Der Eisvogel zeigt an, dass ein Gewässer sauber und fischreich ist. Dass er hier "
            "brütet, ist ein schönes Zeichen dafür, dass die Maßnahmen wirken.",
        species=[("Eisvogel", "vogel"), ("Gebirgsstelze", "vogel"), ("Elritze", "fisch"),
                 ("Bachforelle", "fisch"), ("Gebänderte Prachtlibelle", "insekt"),
                 ("Silber-Weide", "pflanze")],
    ),
    dict(
        slug="station-3", badge="Laichplatz", pic="renaturierung",
        title="Seggernwisch",
        short="Hauptlaichplatz der Forelle",
        year=2018, amounts=(580, 62, 38),
        lat="53.341972", lon="9.724444",     # 53°20'31.1"N 9°43'28.0"E
        topics=["forelle", "kiesbett", "totholz"],
        special_title="Besonderheit: Hauptlaichplatz der Forelle",
        special="Hier liegt das wichtigste Laichgebiet der Forellen an diesem Abschnitt der Este. "
                "Kiesbetten und Totholz zeigen, wie eine gelungene Renaturierung aussieht. "
                "Von Oktober bis April liegen die Eier im Kies – bitte betreten Sie das Wasser nicht.",
        intro="An der Seggernwisch sieht man besonders gut, was Renaturierung bedeutet: Neue "
              "Kiesbetten, Totholz und abwechslungsreiche Strömung machen den Fluss wieder "
              "zur Kinderstube der Forelle.",
        main=[
            ("Die Maßnahme im Detail",
             "2018 wurden 580 Tonnen gesiebte Lesesteine, 62 Tonnen Kies (8–32 mm) und 38 Tonnen "
             "große Feldsteine eingebracht. Dazu kommt Totholz, das die Strömung lenkt. "
             "[Platzhalter: Details der Maßnahme ergänzen.]"),
            ("Die Kinderstube der Forelle",
             "Im Herbst schlagen die Forellenweibchen hier flache Gruben in den Kies und legen "
             "ihre Eier ab. Das sauerstoffreiche Wasser strömt durch die Lücken zwischen den "
             "Steinen und versorgt die Eier bis zum Schlupf im Frühjahr."),
        ],
        why="Ohne geeignete Laichplätze kann sich die Forelle nicht vermehren. Dieser Abschnitt "
            "ist deshalb für den Forellenbestand der gesamten Este von großer Bedeutung.",
        species=[("Bachforelle", "fisch"), ("Meerforelle", "fisch"), ("Groppe", "fisch"),
                 ("Eintagsfliegenlarve", "insekt"), ("Köcherfliegenlarve", "insekt"),
                 ("Flutender Hahnenfuß", "pflanze"), ("Schwarz-Erle", "pflanze")],
    ),
    dict(
        slug="station-4", badge="Springkraut", pic="springkraut",
        title="Steinwehr",
        short="Das Drüsige Springkraut",
        year=2019, amounts=(480, 28, 15),
        lat="53.346694", lon="9.726222",     # 53°20'48.1"N 9°43'34.4"E
        topics=["springkraut", "kiesbett"],
        special_title="Besonderheit: Drüsiges Springkraut",
        special="Am Ufer wächst hier das eingewanderte Springkraut in dichten Beständen. Im Sommer "
                "summen Hummeln und Bienen um die rosa Blüten – doch die Pflanze kann die Ufervegetation "
                "verändern und lässt die Ufer im Winter kahl zurück.",
        intro="Am Steinwehr wurde die Este 2019 mit Steinen und Kies aufgewertet. Gleichzeitig "
              "zeigt dieser Ort ein Problem vieler Flussufer: das eingewanderte Springkraut.",
        main=[
            ("Die Maßnahme im Detail",
             "480 Tonnen gesiebte Lesesteine, 28 Tonnen Kies (8–32 mm) und 15 Tonnen große "
             "Feldsteine wurden 2019 eingebracht. [Platzhalter: Details ergänzen.]"),
            ("Das Springkraut am Ufer",
             "Das Springkraut wächst sehr schnell und bildet dichte Bestände. Wirksam ist das "
             "Ausreißen oder Abschneiden vor der Samenreife, ab Juni in mehreren Durchgängen bis "
             "September – drei bis fünf Jahre hintereinander."),
        ],
        why="Gesunde Ufer mit heimischen Pflanzen schützen vor Abtrag bei Hochwasser und bieten "
            "Insekten über das ganze Jahr Nahrung. Deshalb wird das Springkraut hier im Blick behalten.",
        species=[("Springkraut (eingewandert)", "pflanze"), ("Echtes Mädesüß", "pflanze"),
                 ("Blutweiderich", "pflanze"), ("Hummeln", "insekt"), ("Wildbienen", "insekt"),
                 ("Bachforelle", "fisch")],
    ),
]

# Kiesbett-Bilanz (Aufstellung FUN e.V., Stand 2025). Nur die für den Pfad relevanten Orte;
# station = Nummer der Station (oder None).
MEASURES = [
    ("Butterbergbrücke unterhalb", 2014, 160, None, 60, None),
    ("Butterbergbrücke oberhalb", 2017, 835, 85, 80, 2),
    ("Seggernwisch", 2018, 580, 62, 38, 3),
    ("Steinwehr", 2019, 480, 28, 15, 4),
    ("Kakenstorf West", 2020, 320, 155, 30, 1),
]
TOTALS = dict(lesesteine=5290, kies=1190, feldsteine=346)   # insgesamt bisher, ganze Strecke
STRETCH = "Von Cordshagen bis Perlbach – 16 km Este"

# ---------------------------------------------------------------------------
# THEMEN = allgemeine Informationen; von Stationen und Startseite verlinkt.
# stations = Nummern der Stationen, an denen man das Thema sieht (auf der Karte orange markiert).
# ---------------------------------------------------------------------------
TOPICS = [
    dict(
        slug="kiesbett", pic="kiesbett",
        title="Kiesbetten",
        short="Die Kinderstube unter Wasser",
        stations=[1, 2, 3, 4],
        intro="Seit Jahren bringt FUN e.V. Steine und Kies in die Este ein. So entstehen wieder "
              "Kiesbetten – der Lebensraum, den Forellen und viele Kleintiere dringend brauchen.",
        facts=[("Laichkies", "8–32 mm"), ("Strecke", "16 km Este"),
               ("Bisher eingebracht", f"{5290 + 1190 + 346:,} t".replace(",", "."))],
        main=[
            ("Warum Kies in den Fluss?",
             "Viele Flüsse wurden früher begradigt und ausgebaggert, Sand aus Äckern und Gräben "
             "hat den Boden verstopft. Natürliche Kiesbetten sind dadurch selten geworden. Mit dem "
             "Einbringen von Steinen und Kies bekommt die Este ihren steinigen Grund zurück."),
            ("Drei Materialien, drei Aufgaben",
             "Gesiebte Lesesteine bilden die stabile Grundlage und schaffen Verstecke. Kies in der "
             "Körnung 8–32 mm ist der eigentliche Laichkies – genau die Größe, in der Forellen "
             "ihre Laichgruben schlagen. Große Feldsteine lenken die Strömung, sodass ruhige "
             "und schnelle Bereiche entstehen."),
            ("Leben im Lückensystem",
             "Zwischen den Steinen strömt sauerstoffreiches Wasser. Dort leben winzige Krebse, "
             "Würmer und Insektenlarven – und dort entwickeln sich die Eier der Forelle."),
        ],
        why="Ohne lockeren, sauerstoffreichen Kies ersticken Fischeier und Larven. Jedes neue "
            "Kiesbett ist deshalb ein Baustein für einen gesunden Fluss mit natürlicher "
            "Fortpflanzung von Forelle, Groppe und Bachneunauge.",
        species=[("Bachforelle", "fisch"), ("Bachneunauge", "fisch"), ("Groppe", "fisch"),
                 ("Eintagsfliegenlarve", "insekt"), ("Steinfliegenlarve", "insekt"),
                 ("Bachflohkrebs", "krebs"), ("Flutender Hahnenfuß", "pflanze")],
        fact="In einer einzigen Handvoll Flusskies können über hundert winzige Wirbellose leben.",
        warn=True,
    ),
    dict(
        slug="forelle", pic="forelle",
        title="Die Forelle",
        short="Hier beginnt neues Leben",
        stations=[3],
        intro="Bachforelle und Meerforelle sind die Leitfische der Este. Im Herbst und Winter "
              "suchen sie sauberen Kies, um ihre Eier abzulegen.",
        facts=[("Laichzeit", "Oktober – Januar"), ("Schlupf", "Frühjahr"),
               ("Bitte", "Wasser nicht betreten")],
        main=[
            ("Die Laichgrube",
             "Das Weibchen schlägt mit kräftigen Schwanzbewegungen eine flache Mulde in den Kies. "
             "Dort legt es mehrere hundert Eier ab, die vom Männchen befruchtet werden. "
             "Anschließend wird die Grube wieder mit Kies bedeckt."),
            ("Monate im Verborgenen",
             "Die Eier entwickeln sich je nach Wassertemperatur über viele Wochen im Kies. Nach "
             "dem Schlupf zehren die jungen Fische zunächst von ihrem Dottersack, bevor sie im "
             "Frühjahr aus dem Kies auftauchen."),
            ("Bitte Abstand halten",
             "Die Gelege liegen nur wenige Zentimeter unter der Kiesoberfläche. Schon ein Tritt "
             "kann sie zerstören. Betreten Sie zwischen Oktober und April deshalb nicht das "
             "Wasser – das gilt auch für Hunde und Pferde."),
        ],
        why="Der Bestand der Forelle hängt davon ab, dass sie sich ungestört fortpflanzen kann. "
            "Geeignete Laichplätze sind selten geworden – jedes Kiesbett zählt.",
        species=[("Bachforelle", "fisch"), ("Meerforelle", "fisch"), ("Elritze", "fisch"),
                 ("Groppe", "fisch"), ("Köcherfliegenlarve", "insekt"),
                 ("Wasserstern", "pflanze"), ("Brunnenkresse", "pflanze")],
        fact="Forellen kehren zum Laichen oft genau in den Fluss zurück, in dem sie selbst "
             "geschlüpft sind – sie finden ihn mit ihrem Geruchssinn.",
        warn=True,
    ),
    dict(
        slug="fischotter", pic="fischotter",
        title="Der Fischotter",
        short="Heimlicher Rückkehrer",
        stations=[],
        intro="Lange war er aus vielen Regionen verschwunden – heute ist der Fischotter an der "
              "Este wieder zu Hause. Zu sehen bekommt man ihn selten, seine Spuren aber schon.",
        facts=[("Länge", "bis 1,3 m mit Schwanz"), ("Aktiv", "vor allem nachts"),
               ("Schutz", "streng geschützt")],
        main=[
            ("Ein Leben am und im Wasser",
             "Der Fischotter ist ein hervorragender Schwimmer und Taucher. Er jagt Fische, aber "
             "auch Krebse, Frösche und Insekten. Sein Revier kann sich über viele Kilometer "
             "Fluss erstrecken."),
            ("Spuren lesen",
             "Typisch sind Trittsiegel mit fünf Zehen im Ufermatsch und Kot auf auffälligen "
             "Steinen oder unter Brücken – Otter markieren damit ihr Revier. Frischer Otterkot "
             "riecht übrigens nach Fisch und nicht unangenehm."),
            ("Gefahr auf der Straße",
             "Die häufigste Todesursache ist der Straßenverkehr: Otter laufen ungern unter "
             "niedrigen Brücken hindurch und queren dann die Straße. Ottergerechte Brücken mit "
             "trockenen Bermen helfen."),
        ],
        why="Der Fischotter steht an der Spitze der Nahrungskette am Fluss. Wo er dauerhaft lebt, "
            "ist das Gewässer sauber, fischreich und gut vernetzt.",
        species=[("Fischotter", "saeuger"), ("Bachforelle", "fisch"), ("Groppe", "fisch"),
                 ("Edelkrebs", "krebs"), ("Grasfrosch", "sonstige")],
        fact="Wasser leitet Wärme etwa 23-mal besser als Luft. Damit der Otter trotzdem nicht auskühlt, "
             "hat er ein besonders dichtes Fell – eine Fettschicht wie der Seehund hat er nicht.",
    ),
    dict(
        slug="eisvogel", pic="eisvogel",
        title="Der Eisvogel",
        short="Das blaue Juwel am Ufer",
        stations=[2],
        intro="Ein blauer Blitz über dem Wasser: Der Eisvogel ist scheu und schnell, aber an der "
              "Este zu Hause. Mit etwas Geduld und Ruhe haben Sie Chancen auf eine Begegnung.",
        facts=[("Größe", "17–19,5 cm"), ("Nahrung", "kleine Fische"), ("Brutbeginn", "ab März")],
        main=[
            ("Jäger mit Sturzflug",
             "Von einem Ast über dem Wasser aus beobachtet der Eisvogel seine Beute. Dann stürzt er "
             "sich kopfüber hinein und fängt kleine Fische von bis zu etwa sieben Zentimetern Länge."),
            ("Brutröhre in der Uferwand",
             "Zum Brüten gräbt das Paar eine bis zu 90 Zentimeter lange Röhre in steile Lehm- oder "
             "Sandwände. Natürliche Uferabbrüche sind für ihn daher besonders wertvoll."),
            ("So erkennen Sie ihn",
             "Achten Sie auf einen hellen, durchdringenden Ruf „ziii“ und einen geraden, "
             "pfeilschnellen Flug dicht über der Wasseroberfläche."),
        ],
        why="Der Eisvogel zeigt an, dass ein Gewässer sauber, fischreich und strukturreich ist. "
            "Er braucht Sitzwarten über dem Wasser und naturbelassene Steilufer zum Brüten – "
            "bitte stören Sie ihn dort nicht.",
        species=[("Eisvogel", "vogel"), ("Gebirgsstelze", "vogel"), ("Elritze", "fisch"),
                 ("Dreistachliger Stichling", "fisch"), ("Gebänderte Prachtlibelle", "insekt"),
                 ("Schwarz-Erle", "pflanze"), ("Silber-Weide", "pflanze")],
        fact="Das leuchtende Blau seines Gefieders entsteht nicht durch Farbstoffe, sondern durch "
             "die feine Struktur der Federn, die das Licht bricht.",
    ),
    dict(
        slug="totholz", pic="totholz",
        title="Totholz",
        short="Abgestorben und voller Leben",
        stations=[1, 3],
        intro="Umgestürzte Bäume und Äste im Wasser wirken auf den ersten Blick unordentlich. "
              "Tatsächlich sind sie ein Treffpunkt der Artenvielfalt – und ganz bewusst gewollt.",
        facts=[("Haltbarkeit", "Äste wenige Jahre, Stämme länger"), ("Funktion", "Strömungsvielfalt"),
               ("Artenzahl", "oft zwei-\u00a0bis dreimal höher")],
        main=[
            ("Struktur im Fluss",
             "Totholz bremst die Strömung und lenkt das Wasser um. So entstehen auf engem Raum "
             "tiefe Kolke, flache Kiesbänke, ruhige Buchten und Uferabbrüche nebeneinander."),
            ("Nahrung und Versteck",
             "Auf dem nassen Holz wachsen Algen und Pilze, die von Insektenlarven abgeweidet "
             "werden. Fische finden unter Wurzeln und Ästen Schutz vor Fressfeinden und Hochwasser."),
            ("Langsamer Abbau",
             "Äste zersetzen sich im Wasser meist innerhalb weniger Jahre. Dicke Stämme, sehr starke "
             "Äste und Wurzelteller halten deutlich länger und bilden die dauerhaften Strukturen im Bach."),
        ],
        why="Naturnahe Fließgewässer brauchen Totholz. Ohne die Vielfalt an Strömungen und "
            "Verstecken verarmt der Lebensraum. Deshalb bleibt Holz im Fluss liegen, solange es "
            "keine Gefahr für Brücken oder Siedlungen darstellt.",
        species=[("Bachforelle", "fisch"), ("Eisvogel", "vogel"), ("Köcherfliegenlarve", "insekt"),
                 ("Holzkäfer", "insekt"), ("Baumpilze", "pilz"), ("Moose", "pflanze"),
                 ("Schwarz-Erle", "pflanze")],
        fact="In totholzreichen Bachabschnitten leben oft zehnmal so viele Tiere wie in vergleichbaren "
             "Strecken ohne Totholz.",
    ),
    dict(
        slug="springkraut", pic="springkraut",
        title="Das Problem des Drüsigen Springkrauts",
        short="Eingewandert und durchsetzungsstark",
        stations=[4],
        intro="Hohe Bestände mit rosa Blüten wirken auf den ersten Blick hübsch. Doch das aus dem Himalaya "
              "eingeschleppte Drüsige Springkraut (Impatiens glandulifera), auch Indisches Springkraut "
              "genannt, breitet sich an der Este stark aus – mit Folgen für "
              "heimische Pflanzen und das Ufer.",
        facts=[("Herkunft", "Himalaya"), ("Wuchshöhe", "bis 2,5 m"), ("Bekämpfung", "Juni – September")],
        main=[
            ("Wie es sich ausbreitet",
             "Eine einzige Pflanze bildet weit über tausend Samen. Die reifen Kapseln platzen bei "
             "Berührung auf und schleudern sie mehrere Meter weit. Das Wasser trägt sie dann "
             "flussabwärts zu neuen Standorten."),
            ("Hummeln und Bienen",
             "Die Blüten bilden reichlich süßen Nektar. Besucht werden sie vor allem von Honigbienen, "
             "seltener von Hummeln. Deshalb wurde das Springkraut früher auch gezielt als Bienenweide "
             "ausgesät – das hat seine Ausbreitung gefördert. Heute steht es auf der EU-Liste invasiver "
             "Arten; auch für Imker gelten deshalb Beschränkungen."),
            ("Was dagegen hilft",
             "Wirksam ist das Ausreißen oder Abschneiden vor der Samenreife: ab Juni, wenn die Pflanzen "
             "etwa einen Meter hoch sind, in mehreren Durchgängen bis September – und das drei bis fünf "
             "Jahre hintereinander. Pflanzen mit Samenkapseln müssen entsorgt werden; Pflanzen ohne "
             "Kapseln trocken ablegen, damit sie nicht wieder anwachsen."),
        ],
        why="Das Springkraut bildet dichte Bestände und kann die Zusammensetzung der Ufervegetation "
            "verändern. Weil die Pflanze im Herbst abstirbt, liegt der Boden im Winter kahl – die Ufer "
            "werden bei Hochwasser leichter abgetragen.",
        species=[("Springkraut (eingewandert)", "pflanze"), ("Große Brennnessel", "pflanze"),
                 ("Echtes Mädesüß", "pflanze"), ("Blutweiderich", "pflanze"),
                 ("Hummeln", "insekt"), ("Honigbiene", "insekt"), ("Wildbienen", "insekt")],
        fact="Der Name „Springkraut“ kommt von den Samenkapseln: Sie springen bei der kleinsten "
             "Berührung auf.",
    ),
]
TOPIC = {t["slug"]: t for t in TOPICS}
for _i, _s in enumerate(STATIONS):
    _s["nr"] = _i + 1
    _s["kind"] = "station"
for _t in TOPICS:
    _t["kind"] = "topic"

# Frühere Adressen → neue Seiten (Weiterleitungen, falls alte Links/QR-Codes kursieren)
REDIRECTS = {"laichplatz-forelle.html": "forelle.html", "renaturierung.html": "station-3.html"}


# ---------------------------------------------------------------------------
# FOTOS je Seite: (Schlüssel aus tools/bilder.json, Bildunterschrift = Alternativtext)
# Erstes Foto = Titelbild, weitere = Galerie. Fehlt ein Foto, wird es einfach weggelassen.
# Bildunterschriften beschreiben nur, was zu sehen ist – Orte nur, wenn die Quelle sie nennt.
# ---------------------------------------------------------------------------
HOME_HERO = ("este-boetersheim", "Die Este bei Bötersheim: ein schmaler Fluss zwischen dichtem Grün")
PAGE_PHOTOS = {
    "station-1": [
        ("este-langeloh", "Die Este bei Langeloh: Totholz und Steine im flachen Wasser"),
        ("totholz-bach", "Umgestürzte Stämme lenken die Strömung eines Waldbachs"),
        ("totholz-ast", "Ein abgestorbener Ast ragt aus dem Wasser"),
        ("kies-unterwasser", "Klares Wasser über einem kiesigen Flussbett"),
    ],
    "station-2": [
        ("este-butterbergbruecke", "Die Butterbergbrücke über die Este bei Bötersheim"),
        ("eisvogel-ast", "Ein Eisvogel sitzt auf einem Ast"),
        ("eisvogel-fisch", "Eisvogel mit erbeutetem Fisch im Schnabel"),
        ("este-boetersheim", "Die Este bei Bötersheim"),
    ],
    "station-3": [
        ("forelle-kies", "Eine Bachforelle steht über dem Kiesgrund eines Bachs"),
        ("kies-unterwasser", "Sauberer Kies mit vielen Lücken: ideal zum Laichen"),
        ("totholz-bach", "Totholz im Bach schafft ruhige und schnelle Bereiche"),
        ("forelle-unterwasser", "Bachforelle unter Wasser"),
    ],
    "station-4": [
        ("springkraut-hummel", "Eine Hummel an den Blüten des Drüsigen Springkrauts"),
        ("springkraut-blueten-hell", "Blüten des Drüsigen Springkrauts"),
        ("springkraut-stengel", "Typisch: gezähnte Blätter und rötliche, dicke Stängel"),
        ("este-hollenstedt", "Die Este bei Hollenstedt"),
    ],
    "kiesbett": [
        ("kies-unterwasser", "Klares Wasser strömt über ein kiesiges Flussbett"),
        ("este-hollenstedt", "Flach überströmter Kies in der Este bei Hollenstedt"),
        ("kies-renaturierung", "Ein renaturierter Fluss mit eingebrachten Steinen (Schweiz)"),
        ("forelle-kies", "Eine Bachforelle über dem Kiesgrund"),
    ],
    "forelle": [
        ("forelle-unterwasser", "Bachforelle mit ihren typischen dunklen und roten Punkten"),
        ("forelle-kies", "Gut getarnt: eine Bachforelle über dem Kiesgrund"),
        ("forelle-kopf", "Nahaufnahme vom Kopf einer Bachforelle"),
        ("kies-unterwasser", "In solchem Kies legen Forellen ihre Eier ab"),
    ],
    "fischotter": [
        ("otter-schwimmend", "Ein Fischotter schwimmt – nur Kopf und Rücken schauen heraus"),
        ("otter-ufer", "Fischotter am Ufer"),
        ("otter-ufer-2", "Fischotter auf einem Grasbüschel im Wasser"),
    ],
    "eisvogel": [
        ("eisvogel-ast", "Ein Eisvogel auf seiner Sitzwarte"),
        ("eisvogel-fisch", "Erfolgreiche Jagd: Eisvogel mit Fisch"),
        ("eisvogel-flug", "Pfeilschnell dicht über dem Wasser"),
        ("eisvogel-fluegel", "Eisvogel mit ausgebreiteten Flügeln"),
    ],
    "totholz": [
        ("totholz-bach", "Umgestürzte Stämme in einem naturnahen Bach"),
        ("totholz-ast", "Ein abgestorbener Baum liegt im Wasser"),
        ("totholz-auwald", "Totholz im Auwald am Bach"),
        ("este-langeloh", "Auch in der Este bei Langeloh liegt Totholz"),
    ],
    "springkraut": [
        ("springkraut-hummel", "Hummel an den Blüten des Drüsigen Springkrauts"),
        ("springkraut-bluete-hummel", "Eine Hummel krabbelt in die Blüte"),
        ("springkraut-bluete", "Blüte des Drüsigen Springkrauts"),
        ("springkraut-stengel", "Gezähnte Blätter und rötliche Stängel"),
        ("springkraut-blueten-hell", "Die Blüten können auch hellrosa sein"),
    ],
    "tiere": [
        ("aesche-unterwasser", "Eine Äsche zwischen Steinen am Grund eines klaren Flusses"),
    ],
}

# Fotos in den Steckbriefen der Seite „Tiere an der Este“ (Tier-id → [(Schlüssel, Bildunterschrift)])
ANIMAL_PHOTOS = {
    "aesche": [("aesche-aquarium", "Äsche mit ihrer großen Rückenflosse"),
               ("aesche-schwarm", "Mehrere Äschen im Aquarium")],
    "groppe": [("groppe", "Eine Groppe liegt gut getarnt auf dem Gewässergrund")],
    "kormoran": [("kormoran-baum", "Kormorane auf einem Baum am Wasser"),
                 ("kormoran-mole", "Kormorane auf einer Mauer am Wasser")],
    "graureiher": [("graureiher", "Kopf und Hals eines Graureihers")],
}


def t_station(nr):
    return STATIONS[nr - 1]


def station_points(s):
    return [(s["lat"], s["lon"], "")] if s.get("lat") and s.get("lon") else []


def fmt_n(v):
    return "–" if v is None else f"{v:,}".replace(",", ".")


def fmt_t(v):
    return "–" if v is None else fmt_n(v) + " t"


GROUP_LABEL = dict(fisch="Fisch", insekt="Insekt", vogel="Vogel", pflanze="Pflanze",
                   krebs="Krebstier", pilz="Pilz", saeuger="Säugetier", sonstige="Tier")

# ---------------------------------------------------------------------------
# PLATZHALTER-ILLUSTRATIONEN (SVG, 1200 × 800)
# ---------------------------------------------------------------------------
W, H = 1200, 800


def svg_doc(label, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(label)}">'
            f'<defs>{defs}</defs>{body}</svg>')


def grad(gid, stops, vertical=True):
    x2, y2 = ("0", "1") if vertical else ("1", "0")
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


MOOD = {  # Himmel oben, Himmel unten, ferne Bäume, nahe Bäume, Wiese
    "day":   ("#BFE0EA", "#F3F0DC", "#9DBBA3", "#4E7B5E", "#8FB06D"),
    "warm":  ("#F3D9B5", "#FBF1DA", "#B7B08A", "#5F7650", "#A6A863"),
    "cool":  ("#CFE3E8", "#EEF2EA", "#93AFA6", "#3F6A5A", "#7FA27A"),
}


def treeline(rng, y, col, rmin, rmax, step):
    out, x = [], -60
    while x < W + 60:
        r = rng.uniform(rmin, rmax)
        out.append(f'<circle cx="{x:.0f}" cy="{y - r * 0.6 + rng.uniform(-8, 8):.0f}" r="{r:.0f}"/>')
        x += step * rng.uniform(0.6, 1.2)
    return f'<g fill="{col}">{"".join(out)}<rect x="0" y="{y-10}" width="{W}" height="{H}"/></g>'


def landscape(rng, mood="day", horizon=380, river=True):
    s1, s2, far, near, mead = MOOD[mood]
    defs = grad("sky", [(0, s1), (1, s2)]) + grad("wat", [(0, "#9FCFD6"), (1, "#2F7A92")])
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>',
         f'<circle cx="{rng.randint(150, 1050)}" cy="{rng.randint(90, 160)}" r="60" fill="#fff" opacity=".55"/>',
         treeline(rng, horizon - 30, far, 40, 75, 70),
         treeline(rng, horizon, near, 30, 60, 55),
         f'<rect y="{horizon}" width="{W}" height="{H-horizon}" fill="{mead}"/>']
    if river:
        h = horizon
        b.append(f'<path d="M560,{h} C520,{h+90} 300,{h+170} 180,{H} L1060,{H} '
                 f'C930,{h+170} 700,{h+90} 640,{h} Z" fill="url(#wat)"/>')
        for _ in range(26):
            y = rng.uniform(h + 25, H - 10)
            t = (y - h) / (H - h)
            cx = 600 + rng.uniform(-1, 1) * (40 + 380 * t)
            ln = 15 + 70 * t
            b.append(f'<path d="M{cx-ln:.0f},{y:.0f} q{ln/2:.0f},-6 {ln:.0f},0" stroke="#fff" '
                     f'stroke-width="{1+3*t:.1f}" fill="none" opacity=".45" stroke-linecap="round"/>')
    return defs, "".join(b)


def stones(rng, n, x0, x1, y0, y1, smin, smax, cols=("#B9AE98", "#9C907A", "#CFC6B2", "#857A66", "#D9CFBC", "#A79B84")):
    out = []
    for _ in range(n):
        y = rng.uniform(y0, y1)
        t = (y - y0) / max(1, (y1 - y0))
        s = smin + (smax - smin) * t * rng.uniform(0.6, 1.1)
        x = rng.uniform(x0, x1)
        c = rng.choice(cols)
        out.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s:.0f}" ry="{s*0.62:.0f}" fill="{c}" '
                   f'transform="rotate({rng.uniform(-25, 25):.0f} {x:.0f} {y:.0f})"/>'
                   f'<ellipse cx="{x-s*0.25:.0f}" cy="{y-s*0.25:.0f}" rx="{s*0.35:.0f}" ry="{s*0.16:.0f}" '
                   f'fill="#fff" opacity=".25"/>')
    return "".join(out)


def ripple_overlay(rng, y0, y1, n=30, op=".5"):
    out = []
    for _ in range(n):
        x, y, l = rng.uniform(0, W), rng.uniform(y0, y1), rng.uniform(40, 140)
        out.append(f'<path d="M{x:.0f},{y:.0f} q{l/2:.0f},-10 {l:.0f},0" stroke="#fff" stroke-width="3" '
                   f'fill="none" opacity="{op}" stroke-linecap="round"/>')
    return "".join(out)


def trout(x, y, s, flip=False):
    sx = -s if flip else s
    spots = "".join(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#C8432F" stroke="#F5EAD0" stroke-width="2.5"/>'
                    for cx, cy in [(70, -8), (100, 6), (130, -14), (160, 2), (185, -10), (115, -22)])
    dark = "".join(f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="#2E2A1C"/>'
                   for cx, cy in [(60, -20), (90, -25), (145, -26), (175, -22), (85, -4), (200, -16)])
    return (f'<g transform="translate({x},{y}) scale({sx},{s})">'
            '<path d="M95,-30 L120,-56 L150,-34Z" fill="#6E6A3E"/>'
            '<path d="M120,28 L132,46 L148,26Z" fill="#B88A55"/>'
            '<path d="M60,22 L50,44 L80,26Z" fill="#C9965C"/>'
            '<path d="M0,0 C30,-40 150,-46 228,-14 L280,-46 L268,0 L280,46 L228,14 C150,44 30,38 0,0Z" fill="url(#fish)"/>'
            '<path d="M200,-28 L212,-40 L218,-24Z" fill="#6E6A3E"/>'
            f'{spots}{dark}'
            '<path d="M38,-24 C46,-8 46,10 36,24" stroke="#4A4528" stroke-width="2.5" fill="none" opacity=".6"/>'
            '<circle cx="20" cy="-6" r="6" fill="#1D1A10"/><circle cx="22" cy="-8" r="2" fill="#fff"/>'
            '<path d="M2,6 L14,8" stroke="#3A3420" stroke-width="2"/></g>')


FISH_GRAD = grad("fish", [(0, "#5F6236"), (.45, "#9C8F55"), (.7, "#D9C78F"), (1, "#F2E8C8")])


def kingfisher(x, y, s, dive=False):
    rot = 70 if dive else 0
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            '<path d="M44,120 L70,190 L92,180 L66,112Z" fill="#1B5E8C"/>'
            '<ellipse cx="40" cy="78" rx="44" ry="62" fill="#1F7FB8" transform="rotate(18 40 78)"/>'
            '<ellipse cx="30" cy="92" rx="30" ry="50" fill="#E07A2E" transform="rotate(18 30 92)"/>'
            '<path d="M40,30 C80,40 96,90 80,130 C70,100 56,70 30,56Z" fill="#2AA6CF"/>'
            '<path d="M52,58 L74,74 M50,74 L72,92 M48,90 L68,108" stroke="#7FD3EA" stroke-width="4" stroke-linecap="round"/>'
            '<circle cx="12" cy="24" r="36" fill="#1F7FB8"/>'
            '<path d="M-22,14 L-112,26 L-22,34Z" fill="#20201E"/>'
            '<path d="M-6,22 C6,14 22,18 34,30 C22,38 4,38 -6,30Z" fill="#E07A2E"/>'
            '<path d="M-2,40 C6,46 16,50 26,48 L18,58 C8,56 0,50 -2,40Z" fill="#fff"/>'
            '<path d="M30,26 C40,30 44,38 40,46 L30,44Z" fill="#fff"/>'
            '<circle cx="6" cy="14" r="6" fill="#111"/><circle cx="8" cy="12" r="2" fill="#fff"/>'
            '<path d="M-10,-6 C10,-16 30,-10 42,4" stroke="#6CC6E2" stroke-width="5" fill="none" stroke-linecap="round" stroke-dasharray="2 10"/>'
            '<path d="M24,138 l-6,14 M40,140 l-2,14" stroke="#D0413A" stroke-width="5" stroke-linecap="round"/></g>')


def branch(x0, y0, x1, y1, w=16, col="#5B4330"):
    return (f'<path d="M{x0},{y0} L{x1},{y1}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{(x0+x1)/2:.0f},{(y0+y1)/2:.0f} l60,-50 m-20,16 l24,-6" stroke="{col}" '
            f'stroke-width="{w*0.45:.0f}" stroke-linecap="round" fill="none"/>')


def impatiens(rng, x, base, height, s=1.0):
    """Eine Springkraut-Pflanze: rötlicher Stängel, lanzettliche Blätter, Blütentrauben."""
    top = base - height
    out = [f'<path d="M{x},{base} C{x-10},{base-height*0.5} {x+12},{top+60} {x},{top}" '
           f'stroke="#A2485B" stroke-width="{7*s:.1f}" fill="none"/>']
    for i in range(5):
        yy = base - height * (0.25 + i * 0.14)
        for d in (-1, 1):
            out.append(f'<path d="M{x},{yy:.0f} q{d*45*s:.0f},-30 {d*95*s:.0f},-10 q{-d*50*s:.0f},18 {-d*95*s:.0f},10Z" '
                       f'fill="#3F7A3A" opacity=".95"/>')
    for i in range(rng.randint(4, 6)):
        fx = x + rng.uniform(-55, 55) * s
        fy = top + rng.uniform(-10, 70) * s
        c = rng.choice(["#C24F98", "#D96CB0", "#B23F86", "#E58FC4"])
        out.append(f'<g transform="translate({fx:.0f},{fy:.0f}) scale({s:.2f}) rotate({rng.uniform(-30,30):.0f})">'
                   f'<path d="M0,-10 C18,-14 26,4 18,20 C10,30 -10,30 -16,18 C-22,6 -14,-8 0,-10Z" fill="{c}"/>'
                   f'<path d="M-4,4 C2,0 8,2 10,8 C4,12 -2,12 -4,4Z" fill="#F7D6EA"/>'
                   f'<path d="M0,-10 l-2,-14" stroke="#7A3A4A" stroke-width="2"/></g>')
    return "".join(out)


def pic_kiesbett(v, rng):
    if v in (0, 3):
        d, b = landscape(rng, "day" if v == 0 else "warm", 360)
        b += stones(rng, 60, 640, 1200, 600, 800, 10, 34)
        b += stones(rng, 50, 0, 520, 560, 800, 8, 30)
        b += f'<path d="M0,720 Q300,690 600,720 T1200,710 V800 H0Z" fill="#A79B84" opacity=".6"/>'
        b += stones(rng, 40, 0, 1200, 700, 820, 26, 56)
        return d, b
    if v == 1:  # Draufsicht unter Wasser
        d = grad("wa", [(0, "#7DB9C4"), (1, "#3D8696")])
        b = f'<rect width="{W}" height="{H}" fill="#8C8270"/>' + stones(rng, 260, -40, 1240, -40, 840, 26, 40)
        b += f'<rect width="{W}" height="{H}" fill="url(#wa)" opacity=".42"/>' + ripple_overlay(rng, 0, H, 40, ".35")
        return d, b
    # Querschnitt
    d = grad("wa", [(0, "#BFE3E8"), (1, "#4C97A8")])
    b = f'<rect width="{W}" height="{H}" fill="url(#wa)"/>' + ripple_overlay(rng, 30, 360, 24, ".5")
    b += f'<rect y="430" width="{W}" height="370" fill="#6F6553"/>' + stones(rng, 220, -30, 1230, 430, 820, 18, 30)
    for i in range(6):
        x = 120 + i * 190
        b += (f'<path d="M{x},380 C{x+30},470 {x-30},560 {x+10},680" stroke="#fff" stroke-width="7" '
              f'fill="none" stroke-dasharray="4 16" stroke-linecap="round" opacity=".9"/>'
              f'<path d="M{x-4},676 l14,10 l6,-16" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".9"/>')
    b += '<path d="M0,430 Q300,410 600,432 T1200,428" stroke="#5E5545" stroke-width="6" fill="none"/>'
    return d, b


def pic_forelle(v, rng):
    if v in (0, 1):
        d = grad("wa", [(0, "#A9D6DC"), (1, "#3E8796")]) + FISH_GRAD
        b = f'<rect width="{W}" height="{H}" fill="url(#wa)"/>' + ripple_overlay(rng, 20, 300, 20, ".45")
        b += f'<path d="M0,600 Q300,570 600,600 T1200,590 V800 H0Z" fill="#7B705C"/>'
        b += stones(rng, 140, -30, 1230, 590, 820, 14, 30)
        for i in range(5):
            x = 80 + i * 260 + rng.randint(-30, 30)
            b += (f'<path d="M{x},600 c-10,-90 30,-180 0,-300" stroke="#4E8B52" stroke-width="12" fill="none" opacity=".8"/>'
                  f'<path d="M{x+20},600 c20,-80 -20,-140 20,-230" stroke="#5E9A5C" stroke-width="10" fill="none" opacity=".7"/>')
        if v == 0:
            b += trout(330, 400, 1.5) + trout(860, 260, 0.8, flip=True)
        else:
            b += trout(160, 400, 2.6)
        return d, b
    if v == 2:
        d = grad("wa", [(0, "#BFE3E8"), (1, "#5BA2B1")])
        b = f'<rect width="{W}" height="{H}" fill="url(#wa)"/>' + ripple_overlay(rng, 30, 300, 20, ".5")
        b += f'<path d="M0,420 Q300,400 450,430 Q600,560 750,430 Q900,400 1200,420 V800 H0Z" fill="#7B705C"/>'
        b += stones(rng, 220, -30, 1230, 410, 820, 16, 28)
        eggs = "".join(f'<circle cx="{rng.uniform(470, 730):.0f}" cy="{rng.uniform(560, 650):.0f}" r="11" '
                       f'fill="#F29A3A" stroke="#C86A1A" stroke-width="2"/>' for _ in range(34))
        b += eggs + '<path d="M440,440 Q600,540 760,440" stroke="#fff" stroke-width="4" stroke-dasharray="10 10" fill="none" opacity=".7"/>'
        return d, b
    d, b = landscape(rng, "cool", 360)
    b += stones(rng, 70, 200, 1000, 620, 800, 10, 30)
    return d, b


def pic_totholz(v, rng):
    if v in (0, 3):
        d, b = landscape(rng, "day" if v == 0 else "cool", 360)
        b += ('<g transform="rotate(-14 600 560)">'
              '<rect x="80" y="520" width="980" height="96" rx="48" fill="#6B4E37"/>'
              '<path d="M120,540 H1000 M160,566 H1020 M140,592 H980" stroke="#58402D" stroke-width="5"/>'
              '<ellipse cx="1060" cy="568" rx="30" ry="48" fill="#C9A77E"/>'
              '<ellipse cx="1060" cy="568" rx="18" ry="30" fill="none" stroke="#9C7A55" stroke-width="4"/>'
              '<ellipse cx="1060" cy="568" rx="7" ry="12" fill="#9C7A55"/>'
              '<path d="M300,526 L250,420 L210,400 M250,420 L270,380 M600,522 L640,410 L700,380 M640,410 L620,370 M840,524 L900,440" '
              'stroke="#5B4330" stroke-width="18" stroke-linecap="round" fill="none"/>'
              '<path d="M80,560 L20,500 M90,590 L10,620 M100,600 L40,680 M84,540 L30,470" stroke="#5B4330" stroke-width="12" stroke-linecap="round"/>'
              '<path d="M180,522 q40,-26 90,-4 q50,-24 100,0 q60,-20 110,2 Z" fill="#6F9A4A"/>'
              '<path d="M700,522 q40,-22 80,-2 q40,-20 80,0Z" fill="#6F9A4A"/></g>')
        b += ripple_overlay(rng, 640, 780, 14, ".55")
        return d, b
    d = grad("bark", [(0, "#7A5A40"), (1, "#4E3826")])
    b = f'<rect width="{W}" height="{H}" fill="url(#bark)"/>'
    for i in range(24):
        x = rng.uniform(0, W)
        b += f'<path d="M{x:.0f},0 C{x+rng.uniform(-40,40):.0f},300 {x+rng.uniform(-40,40):.0f},500 {x:.0f},800" stroke="#3E2C1E" stroke-width="{rng.uniform(3,9):.0f}" fill="none" opacity=".6"/>'
    if v == 1:
        for (x, y, s) in [(420, 300, 1.4), (700, 420, 1.1), (520, 540, 0.9), (820, 250, .8)]:
            b += (f'<g transform="translate({x},{y}) scale({s})">'
                  '<path d="M-120,0 C-110,-70 110,-70 120,0 C60,16 -60,16 -120,0Z" fill="#C98E4A"/>'
                  '<path d="M-100,-16 C-60,-50 60,-50 100,-16" stroke="#E7C48C" stroke-width="8" fill="none"/>'
                  '<path d="M-80,-34 C-40,-56 40,-56 80,-34" stroke="#8C5A2A" stroke-width="6" fill="none"/>'
                  '<path d="M-120,0 C-60,16 60,16 120,0" stroke="#F1E1C0" stroke-width="5" fill="none"/></g>')
    else:
        for _ in range(60):
            x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(30, 90)
            b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{rng.choice(["#6F9A4A","#8DB35A","#5C8A3E","#A3C46A"])}" opacity=".85"/>'
        for _ in range(140):
            x, y = rng.uniform(0, W), rng.uniform(0, H)
            b += f'<path d="M{x:.0f},{y:.0f} l0,-18" stroke="#C9D98A" stroke-width="3"/><circle cx="{x:.0f}" cy="{y-20:.0f}" r="3" fill="#8C6A3A"/>'
    return d, b


def pic_eisvogel(v, rng):
    if v in (0, 1):
        d, b = landscape(rng, "day" if v == 0 else "warm", 420)
        b += branch(-20, 300, 760, 360, 20)
        b += kingfisher(420, 140, 1.25 if v == 0 else 1.6)
        return d, b
    if v == 2:
        d = grad("sky2", [(0, "#BFE0EA"), (.55, "#EAF3F1"), (.56, "#7DB9C4"), (1, "#2F7A92")])
        b = f'<rect width="{W}" height="{H}" fill="url(#sky2)"/>'
        b += '<path d="M380,440 q120,-30 240,0 q120,-30 240,0" stroke="#fff" stroke-width="6" fill="none" opacity=".8"/>'
        for i in range(8):
            a = i * 22
            b += f'<circle cx="{620+a*1.5:.0f}" cy="{450-a*0.6:.0f}" r="{8-i*0.6:.1f}" fill="#fff" opacity=".8"/>'
        b += kingfisher(560, 160, 1.4, dive=True)
        return d, b
    d, b = landscape(rng, "warm", 260, river=False)
    b += ('<path d="M0,300 C200,280 500,320 1200,290 V800 H0Z" fill="#B88A5A"/>'
          '<path d="M0,300 C200,280 500,320 1200,290" stroke="#4E7B5E" stroke-width="40"/>')
    for i in range(18):
        y = 360 + i * 24
        b += f'<path d="M0,{y} C300,{y-10+rng.randint(-6,6)} 800,{y+12} 1200,{y-4}" stroke="#A27648" stroke-width="5" fill="none" opacity=".6"/>'
    b += ('<ellipse cx="620" cy="520" rx="58" ry="52" fill="#3A2818"/>'
          '<ellipse cx="620" cy="530" rx="40" ry="34" fill="#22170D"/>')
    b += f'<rect y="700" width="{W}" height="100" fill="#3F8396"/>' + ripple_overlay(rng, 712, 790, 10, ".5")
    return d, b


def pic_springkraut(v, rng):
    if v in (0, 2):
        d, b = landscape(rng, "day" if v == 0 else "warm", 380)
        for i in range(16 if v == 0 else 22):
            x = rng.uniform(-20, 1220)
            b += impatiens(rng, x, H + 20, rng.uniform(280, 460), rng.uniform(0.8, 1.2))
        return d, b
    if v == 1:
        d = grad("bg", [(0, "#D9EBDD"), (1, "#9CC09A")])
        b = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
        for x in (260, 620, 960):
            b += impatiens(rng, x, H + 40, 640, 2.4)
        return d, b
    d, b = landscape(rng, "cool", 360)
    for i in range(10):
        x = rng.uniform(600, 1220)
        b += impatiens(rng, x, H + 20, rng.uniform(260, 400), 1.0)
    # Haufen ausgerissener Pflanzen + Person (stilisiert)
    b += ('<path d="M120,760 C160,640 420,640 470,760Z" fill="#6E8F4A"/>'
          '<path d="M150,740 C200,680 380,680 440,740" stroke="#A2485B" stroke-width="6" fill="none"/>'
          '<g fill="#2E5E4E"><circle cx="330" cy="430" r="34"/>'
          '<path d="M290,470 h80 l20,170 h-120Z"/><rect x="290" y="636" width="34" height="150"/>'
          '<rect x="336" y="636" width="34" height="150"/>'
          '<path d="M370,490 l90,70" stroke="#2E5E4E" stroke-width="26" stroke-linecap="round"/></g>'
          '<path d="M300,416 h60 v-14 h-60z" fill="#E0883A"/>')
    return d, b


def pic_hero(rng):
    d, b = landscape(rng, "warm", 400)
    b += stones(rng, 40, 650, 1200, 640, 800, 10, 30)
    b += branch(-20, 250, 520, 290, 18)
    b += kingfisher(300, 104, 0.85)
    for i in range(6):
        b += impatiens(rng, rng.uniform(1000, 1220), H + 20, rng.uniform(220, 320), 0.8)
    return d, b


def pic_logo():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
            '<rect width="64" height="64" rx="14" fill="#1F4D3A"/>'
            '<path d="M32 9c10 9 10 22 0 30-10-8-10-21 0-30z" fill="#BFE0C8"/>'
            '<path d="M32 18v20" stroke="#1F4D3A" stroke-width="2.5"/>'
            '<path d="M6 44c7-6 13 4 20-1s13 5 20 0 10-3 12-1v12H6z" fill="#7DC0D0"/></svg>')


def young_tree(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<path d="M0,0 L0,-120" stroke="#6B4E37" stroke-width="8"/>'
            '<path d="M14,0 L14,-90" stroke="#C9B28A" stroke-width="5"/>'
            '<circle cx="0" cy="-140" r="42" fill="#5E8C4A"/><circle cx="-22" cy="-118" r="28" fill="#6F9F55"/>'
            '<circle cx="22" cy="-122" r="30" fill="#4F7D3E"/></g>')


def pic_renaturierung(v, rng):
    if v in (0, 3):
        d, b = landscape(rng, "day" if v == 0 else "cool", 360)
        b += stones(rng, 40, 620, 1100, 600, 780, 10, 28)
        for i in range(5 if v == 0 else 7):
            b += young_tree(60 + i * (95 if v == 0 else 75) + rng.randint(-15, 15), 760 - i * 40, 1.1 - i * 0.08)
        b += ('<g transform="rotate(-10 860 560)"><rect x="740" y="540" width="300" height="34" rx="17" fill="#6B4E37"/>'
              '<path d="M780,540 l-30,-40 M960,542 l30,-50" stroke="#5B4330" stroke-width="12" stroke-linecap="round"/></g>')
        return d, b
    if v == 1:  # vorher / nachher
        d = grad("wat", [(0, "#9FCFD6"), (1, "#2F7A92")])
        b = f'<rect width="{W}" height="{H}" fill="#8FB06D"/>'
        b += '<rect x="0" y="0" width="598" height="800" fill="#A7B98A"/>'
        b += '<rect x="230" y="0" width="140" height="800" fill="url(#wat)"/>'
        b += '<rect x="210" y="0" width="22" height="800" fill="#9AA0A0"/><rect x="368" y="0" width="22" height="800" fill="#9AA0A0"/>'
        b += ('<path d="M900,-20 C700,120 1100,240 900,380 C700,520 1080,640 880,820" stroke="url(#wat)" '
              'stroke-width="150" fill="none"/>')
        b += stones(rng, 30, 760, 1060, 300, 460, 8, 18)
        for i in range(6):
            b += young_tree(rng.choice([680, 1120]) + rng.randint(-20, 20), 160 + i * 120, 0.55)
        b += '<rect x="598" y="0" width="4" height="800" fill="#fff"/>'
        b += ('<g font-family="Arial, sans-serif" font-weight="700" font-size="44" fill="#fff">'
              '<rect x="30" y="30" width="200" height="70" rx="35" fill="#1F4D3A"/><text x="130" y="80" text-anchor="middle">vorher</text>'
              '<rect x="630" y="30" width="220" height="70" rx="35" fill="#1F4D3A"/><text x="740" y="80" text-anchor="middle">nachher</text></g>')
        return d, b
    return pic_kiesbett(1, rng)


def otter(x, y, s=1.0, swim=False):
    """Stilisierter Fischotter (Kopf links)."""
    body = ('' if swim else
            '<path d="M60,10 C120,-40 300,-40 360,10 C420,40 520,40 600,70 C520,80 420,80 360,70 C300,90 120,90 60,10Z" fill="#5A4130"/>'
            '<path d="M120,60 l-10,50 h30 l10,-45 M300,60 l10,50 h30 l-5,-50" fill="#4A3426"/>')
    head = ('<ellipse cx="40" cy="0" rx="70" ry="52" fill="#5A4130"/>'
            '<ellipse cx="0" cy="18" rx="40" ry="28" fill="#D9C3A0"/>'
            '<circle cx="62" cy="-48" r="13" fill="#4A3426"/><circle cx="10" cy="-50" r="12" fill="#4A3426"/>'
            '<circle cx="18" cy="-12" r="8" fill="#14100C"/><circle cx="60" cy="-14" r="8" fill="#14100C"/>'
            '<circle cx="21" cy="-15" r="2.5" fill="#fff"/><circle cx="63" cy="-17" r="2.5" fill="#fff"/>'
            '<ellipse cx="-14" cy="6" rx="14" ry="10" fill="#14100C"/>'
            '<path d="M-20,22 l-60,-6 M-20,28 l-58,10 M-14,32 l-50,22" stroke="#EDE3D0" stroke-width="2.5"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{body}{head}</g>'


def pic_fischotter(v, rng):
    if v in (0, 1):  # schwimmend
        d = grad("wa", [(0, "#A9D6DC"), (1, "#3E8796")])
        b = f'<rect width="{W}" height="{H}" fill="url(#wa)"/>' + ripple_overlay(rng, 40, 780, 30, ".45")
        x, y, sc = (520, 380, 1.6) if v == 0 else (420, 360, 2.6)
        b += (f'<path d="M{x+80*sc:.0f},{y+20*sc:.0f} C{x+260*sc:.0f},{y+60*sc:.0f} {x+400*sc:.0f},{y+40*sc:.0f} {x+640*sc:.0f},{y+70*sc:.0f}" '
              f'stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>')
        b += f'<path d="M{x-60*sc:.0f},{y+30*sc:.0f} q{140*sc:.0f},-30 {280*sc:.0f},0" fill="#5A4130"/>'
        b += otter(x, y, sc, swim=True)
        b += f'<path d="M{x-90*sc:.0f},{y+40*sc:.0f} q{120*sc:.0f},{-26*sc:.0f} {240*sc:.0f},0" stroke="#fff" stroke-width="6" fill="none" opacity=".8"/>'
        return d, b
    if v == 2:  # Trittsiegel im Ufermatsch
        d = grad("mud", [(0, "#8C7558"), (1, "#6E5A42")])
        b = f'<rect width="{W}" height="{H}" fill="url(#mud)"/>'
        for _ in range(80):
            b += f'<circle cx="{rng.uniform(0, W):.0f}" cy="{rng.uniform(0, H):.0f}" r="{rng.uniform(3, 12):.0f}" fill="#5E4C37" opacity=".5"/>'
        for i, (px, py) in enumerate([(250, 620), (430, 470), (640, 560), (820, 400), (1010, 480)]):
            r = -30 + i * 4
            b += (f'<g transform="translate({px},{py}) rotate({r})" fill="#3E3022">'
                  '<ellipse cx="0" cy="20" rx="34" ry="28"/>'
                  + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="11" ry="15"/>' for dx, dy in
                            [(-42, -10), (-22, -36), (4, -44), (30, -34), (46, -8)]) + '</g>')
        return d, b
    d, b = landscape(rng, "warm", 380)
    b += '<path d="M0,560 C300,520 700,540 1200,500 V800 H0Z" fill="#6E8F4A"/>'
    b += otter(380, 520, 1.1)
    return d, b


PICTURES = dict(renaturierung=pic_renaturierung, kiesbett=pic_kiesbett, forelle=pic_forelle, fischotter=pic_fischotter,
                totholz=pic_totholz, eisvogel=pic_eisvogel, springkraut=pic_springkraut)


def write_placeholders():
    os.makedirs("assets", exist_ok=True)
    for s in STATIONS + TOPICS:
        for v in range(4):
            rng = random.Random(f"{s['slug']}-{v}")
            d, b = PICTURES[s["pic"]](v, rng)
            label = f"{s['title']} – Platzhalterillustration"
            with open(f"assets/{s['slug']}-{v}.svg", "w", encoding="utf-8") as f:
                f.write(svg_doc(label, b, d))
    d, b = pic_hero(random.Random("hero"))
    with open("assets/hero.svg", "w", encoding="utf-8") as f:
        f.write(svg_doc("Die Este – Platzhalterillustration", b, d))
    with open("assets/logo.svg", "w", encoding="utf-8") as f:
        f.write(pic_logo())


# ---------------------------------------------------------------------------
# HTML-BAUSTEINE
# ---------------------------------------------------------------------------
e = html.escape


def img(name):
    return f"{PHOTO_DIR}/{name}.jpg"


try:
    with open(f"{PHOTO_DIR}/bildnachweise.json", encoding="utf-8") as _f:
        PHOTOS = json.load(_f)
except FileNotFoundError:
    PHOTOS = {}

_USED = []   # Fotos, die auf der gerade erzeugten Seite vorkommen (für den Bildnachweis)


def photos_of(s):
    """(Schlüssel, Bildunterschrift) aller vorhandenen Fotos einer Seite; [0] = Titelbild."""
    return [(k, c) for k, c in PAGE_PHOTOS.get(s["slug"], []) if k in PHOTOS]


def use(key):
    if key not in _USED:
        _USED.append(key)
    return key


def pic(key, alt, cls="", lazy=True, extra=""):
    p = PHOTOS[use(key)]
    return (f'<img{" class=" + chr(34) + cls + chr(34) if cls else ""} src="{img(key)}" alt="{e(alt)}" '
            f'width="{p["width"]}" height="{p["height"]}"{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}{extra}>')


def credit_line(key):
    p = PHOTOS[key]
    return f'Foto: {e(p["author"])} · {e(p["license"])}'


def credits_html(sources="", full=False):
    """Ende einer Seite: Textquellen (falls vorhanden). Die ausführliche Fotoliste (Titel, Quelle, Urheber,
    Lizenz, Link) erscheint nur auf bildnachweise.html (full=True)."""
    if not full:
        _USED.clear()
        if not sources:
            return ""
        return f'''<section class="blk sources" aria-labelledby="h-cr">
    <h2 id="h-cr">Quellen</h2>
    {sources}
    <p class="hint">Urheber und Lizenzen der Fotos: <a href="bildnachweise.html">Bildnachweise</a>.</p>
  </section>'''
    if not _USED:
        return ""
    items = "".join(
        f'''<li><p class="cr-t">{e(PHOTOS[k]["object"])}</p><dl>
        <div><dt>Quelle</dt><dd>{e(PHOTOS[k]["source"])}</dd></div>
        <div><dt>Urheber</dt><dd>{e(PHOTOS[k]["author"])}</dd></div>
        <div><dt>Lizenz</dt><dd>{f'<a href="{e(PHOTOS[k]["license_url"])}" rel="license noopener" target="_blank">{e(PHOTOS[k]["license"])}</a>' if PHOTOS[k]["license_url"] else e(PHOTOS[k]["license"])}</dd></div>
        <div><dt>Original</dt><dd><a href="{e(PHOTOS[k]["page"])}" rel="noopener" target="_blank">{e(PHOTOS[k]["file"].replace("File:", ""))}</a></dd></div>
        <div><dt>Änderungen</dt><dd>{e(PHOTOS[k]["changes"])}</dd></div></dl></li>'''
        for k in _USED)
    _USED.clear()
    return f'''<section class="blk credits" aria-labelledby="h-cr">
    <h2 id="h-cr">Bildnachweis</h2>
    <p class="hint">Alle Fotos dieser Website sind frei lizenziert. Vielen Dank an die Fotografinnen und Fotografen.</p>
    <ol class="cr-list">{items}</ol>
  </section>'''


ICONS = {
    "info": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 15h-2v-6h2zm0-8h-2V7h2z"/>',
    "leaf": '<path d="M20 3C9 3 4 9 4 15c0 2 .6 3.6 1.5 4.8L3 22l1.4 1.4 2.4-2.4C8 22 9.8 22.5 12 22.5 18 22.5 21 16 20 3zm-8 16c-1.4 0-2.6-.3-3.6-.9L15 11.5 13.6 10 7 16.6A6 6 0 0 1 6.5 15c0-4.6 3.6-9.4 11.4-10C18.2 14.4 15.6 19 12 19z"/>',
    "paw": '<path d="M12 13c-3 0-6 3.2-6 6 0 1.7 1.3 2.5 3 2.5 1.2 0 2-.6 3-.6s1.8.6 3 .6c1.7 0 3-.8 3-2.5 0-2.8-3-6-6-6zM5.5 11a2.2 2.8 0 1 0 0-.1zm13 0a2.2 2.8 0 1 0 0-.1zM9 7a2.3 3 0 1 0 0-.1zm6 0a2.3 3 0 1 0 0-.1z"/>',
    "bulb": '<path d="M12 2a7 7 0 0 0-4 12.7V18h8v-3.3A7 7 0 0 0 12 2zM9 20h6v2H9z"/>',
    "photo": '<path d="M4 5h3l2-2h6l2 2h3a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zm8 3.5a4.5 4.5 0 1 0 0 9 4.5 4.5 0 0 0 0-9z"/>',
    "pin": '<path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/>',
    "instagram": '<path d="M7.5 2h9A5.5 5.5 0 0 1 22 7.5v9a5.5 5.5 0 0 1-5.5 5.5h-9A5.5 5.5 0 0 1 2 16.5v-9A5.5 5.5 0 0 1 7.5 2zm0 2A3.5 3.5 0 0 0 4 7.5v9A3.5 3.5 0 0 0 7.5 20h9a3.5 3.5 0 0 0 3.5-3.5v-9A3.5 3.5 0 0 0 16.5 4zM12 7a5 5 0 1 1 0 10 5 5 0 0 1 0-10zm0 2a3 3 0 1 0 0 6 3 3 0 0 0 0-6zm5.3-3.4a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4z"/>',
    "facebook": '<path d="M13.5 22v-8.2h2.8l.4-3.3h-3.2V8.4c0-.9.3-1.6 1.6-1.6h1.7V3.9c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.4H7.3v3.3h2.8V22z"/>',
    "download": '<path d="M11 3h2v9.2l3.3-3.3 1.4 1.4L12 16l-5.7-5.7 1.4-1.4 3.3 3.3zM4 18h16v2H4z"/>',
    "heart": '<path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/>',
}


def icon(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[name]}</svg>'


def head(title, desc, prefix=""):
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#F4F1E8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111713" media="(prefers-color-scheme: dark)">
<meta name="color-scheme" content="light dark">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<link rel="icon" href="assets/logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<link rel="preload" href="vendor/fonts/atkinson-hyperlegible-next.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="vendor/fonts/newsreader.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css">
<script>try{{var d=document.documentElement,f=localStorage.getItem("este-fs"),t=localStorage.getItem("este-theme");if(f>0)d.dataset.fs=f;if(t==="dark"||t==="light")d.dataset.theme=t}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="bar">
  <a class="brand" href="index.html"><img src="assets/logo.svg" alt="" width="34" height="34"><span>{SITE}<small>Digitaler Naturlehrpfad</small></span></a>
  <div class="tools">
    <button id="theme" class="fs-btn theme-btn" type="button" aria-label="Dunkelmodus" aria-pressed="false">
      <svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 15.3A8.5 8.5 0 0 1 8.7 4a8.5 8.5 0 1 0 11.3 11.3z"/></svg>
      <svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 1.5v3M12 19.5v3M1.5 12h3M19.5 12h3M4.6 4.6l2.1 2.1M17.3 17.3l2.1 2.1M4.6 19.4l2.1-2.1M17.3 6.7l2.1-2.1" stroke-width="2" stroke-linecap="round"/></svg>
    </button>
    <button id="fs" class="fs-btn" type="button" aria-label="Schriftgröße ändern">A<span aria-hidden="true">+</span></button>
  </div>
</header>
'''


def social_links(cls="social", long=False):
    items = "".join(
        f'<li><a class="soc soc-{k}" href="{u}" target="_blank" rel="noopener noreferrer">'
        f'{icon(k, "soc-ico")}<span class="soc-t">{e(label if not long else name)}'
        f'{"<small>" + e(label) + "</small>" if long else ""}</span>'
        f'{"<span class=" + chr(34) + "soc-arrow" + chr(34) + " aria-hidden=" + chr(34) + "true" + chr(34) + ">↗</span>" if long else ""}'
        f'<span class="vh"> (öffnet {label} in neuem Fenster)</span></a></li>'
        for k, label, name, u in SOCIAL)
    return f'<ul class="{cls}">{items}</ul>'


FOOT = f'''<footer class="foot">
  <div class="foot-in">
    <p class="foot-brand"><img src="assets/logo.svg" alt="" width="40" height="40"><span><strong>Digitaler Informationspfad Este</strong><br>{CREDIT_SHORT}</span></p>
    <div class="foot-soc"><p>Folgen Sie uns</p>{social_links("social")}</div>
    <nav aria-label="Rechtliches"><a href="index.html">Startseite</a><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a><a href="quellen.html">Quellen</a><a href="bildnachweise.html">Bildnachweise</a></nav>
  </div>
</footer>
<script src="js/main.js" defer></script>
<script src="js/map.js" defer></script>
</body>
</html>
'''


def gallery_html(s):
    ph = photos_of(s)[1:]
    if not ph:
        return ""
    items = "".join(
        f'<li><figure><button class="g" type="button" data-src="{img(k)}" data-cap="{e(cap)} – {credit_line(k)}" '
        f'aria-label="Bild {n} vergrößern: {e(cap)}">{pic(k, cap)}</button>'
        f'<figcaption>{e(cap)}<small>{credit_line(k)}</small></figcaption></figure></li>'
        for n, (k, cap) in enumerate(ph, start=1))
    return f'''<section class="blk" aria-labelledby="h-gal">
    <h2 id="h-gal">Bildergalerie</h2>
    <ul class="gal">{items}</ul>
    <p class="hint">Bild antippen zum Vergrößern.</p>
  </section>'''


# Arten in den Listen „Tiere und Pflanzen in diesem Lebensraum“, zu denen es eine eigene Seite gibt
SPECIES_LINKS = {
    "Bachforelle": "forelle.html", "Meerforelle": "forelle.html#meerforelle", "Eisvogel": "eisvogel.html", "Fischotter": "fischotter.html",
    "Springkraut (eingewandert)": "springkraut.html",
    "Bachneunauge": "tiere.html#bachneunauge", "Groppe": "tiere.html#groppe",
    "Eintagsfliegenlarve": "tiere.html#eintagsfliegen", "Steinfliegenlarve": "tiere.html#steinfliegen",
    "Köcherfliegenlarve": "tiere.html#koecherfliegen",
}


def species_html(s, title="Tiere und Pflanzen in diesem Lebensraum"):
    def item(name, g):
        inner = f'<span class="sp-g">{GROUP_LABEL[g]}</span>'
        href = SPECIES_LINKS.get(name)
        if href and href.split("#")[0] != f'{s["slug"]}.html':
            return (f'<li class="sp sp-{g}"><a class="sp-link" href="{href}">{inner}'
                    f'<span class="sp-n">{e(name)} <span class="sp-arr" aria-hidden="true">→</span></span></a></li>')
        return f'<li class="sp sp-{g}">{inner}{e(name)}</li>'
    items = "".join(item(name, g) for name, g in s["species"])
    return f'''<section class="blk" aria-labelledby="h-sp">
    <h2 id="h-sp">{e(title)}</h2>
    <ul class="species">{items}</ul>
  </section>'''


def hero_html(s, kicker, num=None):
    n = f'<span class="num">{num}</span>' if num else ""
    ph = photos_of(s)
    image = cr = ""
    if ph:
        k, cap = ph[0]
        image = pic(k, cap, lazy=False, extra=' fetchpriority="high"')
        cr = f'<p class="hero-cr">{credit_line(k)}</p>'
    return f'''<section class="hero{"" if ph else " hero-plain"}">
  {image}
  <div class="hero-t">
    <p class="kicker">{n}{e(kicker)}</p>
    <h1>{e(s["title"])}</h1>
    <p class="sub">{e(s["short"])}</p>
  </div>
  {cr}
</section>'''


def chip(st):
    return (f'<a class="also-chip" href="{st["slug"]}.html"><span class="num">{st["nr"]}</span>'
            f'{e(st["title"])}</a>')


def tcards(topics, cls="tcards"):
    def thumb(t):
        ph = photos_of(t)
        return pic(ph[0][0], "") if ph else '<span class="tcard-noimg" aria-hidden="true"></span>'
    return f'<ul class="{cls}">' + "".join(
        f'<li><a class="tcard" href="{t["slug"]}.html">{thumb(t)}'
        f'<span><strong>{e(t["title"])}</strong><small>{e(t["short"])}</small></span></a></li>'
        for t in topics) + "</ul>"


TEASER_ANIMALS = [("aesche-aquarium", "Äsche"), ("groppe", "Groppe"),
                  ("graureiher", "Graureiher"), ("kormoran-baum", "Kormoran")]


def animal_teaser():
    """Große Karte auf der Startseite, die zur Seite „Tiere an der Este“ führt."""
    ph = [(k, n) for k, n in TEASER_ANIMALS if k in PHOTOS]
    pics = "".join(f'<span class="at-pic">{pic(k, "")}<span>{e(n)}</span></span>' for k, n in ph)
    return f'''<a class="animal-teaser" href="tiere.html">
      {f'<span class="at-pics" aria-hidden="true">{pics}</span>' if pics else ""}
      <span class="at-txt"><span class="at-k">Steckbriefe</span><strong>Wer lebt in der Este?</strong>
      <small>Bachneunauge, Äsche, Groppe, Kormoran, Graureiher und Wasserinsekten – mit Fotos und Quellen.</small>
      <span class="at-go">Tiere entdecken <span aria-hidden="true">→</span></span></span>
    </a>'''


def amounts_html(s):
    les, kies, feld = s["amounts"]
    rows = [("Gesiebte Lesesteine", les, "stabiler Untergrund, Verstecke"),
            ("Kies 8–32 mm", kies, "Laichkies für Forellen"),
            ("Große Feldsteine", feld, "lenken die Strömung")]
    mx = max(les, kies, feld)
    li = "".join(
        f'<li><span class="am-k">{e(k)}<small>{e(d)}</small></span><span class="am-v">{fmt_t(v)}</span>'
        f'<span class="am-bar" aria-hidden="true"><span style="width:{max(3, round(v / mx * 100))}%"></span></span></li>'
        for k, v, d in rows)
    return (f'<ul class="amounts" aria-label="Eingebrachtes Material {s["year"]}">{li}</ul>'
            f'<p class="hint">Quelle: Aufstellung FUN e.V. · <a href="kiesbett.html#bilanz">Alle Maßnahmen im Überblick</a></p>')


def stnav_html(cur=None):
    dots = "".join(
        f'<a class="pd{" on" if o is cur else ""}" href="{o["slug"]}.html" '
        f'{"aria-current=" + chr(34) + "page" + chr(34) + " " if o is cur else ""}'
        f'aria-label="Station {o["nr"]}: {e(o["title"])}">{o["nr"]}</a>'
        for o in STATIONS)
    pn = ""
    if cur is not None:
        n = len(STATIONS)
        p, q = STATIONS[(cur["nr"] - 2) % n], STATIONS[cur["nr"] % n]
        pn = (f'<div class="pn"><a class="pn-a" href="{p["slug"]}.html"><small>← Vorherige Station</small>{e(p["title"])}</a>'
              f'<a class="pn-a pn-next" href="{q["slug"]}.html"><small>Nächste Station →</small>{e(q["title"])}</a></div>')
    return f'''<nav class="blk stnav" aria-label="Stationsnavigation">
    <p class="stnav-k">Stationen</p>
    <div class="pdots">{dots}</div>
    {pn}
    <a class="btn" href="index.html">← Zurück zur Startseite</a>
  </nav>'''


def station_page(s):
    _USED.clear()
    n = len(STATIONS)
    topics = [TOPIC[t] for t in s["topics"]]
    total = sum(s["amounts"])
    facts = [("Maßnahme", str(s["year"])), ("Eingebracht", fmt_t(total)),
             ("Besonderheit", s["badge"])]
    facts = "".join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in facts)
    main = "".join(f'<h3>{e(h)}</h3><p>{e(p)}</p>' for h, p in s["main"])
    la, lo = s["lat"], s["lon"]
    return head(f'Station {s["nr"]}: {s["title"]} – {SITE}', s["intro"][:155]) + f'''<main id="inhalt">
{hero_html(s, f"Station {s['nr']} von {n}", s["nr"])}

<div class="wrap">
  <dl class="facts">{facts}</dl>
  {warn_box()}
  <p class="lead">{e(s["intro"])}</p>

  <section class="blk special" aria-labelledby="h-spec">
    <h2 id="h-spec">{e(s["special_title"])}</h2>
    <p>{e(s["special"])}</p>
  </section>

  <section class="blk" aria-labelledby="h-info">
    <h2 id="h-info">Das hat FUN e.V. hier gemacht</h2>
    <p>Im Jahr {s["year"]} wurde an diesem Abschnitt Material in die Este eingebracht:</p>
    {amounts_html(s)}
    {main}
  </section>

  <section class="blk why" aria-labelledby="h-why">
    <h2 id="h-why">Warum ist das wichtig?</h2>
    <p>{e(s["why"])}</p>
  </section>

  {species_html(s)}

  <section class="blk" aria-labelledby="h-more">
    <h2 id="h-more">Mehr erfahren</h2>
    <p>Zu dieser Station passen diese Themen:</p>
    {tcards(topics)}
  </section>

  {gallery_html(s)}

  <section class="blk" aria-labelledby="h-map">
    <h2 id="h-map">Standort dieser Station</h2>
    {map_box(active=s["nr"])}
    <p class="coord"><strong>Koordinaten:</strong> {deg(la)}° N, {deg(lo)}° O</p>
    <p class="maplinks"><a class="btn btn-ghost" href="https://www.openstreetmap.org/?mlat={la}&amp;mlon={lo}#map=17/{la}/{lo}" target="_blank" rel="noopener">In OpenStreetMap öffnen</a><a class="btn btn-ghost" href="https://www.openstreetmap.org/directions?to={la}%2C{lo}" target="_blank" rel="noopener">Route hierher</a></p>
  </section>

  {credits_html()}

  {stnav_html(s)}
</div>
</main>
''' + FOOT


def measures_table():
    rows = "".join(
        f'<tr><th scope="row">{e(ort).replace("brücke", "&shy;brücke")}'
        + (f' <a class="tnum" href="station-{st}.html" aria-label="Station {st}">{st}</a>' if st else "")
        + f'<small>Maßnahme {y}</small></th><td>{fmt_n(a)}</td><td>{fmt_n(b)}</td><td>{fmt_n(c)}</td></tr>'
        for ort, y, a, b, c, st in MEASURES)
    tot = (f'<tr><th scope="row">Insgesamt bisher<small>{e(STRETCH)}, alle Einbauorte, Stand 2025</small></th>'
           f'<td>{fmt_n(TOTALS["lesesteine"])}</td><td>{fmt_n(TOTALS["kies"])}</td><td>{fmt_n(TOTALS["feldsteine"])}</td></tr>')
    return f'''<section class="blk" id="bilanz" aria-labelledby="h-bil">
    <h2 id="h-bil">Was FUN e.V. eingebracht hat</h2>
    <p>Diese Orte entlang des Pfads hat FUN e.V. mit Steinen und Kies aufgewertet. Die Zahlen in der
    untersten Zeile umfassen alle Einbauorte seit Beginn der Arbeiten.</p>
    <div class="tbl-wrap" tabindex="0" role="region" aria-label="Tabelle der Maßnahmen">
    <table class="mtable">
      <thead><tr><th scope="col">Ort</th><th scope="col">Lese&shy;steine</th><th scope="col">Kies</th><th scope="col">Feld&shy;steine</th></tr></thead>
      <tbody>{rows}</tbody>
      <tfoot>{tot}</tfoot>
    </table>
    </div>
    <p class="hint">Quelle: Aufstellung FUN e.V. „Eingebrachtes Material in die Este“, Stand 2025. Alle Mengen in Tonnen; Kies in der Körnung 8–32 mm.</p>
  </section>'''


def topic_page(t):
    _USED.clear()
    facts = "".join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in t["facts"])
    main = "".join(f'<h3>{e(h)}</h3><p>{e(p)}</p>' for h, p in t["main"])
    sts = [t_station(nr) for nr in t["stations"]]
    if sts:
        where = (f'<div class="also"><p><strong>{e(t["title"])}</strong> sehen Sie an '
                 f'{"dieser Station" if len(sts) == 1 else "diesen Stationen"} – auf der Karte orange markiert:</p>'
                 f'<div class="also-list">{"".join(chip(o) for o in sts)}</div></div>')
        map_title = "Hier finden Sie das am Pfad"
    else:
        where = ('<p class="note">Der Fischotter ist an der ganzen Este unterwegs – mit etwas Glück entdecken Sie '
                 'seine Spuren an jeder Station.</p>')
        map_title = "Die Stationen des Pfads"
    others = [o for o in TOPICS if o is not t]
    return head(f'{t["title"]} – {SITE}', t["intro"][:155]) + f'''<main id="inhalt">
{hero_html(t, "Thema")}

<div class="wrap">
  <dl class="facts">{facts}</dl>
  {warn_box() if t.get("warn") else ""}
  <p class="lead">{e(t["intro"])}</p>

  {profile_section(t["slug"]) if t["slug"] in PROFILES else ""}

  <section class="blk" aria-labelledby="h-info">
    <h2 id="h-info">Das sollten Sie wissen</h2>
    {main}
  </section>

  {measures_table() if t["slug"] == "kiesbett" else ""}

  {topic_extra(t["slug"])}

  <section class="blk why" aria-labelledby="h-why">
    <h2 id="h-why">Warum ist das wichtig?</h2>
    <p>{e(t["why"])}</p>
  </section>

  {species_html(t)}

  <aside class="blk fact" aria-labelledby="h-fact">
    <h2 id="h-fact">Wussten Sie schon?</h2>
    <p class="fact-t">{e(t["fact"])}</p>
  </aside>

  {gallery_html(t)}

  <section class="blk" aria-labelledby="h-map">
    <h2 id="h-map">{map_title}</h2>
    {map_box(related=t["stations"])}
    {where}
  </section>

  <section class="blk" aria-labelledby="h-more">
    <h2 id="h-more">Weitere Themen</h2>
    {tcards(others)}
  </section>

  {credits_html(topic_extra_sources(t["slug"]))}

  {stnav_html()}
</div>
</main>
''' + FOOT


def path_map(active=None, rel=()):
    """Schematische Karte (Fallback ohne JavaScript): Stationen nach ihren Koordinaten."""
    import math
    raw = [(o["nr"], float(la), float(lo)) for o in STATIONS for la, lo, _ in station_points(o)]
    out = ['<svg viewBox="0 0 600 300" aria-hidden="true" focusable="false"><rect width="600" height="300" fill="#E6EFE3"/>'
           '<g fill="#CFE0C6"><circle cx="90" cy="60" r="50"/><circle cx="520" cy="250" r="70"/><circle cx="300" cy="280" r="40"/></g>']
    if raw:
        k = math.cos(math.radians(raw[0][1]))
        xs = [lo * k for _, _, lo in raw]; ys = [la for _, la, _ in raw]
        w = max(max(xs) - min(xs), 1e-6); h = max(max(ys) - min(ys), 1e-6)
        sc = min(500 / w, 210 / h)
        ox = 300 - (min(xs) + w / 2) * sc; oy = 150 + (min(ys) + h / 2) * sc
        xy = [(nr, x * sc + ox, oy - y * sc) for (nr, _, _), x, y in zip(raw, xs, ys)]
        line = " ".join(f"{x:.0f},{y:.0f}" for _, x, y in xy)
        out.append(f'<polyline points="{line}" stroke="#7DB9C9" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                   f'<polyline points="{line}" stroke="#B89E78" stroke-width="3" stroke-dasharray="8 7" fill="none"/>')
        for nr, x, y in xy:
            on = nr == active
            cls = " on" if on else (" rel" if nr in rel else "")
            out.append(f'<g class="mp{cls}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{17 if on else 14}"/>'
                       f'<text x="{x:.0f}" y="{y+5:.0f}" text-anchor="middle">{nr}</text></g>')
            if on:
                out.append(f'<g class="you"><rect x="{x-46:.0f}" y="{y-58:.0f}" width="92" height="28" rx="14"/>'
                           f'<text x="{x:.0f}" y="{y-39:.0f}" text-anchor="middle">Sie sind hier</text></g>')
    out.append('<text x="20" y="28" class="mlab">Este</text></svg>')
    return "".join(out)


WARN_PICTO = ('<svg class="warn-ico" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
              '<circle cx="32" cy="32" r="29" fill="#fff"/>'
              '<circle cx="32" cy="15.5" r="4.6" fill="#18221C"/>'
              '<path d="M26.5 22.5h11l4.2 10.2-3.3 1.4-2.9-6.2V41h-8V27.9l-2.9 6.2-3.3-1.4z" fill="#18221C"/>'
              '<path d="M10 41.5c3.7-2.8 7.3-2.8 11 0s7.3 2.8 11 0 7.3-2.8 11 0 7.3 2.8 11 0" fill="none" stroke="#22606E" stroke-width="3.4" stroke-linecap="round"/>'
              '<path d="M13 49.5c3.2-2.4 6.3-2.4 9.5 0s6.3 2.4 9.5 0 6.3-2.4 9.5 0 6.3 2.4 9.5 0" fill="none" stroke="#22606E" stroke-width="3.4" stroke-linecap="round"/>'
              '<circle cx="32" cy="32" r="27" fill="none" stroke="#B3261E" stroke-width="5.5"/>'
              '<path d="M13 13l38 38" stroke="#B3261E" stroke-width="5.5" stroke-linecap="round"/></svg>')


def warn_box():
    months = ",".join(str(m) for m in SPAWN_MONTHS)
    who = "".join(f"<li>{w}</li>" for w in ("Menschen", "Hunde", "Pferde"))
    return f'''<aside class="warn" aria-labelledby="h-warn" data-months="{months}">
    {WARN_PICTO}
    <div class="warn-t">
      <p class="warn-k">Laichzeit · {SPAWN_TEXT}<span class="warn-now" hidden> · gerade jetzt</span></p>
      <h2 id="h-warn">Bitte das Wasser nicht betreten</h2>
      <p>In der Hauptlaichzeit der Forellen und bis zum Schlupf im Frühjahr liegen die Eier nur
      wenige Zentimeter tief im Kies. Jeder Tritt kann sie zerstören.</p>
      <ul class="warn-who" aria-label="Das gilt für">{who}</ul>
    </div>
  </aside>'''


def deg(v):
    return f"{float(v):.5f}".replace(".", ",")


def map_box(active=None, related=()):
    """Kartencontainer: zeigt zuerst die schematische Karte; js/map.js ersetzt sie
    beim Scrollen durch die interaktive OpenStreetMap-Karte.
    active = Nummer der aktuellen Station, related = Nummern der hervorgehobenen Stationen."""
    pts = [dict(n=o["nr"], t=o["title"], u=f'{o["slug"]}.html', lat=float(la), lon=float(lo),
                a=[TOPIC[t]["title"] for t in o["topics"]])
           for o in STATIONS for la, lo, _ in station_points(o)]
    rel = list(related)
    data = e(json.dumps(pts, ensure_ascii=False, separators=(",", ":")))
    if active:
        label = f"Karte mit dem Standort von Station {active}"
    elif rel:
        label = "Karte: hervorgehoben " + ("ist Station " if len(rel) == 1 else "sind die Stationen ") + \
                " und ".join(str(j) for j in rel)
    else:
        label = "Übersichtskarte der Stationen entlang der Este"
    home = " map-home" if not active and not rel else ""
    return (f'<div class="map{home}" role="img" aria-label="{label}" data-points="{data}" data-active="{active or -1}" '
            f'data-related="{",".join(str(j) for j in rel)}">{path_map(active, rel)}</div>')


def gallery_files():
    """Alle Fotos der Website (für „Alle Bilder speichern“)."""
    keys = [HOME_HERO[0]] + [k for s in STATIONS + TOPICS for k, _ in photos_of(s)]
    return [img(k) for k in dict.fromkeys(keys) if k in PHOTOS]


def gallery_size():
    total = sum(os.path.getsize(f) for f in gallery_files() if os.path.exists(f))
    return f"{max(1, round(total / 1024))} KB" if total < 1024 * 1024 else f"{total / 1024 / 1024:.1f} MB".replace(".", ",")


def home_page():
    _USED.clear()
    cards = "".join(
        f'<li><a class="srow" href="{s["slug"]}.html"><span class="srow-n" aria-hidden="true">{s["nr"]}</span>'
        f'<span class="srow-t"><small>Maßnahme {s["year"]}</small><strong>{e(s["title"])}</strong>'
        f'<span>{e(s["short"])}</span></span>'
        f'{pic(photos_of(s)[0][0], "") if photos_of(s) else "<span class=" + chr(34) + "srow-noimg" + chr(34) + "></span>"}</a></li>'
        for s in STATIONS)
    total = TOTALS["lesesteine"] + TOTALS["kies"] + TOTALS["feldsteine"]
    return head(f"{SITE} – Digitaler Naturlehrpfad an der Este",
                "Digitaler Naturlehrpfad an der Este in Niedersachsen: vier Stationen, an denen FUN e.V. den Fluss "
                "mit Kies und Steinen aufgewertet hat – dazu Infos zu Forelle, Fischotter, Eisvogel und mehr.") + f'''<main id="inhalt">
<section class="hero hero-home{"" if HOME_HERO[0] in PHOTOS else " hero-plain"}">
  {pic(HOME_HERO[0], HOME_HERO[1], lazy=False, extra=' fetchpriority="high"') if HOME_HERO[0] in PHOTOS else ""}
  <div class="hero-t">
    <p class="kicker">Digitaler Naturlehrpfad · Niedersachsen</p>
    <h1>Die Este entdecken</h1>
    <p class="sub">{len(STATIONS)} Stationen. Ein lebendiger Fluss.</p>
    <a class="btn btn-light" href="#stationen">Zu den Stationen</a>
  </div>
  {f'<p class="hero-cr">{credit_line(HOME_HERO[0])}</p>' if HOME_HERO[0] in PHOTOS else ""}
</section>

<div class="wrap">
  <p class="lead">Willkommen an der Este! An vier Stationen sehen Sie, wie FUN e.V. den Fluss mit
  Kies, Steinen und Totholz wieder lebendiger gemacht hat – und welche Tiere und Pflanzen davon profitieren.</p>

  {warn_box()}

  <section class="partners" aria-label="Projektpartner">
    <p class="partners-k">Ein gemeinsames Projekt von</p>
    <div class="partners-row">
      <p><strong>Gymnasium Tostedt</strong><span>Seminarfach SF3 · Abiturjahrgang&nbsp;2027 · Herr Tibke</span></p>
      <p class="partners-amp" aria-hidden="true">&amp;</p>
      <p><strong>FUN e.V.</strong><span>Fliegenfischer und Naturschutz&shy;gemeinschaft Nordheide e.V.</span></p>
    </div>
  </section>

  <section class="blk" aria-labelledby="h-how">
    <h2 id="h-how">So funktioniert der Pfad</h2>
    <ol class="steps">
      <li><strong>QR-Code scannen</strong><span>An jeder Station finden Sie eine Tafel mit QR-Code.</span></li>
      <li><strong>Seite öffnet sich</strong><span>Ohne App, ohne Anmeldung – direkt im Browser.</span></li>
      <li><strong>Entdecken</strong><span>Lesen, schauen und die Natur vor Ort beobachten.</span></li>
    </ol>
    <p class="note">Jede Station ist eigenständig. Sie können den Pfad in beliebiger Reihenfolge erkunden.</p>
  </section>

  <section class="blk" id="stationen" aria-labelledby="h-st">
    <h2 id="h-st">Die Stationen</h2>
    <p>An diesen vier Orten hat FUN e.V. Steine und Kies in die Este eingebracht. Jede Station hat ihre eigene Besonderheit.</p>
    {map_box()}
    <ol class="stlist">{cards}</ol>
  </section>

  <section class="blk tally" aria-labelledby="h-tally">
    <h2 id="h-tally">Was FUN e.V. für die Este tut</h2>
    <p>Auf 16 Kilometern Este, von Cordshagen bis Perlbach, bringen die Ehrenamtlichen seit Jahren
    Steine und Kies in den Fluss, damit Forellen wieder Laichplätze finden. Bisher eingebracht:</p>
    <dl class="tally-row">
      <div><dt>Lesesteine</dt><dd>{fmt_t(TOTALS["lesesteine"])}</dd></div>
      <div><dt>Kies</dt><dd>{fmt_t(TOTALS["kies"])}</dd></div>
      <div><dt>Feldsteine</dt><dd>{fmt_t(TOTALS["feldsteine"])}</dd></div>
    </dl>
    <p>Zusammen rund <strong>{fmt_t(total)}</strong> Material, Stand 2025. <a href="kiesbett.html#bilanz">Mehr zu den Kiesbetten →</a></p>
  </section>

  <section class="blk" id="themen" aria-labelledby="h-th">
    <h2 id="h-th">Tiere, Pflanzen und Themen</h2>
    <p>Allgemeine Informationen, die Ihnen an mehreren Stationen begegnen:</p>
    {tcards(TOPICS)}
    {animal_teaser()}
  </section>

  <section class="blk why" aria-labelledby="h-rules">
    <h2 id="h-rules">Bitte beachten Sie</h2>
    <ul class="rules">
      <li>Bleiben Sie auf den Wegen und schonen Sie die Uferböschungen.</li>
      <li><strong>Von {SPAWN_TEXT} das Wasser nicht betreten</strong> – weder Menschen noch Hunde oder Pferde.</li>
      <li>Hunde bitte anleinen.</li>
      <li>Pflücken Sie keine Pflanzen und stören Sie keine Tiere.</li>
      <li>Nehmen Sie Ihren Müll bitte wieder mit.</li>
    </ul>
  </section>

  <section class="blk offline" aria-labelledby="h-off">
    <h2 id="h-off">Für unterwegs speichern</h2>
    <p>Am Fluss ist der Handyempfang manchmal schwach. Alle Seiten werden deshalb beim ersten Besuch automatisch auf Ihrem Gerät gespeichert und funktionieren danach auch ohne Internet.</p>
    <p>Die Fotos können Sie zusätzlich speichern (ca. {gallery_size()}):</p>
    <button class="btn" type="button" id="save-gallery" data-urls="{e(json.dumps(gallery_files()))}">Alle Bilder speichern</button>
    <p class="save-status" id="save-status" aria-live="polite"></p>
    <p class="hint">Tipp: Über das Browsermenü „Zum Startbildschirm hinzufügen“ können Sie den Pfad wie eine App öffnen.</p>
  </section>

  <section class="blk about" aria-labelledby="h-about">
    <h2 id="h-about">Über dieses Projekt</h2>
    <p>{e(CREDIT_LONG)}</p>
  </section>

  <section class="blk follow" aria-labelledby="h-follow">
    <h2 id="h-follow">Aktuelles von der Este</h2>
    <p>Neuigkeiten, Naturbeobachtungen und Termine zur Gewässerpflege finden Sie bei {e(ORG)}:</p>
    {social_links("social social-big", long=True)}
  </section>

  {credits_html()}
</div>
</main>
''' + FOOT


def redirect_page(target):
    return f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Weiterleitung – {SITE}</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{target}">
<meta http-equiv="refresh" content="0; url={target}"></head>
<body><p>Diese Seite ist umgezogen: <a href="{target}">weiter zur neuen Seite</a>.</p></body></html>
'''


def simple_page(slug, title, body):
    _USED.clear()
    return head(f"{title} – {SITE}", f"{title} des Digitalen Informationspfads Este.") + f'''<main id="inhalt" class="plain">
<div class="wrap">
  <h1>{e(title)}</h1>
  {body}
  <p><a class="btn" href="index.html">← Zur Startseite</a></p>
</div>
</main>
''' + FOOT


IMPRESSUM = '''<div class="blk todo"><p><strong>Platzhalter:</strong> Vor der Veröffentlichung durch die echten Angaben ersetzen und rechtlich prüfen lassen.</p></div>
<section class="blk"><h2>Projekt</h2><p>''' + e(CREDIT_LONG) + '''</p></section>
<section class="blk"><h2>Angaben gemäß § 5 DDG</h2>
<p>[Name des Vereins / der Organisation]<br>[Straße Hausnummer]<br>[PLZ Ort]</p>
<p><strong>Vertreten durch:</strong> [Name]</p>
<p><strong>Kontakt:</strong> [Telefon] · [E-Mail]</p></section>
<section class="blk"><h2>Verantwortlich für den Inhalt</h2><p>[Name, Anschrift]</p></section>
<section class="blk"><h2>Bildnachweise</h2><p>Alle Fotos stammen aus Wikimedia Commons und stehen unter freien Lizenzen. Urheber, Lizenz und Link zum Original finden Sie unter jedem Foto, auf jeder Seite im Abschnitt „Bildnachweis“ und gesammelt auf der Seite <a href="bildnachweise.html">Bildnachweise</a>. Logo und Karten-Symbole sind eigene Gestaltungen.</p></section>'''

DATENSCHUTZ = '''<div class="blk todo"><p><strong>Platzhalter:</strong> Vor der Veröffentlichung vollständig ausarbeiten und rechtlich prüfen lassen.</p></div>
<section class="blk"><h2>Verantwortliche Stelle</h2><p>[Name und Anschrift, siehe Impressum]</p></section>
<section class="blk"><h2>Hosting über GitHub Pages</h2>
<p>Diese Website wird über GitHub Pages (GitHub Inc.) bereitgestellt. Beim Aufruf der Seiten verarbeitet der Anbieter technisch notwendige Daten wie die IP-Adresse. [Details und Rechtsgrundlage ergänzen.]</p></section>
<section class="blk"><h2>Kartendienst OpenStreetMap</h2>
<p>Auf der Startseite, den Stations- und den Themenseiten wird eine interaktive Karte angezeigt, sobald Sie zu ihr scrollen. Die Kartenbilder werden dabei von den Servern der OpenStreetMap Foundation (St John’s Innovation Centre, Cowley Road, Cambridge, CB4 0WS, Vereinigtes Königreich) geladen. Dabei wird Ihre IP-Adresse an diese Server übertragen. Weitere Informationen: <a href="https://osmfoundation.org/wiki/Privacy_Policy" rel="noopener">Datenschutzerklärung der OpenStreetMap Foundation</a>. [Rechtsgrundlage, z. B. Art. 6 Abs. 1 lit. f DSGVO, und Drittlandübermittlung rechtlich prüfen lassen.]</p>
<p>Die Funktion „Mein Standort“ fragt Ihre Position nur nach Antippen des Buttons ab. Die Position wird ausschließlich in Ihrem Browser verwendet und nicht übertragen.</p></section>
<section class="blk"><h2>Links zu sozialen Netzwerken</h2>
<p>Diese Website verlinkt auf Instagram (Meta Platforms Ireland Ltd.) und Facebook (Meta Platforms Ireland Ltd.). Es handelt sich um einfache Links, es werden keine Inhalte eingebettet. Daten werden erst übertragen, wenn Sie einen Link anklicken und die jeweilige Plattform aufrufen; dort gelten deren Datenschutzbestimmungen.</p></section>
<section class="blk"><h2>Offline-Speicherung</h2>
<p>Damit der Pfad auch ohne Handyempfang funktioniert, speichert Ihr Browser die Seiten, Bilder und bereits angesehene Kartenausschnitte lokal auf Ihrem Gerät (Service Worker / Cache Storage). Dabei werden keine Daten an uns übertragen. Sie können den Speicher jederzeit über die Browsereinstellungen („Websitedaten löschen“) entfernen.</p></section>
<section class="blk"><h2>Schriften</h2>
<p>Die verwendeten Schriften liegen auf diesem Server. Es wird keine Verbindung zu Schriftanbietern wie Google Fonts aufgebaut.</p></section>
<section class="blk"><h2>Keine Cookies, kein Tracking</h2>
<p>Diese Website verwendet keine Cookies und keine Analyse-Werkzeuge. Lediglich die gewählte Schriftgröße wird – falls geändert – im lokalen Speicher Ihres Browsers abgelegt und nicht übertragen.</p></section>
<section class="blk"><h2>Ihre Rechte</h2><p>[Auskunft, Berichtigung, Löschung, Beschwerderecht usw. ergänzen]</p></section>'''

NOT_FOUND = '''<p class="lead">Diese Seite gibt es leider nicht. Vielleicht hat sich die Adresse geändert.</p>
<p>Alle Stationen und Themen des Informationspfads finden Sie auf der Startseite.</p>'''


def write_manifest():
    write("manifest.webmanifest", json.dumps({
        "name": "Digitaler Informationspfad Este",
        "short_name": "Infopfad Este",
        "description": "Digitaler Naturlehrpfad an der Este in Niedersachsen",
        "lang": "de",
        "start_url": "./index.html",
        "scope": "./",
        "display": "standalone",
        "background_color": "#F4F1E8",
        "theme_color": "#1F4D3A",
        "icons": [
            {"src": "assets/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "assets/icon-512.png", "sizes": "512x512", "type": "image/png"},
            {"src": "assets/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
    }, ensure_ascii=False, indent=2))


def write_sw():
    """Erzeugt sw.js: Liste der vorab gespeicherten Dateien + Version (Fingerabdruck aller Dateien)."""
    pages = (["index.html"] + [f'{s["slug"]}.html' for s in STATIONS + TOPICS]
             + ["tiere.html", "quellen.html", "impressum.html", "datenschutz.html", "bildnachweise.html", "404.html"])
    files = ["css/style.css", "js/main.js", "js/map.js", "vendor/leaflet/leaflet.js", "vendor/leaflet/leaflet.css",
             "vendor/fonts/atkinson-hyperlegible-next.woff2", "vendor/fonts/newsreader.woff2",
             "manifest.webmanifest", "assets/logo.svg", "assets/icon-192.png", "assets/apple-touch-icon.png",
             ] + ([img(HOME_HERO[0])] if HOME_HERO[0] in PHOTOS else [])
    precache = ["./"] + pages + files
    h = hashlib.sha1()
    for f in pages + files + gallery_files() + ["sw-template.js"]:
        if os.path.exists(f):
            h.update(f.encode())
            with open(f, "rb") as fh:
                h.update(fh.read())
    tpl = open("sw-template.js", encoding="utf-8").read()
    out = tpl.replace("__VERSION__", h.hexdigest()[:10]).replace("__PRECACHE__", json.dumps(precache))
    out = out.replace("WIRD VON build.py AUS sw-template.js ERZEUGT", "AUTOMATISCH ERZEUGT von build.py aus sw-template.js – nicht direkt bearbeiten")
    write("sw.js", out)


def credits_page():
    """Alle Fotos der Website mit Bildtitel, Quelle, Urheber, Lizenz und Link."""
    _USED.clear()
    where = {}
    for o in [dict(slug="index", title="Startseite")] + STATIONS + TOPICS + [dict(slug="tiere", title="Tiere an der Este")]:
        keys = [HOME_HERO[0]] if o["slug"] == "index" and HOME_HERO[0] in PHOTOS else [k for k, _ in photos_of(o)]
        if o["slug"] == "index":
            keys += [k for k, _ in TEASER_ANIMALS if k in PHOTOS]
        if o["slug"] == "tiere":
            keys += [k for ph in ANIMAL_PHOTOS.values() for k, _ in ph if k in PHOTOS]
        for k in keys:
            where.setdefault(k, []).append(f'<a href="{o["slug"]}.html">{e(o["title"])}</a>')
    for k in where:
        use(k)
    lst = credits_html(full=True).replace('<h2 id="h-cr">Bildnachweis</h2>', '<h2 id="h-cr">Alle Fotos</h2>')
    for k, pages in where.items():
        lst = lst.replace(f'<p class="cr-t">{e(PHOTOS[k]["object"])}</p>',
                          f'<p class="cr-t">{e(PHOTOS[k]["object"])}</p><p class="cr-where">Verwendet auf: {", ".join(pages)}</p>', 1)
    body = ('<p class="lead">Diese Website verwendet ausschließlich Fotos, die frei genutzt werden dürfen. '
            'Die Lizenzangaben wurden automatisch über die Schnittstelle von Wikimedia Commons übernommen.</p>' + lst)
    return simple_page("bildnachweise", "Bildnachweise", body)


# ---------------------------------------------------------------------------
# Seite „Tiere an der Este“ und Quellenverzeichnis
# Jede Aussage trägt die Kürzel der Quellen, in denen sie nachgelesen wurde (abgerufen am ABGERUFEN).
# Keine Aussage ohne Quelle. Was sich nicht belegen ließ, steht nicht auf der Seite.
# ---------------------------------------------------------------------------
ABGERUFEN = "10.12.2026"

SOURCES = {
    "mu24": dict(who="Niedersächsisches Ministerium für Umwelt, Energie und Klimaschutz",
                 title="Umweltminister Meyer und NSGB-Präsident Trips zeichnen Gewässerprojekte von „Bach im Fluss“ aus (Pressemitteilung 097/2024)",
                 date="30.09.2024", kind="Behörde",
                 url="https://www.umwelt.niedersachsen.de/startseite/aktuelles/pressemitteilungen/umweltminister-meyer-und-nsgb-prasident-trips-zeichnen-gewasserprojekte-von-bach-im-fluss-aus-235988.html"),
    "wb24": dict(who="Kreiszeitung Wochenblatt (Stefanie Hansen)",
                 title="Bachperle 2024 geht an Verein: Revitalisierung der Este wird prämiert",
                 date="09.10.2024", kind="Zeitung",
                 url="https://www.kreiszeitung-wochenblatt.de/hollenstedt/c-panorama/revitalisierung-der-este-wird-praemiert_a334659"),
    "avn24": dict(who="Anglerverband Niedersachsen e. V.",
                  title="Gewinner der diesjährigen Bachperle ist die Fliegenfischer- und Naturschutzgemeinschaft Nordheide (FuN)",
                  date="19.12.2024", kind="Verband",
                  url="https://www.av-nds.de/beitraege/gewinner-der-diesjaehrigen-bachperle-ist-die-fliegenfischer-und-naturschutzgemeinschaft-nordheide-fun"),
    "nlwkn-neun": dict(who="NLWKN / LAVES (Niedersächsische Strategie zum Arten- und Biotopschutz)",
                       title="Vollzugshinweise zum Schutz von Fischarten in Niedersachsen: Bachneunauge (Lampetra planeri)",
                       date="November 2011", kind="Behörde",
                       url="https://www.nlwkn.niedersachsen.de/download/50795"),
    "nlwkn-groppe": dict(who="NLWKN / LAVES (Niedersächsische Strategie zum Arten- und Biotopschutz)",
                         title="Vollzugshinweise zum Schutz von Fischarten in Niedersachsen: Koppe, Groppe oder Mühlkoppe (Cottus gobio)",
                         date="November 2011", kind="Behörde",
                         url="https://nlwkn.niedersachsen.de/download/50798"),
    "nlwkn-aesche": dict(who="NLWKN / LAVES (Niedersächsische Strategie zum Arten- und Biotopschutz)",
                         title="Vollzugshinweise zum Schutz von Fischarten in Niedersachsen: Äsche (Thymallus thymallus)",
                         date="November 2011", kind="Behörde",
                         url="https://nlwkn.niedersachsen.de/download/26043"),
    "nlwkn-meer": dict(abg="12.12.2026", who="NLWKN / LAVES (Niedersächsische Strategie zum Arten- und Biotopschutz)",
                       title="Vollzugshinweise zum Schutz von Fischarten in Niedersachsen: Meerforelle (Salmo trutta, anadrome Wanderform)",
                       date="November 2011", kind="Behörde",
                       url="https://www.nlwkn.niedersachsen.de/download/26047"),
    "nlwkn-ffh190": dict(abg="12.12.2026", who="NLWKN",
                         title="FFH-Gebiet 190 „Este-Unterlauf“",
                         date="ohne Datum", kind="Behörde",
                         url="https://www.nlwkn.niedersachsen.de/ffh-gebiete/ffh-gebiet-190-este-unterlauf-198165.html"),
    "wp-bachforelle": dict(abg="12.12.2026", who="Wikipedia", title="Bachforelle", date="", kind="Lexikon",
                           url="https://de.wikipedia.org/wiki/Bachforelle"),
    "wp-meerforelle": dict(abg="12.12.2026", who="Wikipedia", title="Meerforelle", date="", kind="Lexikon",
                           url="https://de.wikipedia.org/wiki/Meerforelle"),
    "nlwkn-wrrl10": dict(abg="12.12.2026", who="NLWKN",
                         title="Leitfaden Maßnahmenplanung Oberflächengewässer, Teil A Fließgewässer-Hydromorphologie – Ergänzungsband 2017 (Wasserrahmenrichtlinie Band 10), Maßnahme 5.3: Einbau bzw. gezieltes Belassen von Totholz",
                         date="2017", kind="Behörde",
                         url="https://www.nlwkn.niedersachsen.de/download/127011"),
    "lubw-totholz": dict(abg="12.12.2026", who="LUBW Landesanstalt für Umwelt Baden-Württemberg / WBW Fortbildungsgesellschaft für Gewässerentwicklung",
                         title="Vitale Gewässer in Baden-Württemberg – Bausteckbrief 4: Totholzstrukturen anlegen/sichern",
                         date="September 2022", kind="Behörde",
                         url="https://wasserundboden.kea-bw.de/sites/default/files/2025-03/BS%204%20-%20Totholzstrukturen%20anlegen.pdf"),
    "lubw-fisch": dict(abg="12.12.2026", who="LUBW Landesanstalt für Umwelt Baden-Württemberg / WBW Fortbildungsgesellschaft für Gewässerentwicklung",
                       title="Vitale Gewässer in Baden-Württemberg – Kompaktinfo 3: Fischlebensräume erhalten, entwickeln, anlegen",
                       date="Oktober 2021", kind="Behörde",
                       url="https://wasserundboden.kea-bw.de/sites/default/files/2022-01/10261-Kompaktinfo_3__-_Fischlebensr%C3%A4ume_erhalten__entwickeln__anlegen.pdf"),
    "nlwkn-otter": dict(abg="12.12.2026", who="NLWKN (Niedersächsische Strategie zum Arten- und Biotopschutz)",
                        title="Vollzugshinweise zum Schutz von Säugetierarten in Niedersachsen: Fischotter (Lutra lutra)",
                        date="November 2011", kind="Behörde",
                        url="https://nlwkn.niedersachsen.de/download/25876"),
    "rlz-otter": dict(abg="12.12.2026", who="Rote-Liste-Zentrum",
                      title="Artensteckbrief Fischotter (Lutra lutra) – nach: Meinig et al. (2020), Rote Liste und Gesamtartenliste der Säugetiere Deutschlands",
                      date="2020", kind="Behörde",
                      url="https://www.rote-liste-zentrum.de/detail/pdf/53984"),
    "hlnug-otter": dict(abg="12.12.2026", who="Hessisches Landesamt für Naturschutz, Umwelt und Geologie (HLNUG)",
                        title="Artensteckbrief Fischotter (Lutra lutra)",
                        date="2019", kind="Behörde",
                        url="https://www.hlnug.de/fileadmin/dokumente/naturschutz/artenschutz/steckbriefe/Saeugetiere/Steckbriefe/Artensteckbrief_2019_Fischotter_Lutra_lutra.pdf"),
    "nlwkn-eisvogel": dict(abg="12.12.2026", who="NLWKN (Niedersächsische Strategie zum Arten- und Biotopschutz)",
                           title="Vollzugshinweise zum Schutz von Brutvogelarten in Niedersachsen: Eisvogel (Alcedo atthis)",
                           date="November 2011", kind="Behörde",
                           url="https://nlwkn.niedersachsen.de/download/25993"),
    "nlwkn-eisvogel19": dict(abg="12.12.2026", who="NLWKN",
                             title="Leitfaden Artenschutz – Gewässerunterhaltung, Artensteckbrief Eisvogel (Alcedo atthis)",
                             date="Juli 2019", kind="Behörde",
                             url="https://www.nlwkn.niedersachsen.de/download/175264/Eisvogel_-_Alcedo_atthis.pdf"),
    "nabu-eisvogel": dict(abg="12.12.2026", who="NABU – Naturschutzbund Deutschland e.\u00a0V.",
                          title="Vogelporträt: Eisvogel",
                          date="ohne Datum", kind="Verband",
                          url="https://www.nabu.de/tiere-und-pflanzen/voegel/portraets/eisvogel/"),
    "lana-springkraut": dict(abg="12.12.2026", who="Bund/Länder-Arbeitsgemeinschaft Naturschutz (LANA), Expertengruppe „invasive Arten“",
                             title="Drüsiges Springkraut – Management- und Maßnahmenblatt zu VO (EU) Nr. 1143/2014",
                             date="Mai 2019", kind="Behörde",
                             url="https://www.hlnug.de/fileadmin/dokumente/naturschutz/Neobiota/Druesiges_Springkraut__MMB_05_2019_UAKend.pdf"),
    "nlwkn-invasiv": dict(abg="12.12.2026", who="NLWKN",
                          title="Invasive Arten (Unionsliste der Verordnung (EU) Nr. 1143/2014)",
                          date="ohne Datum", kind="Behörde",
                          url="https://www.nlwkn.niedersachsen.de/cites/invasive_arten/invasive-arten-164705.html"),
    "wp-springkraut": dict(abg="12.12.2026", who="Wikipedia", title="Drüsiges Springkraut", date="", kind="Lexikon",
                           url="https://de.wikipedia.org/wiki/Dr%C3%BCsiges_Springkraut"),
    "nlwkn-ffh036": dict(who="NLWKN",
                         title="FFH-Gebiet 036 „Este, Bötersheimer Heide, Glüsinger Bruch und Osterbruch“",
                         date="ohne Datum", kind="Behörde",
                         url="https://www.nlwkn.niedersachsen.de/ffh-gebiete/ffh-gebiet-036-este-botersheimer-heide-glusinger-bruch-und-osterbruch-197223.html"),
    "nabu-groppe": dict(who="NABU – Naturschutzbund Deutschland e. V.",
                        title="Gut versteckt am steinigen Bachgrund – Die Groppe",
                        date="ohne Datum", kind="Verband",
                        url="https://www.nabu.de/natur-und-artenwissen/fische/die-groppe"),
    "nabu-aesche": dict(who="NABU – Naturschutzbund Deutschland e. V.",
                        title="Empfindlicher Kieslaicher in klaren Bächen – Die Äsche ist „Fisch des Jahres“ 2011",
                        date="2011", kind="Verband",
                        url="https://www.nabu.de/natur-und-artenwissen/fische/empfindlicher-kieslaicher-in-klaren-baechen"),
    "nabu-kormoran": dict(who="NABU – Naturschutzbund Deutschland e. V.",
                          title="Vogelporträt: Kormoran",
                          date="ohne Datum", kind="Verband",
                          url="https://www.nabu.de/tiere-und-pflanzen/voegel/portraets/kormoran/"),
    "nabu-reiher": dict(who="NABU – Naturschutzbund Deutschland e. V.",
                        title="Vogelporträt: Graureiher",
                        date="ohne Datum", kind="Verband",
                        url="https://www.nabu.de/tiere-und-pflanzen/voegel/portraets/graureiher/"),
    "wp-este": dict(who="Wikipedia", title="Este (Fluss)", date="", kind="Lexikon",
                    url="https://de.wikipedia.org/wiki/Este_(Fluss)"),
    "wp-neunaugen": dict(who="Wikipedia", title="Neunaugen", date="", kind="Lexikon",
                         url="https://de.wikipedia.org/wiki/Neunaugen"),
    "wp-bachneunauge": dict(who="Wikipedia", title="Bachneunauge", date="", kind="Lexikon",
                            url="https://de.wikipedia.org/wiki/Bachneunauge"),
    "wp-reiher": dict(who="Wikipedia", title="Graureiher", date="", kind="Lexikon",
                      url="https://de.wikipedia.org/wiki/Graureiher"),
    "wp-eintag": dict(who="Wikipedia", title="Eintagsfliegen", date="", kind="Lexikon",
                      url="https://de.wikipedia.org/wiki/Eintagsfliegen"),
    "wp-stein": dict(who="Wikipedia", title="Steinfliegen", date="", kind="Lexikon",
                     url="https://de.wikipedia.org/wiki/Steinfliegen"),
    "wp-koecher": dict(who="Wikipedia", title="Köcherfliegen", date="", kind="Lexikon",
                       url="https://de.wikipedia.org/wiki/K%C3%B6cherfliegen"),
    "wp-saprobie": dict(who="Wikipedia", title="Saprobiensystem", date="", kind="Lexikon",
                        url="https://de.wikipedia.org/wiki/Saprobiensystem"),
}

# Status am Pfad: ja = für die Este belegt, offen = nicht belegt / mit dem Verein klären, nein = laut Quelle nicht vorhanden
ANIMALS = [
    dict(group="Fische und Neunaugen", items=[
        dict(id="bachneunauge", name="Bachneunauge", latin="Lampetra planeri",
             facts=[("Größe", "etwa 15 cm"), ("Larven", "mehrere Jahre im Sand"), ("Rote Liste Nds.", "gefährdet")],
             facts_src=["nlwkn-neun", "wp-bachneunauge"],
             points=[
                 ("Aalförmig und etwa bleistiftdick, meist um 15 cm lang.", ["nlwkn-neun", "wp-bachneunauge"]),
                 ("Streng genommen kein Fisch: Neunaugen haben keinen Kiefer, sondern eine Saugscheibe. Sie gehören zu den Rundmäulern, die oft im weiteren Sinne zu den Fischen gezählt werden.", ["nlwkn-neun", "wp-neunaugen"]),
                 ("Die blinden Larven heißen Querder. Sie leben mehrere Jahre im Sand eingegraben und filtern dort Nahrungsteilchen aus dem Wasser. Die Quellen nennen drei bis sieben Jahre.", ["nlwkn-neun", "wp-bachneunauge"]),
                 ("Zum Laichen braucht es flach überströmten Kies, für die Larven stabile Sandbänke in der Nähe.", ["nlwkn-neun"]),
                 ("Die erwachsenen Tiere fressen nichts mehr. Sie laichen und sterben danach.", ["nlwkn-neun", "wp-bachneunauge"]),
                 ("Es lebt vor allem in sauerstoffreichen, sommerkühlen Bächen mit guter Wasserqualität. Ein Vorkommen spricht deshalb für einen wertvollen Lebensraum.", ["nlwkn-neun"]),
             ],
             este=("ja", "Das FFH-Schutzgebiet „Este, Bötersheimer Heide …“ ist unter anderem für das Bachneunauge ausgewiesen.", ["nlwkn-ffh036", "nlwkn-neun", "wp-este"])),
        dict(id="aesche", name="Äsche", latin="Thymallus thymallus",
             facts=[("Größe", "meist bis 50 cm"), ("Laichzeit", "März bis Mai"), ("Rote Liste Nds.", "stark gefährdet")],
             facts_src=["nlwkn-aesche", "nabu-aesche"],
             points=[
                 ("Ein Lachsfisch mit silberweißen bis messingfarbenen Flanken. Auffällig ist die große Rückenflosse der Männchen, mit der sie in der Laichzeit die Weibchen beeindrucken.", ["nabu-aesche"]),
                 ("Lebt in schnell fließenden, sauerstoffreichen, klaren und sommerkühlen Flussabschnitten mit Kiesgrund. Nach ihr ist die „Äschenregion“ benannt.", ["nlwkn-aesche"]),
                 ("Laicht im Frühjahr bei 5 bis 10 °C auf überströmtem Kies. Die Eier entwickeln sich etwa 5 cm tief im Kies.", ["nlwkn-aesche"]),
                 ("Frisst vor allem Insekten und Bachflohkrebse.", ["nabu-aesche"]),
                 ("Stark gefährdet, vor allem weil Sand und Schlamm die Kiesbänke verstopfen, auf denen sie laicht.", ["nlwkn-aesche"]),
             ],
             este=("offen", "Das FFH-Gebiet der Este zählt laut NLWKN zu den für die Äsche bedeutenden Gebieten. Ob und wo Äschen heute im Abschnitt des Pfads leben, klären wir noch mit FuN e. V.", ["nlwkn-aesche"])),
        dict(id="groppe", name="Groppe (Mühlkoppe)", latin="Cottus gobio",
             facts=[("Größe", "bis 15 cm"), ("Lebt", "am Grund"), ("Rote Liste Nds.", "gefährdet")],
             facts_src=["nabu-groppe", "nlwkn-groppe"],
             points=[
                 ("Kleiner Fisch mit großem Kopf und breitem Maul.", ["nabu-groppe"]),
                 ("Hat keine Schwimmblase. Deshalb lebt sie am Gewässergrund versteckt zwischen Steinen, Kies und Totholz und bewegt sich ruckartig über den Boden.", ["nabu-groppe", "nlwkn-groppe"]),
                 ("Frisst kleine Wassertiere wie Insektenlarven und Bachflohkrebse.", ["nabu-groppe", "nlwkn-groppe"]),
                 ("Braucht saubere, sauerstoffreiche und sommerkühle Bäche. Sie reagiert empfindlich auf Verschmutzung und gilt daher als Bioindikator.", ["nabu-groppe", "nlwkn-groppe"]),
                 ("Schon 15 bis 20 cm hohe Abstürze kann sie nicht überwinden.", ["nlwkn-groppe"]),
             ],
             este=None),
    ]),
    dict(group="Vögel", items=[
        dict(id="kormoran", name="Kormoran", latin="Phalacrocorax carbo",
             facts=[("Größe", "80–100 cm"), ("Taucht", "3–9 m tief"), ("Rote Liste D", "nicht gefährdet")],
             facts_src=["nabu-kormoran"],
             points=[
                 ("Überwiegend dunkel bis schwarz gefärbt, mit weißer Kehle und gelbem Schnabelgrund.", ["nabu-kormoran"]),
                 ("Ein sehr guter Taucher. Sein Gefieder ist nicht eingefettet, deshalb sitzt er nach dem Tauchen oft mit ausgebreiteten Flügeln am Ufer und trocknet es.", ["nabu-kormoran"]),
                 ("Ernährt sich vor allem von Fischen mit 10 bis 20 cm Länge.", ["nabu-kormoran"]),
                 ("Nach starker Verfolgung haben sich die Bestände erholt. Fischer fordern, ihn zu dezimieren; besonders im Winter kann er Äschenbeständen zusetzen.", ["nabu-kormoran", "nlwkn-aesche"]),
             ],
             este=None),
        dict(id="graureiher", name="Graureiher", latin="Ardea cinerea",
             facts=[("Größe", "84–102 cm"), ("Jagt", "im Flachwasser"), ("Rote Liste D", "nicht gefährdet")],
             facts_src=["nabu-reiher"],
             points=[
                 ("Die häufigste Reiherart Mitteleuropas: oben blaugrau, mit langen Beinen und langem Schnabel. Im Flug zieht er den Hals ein.", ["nabu-reiher", "wp-reiher"]),
                 ("Steht oft regungslos im flachen Wasser und lauert auf Beute.", ["nabu-reiher", "wp-reiher"]),
                 ("Frisst vor allem Fische und Amphibien, aber auch Mäuse, Insekten und Regenwürmer.", ["nabu-reiher"]),
                 ("Früher wegen der Fische stark verfolgt, heute nicht mehr gefährdet.", ["nabu-reiher"]),
             ],
             este=None),
    ]),
    dict(group="Wasserinsekten", items=[
        dict(id="eintagsfliegen", name="Eintagsfliegen", latin="Ephemeroptera",
             facts=[], facts_src=[],
             points=[
                 ("Die Larven leben im Wasser. Die meisten Arten bevorzugen sauberes oder nur gering verschmutztes Wasser, viele reagieren empfindlich auf Verschmutzung. Eintagsfliegenlarven gelten als wichtige Bioindikatoren für die Gewässergüte.", ["wp-eintag"]),
             ], este=None),
        dict(id="steinfliegen", name="Steinfliegen", latin="Plecoptera",
             facts=[], facts_src=[],
             points=[
                 ("Die Larven bevorzugen kalte, meist sauerstoffreiche Fließgewässer und zeigen oft eine gute Wasserqualität an.", ["wp-stein"]),
             ], este=None),
        dict(id="koecherfliegen", name="Köcherfliegen", latin="Trichoptera",
             facts=[], facts_src=[],
             points=[
                 ("Viele Larven bauen sich mit Spinnfäden einen schützenden Köcher aus Steinchen, Sand oder Pflanzenstücken.", ["wp-koecher"]),
             ], este=None),
    ]),
]

INSECT_NOTE = ("Welche dieser Tiere in einem Bach leben und wie häufig, verrät Fachleuten viel über das Wasser: "
               "Im sogenannten Saprobiensystem dienen Wassertiere als Bioindikatoren für die Belastung mit organischen Stoffen.",
               ["wp-saprobie", "wp-eintag"])

ESTE_FACTS = [
    ("Die Este ist rund 62 km lang. Sie entspringt bei Wintermoor (Schneverdingen) in der Lüneburger Heide und mündet bei Hamburg-Cranz in die Elbe.", ["wp-este"]),
    ("Oberhalb von Buxtehude ist sie ein sommerkalter Heidebach mit Lachsfischen (Salmoniden). Hier leben Bach-, Fluss- und Meerneunaugen, am Ufer auch der Fischotter.", ["wp-este", "nlwkn-ffh036"]),
]

RENAT_FACTS = [
    ("Die Fliegenfischer- und Naturschutzgemeinschaft Nordheide (FuN e. V.) aus Tostedt hat die Este bei Dierstorf auf 550 Metern aufgewertet.", ["mu24", "wb24"]),
    ("Eingebaut wurden Totholz, Strömungslenker und Sohlsubstrat aus regionalen Ackerlesesteinen. Das bremst die Versandung des Flussbetts.", ["mu24", "wb24", "avn24"]),
    ("Seitdem wechseln tiefe und flache, schnelle und ruhige Bereiche ab. Kieslaichende Fische wie die Forelle finden wieder passende Laichplätze, Kleinstlebewesen neue Verstecke.", ["mu24", "avn24"]),
    ("Dafür erhielt der Verein am 30. September 2024 die „Niedersächsische Bachperle“ im Gewässerwettbewerb „Bach im Fluss“, Kategorie Ehrenamt (2.500 € Preisgeld).", ["mu24", "avn24", "wb24"]),
]


def _src_numbers(blocks):
    """Nummeriert die Quellen in der Reihenfolge, in der sie auf der Seite zuerst vorkommen."""
    order = []
    for refs in blocks:
        for r in refs:
            if r not in order:
                order.append(r)
    return {k: i + 1 for i, k in enumerate(order)}, order


def _refs(refs, num, page=""):
    refs = sorted(refs, key=lambda r: num[r])
    links = ",".join(f'<a href="{page}#q-{r}" aria-label="Quelle {num[r]}">{num[r]}</a>' for r in refs)
    return f'<sup class="ref">[{links}]</sup>'


def _src_item(k, extra=""):
    s = SOURCES[k]
    date = f' ({e(s["date"])})' if s["date"] and s["date"] != "ohne Datum" else ""
    return (f'<li id="q-{k}"><span class="src-who">{e(s["who"])}</span>{date}: '
            f'<a href="{e(s["url"])}" rel="noopener">{e(s["title"])}</a>'
            f'<span class="src-meta">{e(s["kind"])} · abgerufen am {s.get("abg", ABGERUFEN)}</span>{extra}</li>')


ESTE_BADGE = dict(ja=("An der Este nachgewiesen", "st-ja"), offen=("Vorkommen am Pfad noch offen", "st-offen"),
                  nein=("In der Este bisher nicht nachgewiesen", "st-nein"))


# Seite „Die Forelle“: Bachforelle und Meerforelle im Vergleich (jede Zeile mit Quellen)
TROUT_INTRO = ("Bachforelle und Meerforelle sind keine zwei Arten, sondern dieselbe Fischart (Salmo trutta) mit "
               "zwei Lebensweisen. Welche Lebensweise ein Fisch wählt, hängt vor allem davon ab, wie viel Platz und "
               "Nahrung sein Gewässer bietet.", ["nlwkn-meer"])
TROUT_ROWS = [  # (Merkmal, Bachforelle, Quellen, Meerforelle, Quellen)
    ("Lebensweise", "Bleibt ihr ganzes Leben im Fluss oder Bach und wird dort geschlechtsreif.", ["nlwkn-meer"],
     "Wandert als junger Fisch ins Meer, frisst sich dort groß und kommt zum Laichen zurück in den Fluss.", ["nlwkn-meer"]),
    ("Wanderung", "Kaum: Mit dem Alter zieht sie allenfalls weiter flussabwärts.", ["nlwkn-meer"],
     "Junge Forellen von etwa 15 bis 20 cm wandern als „Smolts“ ins Meer. Zum Laichen kehren die meisten in den Fluss zurück, in dem sie aufgewachsen sind.", ["nlwkn-meer"]),
    ("Größe", "Je nach Nahrungsangebot 20 bis 80 cm, meist bis 2 kg.", ["wp-bachforelle"],
     "Bei der Rückkehr zum Laichen meist 50 bis 70 cm.", ["nlwkn-meer"]),
    ("Aussehen", "Rücken olivbraun, an den Seiten rote Flecken mit hellem Rand.", ["wp-bachforelle"],
     "Im Meer silbrig: grausilberne Seiten, graugrüner Rücken, weißer Bauch. Zum Laichen wird sie braun.", ["wp-meerforelle"]),
]
TROUT_POINTS = [
    ("Gerade in kleinen Flüssen im küstennahen Tiefland wandern viele junge Forellen ins Meer ab; nur ein kleinerer Teil bleibt als Bachforelle im Fluss.", ["nlwkn-meer"]),
    ("Die Laichwanderung der Meerforellen findet vor allem von September bis Dezember statt. Nach dem Laichen schwimmen die meisten zurück ins Meer und kommen im nächsten Herbst wieder.", ["nlwkn-meer"]),
    ("Beide brauchen zum Laichen lockeren, gut durchströmten Kies mit wenig Schlamm. Darin schlägt das Weibchen Laichgruben; die Eier liegen meist 10 bis 15 cm tief im Kies.", ["nlwkn-meer"]),
    ("In Niedersachsen gilt die Meerforelle als stark gefährdet (Rote Liste, Stand 2008).", ["nlwkn-meer"]),
    ("Gefährdet ist die Meerforelle vor allem durch Wehre und andere Hindernisse, die ihr den Weg zu den Laichplätzen versperren, und durch verschlammte oder zerstörte Kiesbänke.", ["nlwkn-meer"]),
]
TROUT_ESTE = [
    ("Das Land Niedersachsen zählt die Este zu den Vorranggewässern für den Schutz der Meerforelle; das FFH-Gebiet „Este-Unterlauf“ gehört zu den für sie bedeutenden Schutzgebieten.", ["nlwkn-meer"]),
    ("Die Este ist weitgehend durchgängig und über die Elbe mit der Nordsee verbunden. Flussaufwärts, im Gebiet des Pfads, liegen geeignete Laich- und Aufwuchsgebiete für wandernde Fischarten.", ["nlwkn-ffh190"]),
]


def trout_section():
    """Vergleich Bachforelle / Meerforelle für die Seite forelle.html, mit eigener Quellenliste."""
    blocks = [TROUT_INTRO[1]] + [x for r in TROUT_ROWS for x in (r[2], r[4])] + [r for _, r in TROUT_POINTS] + [r for _, r in TROUT_ESTE]
    num, order = _src_numbers(blocks)
    R = lambda refs: _refs(refs, num)
    rows = "".join(f'<tr><th scope="row">{e(k)}</th><td>{e(b)} {R(br)}</td><td>{e(m)} {R(mr)}</td></tr>'
                   for k, b, br, m, mr in TROUT_ROWS)
    pts = "".join(f'<li>{e(t)} {R(r)}</li>' for t, r in TROUT_POINTS)
    este = "".join(f'<p>{e(t)} {R(r)}</p>' for t, r in TROUT_ESTE)
    return f'''<section class="blk" id="meerforelle" aria-labelledby="h-trout">
    <h2 id="h-trout">Bachforelle oder Meerforelle?</h2>
    <p>{e(TROUT_INTRO[0])} {R(TROUT_INTRO[1])}</p>
    <div class="cmp-wrap"><table class="cmp">
      <thead><tr><th scope="col"><span class="vh">Merkmal</span></th><th scope="col">Bachforelle</th><th scope="col">Meerforelle</th></tr></thead>
      <tbody>{rows}</tbody>
    </table></div>
    <ul class="animal-pts">{pts}</ul>
  </section>

  <section class="blk why" aria-labelledby="h-trout-este">
    <h2 id="h-trout-este">Meerforellen in der Este</h2>
    {este}
  </section>
'''


# Seite „Totholz“: vertiefender Abschnitt mit Quellen
WOOD_INTRO = ("Für Fachleute ist Totholz kein Abfall, sondern ein wichtiger Baustein naturnaher Bäche und Flüsse: "
              "Es ist in allen Gewässertypen unverzichtbar für die Vielfalt der Strukturen und dient sehr vielen "
              "Wassertieren als Lebensraum und Nahrungsquelle.", ["nlwkn-wrrl10", "lubw-totholz"])
WOOD_GROUPS = [
    ("So formt Totholz den Fluss", [
        ("Stämme, starke Äste und Wurzelteller lenken die Strömung um. Dadurch entstehen auf engem Raum Kolke "
         "(tief ausgespülte Stellen), ruhige Rückstau- und Ablagerungszonen, Sand- und Kiesbänke, manchmal kleine "
         "Inseln sowie Uferabbrüche und Steilufer.", ["nlwkn-wrrl10"]),
        ("Wie wichtig das ist, zeigen Untersuchungen aus den USA: Dort gingen in verschiedenen Bächen 65 bis 86 "
         "Prozent der Kolke auf Totholz zurück.", ["nlwkn-wrrl10"]),
        ("Totholz sorgt dafür, dass Wasser besser durch die Lücken im Kies am Gewässergrund strömt. Dieses "
         "Kieslückensystem ist ein wichtiger Lebensraum; auch die Eier der Forellen entwickeln sich dort und brauchen "
         "viel Sauerstoff.", ["nlwkn-wrrl10", "nlwkn-meer"]),
        ("Große Holzstrukturen können verhindern, dass sich ein Bach immer tiefer in seine Sohle eingräbt.", ["nlwkn-wrrl10"]),
    ]),
    ("Lebensraum und Nahrung", [
        ("Das Holz selbst ist oft sehr dicht mit Kleintieren und feinen Algen bewachsen.", ["nlwkn-wrrl10"]),
        ("In den Ästen verfangen sich Laub und Pflanzenreste. Sie sind Nahrung für viele Kleintiere und Baumaterial "
         "für die Köcher der Köcherfliegenlarven.", ["nlwkn-wrrl10"]),
        ("Zwischen Ästen und angeschwemmtem Material finden Kleintiere und Jungfische Schutz vor Fressfeinden und "
         "bei Hochwasser.", ["nlwkn-wrrl10"]),
        ("Totholzansammlungen und Kolke an Wurzeln sind wichtige Aufenthaltsorte für Fische, vor allem für "
         "erwachsene Tiere bei der Nahrungssuche und im Sommer.", ["lubw-fisch"]),
        ("In totholzreichen Abschnitten leben leicht zehnmal so viele Tiere wie in vergleichbaren Strecken ohne "
         "Totholz, und die Zahl der Arten ist meist zwei- bis dreimal so hoch.", ["nlwkn-wrrl10"]),
    ]),
    ("Wie lange hält Totholz?", [
        ("Äste halten im Wasser meist nur wenige Jahre. Dauerhafte Strukturen bilden vor allem Baumstämme, sehr "
         "starke Äste und Wurzelteller.", ["nlwkn-wrrl10"]),
        ("Am besten eignen sich Holzarten, die natürlicherweise am Gewässer wachsen, vor allem Erle und Esche.", ["nlwkn-wrrl10"]),
        ("Damit immer wieder neues Holz ins Wasser gelangt, braucht ein Bach Bäume am Ufer. Wo sie fehlen, sollen "
         "Ufergehölze aufgebaut werden.", ["nlwkn-wrrl10"]),
    ]),
    ("Liegen lassen oder einbauen?", [
        ("Wo Bäume am Ufer stehen, hat es Vorrang, natürlich hineingefallenes Holz liegen zu lassen. Gezielt "
         "eingebaut wird Totholz vor allem dort, wo es fehlt.", ["nlwkn-wrrl10", "lubw-totholz"]),
        ("Kann Holz Brücken oder Durchlässe verstopfen, wird es mit Pfählen, Seilen oder Steinen befestigt oder "
         "vorher aufgefangen. Entfernt werden soll es nur, wenn das nicht möglich ist und größere Schäden drohen.", ["lubw-totholz"]),
    ]),
]
WOOD_ESTE = [
    ("Bei Dierstorf hat FUN e.V. die Este auf 550 Metern mit Totholz, Strömungslenkern und Sohlsubstrat aus "
     "regionalen Ackerlesesteinen aufgewertet.", ["mu24", "wb24"]),
    ("Das Totholz dient dort als Strömungslenker, Sandfang und Unterstand für Kleinstlebewesen.", ["avn24"]),
    ("Der anhaltenden Versandung der Gewässersohle konnte so erfolgreich entgegengewirkt werden.", ["mu24"]),
]


def _wood_blocks():
    return [WOOD_INTRO[1]] + [r for _, pts in WOOD_GROUPS for _, r in pts] + [r for _, r in WOOD_ESTE]


def wood_section():
    num, _ = _src_numbers(_wood_blocks())
    R = lambda refs: _refs(refs, num)
    groups = "".join(f'<h3>{e(h)}</h3><ul class="animal-pts">' + "".join(f'<li>{e(t)} {R(r)}</li>' for t, r in pts) + "</ul>"
                     for h, pts in WOOD_GROUPS)
    este = "".join(f'<p>{e(t)} {R(r)}</p>' for t, r in WOOD_ESTE)
    return f'''<section class="blk" id="mehr-wissen" aria-labelledby="h-wood">
    <h2 id="h-wood">Totholz genauer erklärt</h2>
    <p>{e(WOOD_INTRO[0])} {R(WOOD_INTRO[1])}</p>
    {groups}
  </section>

  <section class="blk why" aria-labelledby="h-wood-este">
    <h2 id="h-wood-este">Totholz an der Este</h2>
    {este}
  </section>
'''


def wood_sources():
    _, order = _src_numbers(_wood_blocks())
    return f'''<h3 id="h-wood-q">Quellen zu „Totholz genauer erklärt“</h3>
    <p class="hint">Das Abrufdatum steht bei jeder Quelle. Alle Quellen der Website: <a href="quellen.html">Quellenverzeichnis</a>.</p>
    <ol class="src-list">{"".join(_src_item(k) for k in order)}</ol>'''


# Kurze Steckbriefe auf den Themenseiten (jede Angabe mit Quellen)
PROFILES = {
    "fischotter": dict(
        name="Fischotter", latin="Lutra lutra",
        facts=[("Länge", "100–120 cm, davon ein Drittel Schwanz"), ("Gewicht", "7–10 kg"),
               ("Aktiv", "vor allem nachts"), ("Rote Liste D", "gefährdet (2020)")],
        facts_src=["nlwkn-otter", "rlz-otter"],
        points=[
            ("Lebt an Flüssen, Bächen und Seen mit dichter Ufervegetation, Gehölzen und vielen ungestörten Verstecken.", ["nlwkn-otter"]),
            ("Braucht große Reviere: mindestens etwa 25 km², eine Mutter mit Jungen etwa 40 km². Männchen legen pro Nacht 10 bis 20 km zurück, meist entlang der Gewässer.", ["nlwkn-otter"]),
            ("Frisst vor allem Fische, daneben Vögel, Mäuse, Amphibien und Weichtiere. Er jagt bevorzugt leichte Beute.", ["nlwkn-otter"]),
            ("Statt einer Fettschicht schützt ihn ein sehr dichtes Fell aus Wollhaaren und darüberliegenden Grannenhaaren vor dem kalten Wasser.", ["hlnug-otter"]),
            ("Ein bis drei Junge kommen nach etwa zwei Monaten Tragzeit zur Welt; selbstständig sind sie frühestens mit einem Jahr.", ["nlwkn-otter"]),
            ("Streng geschützt. Häufigste nachgewiesene Todesursache in Deutschland ist der Straßenverkehr, gefolgt von Fischreusen.", ["nlwkn-otter", "rlz-otter"]),
            ("Der Bestand nimmt wieder zu: In Niedersachsen breitet er sich seit den 1990er-Jahren von der Elbe nach Westen und Süden aus.", ["nlwkn-otter", "rlz-otter"]),
        ],
        este=("ja", "Das FFH-Gebiet „Este, Bötersheimer Heide …“ gehört zu den Gebieten mit besonderer Bedeutung für den Fischotter; dort wurde eine kleine Population nachgewiesen.", ["nlwkn-otter", "nlwkn-ffh036"]),
    ),
    "eisvogel": dict(
        name="Eisvogel", latin="Alcedo atthis",
        facts=[("Größe", "17–19,5 cm"), ("Nahrung", "kleine Fische"),
               ("Brut", "ab März, 1–3 Bruten"), ("Rote Liste Nds.", "Vorwarnliste (2015)")],
        facts_src=["nabu-eisvogel", "nlwkn-eisvogel", "nlwkn-eisvogel19"],
        points=[
            ("Oberseite schillernd azur- bis kobaltblau, Unterseite rostorange, weiße Flecken an Kehle und Hals. Sein Ruf ist ein helles, durchdringendes „ziii“.", ["nabu-eisvogel"]),
            ("Lebt an sauberen, kleinfischreichen Bächen, Flüssen und Teichen. Zum Fischen braucht er klares, ruhiges Wasser und überhängende Äste als Ansitz.", ["nlwkn-eisvogel"]),
            ("Fängt vor allem kleine Süßwasserfische im Sturzflug, daneben Insekten und Kaulquappen.", ["nlwkn-eisvogel"]),
            ("Gräbt seine bis zu 90 cm lange Brutröhre in mindestens 50 cm hohe Steilufer aus Sand oder Lehm, manchmal auch in Wurzelteller umgestürzter Bäume.", ["nlwkn-eisvogel"]),
            ("6 bis 7 Eier, etwa 18 bis 21 Tage Brutzeit; die Jungen bleiben rund 23 bis 27 Tage in der Höhle.", ["nlwkn-eisvogel"]),
            ("Bedroht durch Uferverbau, begradigte Gewässer und regelmäßiges Ausräumen der Ufer. In strengen Wintern mit zugefrorenen Gewässern sterben viele Eisvögel.", ["nlwkn-eisvogel"]),
            ("Streng geschützt und im Anhang I der EU-Vogelschutzrichtlinie aufgeführt.", ["nlwkn-eisvogel19"]),
        ],
        este=("offen", "Ein eigener Nachweis für die Este steht in den hier genutzten Quellen nicht. Der NLWKN nennt die Lüneburger Heide, in der die Este entspringt, als einen Verbreitungsschwerpunkt in Niedersachsen.", ["nlwkn-eisvogel", "wp-este"]),
    ),
    "springkraut": dict(
        name="Drüsiges Springkraut", latin="Impatiens glandulifera",
        facts=[("Herkunft", "Himalaya"), ("Höhe", "bis über 2,5 m"),
               ("Lebensdauer", "einjährig"), ("Samen", "1.600–4.300 je Pflanze")],
        facts_src=["wp-springkraut"],
        points=[
            ("Kam um 1840 als Zierpflanze nach Deutschland und ist heute bundesweit verbreitet, vor allem an Ufern und in Auen.", ["lana-springkraut", "wp-springkraut"]),
            ("Blüten purpurrot, rosa oder weiß, 3 bis 4 cm lang und stark süßlich duftend; sie werden vor allem von Honigbienen besucht.", ["wp-springkraut"]),
            ("Die reifen Kapseln schleudern die Samen bis zu 7 m weit. Fließgewässer und Hochwasser tragen sie weiter flussabwärts.", ["lana-springkraut", "wp-springkraut"]),
            ("Früher wurde es auch gezielt als Bienenweide ausgesät, was seine Ausbreitung gefördert hat.", ["lana-springkraut"]),
            ("Seit 2017 steht es auf der Liste invasiver Arten der EU (Unionsliste).", ["nlwkn-invasiv", "lana-springkraut"]),
            ("Weil dichte Bestände im Herbst absterben und nur flach wurzeln, können Ufer stärker abgetragen werden.", ["lana-springkraut"]),
            ("Ob es die heimische Pflanzenvielfalt verringert, ist umstritten: Manche Studien fanden einen Rückgang, andere nicht.", ["lana-springkraut"]),
            ("Bekämpfung: ab Juni (Pflanzen etwa 1 m hoch) ausreißen oder unter dem untersten Knoten abschneiden, mehrmals bis September und über 3 bis 5 Jahre. Am besten am Oberlauf beginnen. Pflanzen mit Samenkapseln gehören nicht auf den Kompost.", ["lana-springkraut"]),
        ],
        este=None,
    ),
}


def _profile_blocks(slug):
    p = PROFILES[slug]
    return [p["facts_src"]] + [r for _, r in p["points"]] + ([p["este"][2]] if p["este"] else [])


def profile_section(slug):
    p = PROFILES[slug]
    num, _ = _src_numbers(_profile_blocks(slug))
    R = lambda refs: _refs(refs, num)
    facts = "".join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in p["facts"])
    pts = "".join(f'<li>{e(t)} {R(r)}</li>' for t, r in p["points"])
    st = ""
    if p["este"]:
        kind, text, refs = p["este"]
        label, cls = ESTE_BADGE[kind]
        st = f'<p class="este-st {cls}"><strong>{label}.</strong> {e(text)} {R(refs)}</p>'
    return f'''<section class="blk" id="steckbrief" aria-labelledby="h-sb">
    <h2 id="h-sb">Steckbrief</h2>
    <article class="animal profile">
      <h3>{e(p["name"])} <span class="latin">{e(p["latin"])}</span></h3>
      <dl class="facts facts-sm">{facts}</dl>
      <p class="facts-src">Steckbrief: {R(p["facts_src"])}</p>
      <ul class="animal-pts">{pts}</ul>
      {st}
    </article>
  </section>'''


def profile_sources(slug):
    _, order = _src_numbers(_profile_blocks(slug))
    return f'''<h3 id="h-sb-q">Quellen zum Steckbrief</h3>
    <p class="hint">Das Abrufdatum steht bei jeder Quelle. Alle Quellen der Website: <a href="quellen.html">Quellenverzeichnis</a>.</p>
    <ol class="src-list">{"".join(_src_item(k) for k in order)}</ol>'''


def topic_extra(slug):
    """Zusätzlicher Abschnitt mit Quellen auf einer Themenseite."""
    if slug == "forelle":
        return trout_section()
    if slug == "totholz":
        return wood_section()
    return ""


def topic_extra_sources(slug):
    if slug == "forelle":
        return trout_sources()
    if slug == "totholz":
        return wood_sources()
    if slug in PROFILES:
        return profile_sources(slug)
    return ""


def trout_sources():
    """Quellenliste des Forellen-Vergleichs; erscheint auf forelle.html zusammen mit dem Bildnachweis."""
    blocks = [TROUT_INTRO[1]] + [x for r in TROUT_ROWS for x in (r[2], r[4])] + [r for _, r in TROUT_POINTS] + [r for _, r in TROUT_ESTE]
    _, order = _src_numbers(blocks)
    return f'''<h3 id="h-trout-q">Quellen zum Vergleich Bachforelle / Meerforelle</h3>
    <p class="hint">Aufgerufen am 12.12.2026. Alle Quellen der Website: <a href="quellen.html">Quellenverzeichnis</a>.</p>
    <ol class="src-list">{"".join(_src_item(k) for k in order)}</ol>'''


def tiere_page():
    _USED.clear()
    blocks = [r for _, r in ESTE_FACTS]
    for g in ANIMALS:
        for a in g["items"]:
            blocks.append(a["facts_src"])
            blocks += [r for _, r in a["points"]]
            if a["este"]:
                blocks.append(a["este"][2])
    blocks += [INSECT_NOTE[1]] + [r for _, r in RENAT_FACTS]
    num, order = _src_numbers(blocks)
    R = lambda refs: _refs(refs, num)

    toc = "".join(f'<li><a href="#{a["id"]}">{e(a["name"])}</a></li>' for g in ANIMALS for a in g["items"])
    groups = ""
    for gi, g in enumerate(ANIMALS):
        cards = ""
        for a in g["items"]:
            facts = ""
            if a["facts"]:
                facts = ('<dl class="facts facts-sm">' + "".join(
                    f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in a["facts"]) + "</dl>"
                    + f'<p class="facts-src">Steckbrief: {R(a["facts_src"])}</p>')
            pts = "".join(f'<li>{e(t)} {R(r)}</li>' for t, r in a["points"])
            st = ""
            if a["este"]:
                kind, text, refs = a["este"]
                label, cls = ESTE_BADGE[kind]
                st = f'<p class="este-st {cls}"><strong>{label}.</strong> {e(text)} {R(refs)}</p>'
            ph = [(k, c) for k, c in ANIMAL_PHOTOS.get(a["id"], []) if k in PHOTOS]
            figs = ""
            if ph:
                figs = (f'<ul class="gal animal-gal{" one" if len(ph) == 1 else ""}">' + "".join(
                    f'<li><figure><button class="g" type="button" data-src="{img(k)}" data-cap="{e(c)} – {credit_line(k)}" '
                    f'aria-label="Bild vergrößern: {e(c)}">{pic(k, c)}</button>'
                    f'<figcaption>{e(c)}<small>{credit_line(k)}</small></figcaption></figure></li>' for k, c in ph) + "</ul>")
            cards += f'''<article class="animal" id="{a["id"]}" aria-labelledby="h-{a["id"]}">
      <h3 id="h-{a["id"]}">{e(a["name"])} <span class="latin">{e(a["latin"])}</span></h3>
      {figs}
      {facts}
      <ul class="animal-pts">{pts}</ul>
      {st}
    </article>'''
        extra = (f'<p class="note">{e(INSECT_NOTE[0])} {R(INSECT_NOTE[1])}</p>' if g["group"] == "Wasserinsekten" else "")
        groups += f'''<section class="blk" aria-labelledby="h-g{gi}">
    <h2 id="h-g{gi}">{e(g["group"])}</h2>
    {extra}
    <div class="animals">{cards}</div>
  </section>'''

    este = "".join(f'<p>{e(t)} {R(r)}</p>' for t, r in ESTE_FACTS)
    renat = "".join(f'<li>{e(t)} {R(r)}</li>' for t, r in RENAT_FACTS)
    srcs = "".join(_src_item(k) for k in order)
    more = [t for t in TOPICS if t["slug"] in ("forelle", "eisvogel", "fischotter")]
    page = dict(slug="tiere", title="Tiere an der Este", short="Wer im und am Fluss lebt – vom Bachneunauge bis zum Graureiher.")
    return head(f"Tiere an der Este – {SITE}",
                "Bachneunauge, Äsche, Groppe, Kormoran, Graureiher und Wasserinsekten: Steckbriefe mit Quellen.") + f'''<main id="inhalt">
{hero_html(page, "Lebensraum Este")}

<div class="wrap">
  <p class="lead">Fische, Neunaugen, Vögel und Insekten: Die Este ist Lebensraum für viele Tiere. Jede Angabe auf dieser Seite ist mit einer Quelle belegt – die kleinen Zahlen führen zum Quellenverzeichnis unten.</p>

  <nav class="blk toc" aria-label="Tiere auf dieser Seite"><ul>{toc}</ul></nav>

  <section class="blk why" aria-labelledby="h-este">
    <h2 id="h-este">Die Este als Lebensraum</h2>
    {este}
  </section>

  {groups}

  <section class="blk" aria-labelledby="h-ren">
    <h2 id="h-ren">Mehr Platz für Tiere: Renaturierung bei Dierstorf</h2>
    <ul class="animal-pts">{renat}</ul>
  </section>

  <section class="blk" aria-labelledby="h-more">
    <h2 id="h-more">Weitere Tiere am Pfad</h2>
    {tcards(more)}
  </section>

  <section class="blk sources" aria-labelledby="h-q">
    <h2 id="h-q">Quellen dieser Seite</h2>
    <p class="hint">Alle Quellen wurden am {ABGERUFEN} aufgerufen und die Angaben damit abgeglichen. Alle Quellen der Website: <a href="quellen.html">Quellenverzeichnis</a>.</p>
    <ol class="src-list">{srcs}</ol>
  </section>

  {credits_html()}

  {stnav_html()}
</div>
</main>
''' + FOOT


def quellen_page():
    used = {}
    for g in ANIMALS:
        for a in g["items"]:
            for r in a["facts_src"] + [x for _, rr in a["points"] for x in rr] + (a["este"][2] if a["este"] else []):
                used.setdefault(r, set()).add(a["name"])
    for _, rr in ESTE_FACTS:
        for r in rr:
            used.setdefault(r, set()).add("Die Este als Lebensraum")
    for _, rr in RENAT_FACTS:
        for r in rr:
            used.setdefault(r, set()).add("Renaturierung bei Dierstorf")
    for r in INSECT_NOTE[1]:
        used.setdefault(r, set()).add("Wasserinsekten")
    for rr in [TROUT_INTRO[1]] + [y for x in TROUT_ROWS for y in (x[2], x[4])] + [x for _, x in TROUT_POINTS] + [x for _, x in TROUT_ESTE]:
        for r in rr:
            used.setdefault(r, set()).add("Bachforelle oder Meerforelle?")
    for rr in _wood_blocks():
        for r in rr:
            used.setdefault(r, set()).add("Totholz genauer erklärt")
    for slug, pr in PROFILES.items():
        for rr in _profile_blocks(slug):
            for r in rr:
                used.setdefault(r, set()).add(f'Steckbrief {pr["name"]}')
    kinds = ["Behörde", "Verband", "Zeitung", "Lexikon"]
    heads = dict(Behörde="Behörden und Ministerien", Verband="Natur- und Anglerverbände",
                 Zeitung="Presse", Lexikon="Nachschlagewerke")
    body = (f'<p class="lead">Woher stammen die Informationen? Hier stehen alle Quellen der Seite '
            f'<a href="tiere.html">Tiere an der Este</a> und des Vergleichs '
            f'<a href="forelle.html#meerforelle">Bachforelle oder Meerforelle?</a> und '
            f'<a href="totholz.html#mehr-wissen">Totholz genauer erklärt</a> sowie der Steckbriefe zu '
            f'<a href="fischotter.html#steckbrief">Fischotter</a>, <a href="eisvogel.html#steckbrief">Eisvogel</a> und '
            f'<a href="springkraut.html#steckbrief">Drüsigem Springkraut</a>. Jede Angabe wurde mit mindestens einer dieser Quellen abgeglichen '
            f'(Stand: {ABGERUFEN}). Behörden und Fachverbände haben Vorrang vor Lexika.</p>')
    for kd in kinds:
        ks = [k for k in SOURCES if SOURCES[k]["kind"] == kd and k in used]
        if not ks:
            continue
        items = "".join(_src_item(k, f'<span class="src-meta">Belegt: {e(", ".join(sorted(used[k])))}</span>') for k in ks)
        body += f'<section class="blk sources"><h2>{heads[kd]}</h2><ul class="src-list src-plain">{items}</ul></section>'
    body += ('<section class="blk"><h2>Fotos</h2><p>Urheber und Lizenzen aller Fotos stehen unter '
             '<a href="bildnachweise.html">Bildnachweise</a>.</p></section>')
    return simple_page("quellen", "Quellenverzeichnis", body)


def write(name, content):
    with open(name, "w", encoding="utf-8") as f:
        f.write(content)


if __name__ == "__main__":
    if MAKE_PLACEHOLDERS:
        write_placeholders()
    write("index.html", home_page())
    for s in STATIONS:
        write(f"{s['slug']}.html", station_page(s))
    for t in TOPICS:
        write(f"{t['slug']}.html", topic_page(t))
    for old, new in REDIRECTS.items():
        write(old, redirect_page(new))
    write("impressum.html", simple_page("impressum", "Impressum", IMPRESSUM))
    write("datenschutz.html", simple_page("datenschutz", "Datenschutz", DATENSCHUTZ))
    write("tiere.html", tiere_page())
    write("quellen.html", quellen_page())
    write("bildnachweise.html", credits_page())
    write("404.html", simple_page("404", "Seite nicht gefunden", NOT_FOUND))
    write(".nojekyll", "")
    write_manifest()
    write_sw()
    print(f"Fertig: {len(STATIONS)} Stationen, {len(TOPICS)} Themen, {len(REDIRECTS)} Weiterleitungen.")
