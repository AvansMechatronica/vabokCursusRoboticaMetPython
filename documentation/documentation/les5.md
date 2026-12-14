# Les 5: Programmeren van sensoren

:::{note}
De presentatie van deze les: {download}`Les 5 – presentatie (PDF) <../presentaties/les5.pdf>`
:::

Een sensor is een apparaat dat fysieke grootheden uit de omgeving meet en deze omzet in signalen die door een computer of microcontroller kunnen worden verwerkt.

Op de pico-robot zijn verschillende sensoren aanwezig die gebruikt kunnen worden om de omgeving te detecteren. In deze les leer je hoe je deze sensoren kunt programmeren en gebruiken in je robotprojecten.

## Herhaling: de Pico leest sensoren
In les 4 heb je gezien dat de **Raspberry Pi Pico 2** een microcontroller is: een CPU (2 kernen, 150 MHz), werkgeheugen (RAM, 520 kB), opslag (flash, 4 MB) en I/O-pinnen. Vandaag gebruiken we die pinnen als **ingang**. Een pin kan op drie manieren input lezen:

| Manier | Wat leest de Pico? | Sensor | Pinnen |
|---|---|---|---|
| **Digitaal** | alleen 0 of 1 | trackingsensoren | GP2 – GP5 |
| **ADC** (analoog) | een spanning van 0 – 3,3 V als getal van 0 tot 65535 | lichtsensoren | GP26, GP27 |
| **Tijd meten** | hoe lang een puls duurt | ultrasone sensor | GP0 (Trig), GP1 (Echo) |

Een **digitaal** signaal kent maar twee waarden: aan (1) of uit (0). Een **analoog** signaal kan alle waarden ertussen hebben, zoals de hoeveelheid licht. De ADC (Analog to Digital Converter) meet die spanning en maakt er een getal van: 0 V wordt 0, 3,3 V wordt 65535.

Zie ook de [pinout van de Pico in les 4](les4.md).

## Ultrasonische sensor
Een ultrasonische sensor meet de afstand tot een object door geluidsgolven uit te zenden en de tijd te meten die het duurt voordat het geluid terugkeert na het weerkaatsen op het object. Dit maakt het mogelijk om obstakels te detecteren en afstanden te meten, wat handig is voor navigatie en botsingsvermijding. Op de pico-robot is een ultrasonische sensor gemonteerd die kan worden gebruikt om afstanden te meten.
![image](../images/ultrasoonsensor.jpg)

De ultrasonische sensor werkt door het uitzenden van een onhoorbaar ultrasonisch signaal via een zender (transducer). Wanneer dit signaal een object raakt, wordt het teruggekaatst en opgevangen door een ontvanger (receiver). De tijd die het signaal nodig heeft om heen en terug te reizen wordt gemeten, en op basis daarvan kan de afstand tot het object worden berekend.
![inmage](../images/ultrasonic-sensor-working2.gif)
***Bron: [Ultrasonic sensor HC-SR04 with Arduino](https://arnin.in/sensors/ultrasonic-sensor-hc-sr04-with-arduino/?srsltid=AfmBOor5WMsG7SSVyTevzlf4CACYMkjzvcJpYzCU9Wl_XgBbt-MC2_tu)***

```python
import time
from pico_car import ultrasonic

# Initialiseer ultrasone sensor
ultrasonic = ultrasonic()

while True:
    # Lees afstand uit
    distance = ultrasonic.Distance_accurate()
    print("distance is", distance, "cm")
    time.sleep(1)
```
:::{dropdown} Hoe werkt het? Afstand meten met een echo
:color: info

1. De Pico zet de **Trig**-pin (GP0) 10 microseconden aan.
2. De sensor zendt dan 8 korte geluidspulsjes van 40 kHz uit. Dat is te hoog voor mensen om te horen.
3. De **Echo**-pin (GP1) gaat aan en blijft aan totdat het geluid terug is na de weerkaatsing.
4. De Pico meet hoe lang Echo aan was: de tijd **t**.

Geluid gaat met ongeveer 343 m/s door de lucht, en legt de afstand heen én terug af. Daarom:

**afstand = t × 343 m/s ÷ 2**

Voorbeeld: t = 1,2 ms geeft 0,0012 × 343 / 2 = 0,206 m = **20,6 cm**.

`Distance_accurate()` meet 5 keer en neemt het gemiddelde van de middelste metingen, zodat één foute meting weinig uitmaakt. Is er niets binnen bereik, dan geeft de functie `999` terug.
:::

De uitleg van dit Python-programma vind je in de [Ultrasoon Sensor Code Uitleg](les5_uitleg_code_ultrasoon_sensor.md).

### Opdracht 1
Kopieer de bovenstaande code in een eigen bestand (gemaakt in Thonny) en voer deze uit op de pico-robot. Observeer de waarden die worden weergegeven op de console terwijl je voor de sensor een voorwerp (je hand kan ook) houdt op verschillende afstanden van de sensor.
### Opdracht 2
Gebruik de afstandswaarden van de ultrasone sensor om een eenvoudige botsingsvermijdingslogica te implementeren. Bijvoorbeeld: als de afstand kleiner is dan een bepaalde drempel (bijvoorbeeld 20 cm), laat de robot dan stoppen. Je kunt deze code als basis gebruiken:

```python
# Importeer de pico_car-bibliotheek
from pico_car import pico_car
from pico_car import ultrasonic
import time

# Maak een Motor-object aan
Motor = pico_car()
ultrasonic = ultrasonic()

while True:
    # Lees afstand uit
    distance = ultrasonic.Distance_accurate()
    print("distance is", distance, "cm")
    if distance > 20.0:
        # start de motoren
        # TODO: voeg hier de code toe om de robot vooruit te laten rijden
        pass  # vervang pass door je eigen code
    else:
        # stop de motoren
        # TODO: voeg hier de code toe om de robot te laten stoppen
        pass  # vervang pass door je eigen code
    time.sleep(1)
```

### Opdracht 3 (Next-level)
Breid je opdracht 2 uit door de robot een andere richting op te laten draaien wanneer een obstakel wordt gedetecteerd. Bijvoorbeeld: als de afstand kleiner is dan 20 cm, laat de robot dan stoppen en vervolgens naar links of rechts draaien voordat hij weer vooruit gaat.

## Trackingsensoren
Er zijn vier trackingsensoren op de pico-robot. Met deze sensoren kan de robot lijnen op de grond volgen, bijvoorbeeld een zwarte lijn op een witte ondergrond. 

![image](../images/trackingsensors.jpg)

De sensoren werken door het reflecteren van licht: wanneer de sensor boven een donkere lijn staat, wordt minder licht teruggekaatst dan wanneer deze boven een lichte ondergrond staat. Hierdoor kan de robot bepalen of hij zich boven de lijn bevindt of niet. 

Er wordt een bijzonder soort licht gebruikt, infrarood licht, dat voor mensen onzichtbaar is maar wel door de sensoren kan worden gedetecteerd. 

De trackingsensoren geven een digitale waarde terug: `0` (nul) wanneer ze een donkere lijn detecteren (zwart) en `1` (één) wanneer ze een lichte ondergrond detecteren (wit). De trackingsensoren worden gebruikt om op korte afstand een lijn te detecteren en te volgen.

![image](../images/infraroodsensor.gif)

> Zoals al beschreven is het licht niet zichtbaar voor het menselijk oog, maar je kunt het licht wel zien door met de camera van je telefoon naar de sensoren te kijken terwijl ze actief zijn. Je zult een zwak paarsachtig licht zien dat door de infrarood LED's van de sensoren wordt uitgezonden.

:::{attention}
Het licht zal alleen zichtbaar zijn als de batterijen van de robot nog voldoende stroom leveren. Als de batterijen bijna leeg zijn, zal het licht zwakker worden en uiteindelijk niet meer zichtbaar zijn.
:::

:::{hint}
Dit kun je thuis ook doen met een afstandsbediening van een televisie: richt de afstandsbediening op de camera van je telefoon en druk op een knop. Je zult een lichtflits zien op het scherm van je telefoon, wat het infrarode licht van de afstandsbediening is. Zo kun je controleren of de batterijen van de afstandsbediening nog werken!
:::


:::{dropdown} Hoe werkt het? Een lijn zien met infrarood
:color: info

Elke trackingsensor heeft een infrarood-LED en een lichtsensor naast elkaar, die naar de grond kijken.
* **Boven wit** kaatst veel licht terug naar de sensor. De sensor geeft **1**.
* **Boven zwart** wordt het licht opgeslokt en komt er weinig terug. De sensor geeft **0**.

Een chipje op de sensorprint vergelijkt de hoeveelheid licht met een grens en maakt er een digitaal signaal van. Daarom lees je de trackingsensoren met `Pin(..., Pin.IN)` en `value()`, en niet met de ADC.
:::

Hier is een voorbeeldcode om de trackingsensoren uit te lezen en de waarden op de console weer te geven:

```python
from machine import Pin
import time


# Definieer de lijnvolgsensoren, 1-4 van links naar rechts
# Zwart wordt herkend als 0 en wit als 1
# Tracing_1 Tracing_2 Tracing_3 Tracing_4
#    2         3        4          5     
Tracing_1 = Pin(2, Pin.IN)
Tracing_2 = Pin(3, Pin.IN)
Tracing_3 = Pin(4, Pin.IN)
Tracing_4 = Pin(5, Pin.IN)

while True:
    print("T1:", Tracing_1.value(), "T2:", Tracing_2.value(), "T3:", Tracing_3.value(), "T4:", Tracing_4.value())

    time.sleep(0.1)
```

De uitleg van dit Python-programma vind je in de [Trackingsensor Code Uitleg](les5_uitleg_code_trackingsensor.md).

### Opdracht 1
Kopieer de bovenstaande code in een eigen bestand (gemaakt in Thonny) en voer deze uit op de pico-robot. Plaats de robot op een oppervlak met een duidelijke lijn (bijvoorbeeld een zwarte tape op een witte vloer) en observeer de waarden die worden weergegeven op de console terwijl de robot over de lijn beweegt. Kijk ook naar de led's boven op de robot: deze zullen uitgaan wanneer de bijbehorende trackingsensor een donkere lijn detecteert.

### Opdracht 2 (Next-level): Lijn volgen
Laat de robot zelf een zwarte lijn volgen. Gebruik alle vier de sensoren (`Tracing_1` tot en met `Tracing_4`) en de motorfuncties uit les 3. Met de twee middelste sensoren houd je de robot op de lijn; met de buitenste sensoren zie je een scherpe bocht of een dwarse lijn.

| T1 | T2 | T3 | T4 | Wat betekent het? | Wat doet de robot? |
|----|----|----|----|-------------------|--------------------|
| 1 | 0 | 0 | 1 | lijn in het midden | rechtdoor |
| 1 | 0 | 1 | 1 | lijn iets naar links | flauwe bocht naar links |
| 0 | 0 | 1 | 1 | lijn ver naar links | scherpe bocht naar links |
| 1 | 1 | 0 | 1 | lijn iets naar rechts | flauwe bocht naar rechts |
| 1 | 1 | 0 | 0 | lijn ver naar rechts | scherpe bocht naar rechts |
| 0 | 0 | 0 | 0 | dwarse lijn | ? |
| 1 | 1 | 1 | 1 | lijn kwijt | ? |

Bedenk zelf wat de robot moet doen bij de laatste twee regels. Er kunnen ook andere combinaties voorkomen: wat doe je daarmee?

:::{tip}
Rijd langzaam (bijvoorbeeld snelheid 80 tot 120) en gebruik een korte wachttijd, zoals `time.sleep(0.01)`. Lijnvolgen heb je nodig bij de examenopdracht.

Optie: met `Motor.Car_MaxSpeed(...)` begrens je in één keer de snelheid van alle motorfuncties (standaard 128, maximaal 257). Zie de [Pico Car functies](pico_car_functies.md).
:::

## Lichtsensoren (extra)

:::{note}
De lichtsensoren heb je niet nodig voor de examenopdracht. Heb je de opdrachten met de ultrasone sensor en de trackingsensoren af? Ga dan verder met dit deel.
:::

Er zijn twee lichtsensoren op de pico-robot.

::::{grid} 2
:::{grid-item-card} 
![Image](../images/lightsensor1.jpg)
:::
:::{grid-item-card}
![Image](../images/lightsensor2.jpg)
:::
::::

Deze sensoren kunnen de hoeveelheid licht in de omgeving meten. Dit doen ze met behulp van een fotoweerstand die de weerstand verandert afhankelijk van de hoeveelheid licht die erop valt. De gemeten waarden kunnen worden gebruikt om beslissingen te nemen in je robotprogramma, zoals het volgen van een lichtbron of het vermijden van donkere gebieden. De waarden die de lichtsensoren teruggeven liggen tussen 0 (geen licht) en 65535 (veel licht). De waarde van de lichtsensoren kan worden uitgelezen met behulp van de ADC (Analog to Digital Converter) functionaliteit van de microcontroller.

Een ADC is een apparaat dat een analoog signaal (zoals de spanning van een sensor) omzet in een digitaal signaal dat door de microcontroller kan worden verwerkt. In dit geval wordt de analoge spanning van de lichtsensoren omgezet in een digitale waarde tussen 0 en 65535.

Hier is een voorbeeldcode om de lichtsensoren uit te lezen en de waarden op de console weer te geven:

```python
from machine import Pin, ADC
import time

# Light1 -> GP27
# Light2 -> GP26
light1 = ADC(27)
light2 = ADC(26)

while True:
    # Lees waarden uit
    LightS1 = light1.read_u16()
    LightS2 = light2.read_u16()
    print("light1 is", LightS1)
    print("light2 is", LightS2)
    time.sleep(0.5)
```
:::{dropdown} Hoe werkt het? Licht meten met een LDR
:color: info

De lichtsensor is een **LDR** (lichtgevoelige weerstand): hoe meer licht erop valt, hoe lager de weerstand. De LDR staat in serie met een vaste weerstand R tussen 3,3 V en GND. Zo'n schakeling heet een *spanningsdeler*. De spanning op het punt ertussen gaat naar de ADC-pin (GP26 of GP27).

* **Donker**: de LDR heeft een hoge weerstand, er staat weinig spanning op de ADC-pin en `read_u16()` geeft een lage waarde.
* **Licht**: de LDR heeft een lage weerstand, er staat meer spanning op de ADC-pin en de waarde is hoog.

Welke getallen je precies krijgt, hangt af van de weerstanden en het licht in het lokaal. Meet daarom zelf welke waarde "donker" en welke "licht" is, voordat je een grens in je programma kiest.
:::

De uitleg van dit Python-programma vind je in de [Licht Sensor Code Uitleg](les5_uitleg_code_licht_sensor.md).

### Opdracht
Kopieer de bovenstaande code in een eigen bestand (gemaakt in Thonny) en voer deze uit op de pico-robot. Observeer de waarden die worden weergegeven op de console terwijl je de lichtsensoren blootstelt aan verschillende lichtomstandigheden (gebruik de zaklamp van je telefoon als lichtbron om op de sensor te schijnen).
    
