# Eindopdracht: de magazijnrobot

:::{note}
Concept, nog niet gepubliceerd.
:::

## De opdracht
Je werkt als junior-robotengineer voor een internetwinkel met een groot magazijn. In het magazijn staan drie stellingen: **ST1**, **ST2** en **ST3**. Bij de start van een run zijn **ST1 en ST3 gevuld** met een product (een blokje). ST2 is leeg.

Jullie robot start in de **Expeditie**, haalt de producten uit ST1 en ST3 en brengt ze naar de Expeditie. Dat doet de robot helemaal zelfstandig: de afstandsbediening mag je niet gebruiken.

Je werkt in tweetallen. De docent wijst elk tweetal een van de twee magazijnen toe:

| Magazijn | Hoe ziet het eruit? |
|---|---|
| **Lijnmagazijn** | Een zwarte lijn loopt van de Expeditie naar de stellingen. Bij elke stelling eindigt de lijn met een dwarse balk. Let op: er is ook een doodlopende afslag. |
| **Doolhofmagazijn** | 4 × 7 vakken van 21 cm, met wanden ertussen en zwarte lijnen op de vloer. |

Welke sensoren de robot gebruikt, kiezen jullie zelf. Bekijk jullie magazijn goed en bedenk welke sensoren het beste passen: hoe weet de robot waar hij is, hoe weet hij dat hij bij een stelling is en hoe voorkomt hij dat hij ergens tegenaan rijdt? Leg jullie keuze uit in het verslag.


::::{grid} 2
:::{grid-item-card} Lijnmagazijn
![Lijnmagazijn](../../images/eindopdracht/magazijn_3d.jpg)
:::
:::{grid-item-card} Doolhofmagazijn
![Doolhofmagazijn](../../images/eindopdracht/doolhof_3d.jpg)
:::
::::

:::::{dropdown} Plattegronden van beide magazijnen
::::{grid} 2
:::{grid-item}
![Plattegrond lijnmagazijn](../../images/eindopdracht/magazijn_plattegrond.png)
:::
:::{grid-item}
![Plattegrond doolhofmagazijn](../../images/eindopdracht/doolhof_plattegrond.png)
:::
::::
:::::

## Het werktuig
Voor de eindopdracht zijn er twee nieuwe werktuigen: een voor de **voorkant** en een voor de **achterkant** van de robot. Kies er een van. Je mag het werktuig aanpassen, bijvoorbeeld met karton of tape. Leg in je verslag uit waarom je voor dit werktuig hebt gekozen en wat je eventueel hebt aangepast.

::::{grid} 2
:::{grid-item-card} Werktuig aan de voorkant
![Werktuig aan de voorkant](../../images/eindopdracht/eind_werktuig_voor.png)
:::
:::{grid-item-card} Werktuig aan de achterkant
![Werktuig aan de achterkant](../../images/eindopdracht/eind_werktuig_achter.png)
:::
::::

:::{note}
In elk product zit een klein **magneetje**. In het gat in het plaatje van het werktuig zit een **metalen schroefje**. Rijdt de robot met het werktuig tegen het product aan, dan blijft het product aan het werktuig plakken. Zo valt het tijdens het rijden niet weg.
:::

In de Expeditie mag je het product **met de hand** van het werktuig halen. De robot stopt daarvoor in de Expeditie en geeft een piepje. Daarna rijdt hij zelf verder naar de volgende stelling, bijvoorbeeld na een paar seconden wachten. Zorg dat je de robot zelf niet optilt of verschuift.

## Pakket van eisen

### Eisen (moet)
| Nr | Eis | Hoe controleren we het? |
|---|---|---|
| E1 | De robot start volledig binnen de Expeditie. | Kijken bij de start. |
| E2 | De afstandsbediening wordt niet gebruikt, ook niet bij de start. De robot start zelf, bijvoorbeeld als je hem aanzet, en rijdt daarna zelfstandig. | Kijken bij de start en tijdens de run. |
| E3 | De robot haalt de producten uit **ST1 en ST3**. ST2 is leeg en hoeft niet bezocht te worden. | Kijken tijdens de run. |
| E4 | De robot haalt beide producten op en levert ze af in de Expeditie. De robot stopt met het product in de Expeditie en geeft een piepje; je haalt het product er met de hand af. Het product telt als het werktuig met het product binnen de Expeditie stond. | Kijken tijdens de run. |
| E5 | De robot rijdt nergens hard tegenaan: niet tegen wanden, stellingen of andere voorwerpen. | Kijken tijdens de run. |
| E6 | De run duurt maximaal **5 minuten**. Aan het einde staat de robot stil in de Expeditie en geeft hij een piepje als "klaar". | Stopwatch. |
| E7 | Het programma is geschreven in MicroPython met `pico_car`, gebruikt eigen functies (`def`) en heeft uitleg in commentaar (`#`). Het staat als `main.py` op de robot, zodat hij zonder laptop werkt. | Code bekijken. |

### Wensen (mag)
| Nr | Wens |
|---|---|
| W1 | Het OLED-scherm laat zien wat de robot doet, bijvoorbeeld "naar ST2" of "terug". |
| W2 | De NeoPixels geven de status aan, bijvoorbeeld rood bij een obstakel. |
| W3 | De robot haalt beide producten op in één keer rijden, of is extra snel. |

## Testen en demonstratie
- **Testen**: tijdens het werken aan de opdracht mag je onbeperkt testen in het magazijn.
- **Demonstratie**: aan de examinator laat je je robot **één keer** zien. Er is maar één run; een tweede poging is er niet.
- Pak je de robot tijdens de demonstratie op, dan stopt de run. De producten die al in de Expeditie liggen, tellen mee.

:::{tip}
Test vaak, ook met een volle en een bijna lege batterij: de robot rijdt dan net iets anders. Bij de demonstratie heb je maar één kans.
:::

## Planning
| Les | Wat |
|---|---|
| Les 7 | Uitleg van de opdracht, werktuig kiezen, plan maken en de eerste stukken code testen. |
| Les 8 | Verder bouwen en testen in het magazijn. Aan het einde: een proefrun. |
| Les 9 | Criterium gericht interview (CGI) en de demonstratie: één run van je robot. |
| Les 10 | Presentatie van jullie robot. |

## Inleveren
- Je code (`main.py` en eventuele andere bestanden).
- Een kort verslag (1 tot 2 A4) met:
  - jullie keuze van de sensoren en waarom die het beste passen bij jullie magazijn;
  - jullie aanpak: hoe vindt de robot de weg en hoe weet hij dat hij bij een stelling is?
  - de keuze voor het werktuig en eventuele aanpassingen;
  - de problemen die jullie tegenkwamen en hoe jullie ze oplosten;
  - wie wat heeft gedaan.

:::{tip}
Begin klein: laat de robot eerst alleen van de Expeditie naar één stelling rijden en stoppen. Breid daarna stap voor stap uit: product oppakken, terugrijden en stoppen in de Expeditie, daarna de tweede stelling.
:::
