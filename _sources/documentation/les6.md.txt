# Les 6: Gebruik een robot-werktuig

In deze les bevestig je een werktuig, bijvoorbeeld een schep, aan je Pico-robot en oefen je met het verplaatsen van een voorwerp. Je combineert hierbij alles wat je in les 3 tot en met 5 hebt geleerd. Dit is de laatste oefening voor de examenopdracht die je in les 7 krijgt.

## Het werktuig
Met een schep aan de voor- of achterkant van de robot kun je een rond "vat" verplaatsen. Het werktuig heeft geen eigen motor: de robot duwt het vat door te rijden.

![image](../images/werktuig/Afbeelding1.png)

## Opdracht 1: Vat verplaatsen
Bevestig het werktuig en programmeer de robot zo dat hij een vat ongeveer 50 cm rechtuit duwt en daarna stopt.
- Hoe snel kun je rijden zonder dat het vat wegrolt?

## Opdracht 2: Vat langs de lijn
Combineer het werktuig met het lijnvolgen uit les 5 (trackingsensoren, opdracht 2): laat de robot een vat langs een zwarte lijn van het begin naar het einde brengen.

:::{tip}
Rijd langzamer dan zonder vat. In bochten rolt het vat makkelijk weg.
:::

## Opdracht 3 (Next-level): Stoppen bij een obstakel
Laat de robot met de ultrasone sensor (les 5) stoppen als er iets op de lijn staat, en een piepje geven met je functie `piep()` (les 4).
- Controleer of het werktuig de ultrasone sensor niet blokkeert. Meet de sensor de schep in plaats van het obstakel? Zoek dan een oplossing.
