# Les 3: Bouw en programmeer je eerste robot

:::{note}
De presentatie van deze les: {download}`Les 3 – presentatie (PDF) <../presentaties/les3.pdf>`
:::

Welkom bij les 3! Dit wordt een spannende les waarin je je eigen robot gaat bouwen en programmeren. Je gaat de Pico-robot in elkaar zetten, de software installeren en je eerste programma schrijven waarmee de robot kan bewegen.

## Leerdoelen

Aan het einde van deze les kun je:
- De Pico-robot correct in elkaar zetten
- Thonny IDE installeren en gebruiken
- Een eenvoudig programma schrijven om de robot te besturen
- Code uploaden naar de Raspberry Pi Pico
- De robot testen en debuggen

## Wat is de Pico-robot?

De **Pico-robot** is een klein robotvoertuig dat wordt aangestuurd door een **Raspberry Pi Pico** microcontroller. Dit is een klein computertje dat speciaal is ontworpen om apparaten aan te sturen.

**De robot heeft:**
- **Motoren** - om te kunnen rijden
- **Wielen** - voor beweging
- **Sensoren** - om de omgeving waar te nemen (zoals ultrasone sensor, lijnvolg sensoren)
- **LEDs** - voor visuele feedback
- **Buzzer** - voor geluid
- **Batterijen** - voor stroomvoorziening
- **Raspberry Pi Pico** - het "brein" van de robot

![image](../images/pico-robot.png)

## Stap 1: Bouwen van de Pico-robot

### Bouwstappen
[Bekijk de bouwstappen hier](les3_bouwstappen.md)

**De Raspberry Pi wordt door je docent geprogrammeerd met de benodigde firmware. Je kunt deze stap dus overslaan!**


### Onderdelen herkennen - Opdracht

Bekijk je robot goed en beantwoord de volgende vragen:
1. Waar zitten de motoren?
2. Welke sensor zit aan de voorkant?
3. Waar zit de Raspberry Pi Pico?
4. Hoeveel wielen heeft de robot in totaal?
5. Waar komen de batterijen?

## Stap 2: Thonny software installeren

**Thonny** is een IDE (Integrated Development Environment) speciaal ontworpen voor Python. Het is perfect voor beginners omdat het eenvoudig en overzichtelijk is.

### Installatie op Windows

**Stap 2.1:** Download Thonny
- Ga naar [https://thonny.org](https://thonny.org)
- Klik op de grote groene knop **"Windows"**
- Het bestand wordt gedownload (thonny-x.x.x.exe)

**Stap 2.2:** Installeer Thonny
- Dubbelklik op het gedownloade bestand
- Klik op **"Install for all users"** (aanbevolen)
- Klik op **"Next"** en volg de instructies
- Klik op **"Finish"** wanneer de installatie klaar is

**Stap 2.3:** Start Thonny
- Open Thonny via het Start menu
- Bij de eerste keer opstarten wordt gevraagd om een taal te kiezen
- Kies **"Nederlands"** of **"English"** (naar jouw voorkeur)

### Thonny configureren voor MicroPython
**Stap 2.4:** Verbinden met de Raspberry Pi Pico
- Sluit de Raspberry Pi Pico aan op je computer via een USB-kabel

**Stap 2.5:** Controleer de verbinding

- In Thonny: klik rechtsonder en kies **"MicroPython (Raspberry Pi Pico)"**
- In het onderste venster (Shell) zou je nu moeten zien: `>>>`
- Dit betekent dat de verbinding werkt! ✓

**Test de verbinding:**
```python
>>> print("Hello, Robot!")
Hello, Robot!
```

Typ dit in de Shell en druk op Enter. Zie je "Hello, Robot!"? Dan werkt alles!

Hieronder kun je zien hoe het er op je scherm uitziet.
![imgage](../images/thony_hello_world.png)

## Stap 3: De pico_car bibliotheek installeren

De robot gebruikt een speciale bibliotheek genaamd `pico_car`. Deze bevat alle functies om de robot aan te sturen. Deze bibliotheek is al door je docent op de Raspberry Pi Pico gezet. Je kunt deze stap dus overslaan!


## Stap 4: Je eerste programma voor de robot schrijven

Nu gaat het gebeuren - we gaan de robot laten bewegen!

### Wat doet dit programma?

We schrijven een eenvoudig programma dat:
1. De robot 5 seconden vooruit laat rijden
2. Vervolgens de robot stopt

### Code schrijven

**Stap 4.1:** Open een nieuw bestand in Thonny
- Klik op **"File"** → **"New"**
- Je ziet nu een leeg code-venster

**Stap 4.2:** Type de volgende code over:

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
De uitleg van dit programma kun je vinden in de [Eerste Robot Programma Code Uitleg](les3_eerste_robot_programma.md).

**Stap 4.3:** Bewaar het programma
- Klik op **"File"** → **"Save as..."**
- Kies **"Raspberry Pi Pico"** (niet je computer!)
- Geef het bestand een naam: `test_vooruit.py`
- Klik op **"OK"**

## Stap 5: Het programma uploaden naar de robot

Het programma staat nu op de Pico, maar draait nog niet automatisch.

:::{danger}
⚠️ **Test de robot veilig**
  * Zet de robot op een vlakke, ruime plek, uit de buurt van tafelranden, trappen en andere obstakels.
  * Test de robot bij voorkeur op de grond.
  * Houd vingers, haren en losse kleding uit de buurt van de wielen en motoren. 
  * Zorg dat mensen en huisdieren uit de buurt blijven en dat er geen kabels op de rijroute liggen.
  * Begin met een lage snelheid en een korte test. Stop het programma of zet de schakelaar uit als de robot onverwacht beweegt.
  * Gebruik een USB-verlengkabel

:::

:::{warning}
Wees zuinig op je robot. Hij zal slechts 1 keer verstrekt worden. Raakt je robot beschadigd dan zul je met een andere student samen 1 robot moeten delen.
:::

### Optie A: Direct uitvoeren (voor testen)

**Stap 5.1:** Zorg dat de robot klaar is
- ⚠️ **Plaats de robot op een open plek** 
- Leg de robot op de grond of op een grote tafel
- Plaats de batterijen in de batterijhouder
- Zet de schakelaar op **"ON"**

**Stap 5.2:** Voer het programma uit
- In Thonny: klik op de groene **"Play"** knop (▶) of druk op **F5**
- De robot zal nu 5 seconden vooruit rijden en dan stoppen!

### Optie B: Automatisch opstarten

Als je wilt dat het programma automatisch start wanneer je de robot aanzet:

**Stap 5.3:** Hernoem naar main.py
- Het bestand moet `main.py` heten
- De Pico voert automatisch `main.py` uit bij het opstarten
- Klik op **"File"** → **"Save as..."**
- Kies **"Raspberry Pi Pico"**
- Noem het bestand: `main.py`

**Let op:** Er kan maar één `main.py` zijn op de Pico!

## Stap 6: De robot voor de eerste keer testen

### Veiligheidscheck voor het testen!

⚠️ **BELANGRIJK - Lees dit voordat je de robot test:**
- ✓ Test de robot NIET op een tafel zonder beveiliging
- ✓ Houd de robot vast als je voor het eerst test
- ✓ Zorg dat er geen obstakels in de weg staan
- ✓ Houd je handen uit de buurt van de wielen
- ✓ Test op de grond of op een grote, lege tafel

### Test 1: Basistest

**Stap 6.1:** Eerste testrun
- Zet de robot op de grond
- Zet de schakelaar op ON
- Druk op de Play knop in Thonny (of reset de Pico als je main.py hebt)
- **Observeer:** Rijdt de robot vooruit? Hoeveel seconden?

**Mogelijke problemen:**

❌ **De robot beweegt niet**
- Controleer: Staan de batterijen erin en is de schakelaar op ON?
- Controleer: Zijn de motor kabels goed aangesloten?
- Controleer: Staat de USB-kabel nog aangesloten? (Voor testen is dit nodig)

❌ **De robot rijdt achteruit in plaats van vooruit**
- De motoren zijn verkeerd aangesloten
- Wissel de draadjes van beide motoren om (+ en - omdraaien)

❌ **De robot draait in een cirkel**
- Eén motor loopt sneller dan de andere
- Dit is normaal! We kunnen dit in de code corrigeren

❌ **Foutmelding in Thonny**
- Lees de foutmelding goed
- Controleer in Thonny (**Weergave → Bestanden**) of `pico_car.py` op de Pico staat. Staat hij er niet? Vraag de docent
- Controleer of je code exact hetzelfde is als het voorbeeld

### Test 2: Snelheid aanpassen

Nu gaan we experimenteren met verschillende snelheden!

**Test 2a:** Langzamer rijden
```python
from pico_car import pico_car
import time

Motor = pico_car()

# Probeer verschillende snelheden
Motor.Car_Run(100, 100)  # Halve snelheid
time.sleep(5)
Motor.Car_Stop()
```

**Test 2b:** Verschillende snelheden per motor
```python
from pico_car import pico_car
import time

Motor = pico_car()

# Links sneller dan rechts - de robot draait naar rechts
Motor.Car_Run(200, 100)
time.sleep(3)
Motor.Car_Stop()
```

**Vraag:** Wat gebeurt er als de linker motor sneller draait dan de rechter motor?

### Test 3: Verschillende bewegingen

De `pico_car` bibliotheek heeft meer functies dan alleen vooruit rijden!

**Beschikbare functies:**

| Functie | Wat doet het? |
|---------|---------------|
| `Motor.Car_Run(links, rechts)` | Beide motoren vooruit |
| `Motor.Car_Back(links, rechts)` | Beide motoren achteruit |
| `Motor.Car_Left(links, rechts)` | Draai naar links |
| `Motor.Car_Right(links, rechts)` | Draai naar rechts |
| `Motor.Car_Stop()` | Stop beide motoren |

## Opdrachten

Werk de opdrachten op volgorde door: ze worden steeds een stukje moeilijker.

### Opdracht 1: Basis bewegingen
Schrijf programma's voor de volgende bewegingen:
- **A)** Rij 3 seconden vooruit, stop, rij 3 seconden achteruit
- **B)** Rij 2 seconden vooruit, draai 1 seconde naar links, rij 2 seconden vooruit
- **C)** Maak een "zigzag" beweging

### Opdracht 2: Snelheid experimenteren
- **A)** Rij met 3 verschillende snelheden (langzaam, gemiddeld, snel)
- **B)** Vind de minimale snelheid waarbij de robot nog beweegt

### Opdracht 3: Patronen maken

**A)** Maak een vierkant. Hiervoor gebruik je een for-loop uit les 2b:
```python
from pico_car import pico_car
import time

Motor = pico_car()

# Herhaal 4 keer (voor 4 zijden van het vierkant)
for i in range(4):
    # Rij vooruit
    Motor.Car_Run(200, 200)
    time.sleep(1)
    
    # Draai 90 graden naar rechts
    Motor.Car_Right(200, 200)
    time.sleep(0.5)  # Experimenteer met deze tijd!

# Stop
Motor.Car_Stop()
```

**B)** Programmeer de robot om een driehoek te rijden

**C)** Maak een dans-programma:
```python
from pico_car import pico_car
import time

Motor = pico_car()

# Vooruit
Motor.Car_Run(255, 255)
time.sleep(1)

# Achteruit
Motor.Car_Back(255, 255)
time.sleep(1)

# Spin naar links
Motor.Car_Left(255, 255)
time.sleep(0.5)

# Spin naar rechts
Motor.Car_Right(255, 255)
time.sleep(0.5)

# Stop
Motor.Car_Stop()

print("Dans afgelopen!")
```

**D)** Maak een "obstakelvermijding" patroon: vooruit, links, vooruit, rechts, vooruit

**E)** Programmeer de robot om een achtje (∞) te rijden

### Opdracht 4: Uitdaging!
Programmeer de robot om:
1. 2 seconden vooruit te rijden
2. Een volledige draai te maken (360 graden)
3. Terug te rijden naar het beginpunt

:::{tip} Experimenteer met de tijd voor de draai. Begin met 1 seconde en pas aan totdat het precies een volledige draai is.
:::

## Troubleshooting: Veelvoorkomende problemen

### Probleem 1: Robot rijdt niet recht
**Oorzaak:** Motoren lopen niet exact dezelfde snelheid
**Oplossing:** Pas de snelheden aan in je code
```python
# Als robot naar links trekt:
Motor.Car_Run(220, 255)  # Linkermotor iets langzamer

# Als robot naar rechts trekt:
Motor.Car_Run(255, 220)  # Rechtermotor iets langzamer
```

### Probleem 2: Robot reageert traag
**Oorzaak:** Batterijen bijna leeg
**Oplossing:** Vervang de batterijen door nieuwe

### Probleem 3: ImportError: no module named 'pico_car'
**Oorzaak:** De bibliotheek is niet geüpload naar de Pico
**Oplossing:** Controleer of je `pico_car` met kleine letters schrijft. Staat `pico_car.py` niet meer op de Pico? Vraag de docent om hem terug te zetten

### Probleem 4: Robot stopt niet
**Oorzaak:** `Motor.Car_Stop()` wordt niet aangeroepen
**Oplossing:** Voeg altijd een stop commando toe aan het einde van je programma

### Probleem 5: Code werkt niet na reset
**Oorzaak:** Het programma heet niet `main.py`
**Oplossing:** Sla je programma op als `main.py` op de Pico

## Tips voor succesvol programmeren

💡 **Tip 1:** Test kleine stapjes
- Schrijf niet alle code in één keer
- Test elke beweging apart
- Voeg dan pas de volgende beweging toe

💡 **Tip 2:** Gebruik comments
```python
# Dit is een comment - uitleg voor jezelf en anderen
Motor.Car_Run(255, 255)  # Start motoren op volle snelheid
```

💡 **Tip 3:** Experimenteer met tijden
- `time.sleep()` is vaak anders dan je verwacht
- Test verschillende waarden om te zien wat werkt

💡 **Tip 4:** Houd een logboek bij
- Noteer welke snelheden goed werken
- Noteer hoelang een draai duurt
- Dit helpt bij latere programma's

💡 **Tip 5:** Batterijen controleren
- Zwakke batterijen = traag rijden
- Test altijd met volle batterijen

## Samenvatting

In deze les heb je:
- ✅ De Pico-robot in elkaar gezet
- ✅ Thonny IDE geïnstalleerd en geconfigureerd
- ✅ Thonny verbonden met de Raspberry Pi Pico
- ✅ Een programma opgeslagen op de Pico
- ✅ Je eerste robotprogramma geschreven
- ✅ De robot laten bewegen met verschillende snelheden
- ✅ Verschillende bewegingspatronen geprogrammeerd

**Je hebt nu de basis om je robot te programmeren!**

## Extra uitdagingen (voor thuis)

**Uitdaging A:** Parkeer-programma
Programmeer de robot om:
- Vooruit te rijden tot een "parkeerplek"
- Achteruit in te parkeren
- Precies recht te staan

**Uitdaging B:** Race-circuit
- Maak een parcours met tape op de grond
- Programmeer de robot om het parcours te volgen
- Meet hoelang het duurt

**Uitdaging C:** Hindernisbaan
- Zet wat hindernissen neer (bekers, boeken)
- Programmeer een route eromheen
- Probeer zo snel mogelijk te zijn

## Volgende les

In de volgende les (les 4) gaan we verder met de actoren van de robot:
- Motoren nauwkeuriger aansturen
- De LED aan- en uitzetten
- Tekst tonen op het OLED-display
- Geluid maken met de buzzer en je eigen functies schrijven

In les 5 leer je daarna sensoren uitlezen, zodat de robot kan reageren op zijn omgeving.

## Veelgestelde vragen (FAQ)
### Hoe kan ik de Python-bestanden op de Pico-robot bekijken?

- Open in Thonny de bestandsverkenner via **Weergave → Bestanden**.
- In de bestandsverkenner zie je de bestanden op je computer en op de Pico.
![image](../images/delete_main.py.png)

### Waarom werkt de Pico-robot niet meer als ik de USB-verbinding losmaak en de robot opnieuw opstart?

- De Pico bewaart bestanden ook als de stroom uitvalt. Zonder USB moet de robot wel stroom krijgen van de batterijen: controleer of ze goed geplaatst zijn en zet de schakelaar op **ON**.
- Een programma start vanzelf als het op de Pico is opgeslagen met de naam `main.py`. Sla het bestand in Thonny op met **Bestand → Opslaan als... → Raspberry Pi Pico** en geef het de naam `main.py`. Een bestand met een andere naam start niet automatisch; voer dat uit vanuit Thonny.
- Koppel de USB-kabel los en start de robot opnieuw op. Controleer in Thonny of `main.py` op de Pico staat en de juiste code bevat.

### Hoe kan ik `main.py` op de Pico-robot verwijderen?

- Open in Thonny de bestandsverkenner via **Weergave → Bestanden**. Selecteer `main.py`, klik met de rechtermuisknop en kies **Verwijderen**.

![image](../images/delete_main.py.png)

:::{warning}
Verwijder nooit het `pico_car.py` bestand. Dit bestand bevat de bibliotheek met de basis functies om de Pico-robot aan te sturen.
:::