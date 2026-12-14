# Eindopdracht: de magazijnrobot

:::{note}
Concept, nog niet gepubliceerd.
:::

## De opdracht
Je werkt als junior-robotengineer voor een internetwinkel met een groot magazijn. In het magazijn staan drie stellingen: **ST1**, **ST2** en **ST3**. Bij de start van een run zijn **twee van de drie stellingen gevuld** met een product (een blokje). De derde stelling is leeg.

Jullie robot start in de **Expeditie**, haalt de twee producten uit de stellingen en brengt ze naar de Expeditie. Dat doet de robot zelfstandig: tijdens de run stuur je niet bij met de afstandsbediening.

Je werkt in tweetallen. De docent wijst elk tweetal een van de twee magazijnen toe:

| Magazijn | Hoe vindt de robot de weg? |
|---|---|
| **Lijnmagazijn** | De robot volgt de zwarte lijn met de trackingsensoren. Bij elke stelling eindigt de lijn met een dwarse stopbalk. Let op: er is ook een doodlopende afslag. |
| **Doolhofmagazijn** | 4 × 7 vakken van 21 cm met wanden. De robot meet de wanden met de ultrasone sensor en telt de vakken met de kruispunten van de zwarte lijnen. |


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
Kies een van de twee werktuigen die je in les 6 hebt gebruikt: het werktuig voor de **voorkant** of voor de **achterkant** van de robot. Je mag het werktuig aanpassen, bijvoorbeeld met karton of tape. Leg in je verslag uit waarom je voor dit werktuig hebt gekozen en wat je eventueel hebt aangepast.

::::{grid} 2
:::{grid-item-card} Werktuig aan de voorkant
![Werktuig aan de voorkant](../../images/eindopdracht/Pico_w_WerktuigVoor.png)
:::
:::{grid-item-card} Werktuig aan de achterkant
![Werktuig aan de achterkant](../../images/eindopdracht/Pico_w_WerktuigAchter.png)
:::
::::

In elk product zit een klein **magneetje** en in het werktuig zit een **metalen schroefje**. Rijdt de robot met het werktuig tegen het product aan, dan blijft het product aan het werktuig plakken. Zo valt het tijdens het rijden niet weg.

Maar in de Expeditie moet het product er juist weer **af**. Bedenk hoe jullie robot het product loskrijgt. Dat is een belangrijk deel van de opdracht: leg je oplossing uit in je verslag.

## Pakket van eisen

### Eisen (moet)
| Nr | Eis | Hoe controleren we het? |
|---|---|---|
| E1 | De robot start volledig binnen de Expeditie. | Kijken bij de start. |
| E2 | Na het startsignaal rijdt de robot zelfstandig. Het startsignaal is een knop op de afstandsbediening. Daarna raak je de afstandsbediening niet meer aan. | Kijken tijdens de run. |
| E3 | De docent bepaalt vlak voor de run welke twee stellingen gevuld zijn. De robot moet met elke combinatie werken. Je mag de combinatie vóór het startsignaal invoeren met de afstandsbediening (bijvoorbeeld knop 1, 2 of 3). | De docent kiest een combinatie. |
| E4 | De robot haalt beide producten op en levert ze af in de Expeditie. Een product telt als het **los van het werktuig** en met minstens de helft binnen de Expeditie ligt. | Tellen na de run. |
| E5 | De robot rijdt nergens hard tegenaan: niet tegen wanden, stellingen of andere voorwerpen. | Kijken tijdens de run. |
| E6 | De run duurt maximaal **5 minuten**. Aan het einde staat de robot stil in de Expeditie en geeft hij een piepje als "klaar". | Stopwatch. |
| E7 | Het programma is geschreven in MicroPython met `pico_car`, gebruikt eigen functies (`def`) en heeft uitleg in commentaar (`#`). Het staat als `main.py` op de robot, zodat hij zonder laptop werkt. | Code bekijken. |

### Wensen (mag)
| Nr | Wens |
|---|---|
| W1 | Het OLED-scherm laat zien wat de robot doet, bijvoorbeeld "naar ST2" of "terug". |
| W2 | De NeoPixels geven de status aan, bijvoorbeeld rood bij een obstakel. |
| W3 | De robot ontdekt zelf welke stellingen gevuld zijn, zonder dat je het invoert. |
| W4 | De robot haalt beide producten op in één keer rijden, of is extra snel. |

## Regels voor de run
- Je krijgt maximaal **3 pogingen**. De beste poging telt.
- Tussen de pogingen mag je je code aanpassen.
- Pak je de robot tijdens een run op, dan stopt die poging. De producten die al in de Expeditie liggen, tellen mee.

## Planning
| Les | Wat |
|---|---|
| Les 7 | Uitleg van de opdracht, werktuig kiezen, plan maken en de eerste stukken code testen. |
| Les 8 | Verder bouwen en testen in het magazijn. Aan het einde: een proefrun. |
| Les 9 | Criterium gericht interview (CGI) met de docent, met een run van je robot. |
| Les 10 | Presentatie van jullie robot. |

## Inleveren
- Je code (`main.py` en eventuele andere bestanden).
- Een kort verslag (1 tot 2 A4) met:
  - jullie aanpak: hoe vindt de robot de weg en hoe weet hij dat hij bij een stelling is?
  - de keuze voor het werktuig en eventuele aanpassingen;
  - hoe jullie robot het product in de Expeditie loskrijgt;
  - de problemen die jullie tegenkwamen en hoe jullie ze oplosten;
  - wie wat heeft gedaan.

:::{tip}
Begin klein: laat de robot eerst alleen van de Expeditie naar één stelling rijden en stoppen. Breid daarna stap voor stap uit: product oppakken, terugrijden, product loskrijgen, de tweede stelling.
:::
