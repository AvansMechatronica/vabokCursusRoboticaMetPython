# Les 4: Programmeren van actoren

:::{note}
De presentatie van deze les: {download}`Les 4 – presentatie (PDF) <../presentaties/les4.pdf>`
:::

Een actor is een apparaat dat signalen van een computer of microcontroller omzet in fysieke acties, zoals beweging of lichtsignalen af te geven. Op de pico-robot zijn verschillende actoren aanwezig die je kunt programmeren om je robot te laten bewegen en reageren op de omgeving.

## De microcontroller: de Raspberry Pi Pico 2

Het brein van de pico-robot is een **Raspberry Pi Pico 2**. Dat is een *microcontroller*: een complete kleine computer op één chip (de RP2350). Hij bestaat uit drie delen:

| Onderdeel | Op de Pico 2 | Wat doet het? |
|---|---|---|
| **CPU** (processor) | 2 rekenkernen, 150 MHz | Voert je programma regel voor regel uit, ruim 100 miljoen stappen per seconde. |
| **RAM** (werkgeheugen) | 520 kB | Bewaart je variabelen terwijl het programma draait. Leeg na uitzetten. |
| **Flash** (opslag) | 4 MB | Bewaart bestanden, ook zonder stroom: MicroPython, `pico_car.py` en `main.py`. |
| **I/O-pinnen** | GP0 t/m GP28 | De pootjes waarmee de chip met de buitenwereld praat: aan/uit, PWM, ADC en I2C. |

Aan die pinnen zitten de sensoren (input, les 5) en de actoren (output, deze les). Elk robotprogramma doet steeds hetzelfde rondje: **input lezen → beslissen → output sturen**.

![Pinout van de Raspberry Pi Pico](../images/pico-pinout.png)

| Onderdeel | Pin(nen) | Soort |
|---|---|---|
| Ultrasone sensor | GP0 (Trig), GP1 (Echo) | input |
| Trackingsensoren | GP2 – GP5 | input |
| Lichtsensoren | GP26, GP27 (ADC) | input |
| NeoPixels | GP6 | output |
| Motoren | GP10 – GP13 (PWM) | output |
| OLED-display | GP14 (SDA), GP15 (SCL), I2C | output |
| Buzzer | GP22 (PWM) | output |
| LED | GP25 | output |

### Programmeren via USB
Op de Pico staat **MicroPython**: een programma (firmware) dat Python-regels begrijpt en uitvoert. Thonny op je laptop stuurt je code als tekst via de USB-kabel naar de Pico; dezelfde kabel geeft ook stroom.
* **Run (F5)**: de code komt in het RAM en wordt meteen uitgevoerd. Wat je met `print()` afdrukt, gaat via USB terug naar de Shell in Thonny.
* **Opslaan op de Pico**: het bestand komt in het flashgeheugen. Een bestand met de naam `main.py` start automatisch bij het aanzetten, ook op batterijen zonder laptop.

## Motoren

De pico-robot heeft twee motoren die de wielen aandrijven. Je kunt deze motoren programmeren om vooruit, achteruit, links of rechts te bewegen. Hier is een voorbeeld van hoe je de motoren kunt aansturen:

```python
# Importeer de pico_car-bibliotheek
from pico_car import pico_car
import time

# Maak een Motor-object aan
Motor = pico_car()

print("Robot start met bewegen!")

# Auto vooruit, parameter (snelheid linkermotor, snelheid rechtermotor)
# Snelheid kan tussen 0-255 zijn
Motor.Car_Run(255, 255)

# Wacht 5 seconden
time.sleep(5)

# Stop de auto
Motor.Car_Stop()

print("Robot gestopt!")
```

De uitleg van dit Python-programma vind je in de [Motor Code Uitleg](les3_eerste_robot_programma.md).

:::{note}
De robot gaat rijden!!! Plaats de robot op een open oppervlak voordat je dit programma uitvoert, of houd de robot vast terwijl je het programma uitvoert.
:::

:::{dropdown} Hoe werkt het? Snelheid met PWM en richting met een H-brug
:color: info

**PWM (pulsbreedtemodulatie).** Een pin van de Pico kan alleen aan (3,3 V) of uit (0 V). Om een motor half zo snel te laten draaien, zet de Pico de motor heel snel aan en uit: 1000 keer per seconde (1000 Hz). Het deel van de tijd dat het signaal aan is, heet de *duty cycle*.

| Snelheid in `Car_Run` | Duty cycle | Effect |
|---|---|---|
| 0 | 0 % | motor staat stil |
| 128 | ±50 % | ongeveer halve snelheid |
| 255 | 100 % | volle snelheid |

De motor is te traag om elk pulsje te volgen en reageert op het gemiddelde: hoe langer aan, hoe sneller.

**H-brug.** De pin zelf levert te weinig stroom voor een motor. Daarom zit er een motordriver (H-brug) tussen: vier schakelaars rond de motor. Zijn de ene twee schakelaars dicht, dan loopt de stroom van links naar rechts door de motor en draait hij vooruit. Zijn de andere twee dicht, dan loopt de stroom andersom en draait hij achteruit. Elke motor heeft daarom twee pinnen (GP10 – GP13): één pin krijgt het PWM-signaal, de andere blijft uit. Welke van de twee bepaalt de richting.
:::

### Opwarmer (±5 minuten)
De motoren ken je al uit les 3. Schrijf kort een programma dat de robot:
* 3 seconden vooruit laat rijden
* 2 seconden een bocht naar rechts laat maken (door de linker motor sneller te laten draaien dan de rechter)
* laat stoppen

Je kunt ook je programma van les 3, opdracht 1 gebruiken. Dit motorprogramma breid je in de volgende opdrachten uit met de LED, het display en de buzzer.


## LED
Op de pico-robot is ook een lampje aanwezig. We noemen zo'n lampje een LED (Light Emitting Diode). Je kunt deze LED aan- en uitzetten met je programma. Hier is een voorbeeld:

```python
import machine 
import time 
led_onboard = machine.Pin(25, machine.Pin.OUT)

while True: 
    # Zet de LED aan
    led_onboard.value(1) 
    # Wacht 1 seconde
    time.sleep(1) 
    # Zet de LED uit
    led_onboard.value(0) 
    # Wacht 1 seconde
    time.sleep(1)
```

:::{dropdown} Hoe werkt het? Een LED aan- en uitzetten
:color: info

`Pin(25, Pin.OUT)` maakt van GP25 een uitgang. Met `value(1)` zet de Pico 3,3 V op de pin en loopt er stroom door de LED, die dan licht geeft. Met `value(0)` is de pin 0 V en is de LED uit. Een weerstand in serie begrenst de stroom, zodat de LED niet doorbrandt.

Een LED is een *diode*: de stroom kan er maar in één richting door. Daarom heeft een losse LED een lang (+) en een kort (−) pootje.
:::

De uitleg van dit Python-programma vind je in de [LED Code Uitleg](les4_uitleg_led.md).

### Opdracht
Breid het programma van de motoren uit door de LED aan te zetten wanneer de robot vooruit rijdt en uit te zetten wanneer de robot stopt.

## Display
Op de pico-robot zit ook een klein schermpje, een OLED-display. OLED staat voor "Organic Light Emitting Diode". Je kent misschien de term wel van de OLED-tv, deze werkt volgens hetzelfde principe. Je kunt hier tekst en eenvoudige afbeeldingen op weergeven. Hier is een voorbeeld van hoe je het OLED-display kunt gebruiken:

```python
from machine import Pin, I2C
from pico_car import SSD1306_I2C
import time

# Stel de I2C-pinnen in
i2c = I2C(1, scl=Pin(15), sda=Pin(14), freq=100000)
# Initialiseer OLED
oled = SSD1306_I2C(128, 32, i2c)
# Toon "Hello" op OLED op positie 0,0
oled.text("Hello", 0, 0)
oled.show()
oled.fill(0)
time.sleep(1)
# Toon "World" op OLED op positie 0,10
oled.text("World", 0, 10)
oled.show()
oled.fill(0)
time.sleep(1)
# Toon pixel op positie 100,30
oled.pixel(100, 30, 1)
oled.show()
oled.fill(0)
time.sleep(1)
```

:::{dropdown} Hoe werkt het? Het display praat via I2C
:color: info

Het OLED-scherm heeft 128 × 64 pixels en is aangesloten via **I2C**: een bus met maar twee draden.
* **SCL** (GP15) is de klok: bij elke tik wordt één bit verstuurd.
* **SDA** (GP14) is de datalijn: de bits zelf, 0 of 1.

Elk apparaat op de bus heeft een adres; het display luistert naar adres `0x3C`. Daardoor kunnen meerdere apparaten dezelfde twee draden delen.

`oled.text()` en `oled.pixel()` tekenen eerst alleen in het werkgeheugen van de Pico (het *framebuffer*). Pas `oled.show()` stuurt het hele beeld via I2C naar het scherm. Vergeet je `show()`, dan zie je dus niets.
:::

De uitleg van dit Python-programma vind je in de [Display Code Uitleg](les4_uitleg_display.md).

### Opdracht
Programmeer een programma dat de tekst "Pico Robot" op het OLED-display toont wanneer de robot vooruit rijdt en "Stopped" wanneer de robot stopt. 

## Buzzer
De pico-robot heeft ook een buzzer, een klein apparaatje dat geluid kan maken. Je kunt deze buzzer gebruiken om geluidssignalen te geven. We beginnen met een eenvoudig piepje:

```python
from machine import Pin, PWM
import time

# Stel de buzzerpin in
BZ = PWM(Pin(22))

def piep():
    BZ.freq(1000)        # toonhoogte: 1000 Hz
    BZ.duty_u16(500)     # geluid aan
    time.sleep(0.2)      # 0,2 seconde wachten
    BZ.duty_u16(0)       # geluid uit

piep()
time.sleep(1)
piep()
```

### Nieuw: een eigen functie met `def`
Met `def piep():` maak je een eigen **functie**: een stukje code met een naam. De regels die ingesprongen onder `def` staan, worden pas uitgevoerd als je de functie **aanroept** met `piep()`. Zo kun je hetzelfde piepje zo vaak gebruiken als je wilt, zonder de code steeds opnieuw te typen.

:::{note}
Vergeet `BZ.duty_u16(0)` niet, anders blijft de buzzer piepen.
:::

:::{dropdown} Hoe werkt het? Geluid maken met de buzzer
:color: info

Geluid is lucht die heen en weer trilt. De buzzer bevat een plaatje dat meetrilt met een PWM-signaal op GP22.
* `BZ.freq(1000)` bepaalt hoe vaak per seconde het plaatje trilt: **1000 Hz**. Een hogere frequentie geeft een hogere toon (440 Hz is de noot A).
* `BZ.duty_u16(500)` zet het geluid aan. `BZ.duty_u16(0)` betekent dat het signaal altijd uit is: het plaatje trilt niet en de buzzer is stil.

Bij de motor bepaalt de duty cycle de snelheid. Bij de buzzer is vooral de frequentie belangrijk: die bepaalt de toonhoogte.
:::

### Opdracht
Breid je motorprogramma uit: laat de robot een piepje geven met je functie `piep()` wanneer hij gaat rijden en wanneer hij stopt.

### Extra: een liedje afspelen
Wil je meer? Met een lijst van tonen (zie les 2b, "Eén item uit een lijst halen") kun je een heel liedje afspelen:

```python
from machine import Pin, PWM
import time
# Stel de buzzerpin in
BZ = PWM(Pin(22))
BZ.freq(1000)
# Initialiseer muziek
CM = [0, 330, 350, 393, 441, 495, 556, 624] 
song = [CM[1],CM[1],CM[5],CM[5],CM[6],CM[6],CM[5],CM[4],CM[4],CM[3],CM[3],CM[2],CM[2],CM[1],]
beat = [ 0.5,0.5,0.5,0.5,0.5,0.5,1,0.5,0.5,0.5,0.5,0.5,0.5,1,]
# Muziekfunctie   
def music():
        print('Speelt liedje ...')
        for i in range(len(song)):
            BZ.duty_u16(500)
            BZ.freq(song[i])
            time.sleep(beat[i]) 
            BZ.duty_u16(0)
            time.sleep(0.01) 
# Speel muziek   
music()
print("Einde")
```
De uitleg van dit Python-programma vind je in de [Buzzer Code Uitleg](les4_uitleg_buzzer.md).

### Extra opdracht
Maak een eigen functie, bijvoorbeeld `sirene()` of `toeter()`, en gebruik die in je motorprogramma.

### Next Level: NeoPixels
De pico-robot heeft ook een rijtje van 8 kleine 3 kleuren-leds, ook wel NeoPixels genoemd. Deze kleuren leds zitten aan de onderkant van de robot. Deze kunnen in verschillende kleuren oplichten. Hier is een voorbeeld van hoe je de NeoPixels kunt aansturen:

```python
import time
from pico_car import ws2812b

num_leds = 8  # Aantal NeoPixels
# Pin waar NeoPixels zijn aangesloten
pixels = ws2812b(num_leds, 0)
# Zet alle leds aan
pixels.fill(10,10,10)
pixels.show()
# Lopend lichteffect
while True:
    for i in range(num_leds):
        for j in range(num_leds):
            #pixel_nummer, rood, groen, blauw
            pixels.set_pixel(j,abs(i+j)%10,abs(i-(j+3))%10,abs(i-(j+6))%10)
        pixels.show()
        time.sleep(0.05)
```
De uitleg van dit Python-programma vind je in de [NeoPixel Code Uitleg](les4_uitleg_neopixel.md).

:::{dropdown} Hoe werkt het? Hoe maken NeoPixels kleuren?
:color: info

Elke NeoPixel bevat drie kleine LED's (rood, groen en blauw) en een eigen chipje. Door de drie kleuren te mengen maak je elke kleur: rood + groen = geel, alle drie vol = wit. Elke kleur heeft een waarde van 0 tot 255, bijvoorbeeld `(255, 0, 0)` voor rood.

Alle acht NeoPixels hangen achter elkaar aan **één draad** (GP6). De Pico stuurt een lange reeks bits: de eerste NeoPixel houdt de eerste 24 bits (3 kleuren × 8 bits) voor zichzelf en geeft de rest door aan de volgende. Pas bij `show()` gaat die reeks de draad op.
:::

