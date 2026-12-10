# Bildliste: alle gefundenen Fotos

Stand 10.12.2026. Alle Fotos stammen von **Wikimedia Commons**. Lizenz und Urheber wurden über die Commons-Schnittstelle (API) abgefragt und nicht von Hand eingetragen. Beim endgültigen Download liest `tools/bilder_laden.py` diese Angaben noch einmal frisch aus und schreibt sie in `assets/fotos/bildnachweise.json`. Maßgeblich ist immer die Commons-Seite.

- **Commons-Seite** = Beschreibungsseite mit Lizenz (für den Bildnachweis verlinken)
- **Datei** = direkter Link zur Originaldatei (zum Herunterladen)
- Von Hand geladene Dateien als `assets/fotos/<Name>.jpg` speichern (Name = fett gedruckter Schlüssel). `python3 tools/bilder_laden.py` lädt dann nur noch die fehlenden Dateien, holt für alle die Lizenzdaten und verkleinert sie. Danach `python3 build.py`.

## A. Ausgewählt und angesehen (25 Fotos, eingetragen in `tools/bilder.json`)


### Die Este

**este-boetersheim**: Este bei Bötersheim.jpg
- Urheber: smarties · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Este_bei_B%C3%B6tersheim.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/3/3b/Este_bei_B%C3%B6tersheim.jpg
- Verwendung: index (Titelbild): „Die Este bei Bötersheim: ein schmaler Fluss zwischen dichtem Grün“; station-2.html: „Die Este bei Bötersheim“

**este-butterbergbruecke**: Butterbarg Brügg über die Este in Bötersheim.jpg
- Urheber: smarties · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Butterbarg_Br%C3%BCgg_%C3%BCber_die_Este_in_B%C3%B6tersheim.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/8/8c/Butterbarg_Br%C3%BCgg_%C3%BCber_die_Este_in_B%C3%B6tersheim.jpg
- Verwendung: station-2.html: „Die Butterbergbrücke über die Este bei Bötersheim“

**este-hollenstedt**: Este bei Hollenstedt.jpg
- Urheber: smarties · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Este_bei_Hollenstedt.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/9/96/Este_bei_Hollenstedt.jpg
- Verwendung: station-4.html: „Die Este bei Hollenstedt“; kiesbett.html: „Flach überströmter Kies in der Este bei Hollenstedt“

**este-langeloh**: Este bei Langeloh.jpg
- Urheber: smarties · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Este_bei_Langeloh.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/9/9b/Este_bei_Langeloh.jpg
- Verwendung: station-1.html: „Die Este bei Langeloh: Totholz und Steine im flachen Wasser“; totholz.html: „Auch in der Este bei Langeloh liegt Totholz“


### Eisvogel

**eisvogel-ast**: Eisvogel kingfisher.jpg
- Urheber: Frank-2.0 · Lizenz: CC0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Eisvogel_kingfisher.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/d/d2/Eisvogel_kingfisher.jpg
- Verwendung: station-2.html: „Ein Eisvogel sitzt auf einem Ast“; eisvogel.html: „Ein Eisvogel auf seiner Sitzwarte“

**eisvogel-fisch**: Common kingfisher (Alcedo atthis) with a fish.jpg
- Urheber: Вых Пыхманн · Lizenz: CC BY-SA 3.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Common_kingfisher_%28Alcedo_atthis%29_with_a_fish.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/c/c8/Common_kingfisher_%28Alcedo_atthis%29_with_a_fish.jpg
- Verwendung: station-2.html: „Eisvogel mit erbeutetem Fisch im Schnabel“; eisvogel.html: „Erfolgreiche Jagd: Eisvogel mit Fisch“

**eisvogel-flug**: Common kingfisher in flight.jpg
- Urheber: Prasan Shrestha · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Common_kingfisher_in_flight.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/2/29/Common_kingfisher_in_flight.jpg
- Verwendung: eisvogel.html: „Pfeilschnell dicht über dem Wasser“

**eisvogel-fluegel**: Common kingfisher on a branch opening its wings.jpg
- Urheber: Alexis LOURS · Lizenz: CC BY 2.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Common_kingfisher_on_a_branch_opening_its_wings.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/5/5a/Common_kingfisher_on_a_branch_opening_its_wings.jpg
- Verwendung: eisvogel.html: „Eisvogel mit ausgebreiteten Flügeln“


### Forelle

**forelle-unterwasser**: Salmo trutta fario - Truite fario - Brown trout.jpg
- Urheber: Gilles San Martin · Lizenz: CC BY-SA 2.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Salmo_trutta_fario_-_Truite_fario_-_Brown_trout.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/c/c1/Salmo_trutta_fario_-_Truite_fario_-_Brown_trout.jpg
- Verwendung: station-3.html: „Bachforelle unter Wasser“; forelle.html: „Bachforelle mit ihren typischen dunklen und roten Punkten“

**forelle-kies**: Bachforelle Stadtbach.JPG
- Urheber: Stefan Weigel · Lizenz: CC BY 3.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Bachforelle_Stadtbach.JPG
- Datei: https://upload.wikimedia.org/wikipedia/commons/0/05/Bachforelle_Stadtbach.JPG
- Verwendung: station-3.html: „Eine Bachforelle steht über dem Kiesgrund eines Bachs“; kiesbett.html: „Eine Bachforelle über dem Kiesgrund“; forelle.html: „Gut getarnt: eine Bachforelle über dem Kiesgrund“

**forelle-kopf**: Salmo trutta fario 2.jpg
- Urheber: Assianir · Lizenz: CC BY-SA 3.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Salmo_trutta_fario_2.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/1/1b/Salmo_trutta_fario_2.jpg
- Verwendung: forelle.html: „Nahaufnahme vom Kopf einer Bachforelle“


### Drüsiges Springkraut

**springkraut-hummel**: 20220922 Bombus 01.jpg
- Urheber: Flocci Nivis · Lizenz: CC BY 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:20220922_Bombus_01.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/0/0e/20220922_Bombus_01.jpg
- Verwendung: springkraut.html: „Hummel an den Blüten des Drüsigen Springkrauts“

**springkraut-hummel-2**: 20220922 Bombus sylvarum 01.jpg
- Urheber: Flocci Nivis · Lizenz: CC BY 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:20220922_Bombus_sylvarum_01.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/1/14/20220922_Bombus_sylvarum_01.jpg
- Verwendung: station-4.html: „Eine Hummel an der Blüte des Drüsigen Springkrauts“

**springkraut-bluete-hummel**: Impatiens glandulifera 2016-09-03 3980.jpg
- Urheber: Salicyna · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Impatiens_glandulifera_2016-09-03_3980.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/3/3d/Impatiens_glandulifera_2016-09-03_3980.jpg
- Verwendung: springkraut.html: „Eine Hummel krabbelt in die Blüte“

**springkraut-bluete**: Impatiens glandulifera (44199716125).jpg
- Urheber: Björn S... · Lizenz: CC BY-SA 2.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Impatiens_glandulifera_%2844199716125%29.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/0/0d/Impatiens_glandulifera_%2844199716125%29.jpg
- Verwendung: springkraut.html: „Blüte des Drüsigen Springkrauts“

**springkraut-stengel**: Himalayan Balsam (Impatiens glandulifera) - Waterloo, Ontario 03.jpg
- Urheber: Ryan Hodnett · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Himalayan_Balsam_%28Impatiens_glandulifera%29_-_Waterloo%2C_Ontario_03.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/c/c2/Himalayan_Balsam_%28Impatiens_glandulifera%29_-_Waterloo%2C_Ontario_03.jpg
- Verwendung: station-4.html: „Typisch: gezähnte Blätter und rötliche, dicke Stängel“; springkraut.html: „Gezähnte Blätter und rötliche Stängel“

**springkraut-blueten-hell**: Reuzenbalsemien (Impatiens glandulifera) 02.JPG
- Urheber: Dominicus Johannes Bergsma · Lizenz: CC BY-SA 3.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Reuzenbalsemien_%28Impatiens_glandulifera%29_02.JPG
- Datei: https://upload.wikimedia.org/wikipedia/commons/b/b7/Reuzenbalsemien_%28Impatiens_glandulifera%29_02.JPG
- Verwendung: station-4.html: „Blüten des Drüsigen Springkrauts“


### Fischotter

**otter-schwimmend**: Otter - Eurasian otter - Lutra lutra.jpg
- Urheber: Bouke ten Cate · Lizenz: CC BY 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Otter_-_Eurasian_otter_-_Lutra_lutra.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/7/7f/Otter_-_Eurasian_otter_-_Lutra_lutra.jpg
- Verwendung: fischotter.html: „Ein Fischotter schwimmt – nur Kopf und Rücken schauen heraus“

**otter-ufer**: European otter 02.jpg
- Urheber: Alexander Leisser · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:European_otter_02.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/4/41/European_otter_02.jpg
- Verwendung: fischotter.html: „Fischotter am Ufer“

**otter-ufer-2**: European otter 01.jpg
- Urheber: Alexander Leisser · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:European_otter_01.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/0/01/European_otter_01.jpg
- Verwendung: fischotter.html: „Fischotter auf einem Grasbüschel im Wasser“


### Totholz

**totholz-bach**: NSG HA-021 Hasper Bach (42).jpg
- Urheber: DiAuras · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:NSG_HA-021_Hasper_Bach_%2842%29.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/f/f6/NSG_HA-021_Hasper_Bach_%2842%29.jpg
- Verwendung: station-1.html: „Umgestürzte Stämme lenken die Strömung eines Waldbachs“; station-3.html: „Totholz im Bach schafft ruhige und schnelle Bereiche“; totholz.html: „Umgestürzte Stämme in einem naturnahen Bach“

**totholz-ast**: Dead Wood in the River - geograph.org.uk - 5329719.jpg
- Urheber: Des Blenkinsopp · Lizenz: CC BY-SA 2.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Dead_Wood_in_the_River_-_geograph.org.uk_-_5329719.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/c/c3/Dead_Wood_in_the_River_-_geograph.org.uk_-_5329719.jpg
- Verwendung: station-1.html: „Ein abgestorbener Ast ragt aus dem Wasser“; totholz.html: „Ein abgestorbener Baum liegt im Wasser“

**totholz-auwald**: NSG Krabbenheider Bach in Gevelsberg nordwestl. Teil (5).jpg
- Urheber: DiAuras · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:NSG_Krabbenheider_Bach_in_Gevelsberg_nordwestl._Teil_%285%29.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/b/b9/NSG_Krabbenheider_Bach_in_Gevelsberg_nordwestl._Teil_%285%29.jpg
- Verwendung: totholz.html: „Totholz im Auwald am Bach“


### Kiesbetten

**kies-unterwasser**: Stream bed of Fishing Creek.JPG
- Urheber: Jakec · Lizenz: CC BY-SA 3.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Stream_bed_of_Fishing_Creek.JPG
- Datei: https://upload.wikimedia.org/wikipedia/commons/c/c1/Stream_bed_of_Fishing_Creek.JPG
- Verwendung: station-1.html: „Klares Wasser über einem kiesigen Flussbett“; station-3.html: „Sauberer Kies mit vielen Lücken: ideal zum Laichen“; kiesbett.html: „Klares Wasser strömt über ein kiesiges Flussbett“; forelle.html: „In solchem Kies legen Forellen ihre Eier ab“

**kies-renaturierung**: Restored Fildrich river Diemtigtal Switzerland 2.jpg
- Urheber: Parchaco · Lizenz: CC0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Restored_Fildrich_river_Diemtigtal_Switzerland_2.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/9/94/Restored_Fildrich_river_Diemtigtal_Switzerland_2.jpg
- Verwendung: kiesbett.html: „Ein renaturierter Fluss mit eingebrachten Steinen (Schweiz)“

## B. Kandidaten für die Seite „Tiere an der Este“ (noch NICHT angesehen)

Diese Fotos haben laut Commons-Suche eine freie Lizenz, wurden aber wegen der Sperre noch nicht angesehen. Bitte vor der Verwendung prüfen, ob das Motiv passt.

### Bachneunauge

**Brook Lampreys nesting - Lampetra planeri 5.jpg**
- Urheber: Sarah · Lizenz: CC BY-SA 2.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Brook_Lampreys_nesting_-_Lampetra_planeri_5.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/3/39/Brook_Lampreys_nesting_-_Lampetra_planeri_5.jpg

**Lampetra planeri 119292092.jpg**
- Urheber: Valentin Moser · Lizenz: CC BY 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Lampetra_planeri_119292092.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/4/46/Lampetra_planeri_119292092.jpg

**Lampetra planeri 202155684.jpg**
- Urheber: mnauky · Lizenz: CC BY 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Lampetra_planeri_202155684.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/5/5b/Lampetra_planeri_202155684.jpg

**Lampetra planeri 76210231.jpg**
- Urheber: Julien Renoult · Lizenz: CC BY 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Lampetra_planeri_76210231.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/f/fd/Lampetra_planeri_76210231.jpg

**Lampetra planeri. 1.jpg**
- Urheber: Sturisoma · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Lampetra_planeri._1.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/6/66/Lampetra_planeri._1.jpg

### Äsche

**Grayling Underwater (Thymallus Thymallus).jpg**
- Urheber: Liquid Art · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Grayling_Underwater_%28Thymallus_Thymallus%29.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/f/fc/Grayling_Underwater_%28Thymallus_Thymallus%29.jpg

**Thymallus thymallus2.jpg**
- Urheber: Gilles San Martin · Lizenz: CC BY-SA 2.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Thymallus_thymallus2.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/9/99/Thymallus_thymallus2.jpg

**Thymallus thymallus acqMilano.jpg**
- Urheber: Marrabbio2 · Lizenz: CC BY-SA 3.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Thymallus_thymallus_acqMilano.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/4/45/Thymallus_thymallus_acqMilano.jpg

**Harjus.JPG**
- Urheber: Original uploader was Orjatar at fi.wiki · Lizenz: CC BY-SA 3.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Harjus.JPG
- Datei: https://upload.wikimedia.org/wikipedia/commons/b/bb/Harjus.JPG

### Groppe

**Cottus gobio (in situ).jpg**
- Urheber: Hans Hillewaert · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Cottus_gobio_%28in_situ%29.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/2/28/Cottus_gobio_%28in_situ%29.jpg

**Cottus gobio 2023.jpg**
- Urheber: Jürgen Karvak · Lizenz: CC BY 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Cottus_gobio_2023.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/8/81/Cottus_gobio_2023.jpg

**Untere Argen-Groppe (Cottus gobio).jpg**
- Urheber: A.Morlok · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Untere_Argen-Groppe_%28Cottus_gobio%29.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/f/fb/Untere_Argen-Groppe_%28Cottus_gobio%29.jpg

**CottusGobioSpreadingFins.JPG**
- Urheber: Piet Spaans · Lizenz: CC BY-SA 2.5
- Commons-Seite: https://commons.wikimedia.org/wiki/File:CottusGobioSpreadingFins.JPG
- Datei: https://upload.wikimedia.org/wikipedia/commons/b/bb/CottusGobioSpreadingFins.JPG

### Kormoran

**Phalacrocorax carbo sinensis Kormoran 2024-07-01 Łazy 03.jpg**
- Urheber: Agnieszka Kwiecień, Nova · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Phalacrocorax_carbo_sinensis_Kormoran_2024-07-01_%C5%81azy_03.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/c/c3/Phalacrocorax_carbo_sinensis_Kormoran_2024-07-01_%C5%81azy_03.jpg

**Phalacrocorax carbo sinensis Kormoran 2025-06-22 Łazy 02.jpg**
- Urheber: Agnieszka Kwiecień, Nova · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Phalacrocorax_carbo_sinensis_Kormoran_2025-06-22_%C5%81azy_02.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/3/3c/Phalacrocorax_carbo_sinensis_Kormoran_2025-06-22_%C5%81azy_02.jpg

**Phalacrocorax carbo sinensis Kormoran 2026-07-18 Ruda Milicka 12.jpg**
- Urheber: Agnieszka Kwiecień, Nova · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Phalacrocorax_carbo_sinensis_Kormoran_2026-07-18_Ruda_Milicka_12.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/c/cd/Phalacrocorax_carbo_sinensis_Kormoran_2026-07-18_Ruda_Milicka_12.jpg

### Graureiher

**Ardea cinerea in the river.jpg**
- Urheber: Joselodos · Lizenz: CC0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Ardea_cinerea_in_the_river.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/8/87/Ardea_cinerea_in_the_river.jpg

**Ardea cinerea at Entella river 16.jpg**
- Urheber: Mariomassone · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Ardea_cinerea_at_Entella_river_16.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/3/3a/Ardea_cinerea_at_Entella_river_16.jpg

**Ardea cinerea at Entella river 04.jpg**
- Urheber: Mariomassone · Lizenz: CC BY-SA 4.0
- Commons-Seite: https://commons.wikimedia.org/wiki/File:Ardea_cinerea_at_Entella_river_04.jpg
- Datei: https://upload.wikimedia.org/wikipedia/commons/e/e2/Ardea_cinerea_at_Entella_river_04.jpg

Hinweis: Urhebernamen sind so übernommen, wie Commons sie liefert (teils Benutzernamen, teils gekürzt). Den vollständigen Namen trägt das Ladeskript ein.

Für Eintags-, Stein- und Köcherfliegen wurde noch nicht gesucht.


## C. Auf der Website eingebaut (Stand 10.12.2026)

Die Fotos wurden von Hand heruntergeladen und liegen in `assets/fotos/`. Urheber und Lizenz stammen aus der Commons-Schnittstelle und stehen in `assets/fotos/bildnachweise.json`.

| Schlüssel | Commons-Datei | Urheber | Lizenz |
|---|---|---|---|
| `aesche-aquarium` | Thymallus thymallus2.jpg | Gilles San Martin | CC BY-SA 2.0 |
| `aesche-schwarm` | Thymallus thymallus acqMilano.jpg | Marrabbio2 | CC BY-SA 3.0 |
| `aesche-unterwasser` | Grayling Underwater (Thymallus Thymallus).jpg | Liquid Art | CC BY-SA 4.0 |
| `eisvogel-ast` | Eisvogel kingfisher.jpg | Frank-2.0 | CC0 |
| `eisvogel-fisch` | Common kingfisher (Alcedo atthis) with a fish.jpg | Вых Пыхманн | CC BY-SA 3.0 |
| `eisvogel-flug` | Common kingfisher in flight.jpg | Prasan Shrestha | CC BY-SA 4.0 |
| `este-boetersheim` | Este bei Bötersheim.jpg | smarties | CC BY-SA 4.0 |
| `este-butterbergbruecke` | Butterbarg Brügg über die Este in Bötersheim.jpg | smarties | CC BY-SA 4.0 |
| `este-hollenstedt` | Este bei Hollenstedt.jpg | smarties | CC BY-SA 4.0 |
| `este-langeloh` | Este bei Langeloh.jpg | smarties | CC BY-SA 4.0 |
| `forelle-kies` | Bachforelle Stadtbach.JPG | Stefan Weigel | CC BY 3.0 |
| `forelle-kopf` | Salmo trutta fario 2.jpg | Assianir | CC BY-SA 3.0 |
| `forelle-unterwasser` | Salmo trutta fario - Truite fario - Brown trout.jpg | Gilles San Martin | CC BY-SA 2.0 |
| `graureiher` | Ardea cinerea at Entella river 16.jpg | Mariomassone | CC BY-SA 4.0 |
| `groppe` | Cottus gobio (in situ).jpg | Hans Hillewaert | CC BY-SA 4.0 |
| `kies-unterwasser` | Stream bed of Fishing Creek.JPG | Jakec | CC BY-SA 3.0 |
| `kormoran-baum` | Phalacrocorax carbo sinensis Kormoran 2026-07-18 Ruda Milicka 12.jpg | Agnieszka Kwiecień, Nova | CC BY-SA 4.0 |
| `kormoran-mole` | Phalacrocorax carbo sinensis Kormoran 2024-07-01 Łazy 03.jpg | Agnieszka Kwiecień, Nova | CC BY-SA 4.0 |
| `otter-schwimmend` | Otter - Eurasian otter - Lutra lutra.jpg | Bouke ten Cate | CC BY 4.0 |
| `otter-ufer` | European otter 02.jpg | Alexander Leisser | CC BY-SA 4.0 |
| `otter-ufer-2` | European otter 01.jpg | Alexander Leisser | CC BY-SA 4.0 |
| `springkraut-bluete-hummel` | Impatiens glandulifera 2016-09-03 3980.jpg | Salicyna | CC BY-SA 4.0 |
| `springkraut-blueten-hell` | Reuzenbalsemien (Impatiens glandulifera) 02.JPG | Dominicus Johannes Bergsma | CC BY-SA 3.0 |
| `springkraut-hummel` | 20220922 Bombus 01.jpg | Flocci Nivis | CC BY 4.0 |
| `totholz-bach` | NSG HA-021 Hasper Bach (42).jpg | DiAuras | CC BY-SA 4.0 |

Noch nicht eingebaut, weil die genaue Commons-Datei nicht sicher feststeht (verschiedene Urheber möglich):
- zwei Fotos vom Bachneunauge (eins unter Wasser auf Kies, eins auf Baumrinde). In Frage kommen `Lampetra planeri 119292092.jpg` (Valentin Moser, CC BY 4.0), `Lampetra planeri 202155684.jpg` (mnauky, CC BY 4.0) und `Lampetra planeri. 1.jpg` (Sturisoma, CC BY-SA 4.0).
