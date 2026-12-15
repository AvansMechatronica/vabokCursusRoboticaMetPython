# Les 6: Afstandsbediening en werktuig

Deze les bestaat uit twee delen. In deel 1 bestuur je de robot op afstand met de infrarood-afstandsbediening. In deel 2 bevestig je een werktuig aan je robot en oefen je met het verplaatsen van een vat, eerst met de afstandsbediening en daarna automatisch. Je combineert hierbij alles wat je in les 3 tot en met 5 hebt geleerd. Dit is de laatste oefening voor de examenopdracht die je in les 7 krijgt.

## Deel 1: De robot besturen met de afstandsbediening

:::{image} ../images/afstandsbediening.png
:alt: De infrarood-afstandsbediening
:width: 150px
:align: right
:::

Op de pico-robot zit een infrarood-ontvanger (IR-ontvanger) op pin GP7. Daarmee kan de robot de knoppen van de afstandsbediening ontvangen. Je bestuurt de robot met deze afstandsbediening: hij heeft de cijfers 0 tot en met 9 en nog een aantal andere knoppen.

:::{dropdown} Hoe werkt het? Een afstandsbediening met infrarood
:color: info

Als je een knop indrukt, knippert de LED voorin de afstandsbediening heel snel met infrarood licht. Dat licht is voor mensen onzichtbaar, net als bij de trackingsensoren uit les 5. Je kunt het wel zien met de camera van je telefoon.

Het knipperen is een code van 32 bits (enen en nullen): een kort stukje licht met een korte pauze is een 0, met een lange pauze een 1. In die code zit het nummer van de knop. De IR-ontvanger op de robot vangt het licht op, en `Ir.Getir()` uit `pico_car` zet de bits om in het knopnummer.

* Is er een knop ingedrukt, dan geeft `Getir()` het **nummer** van die knop.
* Is er geen knop ingedrukt, dan geeft `Getir()` **`None`** (niets).

Houd je een knop ingedrukt, dan blijft de afstandsbediening de code herhalen. Zo weet de robot dat de knop nog steeds is ingedrukt.
:::

### Startprogramma: vooruit en achteruit

Met dit startprogramma rijdt de robot vooruit zolang je de ene knop ingedrukt houdt, en achteruit met de andere knop. Laat je los, dan stopt de robot. In de volgende opdrachten breid je dit programma zelf uit.

```python
import time
from pico_car import pico_car, ir

# Maak een Motor-object en een IR-object aan
Motor = pico_car()
Ir = ir()

# Knopnummers van de afstandsbediening
VOORUIT = 1
ACHTERUIT = 9

while True:
    # Lees welke knop is ingedrukt (None = geen knop)
    knop = Ir.Getir()

    if knop == VOORUIT:
        Motor.Car_Run(150, 150)
    elif knop == ACHTERUIT:
        Motor.Car_Back(150, 150)
    elif knop == None:
        Motor.Car_Stop()

    # Kort wachten, zodat de robot geen knop mist
    time.sleep(0.01)
```

:::{note}
De robot gaat rijden!!! Zet de robot op de grond of houd hem vast. Richt de afstandsbediening op de voorkant van de robot.
:::

:::{attention}
Gebruik in deze lus geen lange `time.sleep()`, zoals `time.sleep(1)`. Zolang de robot wacht, kijkt hij niet naar de afstandsbediening en mist hij je knoppen.
:::

### Opdracht 1: Knoppen ontdekken
Werkt het startprogramma niet met de knoppen die je verwacht? Dan heeft jouw afstandsbediening andere nummers. Zoek ze uit met dit programma:

```python
import time
from pico_car import ir

Ir = ir()

while True:
    knop = Ir.Getir()
    if knop != None:
        print("knop:", knop)
    time.sleep(0.01)
```

Druk op alle knoppen en schrijf in een tabel op welk nummer bij welke knop hoort. Pas zo nodig `VOORUIT` en `ACHTERUIT` in het startprogramma aan.

### Opdracht 2: Links en rechts
Breid het startprogramma uit, zodat je met twee andere knoppen naar links en naar rechts kunt draaien. Gebruik `Motor.Car_Left(130, 130)` en `Motor.Car_Right(130, 130)`. Maak er net als bij `VOORUIT` en `ACHTERUIT` eerst een naam voor de knop van.

### Opdracht 3: Toeter, lichten en scherm
Geef je robot meer functies met wat je in les 4 hebt geleerd. Kies er minstens twee:
* Een knop laat de robot toeteren met je functie `piep()`.
* De NeoPixels laten zien welke kant de robot op gaat, zoals een richtingaanwijzer.
* Het OLED-scherm toont wat de robot doet: "Vooruit", "Achteruit", "Links", "Rechts" of "Stop".

### Opdracht 4 (Next-level): Slimme besturing
* Maak een knop waarmee je wisselt tussen langzaam en snel rijden. Tip: bewaar de snelheid in een variabele.
* Bouw een veiligheidsrem: de robot weigert vooruit te rijden als de ultrasone sensor (les 5) minder dan 15 cm meet, ook als je de knop indrukt.

## Deel 2: Gebruik een robot-werktuig

### Het werktuig
Er zijn twee werktuigen: een voor de voorkant en een voor de achterkant van de robot. Een werktuig heeft geen eigen motor: de robot verplaatst een voorwerp door te rijden. Je gebruikt je programma met de afstandsbediening uit deel 1 om de robot te besturen.

::::{grid} 2
:::{grid-item-card} Werktuig aan de voorkant
![Werktuig aan de voorkant](../images/werktuig/Pico_w_WerktuigVoor.png)
:::
:::{grid-item-card} Werktuig aan de achterkant
![Werktuig aan de achterkant](../images/werktuig/Pico_w_WerktuigAchter.png)
:::
::::

Je gaat twee voorwerpen verplaatsen:
* een **rechthoekig blokje**
* een **cilinder** (het vat)

De docent wijst aan waar de voorwerpen staan en waar ze naartoe moeten.

### Opdracht 5: Het blokje wegbrengen
Bevestig het werktuig. Rijd met de afstandsbediening naar het blokje, neem het mee met het werktuig en zet het neer op de plek die de docent aanwijst. Rijd daarna weg zonder het blokje om te duwen.

### Opdracht 6: Het vat wegbrengen
Doe nu hetzelfde met het vat. Let goed op wat er gebeurt:
- Wanneer gaat het mis? Bij het oppakken, bij rechtuit rijden, in een bocht of bij het stoppen?
- Wat doet het vat anders dan het blokje?

### Opdracht 7: Bedenk een oplossing
Het vat rolt of glijdt waarschijnlijk uit het werktuig. Bedenk met je groepje hoe je dit kunt oplossen. Denk aan twee soorten oplossingen:
1. **Anders rijden.** Kun je het probleem oplossen met je programma of met de manier waarop je rijdt?
2. **Een ander werktuig.** Hoe zou het werktuig eruit moeten zien om het vat goed vast te houden?

Maak een schets van je beste idee en leg aan de docent uit waarom het werkt. Heb je tijd over? Probeer je idee dan uit, bijvoorbeeld met karton en tape.

:::{dropdown} Hint: waarom rolt een vat weg?
* Een cilinder raakt een vlakke schep maar op één lijn. Er is bijna niets dat hem tegenhoudt als hij opzij wil.
* In een bocht wil het vat rechtdoor blijven gaan. Hoe sneller en scherper de bocht, hoe sterker.
* Remt de robot hard, dan rolt het vat door.

Waar kun je dan aan denken? Bijvoorbeeld aan de snelheid, de manier van draaien en de vorm van de schep.
:::

### Opdracht 8 (Next-level): Automatisch
Laat de robot zonder afstandsbediening werken:
- Duw het blokje of het vat ongeveer 50 cm rechtuit en stop dan.
- Breng een voorwerp langs een zwarte lijn met het lijnvolgen uit les 5 (trackingsensoren, opdracht 2).
- Laat de robot met de ultrasone sensor stoppen en `piep()` geven als er iets in de weg staat. Controleer of het werktuig de sensor niet blokkeert.

:::{tip}
Dit lijkt op de examenopdracht die je in les 7 krijgt. Wat je hier leert over het werktuig, kun je daar gebruiken.
:::
