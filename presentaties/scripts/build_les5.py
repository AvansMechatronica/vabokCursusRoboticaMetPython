"""Bouwt de presentatie voor les 5: Programmeren van sensoren.
Gebruik: python build_les5.py <repo-root> <uitvoer.pptx> <screenshot-website.png>"""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "helpers.py"), encoding="utf-8").read())

IMG = ROOT + "/documentation/images/"
IMG_SITE = sys.argv[3]


# ================================================================ techniek: "Hoe werkt het?"-dia's met animaties
BLAUW = RGBColor(0x20, 0x60, 0xE0)


def tech_microcontroller():
    s = new(L_TITLE_ONLY, "Hoe werkt het? De Pico leest sensoren",
            "Herhaling uit les 4 (±3 min), nu vanuit de sensoren bekeken.\n"
            "Klik 1: de Pico 2 is een microcontroller: CPU (2 kernen, 150 MHz), RAM (520 kB, werkgeheugen) en flash (4 MB, bewaart main.py en pico_car.py). "
            "Via de I/O-pinnen praat hij met de buitenwereld.\n"
            "Klik 2: een pin kan op drie manieren input lezen. Digitaal: alleen 0 of 1 (trackingsensoren). "
            "ADC: een spanning van 0 tot 3,3 V wordt een getal van 0 tot 65535 (lichtsensoren). "
            "Tijd meten: hoe lang een puls duurt (ultrasoon, Echo-pin).\n"
            "Klik 3: de sensoren op de robot en hun pinnen.\n"
            "Klik 4: het vaste rondje van elk robotprogramma. Vandaag gaat het om de eerste stap: input lezen.")
    box(s, 0.8, 1.65, 4.8, 4.45, NAVY, radius=0.05)
    text(s, 0.95, 1.72, 4.5, 0.4, "Raspberry Pi Pico 2", size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    pico = [lbox(s, 1.0, 2.25, 4.4, 0.95, RED, "CPU: 2 kernen, 150 MHz\nvoert je programma uit", size=14),
            lbox(s, 1.0, 3.35, 2.15, 1.1, LILAC_T, "RAM  520 kB\nwerkgeheugen", color=NAVY, size=13),
            lbox(s, 3.25, 3.35, 2.15, 1.1, LILAC_T, "Flash  4 MB\nmain.py bewaard", color=NAVY, size=13),
            lbox(s, 1.0, 4.6, 4.4, 1.3, BLUE_T, "I/O-pinnen (GP0 – GP28)\nhier komen de sensoren binnen", color=NAVY, size=14)]
    soorten = [("Digitaal\nleest 0 of 1", 1.75), ("ADC\n0 … 3,3 V → 0 … 65535", 3.2), ("Tijd meten\nhoe lang duurt een puls?", 4.65)]
    sens = [("Tracking\nGP2 – GP5", 1.75), ("Licht\nGP26, GP27", 3.2), ("Ultrasoon\nGP0, GP1", 4.65)]
    k2 = []
    for lab, y in soorten:
        k2.append(lbox(s, 6.15, y, 3.2, 1.2, GREY, lab, color=NAVY, size=14))
        k2.append(lijn(s, 6.1, y + 0.6, 5.45, 5.25, color=RED, w=3, pijl=True))
    k3 = []
    for lab, y in sens:
        k3.append(lbox(s, 10.0, y, 2.6, 1.2, RED_T, lab, color=NAVY, size=15))
        k3.append(lijn(s, 9.95, y + 0.6, 9.4, y + 0.6, color=RED, w=3, pijl=True))
    rondje = pill(s, 3.25, 6.3, 6.8, "input lezen  →  beslissen  →  output sturen  ↻", fill=RED)
    animeer(s, [
        [(sh, "in", {"delay": k * 200}) for k, sh in enumerate(pico)],
        [(sh, "in", {"delay": k * 150}) for k, sh in enumerate(k2)],
        [(sh, "in", {"delay": k * 150}) for k, sh in enumerate(k3)],
        [(rondje, "in", {})],
    ])
    strip_empty(s)


def tech_analoog_digitaal():
    import math
    s = new(L_TITLE_ONLY, "Hoe werkt het? Digitaal of analoog",
            "Achtergrond (±3 min). Klik 1: een digitaal signaal kent maar twee standen: 3,3 V (1) of 0 V (0). Zo werken de trackingsensoren: Pin(…, Pin.IN) en .value().\n"
            "Klik 2: een analoog signaal kan elke spanning tussen 0 en 3,3 V hebben, zoals bij de lichtsensoren.\n"
            "Klik 3: de ADC (analoog-digitaal-omzetter) meet die spanning steeds opnieuw en maakt er een getal van: 0 V → 0, 3,3 V → 65535.\n"
            "De ADC van de Pico 2 meet eigenlijk in 4096 stappen (12 bit); MicroPython schaalt dat met read_u16() op naar 0–65535.\n"
            "De ultrasone sensor zit er tussenin: digitale pulsen, maar de lengte van de puls geeft de afstand.")
    t1 = text(s, 0.8, 1.6, 5.6, 0.4, [[("Digitaal", {"bold": True, "color": NAVY}), ("  ·  trackingsensor, Pin.IN", {})]], size=16)
    d = golf(s, 0.8, 2.15, 5.6, 0.8, bits=[1, 1, 0, 0, 1, 0, 1, 1, 1, 0], color=NAVY)
    l1 = text(s, 6.5, 1.98, 0.9, 0.35, "1", size=16, bold=True, color=RED, font="Courier New")
    l0 = text(s, 6.5, 2.78, 0.9, 0.35, "0", size=16, bold=True, color=RED, font="Courier New")
    t2 = text(s, 0.8, 3.45, 5.6, 0.4, [[("Analoog", {"bold": True, "color": NAVY}), ("  ·  lichtsensor, ADC", {})]], size=16)
    pts = [(0.8 + 5.6 * k / 60, 4.45 - 0.45 * math.sin(k / 60 * 2 * math.pi * 1.3) - 0.12 * math.sin(k / 60 * 9)) for k in range(61)]
    a = polylijn(s, pts, color=NAVY, w=2.5)
    dots = []
    for k in range(0, 61, 6):
        x, y = pts[k]
        c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x - 0.07), Inches(y - 0.07), Inches(0.14), Inches(0.14))
        c.fill.solid(); c.fill.fore_color.rgb = RED; c.line.fill.background(); c.shadow.inherit = False
        dots.append(c)
    adc = pill(s, 0.8, 5.35, 5.6, "ADC: 0 V → 0   …   3,3 V → 65535", fill=RED)
    card(s, 7.6, 1.7, 5.0, 4.4, "Wat leest de Pico?", [
        "Digitaal: alleen 0 of 1.", "Bijvoorbeeld: zie ik zwart of wit?", "",
        "Analoog: alle waarden ertussen.", "Bijvoorbeeld: hoe licht is het?", "",
        "De ADC meet de spanning vele keren per seconde en maakt er een getal van."], fill=BLUE_T, size=15)
    animeer(s, [
        [(t1, "in", {}), (d, "in", {}), (l1, "in", {"delay": 300}), (l0, "in", {"delay": 300})],
        [(t2, "in", {}), (a, "in", {})],
        [(c, "in", {"delay": k * 150, "dur": 250}) for k, c in enumerate(dots)] + [(adc, "in", {"delay": len(dots) * 150})],
    ])
    strip_empty(s)


def tech_ultrasoon():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Afstand meten met echo",
            "Achtergrond (±4 min). Klik 1: de Pico zet Trig (GP0) 15 microseconde hoog: het startsein.\n"
            "Klik 2: de sensor zendt 8 korte pulsjes ultrasoon geluid uit (40 kHz, te hoog om te horen).\n"
            "Klik 3: het geluid kaatst terug. Zolang het onderweg is, staat Echo (GP1) hoog. De Pico meet hoe lang: t.\n"
            "Klik 4: afstand = t x 343 m/s / 2 (heen en terug).\n"
            "Distance_accurate() in pico_car meet 5 keer en neemt het gemiddelde van 3 metingen; buiten bereik (0 of 500 cm of meer) geeft hij 999.")
    lbox(s, 0.8, 1.75, 1.4, 1.0, NAVY, "sensor\nTrig · Echo", size=13)
    muur = box(s, 6.2, 1.6, 0.3, 1.4, RGBColor(0x88, 0x88, 0x88), radius=0.02)
    text(s, 5.7, 3.0, 1.3, 0.35, "voorwerp", size=12, color=MUTED, align=PP_ALIGN.CENTER)
    heen = [text(s, x, 1.55, 0.5, 0.6, ")", size=30, bold=True, color=RED) for x in (2.5, 3.3, 4.1, 4.9, 5.6)]
    terug = [text(s, x, 2.15, 0.5, 0.6, "(", size=30, bold=True, color=BLAUW) for x in (5.6, 4.9, 4.1, 3.3, 2.5)]
    text(s, 0.8, 3.55, 1.6, 0.4, "Trig (GP0)", size=13, bold=True, color=NAVY)
    trig = polylijn(s, [(2.4, 3.9), (2.7, 3.9), (2.7, 3.55), (2.85, 3.55), (2.85, 3.9), (6.5, 3.9)], color=NAVY, w=2.5)
    text(s, 0.8, 4.2, 1.6, 0.4, "geluid", size=13, bold=True, color=RED)
    burst = golf(s, 2.95, 4.2, 0.7, 0.3, duty=0.5, n=8, color=RED, dikte=1.5)
    text(s, 0.8, 4.85, 1.6, 0.4, "Echo (GP1)", size=13, bold=True, color=BLAUW)
    echo = polylijn(s, [(2.4, 5.2), (3.65, 5.2), (3.65, 4.85), (5.6, 4.85), (5.6, 5.2), (6.5, 5.2)], color=BLAUW, w=2.5)
    tl = lijn(s, 3.65, 5.4, 5.6, 5.4, color=BLAUW, w=1.5, pijl=True)
    tt = text(s, 3.65, 5.45, 2.0, 0.35, "t = tijd heen en terug", size=12, bold=True, color=BLAUW, align=PP_ALIGN.CENTER)
    form = pill(s, 0.8, 6.0, 5.7, "afstand = t × 343 m/s ÷ 2", fill=RED)
    card(s, 7.3, 1.7, 5.3, 4.4, "Rekenvoorbeeld", [
        "Geluid gaat 343 meter per seconde.", "",
        "De echo is na t = 1,2 ms terug.", "",
        "1,2 ms × 343 m/s = 41 cm heen en terug.", "",
        "÷ 2  →  het voorwerp staat op 20,6 cm."], fill=BLUE_T, size=15)
    animeer(s, [
        [(trig, "in", {})],
        [(burst, "in", {})] + [(h, "in", {"delay": 200 + k * 250, "dur": 250}) for k, h in enumerate(heen)],
        [(c, "in", {"delay": k * 250, "dur": 250}) for k, c in enumerate(terug)] + [(echo, "in", {"delay": 1300}), (tl, "in", {"delay": 1600}), (tt, "in", {"delay": 1600})],
        [(form, "in", {})],
    ])
    strip_empty(s)


def tech_tracking():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Een lijn zien met infrarood",
            "Achtergrond (±3 min). Elke trackingsensor heeft een infrarood-led en een lichtontvanger naast elkaar.\n"
            "Klik 1: boven wit kaatst veel infrarood licht terug naar de ontvanger: de sensor geeft 1.\n"
            "Klik 2: boven zwart wordt het licht opgeslokt; er komt weinig terug: de sensor geeft 0.\n"
            "Een kleine schakeling (comparator) vergelijkt het teruggekaatste licht met een drempel en maakt er 0 of 1 van. Het ledje boven op de robot laat de uitkomst zien.\n"
            "Daarom werkt het alleen vlak boven de grond, en kan een glimmende vloer de sensor in de war brengen.")
    stappen = []
    for px, wit in ((0.8, True), (6.9, False)):
        box(s, px, 1.65, 5.7, 4.2, GREY)
        text(s, px + 0.25, 1.75, 5.2, 0.45, "Boven wit" if wit else "Boven zwart", size=18, bold=True, color=NAVY)
        lbox(s, px + 1.6, 2.3, 2.5, 0.75, NAVY, "IR-led   ·   ontvanger", size=13)
        opp = box(s, px + 0.5, 4.3, 4.7, 0.5, WHITE if wit else BLACK, radius=0.02)
        opp.line.color.rgb = RGBColor(0x99, 0x99, 0x99); opp.line.width = Pt(1)
        neer = lijn(s, px + 2.2, 3.1, px + 2.7, 4.25, color=RED, w=3, pijl=True)
        if wit:
            op = lijn(s, px + 3.1, 4.25, px + 3.6, 3.1, color=RED, w=3, pijl=True)
            uit = pill(s, px + 0.5, 5.05, 4.7, "veel licht terug  →  1", fill=NAVY)
            stappen.append([(neer, "in", {}), (op, "in", {"delay": 500}), (uit, "in", {"delay": 900})])
        else:
            weg = text(s, px + 2.9, 3.55, 2.2, 0.4, "opgeslokt", size=14, bold=True, color=RED)
            uit = pill(s, px + 0.5, 5.05, 4.7, "weinig licht terug  →  0", fill=NAVY)
            stappen.append([(neer, "in", {}), (weg, "in", {"delay": 500}), (uit, "in", {"delay": 900})])
    text(s, 0.8, 6.0, 11.8, 0.6, "Een comparator vergelijkt het teruggekaatste licht met een drempel en maakt er 0 of 1 van. Het ledje boven op de robot toont de uitkomst.",
         size=14, color=MUTED)
    animeer(s, stappen)
    strip_empty(s)


def tech_licht():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Licht meten met een LDR",
            "Achtergrond (±3 min). De lichtsensor is een LDR (lichtgevoelige weerstand): veel licht = kleine weerstand, donker = grote weerstand.\n"
            "Samen met een vaste weerstand R vormt hij een spanningsdeler. De spanning in het midden gaat naar de ADC (GP26 of GP27).\n"
            "Klik 1: donker, LDR ongeveer 100 kΩ: er blijft weinig spanning over voor de ADC (±0,3 V → ±6 000).\n"
            "Klik 2: licht, LDR ongeveer 1 kΩ: bijna alle spanning komt bij de ADC (±3,0 V → ±60 000).\n"
            "De getallen zijn een voorbeeld met R = 10 kΩ; meet ze in de opdracht zelf.")
    text(s, 2.0, 1.6, 1.0, 0.4, "3,3 V", size=14, bold=True, align=PP_ALIGN.CENTER)
    lijn(s, 2.5, 2.0, 2.5, 2.3, w=2.5)
    lbox(s, 2.1, 2.3, 0.8, 1.1, LILAC_T, "LDR", color=NAVY, size=14, radius=0.05)
    lijn(s, 2.5, 3.4, 2.5, 4.3, w=2.5)
    lbox(s, 2.1, 4.3, 0.8, 1.1, GREY, "R", color=NAVY, size=14, radius=0.05)
    lijn(s, 2.5, 5.4, 2.5, 5.7, w=2.5)
    for x1, x2, yy in ((2.2, 2.8, 5.7), (2.3, 2.7, 5.82), (2.4, 2.6, 5.94)):
        lijn(s, x1, yy, x2, yy, w=2.5)
    lijn(s, 2.5, 3.85, 4.15, 3.85, color=RED, w=2.5, pijl=True)
    lbox(s, 4.2, 3.6, 1.8, 0.5, RED, "ADC (GP26)", size=14)
    zon = text(s, 0.8, 2.4, 1.2, 0.9, "☀", size=40, color=RGBColor(0xE8, 0xC0, 0x10), align=PP_ALIGN.CENTER)
    box(s, 6.6, 2.0, 0.6, 3.6, GREY, radius=0.05)
    laag = box(s, 6.6, 5.25, 0.6, 0.35, NAVY, radius=0.05)
    hoog = box(s, 6.6, 2.3, 0.6, 3.3, RED, radius=0.05)
    t_d = text(s, 7.4, 4.95, 5.2, 0.7, [[("Donker: ", {"bold": True, "color": NAVY}), ("LDR ≈ 100 kΩ  →  ±0,3 V  →  ±6 000", {})]], size=15)
    t_l = text(s, 7.4, 2.2, 5.2, 0.7, [[("Licht: ", {"bold": True, "color": RED}), ("LDR ≈ 1 kΩ  →  ±3,0 V  →  ±60 000", {})]], size=15)
    text(s, 7.4, 3.35, 5.2, 1.4, "Meer licht → kleinere LDR → meer spanning naar de ADC → hoger getal.", size=15, italic=True, color=MUTED)
    animeer(s, [
        [(laag, "in", {}), (t_d, "in", {"delay": 300})],
        [(zon, "in", {}), (hoog, "in", {"delay": 300}), (t_l, "in", {"delay": 600})],
    ])
    strip_empty(s)

# ---------------------------------------------------------------- titel + planning
titel("5: Programmeren van sensoren",
      "Welkom. Vandaag leert de robot waarnemen: afstand, lijnen op de grond en licht.\n"
      "Daarna laat je hem zelf beslissen wat hij doet: sensor → beslissen → actor.")

agenda([
    ("12:30  ", "Introductie en terugblik"),
    ("12:45  ", "Ultrasone sensor: afstand meten"),
    ("13:10  ", "Botsing vermijden (opdracht 2 en 3)"),
    ("14:00  ", "Pauze"),
    ("14:15  ", "Trackingsensoren: lijnen zien"),
    ("14:40  ", "Lijn volgen (opdracht 2)"),
    ("15:15  ", "Extra: lichtsensoren"),
    ("15:30  ", "Afsluiting en vooruitblik"),
], "De tijden zijn richtlijnen. Botsing vermijden is het belangrijkste onderdeel: daar komt alles samen.")

# ---------------------------------------------------------------- terugblik
s = new(L_TITLE_ONLY, "Opwarmer: wat gebeurt er?",
        "Terugblik op les 4 (±3 min). Eerst voorspellen.\n"
        "Antwoorden: 1) Niets op het scherm: oled.show() ontbreekt.\n"
        "2) De buzzer blijft piepen: duty_u16(0) ontbreekt.\n"
        "3) Er gebeurt niets: de functie wordt gemaakt maar nooit aangeroepen.")
qs = ['oled.text("Hallo", 0, 0)\ntime.sleep(2)',
      "BZ.freq(800)\nBZ.duty_u16(500)\nprint(\"Klaar\")",
      "def piep():\n    BZ.duty_u16(500)\n    time.sleep(0.2)\n    BZ.duty_u16(0)"]
x = 0.8
for k, q in enumerate(qs):
    circle_num(s, x, 1.65, k + 1)
    code(s, x, 2.4, 3.75, q, size=14, h=1.9)
    box(s, x, 4.55, 3.75, 0.9, GREY)
    text(s, x + 0.2, 4.55, 3.35, 0.9, "Wat gebeurt er? …", size=16, color=MUTED, italic=True, anchor=MSO_ANCHOR.MIDDLE)
    x += 4.02
strip_empty(s)

tech_microcontroller()

# ---------------------------------------------------------------- wat is een sensor
s = new(L_TITLE_ONLY, "Wat is een sensor?",
        "Kernbegrip (±3 min). Een sensor meet iets uit de omgeving en zet dat om in een getal dat de Pico kan lezen.\n"
        "Drie soorten waarden vandaag: een analoge waarde (0–65535), een afstand in cm en een digitale waarde (0 of 1).\n"
        "Koppeling met les 2: input → if → actie. Nu komt de input niet van het toetsenbord maar van een sensor.")
flow = [("Sensor", "meet iets", "vandaag", RED_T, RED),
        ("Pico", "beslist met if", "les 2", BLUE_T, NAVY),
        ("Actor", "doet iets", "les 4", LILAC_T, NAVY)]
x = 0.8
for k, (h, b, l, f, c) in enumerate(flow):
    box(s, x, 1.75, 3.6, 1.7, f)
    text(s, x + 0.3, 1.85, 3.0, 0.55, h, size=24, bold=True, color=c)
    text(s, x + 0.3, 2.45, 3.0, 0.45, b, size=17)
    text(s, x + 0.3, 2.9, 3.0, 0.45, l, size=15, italic=True, color=MUTED)
    if k < 2:
        text(s, x + 3.62, 2.2, 0.5, 0.8, "→", size=36, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
    x += 4.1
sens = [("Ultrasoon", "bijv. 24 cm", "afstand tot een voorwerp"),
        ("Trackingsensoren", "0 of 1", "digitaal: zwart of wit"),
        ("Lichtsensoren", "0 … 65535", "analoog: veel tussenwaarden")]
x = 0.8
for h, v, b in sens:
    box(s, x, 3.8, 3.8, 2.3, GREY)
    text(s, x + 0.25, 3.95, 3.3, 0.45, h, size=18, bold=True, color=NAVY)
    text(s, x + 0.25, 4.5, 3.3, 0.6, v, size=24, bold=True, color=RED, font="Courier New")
    text(s, x + 0.25, 5.25, 3.3, 0.7, b, size=15)
    x += 4.0
strip_empty(s)

tech_analoog_digitaal()

# ---------------------------------------------------------------- leerdoelen
s = new(L_TITLE_ONLY, "Leerdoelen van vandaag",
        "Het doel is niet alleen sensoren uitlezen, maar vooral: de robot laten reageren op wat hij meet.")
card(s, 0.8, 1.7, 5.7, 4.4, "Je kunt…", [
    "• uitleggen wat een sensor is", "• afstand meten met de ultrasone sensor",
    "• een lijn herkennen met de trackingsensoren", "• de robot laten reageren op een sensor",
    "• extra: lichtsensoren uitlezen (ADC)"], fill=LILAC_T, size=19)
card(s, 6.9, 1.7, 5.7, 4.4, "Herhaling uit les 2", [
    [("while True:", {"font": "Courier New", "bold": True, "color": RED}), ("  steeds opnieuw meten", {})],
    [("if / else", {"font": "Courier New", "bold": True, "color": RED}), ("  beslissen op basis van de meting", {})],
    [("> <  ==", {"font": "Courier New", "bold": True, "color": RED}), ("  vergelijken met een drempel", {})],
    "", "Meten → beslissen → doen → opnieuw"], fill=BLUE_T, size=19)
strip_empty(s)

website(["Open de website (link hieronder)", "Kies in het menu links Les 5",
         "Per sensor: uitleg, voorbeeldcode, opdracht", "Uitleg van de code via de link onder elk voorbeeld"],
        "Laat de website zien. Wijs op de animaties bij de ultrasone sensor en de trackingsensoren.", IMG_SITE)

# ================================================================ DEEL 1
deel(L_DEEL_A, "Deel 1", "Afstand meten en botsing vermijden",
     "Start deel 1 (12:45). Robot klaarzetten, Thonny verbonden. Een boek of tas als obstakel bij de hand.")

# ---------------------------------------------------------------- ultrasoon
s = new(L_TITLE_ONLY, "Ultrasone sensor: afstand meten",
        "Just-in-time uitleg (±4 min). De sensor zendt een onhoorbare geluidspuls uit en meet hoe lang de echo onderweg is.\n"
        "Geluid gaat ongeveer 343 meter per seconde. Afstand = tijd x snelheid / 2 (heen en terug).\n"
        "De animatie speelt alleen in de diavoorstelling.")
pic(s, IMG + "ultrasoonsensor.jpg", 0.8, 1.7, 5.6, 2.1)
pic(s, IMG + "ultrasonic-sensor-working2.gif", 0.8, 3.95, 2.9, 2.3)
card(s, 3.9, 3.95, 2.5, 2.3, "Echo", ["zender → voorwerp", "→ ontvanger", "tijd → afstand"], fill=BLUE_T, size=14, head_size=17)
code(s, 6.8, 1.7, 5.8, "from pico_car import ultrasonic\nimport time\n\nsonar = ultrasonic()\n\nwhile True:\n    afstand = sonar.Distance_accurate()\n    print(\"afstand:\", afstand, \"cm\")\n    time.sleep(1)", size=15)
box(s, 6.8, 4.9, 5.8, 1.2, GREY)
text(s, 7.0, 4.9, 5.4, 1.2, [[("Distance_accurate()", {"font": "Courier New", "bold": True, "color": RED}),
                              (" geeft de afstand in centimeters.", {})]], size=16, anchor=MSO_ANCHOR.MIDDLE)
next_step(s, "opdracht 1: afstand meten")
strip_empty(s)

tech_ultrasoon()

doen("Aan de slag: opdracht 1", [
    ("Opdracht  ", "Meet de afstand tot je hand op verschillende afstanden"),
    ("Onderzoek  ", "Wat is de kleinste en de grootste afstand die klopt?"),
    ("Onderzoek  ", "Werkt het ook met een zachte trui of een schuin boek?"),
], "Opdracht 1 (±10 min). Zachte en schuine oppervlakken kaatsen het geluid slecht terug: goede discussie over meetfouten.",
    foot="Lesmateriaal: les 5, Ultrasone sensor")

# ---------------------------------------------------------------- botsing vermijden
s = new(L_TITLE_ONLY, "Meten, beslissen, doen",
        "Just-in-time uitleg (±5 min). Hier komt alles samen: de while-loop meet steeds opnieuw, de if beslist, de motor doet.\n"
        "In het basisbestand van de handleiding staat onder if en else nog pass: dat vervangen ze door hun eigen code.\n"
        "Bespreek de drempel van 20 cm en de sleep(1): te lang wachten = te laat remmen. Probeer 0.1.")
code(s, 0.8, 1.7, 6.8, "while True:\n    afstand = sonar.Distance_accurate()\n\n    if afstand > 20:\n        Motor.Car_Run(150, 150)   # rijden\n    else:\n        Motor.Car_Stop()          # stop\n\n    time.sleep(0.1)", size=16)
steps3 = [("Meten", "sonar.Distance_accurate()", LILAC_T), ("Beslissen", "if afstand > 20:", BLUE_T),
          ("Doen", "Car_Run() of Car_Stop()", RED_T)]
y = 1.7
for k, (h, c_, f) in enumerate(steps3):
    box(s, 8.0, y, 4.6, 1.15, f)
    circle_num(s, 8.2, y + 0.3, k + 1, fill=NAVY, d=0.55, size=17)
    text(s, 8.95, y + 0.12, 3.5, 0.45, h, size=19, bold=True, color=NAVY)
    text(s, 8.95, y + 0.58, 3.5, 0.45, c_, size=12, font="Courier New", bold=True)
    y += 1.3
text(s, 8.0, y + 0.05, 4.6, 0.6, "↻  en weer opnieuw, 10 keer per seconde", size=15, italic=True, color=MUTED)
next_step(s, "opdracht 2 en 3")
strip_empty(s)

doen("Aan de slag: opdracht 2 en 3", [
    ("2  ", "Rij vooruit en stop als er iets dichter dan 20 cm is"),
    ("3  ", "Next level: stop, draai een stukje en rij weer verder"),
    ("Extra  ", "Laat de LED of buzzer waarschuwen als het dichtbij komt"),
], "Opdracht 2 en 3 (tot de pauze). Veiligheid: test op de grond, met een boek of tas als obstakel.\n"
   "Opdracht 3 combineert Car_Stop, Car_Left/Right en sleep in de else.",
    foot="Lesmateriaal: les 5, Ultrasone sensor")

pauze("Pauze\n14:15 verder met deel 2",
      "Pauze (14:00–14:15). Robot uit (schakelaar OFF). Zet in de pauze een stuk zwarte tape op een witte ondergrond klaar.")

# ================================================================ DEEL 2
deel(L_DEEL_B, "Deel 2", "Lijnen zien met de trackingsensoren",
     "Start deel 2 (14:15). Zorg voor witte vellen of een witte vloer met zwarte tape.")

# ---------------------------------------------------------------- trackingsensoren
s = new(L_TITLE_ONLY, "Trackingsensoren: zwart of wit?",
        "Just-in-time uitleg (±5 min). Elke sensor zendt infrarood licht uit en meet hoeveel er terugkaatst.\n"
        "Wit kaatst veel terug (1), zwart weinig (0). Infrarood is onzichtbaar, maar een telefooncamera ziet het als paars licht.\n"
        "Laat iemand het met de telefoon proberen. De ledjes boven op de robot gaan uit boven zwart.")
pic(s, IMG + "trackingsensors.jpg", 0.8, 1.7, 6.0, 2.4)
pic(s, IMG + "infraroodsensor.gif", 0.8, 4.3, 1.6, 2.0)
card(s, 2.6, 4.3, 4.2, 2.0, "Probeer het zelf", ["Kijk met je telefooncamera", "naar de sensoren: je ziet", "zwak paars licht."],
     fill=BLUE_T, size=14, head_size=16)
vals = [("wit", "1", WHITE, NAVY), ("zwart", "0", BLACK, WHITE)]
y = 1.7
for naam, v, f, c in vals:
    b = box(s, 7.2, y, 2.4, 1.4, f)
    b.line.color.rgb = RGBColor(0x99, 0x99, 0x99); b.line.width = Pt(1)
    text(s, 7.2, y + 0.1, 2.4, 0.5, naam, size=18, bold=True, color=c, align=PP_ALIGN.CENTER)
    text(s, 7.2, y + 0.55, 2.4, 0.8, v, size=36, bold=True, color=c, align=PP_ALIGN.CENTER, font="Courier New")
    y += 1.6
card(s, 9.9, 1.7, 2.7, 3.0, "4 sensoren", ["T1 T2 T3 T4", "van links", "naar rechts"], fill=LILAC_T, size=15)
text(s, 7.2, 5.0, 5.4, 1.2, ["Werkt alleen op korte afstand", "boven de grond (een paar mm)."], size=15, italic=True, color=MUTED)
strip_empty(s)

tech_tracking()

# ---------------------------------------------------------------- tracking code + patronen
s = new(L_TITLE_ONLY, "Van sensorwaarden naar sturen",
        "Uitleg (±5 min). De code leest de vier sensoren uit. Bespreek daarna samen de tabel: welke kant moet de robot op?\n"
        "Dit is de denkstap voor de uitdaging lijn volgen (opdracht 2, met alle vier de sensoren). Laat studenten de tabel zelf aanvullen voordat je de antwoorden noemt. In de lesstof staan ook flauwe en scherpe bochten en de dwarse lijn (0 0 0 0).\n"
        "Een uitgewerkt voorbeeld staat in VisualCode_RaspberryPico/3.Robotics course/4.Car tracking.py.")
code(s, 0.8, 1.7, 6.0, "from machine import Pin\nimport time\n\nT1 = Pin(2, Pin.IN)   # links\nT2 = Pin(3, Pin.IN)\nT3 = Pin(4, Pin.IN)\nT4 = Pin(5, Pin.IN)   # rechts\n\nwhile True:\n    print(T1.value(), T2.value(),\n          T3.value(), T4.value())\n    time.sleep(0.1)", size=15)
text(s, 7.2, 1.7, 5.4, 0.45, "Wat moet de robot doen?", size=19, bold=True, color=NAVY)
rows = [("1 0 0 1", "lijn in het midden", "rechtdoor"), ("0 0 1 1", "lijn links", "bocht links"),
        ("1 1 0 0", "lijn rechts", "bocht rechts"), ("1 1 1 1", "geen lijn", "?")]
y = 2.25
for v, b, a in rows:
    box(s, 7.2, y, 5.4, 0.78, GREY)
    text(s, 7.35, y, 1.6, 0.78, v, size=16, bold=True, font="Courier New", color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 8.95, y, 2.0, 0.78, b, size=14, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 10.95, y, 1.6, 0.78, a, size=15, bold=True, color=RED, anchor=MSO_ANCHOR.MIDDLE)
    y += 0.88
text(s, 7.2, y + 0.05, 5.4, 0.5, "0 = zwart (lijn)   1 = wit", size=14, italic=True, color=MUTED)
next_step(s, "opdracht trackingsensoren")
strip_empty(s)

doen("Aan de slag: lijnen zien", [
    ("1  ", "Lees de vier sensoren uit en beweeg de robot met de hand over de lijn"),
    ("Kijk ook  ", "naar de ledjes boven op de robot"),
    ("2  ", "Next level: laat de robot de lijn volgen met alle vier de sensoren"),
    ("Klaar?  ", "extra: lichtsensoren, of maak opdracht 3 af"),
], "Opdracht 1 (±15 min) en daarna lijn volgen (tot ±15:15). Begin langzaam (snelheid 80–120).\n"
   "Lijn volgen is de belangrijkste vaardigheid voor de examenopdracht en voor les 6.",
    foot="Lesmateriaal: les 5, Trackingsensoren")

# ---------------------------------------------------------------- lichtsensoren
s = new(L_TITLE_ONLY, "Extra: lichtsensoren",
        "Voor wie lijn volgen af heeft (±4 min uitleg, of laten lezen). Telefoon met zaklamp bij de hand. Een fotoweerstand verandert met de hoeveelheid licht. De ADC (analoog-digitaal-omzetter)\n"
        "maakt daar een getal van tussen 0 en 65535.\n"
        "ADC(27) en ADC(26) zijn de aansluitingen van de twee lichtsensoren.")
pic(s, IMG + "lightsensor1.jpg", 0.8, 1.7, 1.9, 2.1)
pic(s, IMG + "lightsensor2.jpg", 2.9, 1.7, 1.9, 2.1)
# schaal
text(s, 0.8, 4.05, 4.0, 0.4, "Wat geeft de sensor terug?", size=16, bold=True, color=NAVY)
bar = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.55), Inches(4.0), Inches(0.45))
bar.fill.gradient(); bar.fill.gradient_angle = 0
bar.fill.gradient_stops[0].color.rgb = BLACK; bar.fill.gradient_stops[1].color.rgb = RGBColor(0xFF, 0xE8, 0x80)
bar.line.fill.background(); bar.shadow.inherit = False
text(s, 0.8, 5.05, 2.0, 0.4, "0  donker", size=14, bold=True)
text(s, 2.8, 5.05, 2.0, 0.4, "65535  licht", size=14, bold=True, align=PP_ALIGN.RIGHT)
code(s, 5.2, 1.7, 7.4, "from machine import ADC\nimport time\n\nlight1 = ADC(27)     # lichtsensor 1\nlight2 = ADC(26)     # lichtsensor 2\n\nwhile True:\n    l1 = light1.read_u16()\n    l2 = light2.read_u16()\n    print(\"licht1:\", l1, \" licht2:\", l2)\n    time.sleep(0.5)", size=15)
next_step(s, "opdracht lichtsensoren")
strip_empty(s)

tech_licht()

doen("Aan de slag: licht meten", [
    ("Opdracht  ", "Lees beide sensoren uit en schijn er met je telefoonlamp op"),
    ("Onderzoek  ", "Wat is de waarde in het donker, in het lokaal en met de lamp?"),
    ("Extra  ", "Print \"links is lichter\" of \"rechts is lichter\" met een if"),
], "Extra opdracht lichtsensoren (±15 min). Laat ze hun meetwaarden noteren: die hebben ze nodig om een drempel te kiezen.",
    foot="Lesmateriaal: les 5, Lichtsensoren (extra)")

# ---------------------------------------------------------------- hulpkaart
s = new(L_TITLE_ONLY, "Hulpkaart: de sensor doet raar",
        "Kan blijven staan tijdens het werken.")
kaartgrid(s, [
    ("Waarde verandert niet", ["Juiste pin? ADC(27), ADC(26)", "Schijn recht op de sensor"]),
    ("IndentationError", ["Lege if of else?", "Zet er tijdelijk pass neer"]),
    ("Robot remt te laat", ["sleep(1) is te lang", "Probeer time.sleep(0.1)"]),
    ("Afstand klopt niet", ["Zachte of schuine dingen", "kaatsen slecht terug"]),
    ("Tracking altijd 1", ["Robot te hoog of op glans?", "Batterijen bijna leeg?"]),
    ("Lijn kwijt", ["Rij langzamer", "Bocht scherper maken"]),
])
strip_empty(s)

# ---------------------------------------------------------------- afsluiting
s = new(L_TITLE_ONLY, "Afsluiting: wat kun je nu?",
        "Afsluiting (15:30, ±10 min). Laat een robot zien die obstakels ontwijkt en een die een lijn volgt.\n"
        "Vooruitblik: in les 6 gebruik je een robot-werktuig om een vat te verplaatsen. Schakelaar op OFF.")
checklist(s, 0.8, 1.75, ["Uitleggen wat een sensor is", "Afstand meten met ultrasoon", "Zwart en wit zien met tracking",
                         "Meten → beslissen → doen", "Een robot die zelf reageert", "Extra: licht meten met de ADC"])
box(s, 6.9, 1.7, 5.7, 4.5, BLUE_T)
text(s, 7.15, 1.85, 5.2, 0.5, "Volgende week: les 6", size=20, bold=True, color=NAVY)
text(s, 7.15, 2.5, 5.2, 1.0, "Een robot-werktuig gebruiken", size=24, bold=True, color=RED)
text(s, 7.15, 3.6, 5.2, 2.0, ["Je verplaatst een vat met een schep", "langs de lijn: alles wat je hebt geleerd",
                              "komt samen. De laatste oefening voor het examen."], size=17)
strip_empty(s)

afronden(OUT, "Vragen? Schakelaar op OFF en de robot veilig opbergen.")
