"""Bouwt de presentatie voor les 6: Afstandsbediening en werktuig.
Gebruik: python build_les6.py <repo-root> <uitvoer.pptx> <screenshot-website.png>"""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "helpers.py"), encoding="utf-8").read())

IMG = ROOT + "/documentation/images/"
IMG_SITE = sys.argv[3]


# ================================================================ techniek: "Hoe werkt het?"-dia's met animaties
BLAUW = RGBColor(0x20, 0x60, 0xE0)


def ovaal(s, x, y, d, fill, line=None):
    o = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    o.fill.solid(); o.fill.fore_color.rgb = fill
    if line is None:
        o.line.fill.background()
    else:
        o.line.color.rgb = line; o.line.width = Pt(2)
    o.shadow.inherit = False
    return o


def tech_ir():
    s = new(L_TITLE_ONLY, "Hoe werkt het? De afstandsbediening",
            "Achtergrond (±4 min). Klik per stap.\n"
            "Klik 1: druk je op een knop, dan knippert de infrarood-led voorin de afstandsbediening heel snel. Onzichtbaar voor ons, net als bij de trackingsensoren (les 5). Laat het zien met een telefooncamera.\n"
            "Klik 2: het knipperen is een code van 32 bits. Steeds een kort flitsje licht; een korte pauze erna betekent 0, een lange pauze betekent 1. In de code zitten een adres en het knopnummer.\n"
            "Klik 3: de IR-ontvanger op de robot (GP7) vangt het licht op. Ir.Getir() uit pico_car zet de bits om in het knopnummer.\n"
            "Klik 4: geen knop ingedrukt: Getir() geeft None. Knop ingedrukt houden: de afstandsbediening herhaalt de code, dus Getir() blijft het nummer geven.")
    lbox(s, 0.8, 1.75, 1.9, 3.4, GREY, "Afstands-\nbediening", color=NAVY, size=16)
    led = lbox(s, 1.25, 1.95, 1.0, 0.45, RED, "IR-led", size=12)
    bits = [1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0]
    flits = golf(s, 3.2, 2.1, 5.2, 0.7, bits=bits, color=RED, dikte=3)
    lab1 = text(s, 3.2, 2.9, 5.2, 0.4, "licht aan/uit, onzichtbaar infrarood", size=14, italic=True, color=MUTED, align=PP_ALIGN.CENTER)
    pijl1 = lijn(s, 2.75, 2.45, 3.15, 2.45, color=RED, w=3)
    pijl2 = lijn(s, 8.45, 2.45, 9.25, 2.45, color=RED, w=3, pijl=True)
    nul = box(s, 3.2, 3.5, 2.5, 1.55, BLUE_T)
    g0 = golf(s, 3.45, 3.65, 1.0, 0.45, bits=[1, 0, 0], color=NAVY)
    t0 = text(s, 4.6, 3.6, 1.0, 0.55, "= 0", size=22, bold=True, color=NAVY, font="Courier New")
    u0 = text(s, 3.3, 4.25, 2.3, 0.7, "flitsje + korte pauze", size=13, color=NAVY)
    een = box(s, 5.9, 3.5, 2.5, 1.55, BLUE_T)
    g1 = golf(s, 6.1, 3.65, 1.3, 0.45, bits=[1, 0, 0, 0, 0], color=NAVY)
    t1 = text(s, 7.45, 3.6, 0.9, 0.55, "= 1", size=22, bold=True, color=NAVY, font="Courier New")
    u1 = text(s, 6.0, 4.25, 2.3, 0.7, "flitsje + lange pauze", size=13, color=NAVY)
    bits_txt = text(s, 3.2, 5.15, 5.2, 0.45, "32 bits: adres + knopnummer", size=15, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
    box(s, 9.3, 1.65, 3.3, 3.5, NAVY, radius=0.05)
    text(s, 9.45, 1.72, 3.0, 0.4, "Pico-robot", size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    ontv = lbox(s, 9.5, 2.2, 2.9, 0.75, RED, "IR-ontvanger  ·  GP7", size=14)
    getir = lbox(s, 9.5, 3.15, 2.9, 0.8, LILAC_T, "knop = Ir.Getir()", color=NAVY, size=15, font="Courier New")
    nr = lbox(s, 9.5, 4.15, 2.9, 0.8, WHITE, "knop is 1", color=RED, size=18, font="Courier New")
    none = pill(s, 0.8, 5.95, 11.8, "geen knop ingedrukt  →  Getir() geeft None  →  robot stopt", fill=RED)
    animeer(s, [
        [(led, "in", {}), (pijl1, "in", {"delay": 200}), (flits, "in", {"delay": 400}), (lab1, "in", {"delay": 600})],
        [(sh, "in", {"delay": k * 120}) for k, sh in enumerate([nul, g0, t0, u0, een, g1, t1, u1, bits_txt])],
        [(pijl2, "in", {}), (ontv, "in", {"delay": 300}), (getir, "in", {"delay": 600}), (nr, "in", {"delay": 900})],
        [(none, "in", {})],
    ])
    strip_empty(s)


def tech_lus():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Waarom geen lange sleep?",
            "Achtergrond (±3 min). Een programma doet maar één ding tegelijk.\n"
            "Klik 1: een student drukt even (±0,3 s) op een knop.\n"
            "Klik 2: met time.sleep(0.01) kijkt de lus ongeveer 100 keer per seconde of er een knop is ingedrukt. Elk streepje is één keer Getir(). De knop wordt zeker gezien.\n"
            "Klik 3: met time.sleep(1) kijkt de lus maar één keer per seconde. Valt de knop tussen twee keer kijken in, dan mist de robot hem.\n"
            "Dit geldt ook voor sensoren: hoe korter de wachttijd, hoe sneller de robot reageert.")
    x0, x1 = 1.2, 12.4
    t_s = (x1 - x0) / 2.0   # 2 seconden over de breedte
    rijen = [(2.55, "time.sleep(0.01)", 0.01 * 6), (4.55, "time.sleep(1)", 1.0)]
    knoppen, lussen = [], []
    for y, lab, dt in rijen:
        text(s, 0.8, y - 0.75, 5.0, 0.45, lab, size=17, bold=True, color=NAVY, font="Courier New")
        lijn(s, x0, y + 0.6, x1, y + 0.6, color=MUTED, w=1.5, pijl=True)
        kb = box(s, x0 + 0.85 * t_s, y, 0.3 * t_s, 0.45, RED_T, radius=0.15)
        kt = text(s, x0 + 0.85 * t_s, y, 0.3 * t_s, 0.45, "knop", size=13, bold=True, color=RED, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        knoppen += [kb, kt]
        streepjes = []
        t = 0.0
        while t <= 2.0001:
            x = x0 + t * t_s
            binnen = 0.85 <= t <= 1.15
            streepjes.append(lijn(s, x, y + 0.45, x, y + 0.75, color=GREEN if binnen else NAVY, w=2.5 if binnen else 1.5))
            t += dt
        lussen.append(streepjes)
    text(s, x1 - 1.0, 3.2, 1.3, 0.4, "tijd (s)", size=12, color=MUTED)
    ok = text(s, 7.0, 3.3, 5.6, 0.45, "elke 0,01 s kijken: knop gezien", size=15, bold=True, color=GREEN)
    mis = text(s, 7.0, 5.3, 5.6, 0.45, "1 keer per seconde kijken: knop gemist!", size=15, bold=True, color=RED)
    regel = pill(s, 2.8, 6.15, 7.7, "Gebruik in de lus alleen korte wachttijden: time.sleep(0.01)", fill=NAVY)
    animeer(s, [
        [(sh, "in", {}) for sh in knoppen],
        [(sh, "in", {}) for sh in lussen[0]] + [(ok, "in", {"delay": 400})],
        [(sh, "in", {}) for sh in lussen[1]] + [(mis, "in", {"delay": 400}), (regel, "in", {"delay": 800})],
    ])
    strip_empty(s)


def tech_vat():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Waarom rolt het vat weg?",
            "Achtergrond (±3 min), na opdracht 6, als de studenten zelf gezien hebben dat het vat wegrolt. Bovenaanzicht.\n"
            "Klik 1: een blokje raakt de schep met een hele kant. Het kan niet draaien en blijft liggen.\n"
            "Klik 2: een cilinder raakt een vlakke schep maar op één lijn (van boven: één punt). Er is bijna niets dat hem opzij tegenhoudt.\n"
            "Klik 3: in een bocht wil het vat rechtdoor blijven gaan (traagheid). Hoe sneller en scherper de bocht, hoe sterker.\n"
            "Klik 4: bij hard remmen rolt het vat door.\n"
            "Geef nog geen oplossing: dat is opdracht 7. Vraag: wat moet er aan de rijstijl of aan de schep veranderen?")
    panelen = [(0.8, "Blokje"), (4.85, "Vat (cilinder)"), (8.9, "In een bocht")]
    for px, kop in panelen:
        box(s, px, 1.65, 3.7, 4.25, GREY)
        text(s, px + 0.2, 1.72, 3.3, 0.45, kop, size=18, bold=True, color=NAVY)

    def schep(px):
        return polylijn(s, [(px + 0.6, 3.0), (px + 0.6, 4.6), (px + 3.1, 4.6), (px + 3.1, 3.0)], color=GREEN, w=5)
    schep(0.8)
    blok = box(s, 1.55, 3.3, 1.6, 1.2, NAVY, radius=0.02)
    contact1 = lijn(s, 1.55, 4.55, 3.15, 4.55, color=RED, w=5)
    t1 = text(s, 0.95, 4.85, 3.4, 0.9, "raakt met een hele kant: blijft liggen", size=14, color=NAVY)
    schep(4.85)
    vat = ovaal(s, 5.85, 3.15, 1.4, NAVY)
    punt = ovaal(s, 6.45, 4.45, 0.2, RED)
    opzij = lijn(s, 6.55, 3.85, 8.1, 3.85, color=RED, w=3, pijl=True)
    t2 = text(s, 5.0, 4.85, 3.4, 0.9, "raakt op één punt: rolt makkelijk opzij", size=14, color=NAVY)
    baan = polylijn(s, [(9.3, 5.6), (9.6, 4.6), (10.1, 3.8), (10.8, 3.2), (11.7, 2.85)], color=MUTED, w=2.5, pijl=True)
    vat2 = ovaal(s, 9.4, 4.05, 0.7, NAVY)
    rechtdoor = lijn(s, 9.9, 4.1, 10.5, 2.45, color=RED, w=3, pijl=True)
    t3 = text(s, 10.25, 4.3, 2.2, 0.9, "het vat wil rechtdoor", size=14, bold=True, color=RED)
    rem = pill(s, 0.8, 6.15, 11.8, "Hard remmen?  Het vat rolt door.", fill=RED)
    animeer(s, [
        [(contact1, "in", {}), (t1, "in", {"delay": 300})],
        [(punt, "in", {}), (opzij, "in", {"delay": 300}), (t2, "in", {"delay": 600})],
        [(rechtdoor, "in", {}), (t3, "in", {"delay": 300})],
        [(rem, "in", {})],
    ])
    strip_empty(s)


# ---------------------------------------------------------------- titel + planning
titel("6: Afstandsbediening en werktuig",
      "Welkom. Vandaag bestuur je de robot op afstand met de afstandsbediening.\n"
      "Daarna zet je er een werktuig op en verplaats je een blokje en een vat. Het vat gaat waarschijnlijk niet vanzelf goed: dat los je zelf op.")

agenda([
    ("12:30  ", "Introductie en terugblik"),
    ("12:45  ", "Afstandsbediening: hoe werkt het?"),
    ("13:00  ", "Startprogramma en opdracht 1 en 2"),
    ("13:30  ", "Opdracht 3 en 4: je besturing uitbreiden"),
    ("14:00  ", "Pauze"),
    ("14:15  ", "Werktuig: blokje en vat wegbrengen"),
    ("14:45  ", "Bedenk een oplossing (opdracht 7)"),
    ("15:30  ", "Afsluiting en vooruitblik op het examen"),
], "De tijden zijn richtlijnen. Deel 2 is het belangrijkste: de studenten moeten zelf nadenken over het werktuig.")

# ---------------------------------------------------------------- terugblik
s = new(L_TITLE_ONLY, "Opwarmer: wat gebeurt er?",
        "Terugblik op les 5 (±3 min). Eerst voorspellen.\n"
        "Antwoorden: 1) De robot rijdt: er staat niets voor de sensor, Distance_accurate() geeft 999 en 999 > 20.\n"
        "2) Er komt 0: boven zwart wordt het licht opgeslokt.\n"
        "3) Een hoog getal, bijvoorbeeld rond de 60 000: veel licht.")
qs = ["# niets voor de sensor\nafstand = sonar.Distance_accurate()\nif afstand > 20:\n    Motor.Car_Run(100, 100)\nelse:\n    Motor.Car_Stop()",
      "# sensor boven zwarte lijn\nt = Pin(2, Pin.IN)\nprint(t.value())",
      "# zaklamp op de sensor\nlicht = ADC(27)\nprint(licht.read_u16())"]
x = 0.8
for k, q in enumerate(qs):
    circle_num(s, x, 1.65, k + 1)
    code(s, x, 2.4, 3.75, q, size=12, h=2.2)
    box(s, x, 4.85, 3.75, 0.9, GREY)
    text(s, x + 0.2, 4.85, 3.35, 0.9, "Wat gebeurt er? …", size=16, color=MUTED, italic=True, anchor=MSO_ANCHOR.MIDDLE)
    x += 4.02
strip_empty(s)

# ---------------------------------------------------------------- leerdoelen
s = new(L_TITLE_ONLY, "Leerdoelen van vandaag",
        "Vandaag komt alles samen: input (afstandsbediening), beslissen (if/elif) en output (motoren, buzzer, lichten).")
card(s, 0.8, 1.7, 5.7, 4.4, "Je kunt…", [
    "• uitleggen hoe een IR-afstandsbediening werkt", "• de robot op afstand besturen",
    "• een programma zelf uitbreiden", "• een voorwerp verplaatsen met een werktuig",
    "• een probleem analyseren en een oplossing bedenken"], fill=LILAC_T, size=18)
card(s, 6.9, 1.7, 5.7, 4.4, "Herhaling", [
    [("if / elif", {"font": "Courier New", "bold": True, "color": RED}), ("  welke knop is ingedrukt?", {})],
    [("None", {"font": "Courier New", "bold": True, "color": RED}), ("  geen knop: stoppen", {})],
    [("def piep():", {"font": "Courier New", "bold": True, "color": RED}), ("  je functie uit les 4", {})],
    "", "Input → beslissen → output → opnieuw"], fill=BLUE_T, size=19)
strip_empty(s)

website(["Open de website (link hieronder)", "Kies in het menu links Les 6",
         "Deel 1: afstandsbediening, deel 2: werktuig", "Klap 'Hoe werkt het?' open voor de uitleg"],
        "Laat de website zien. Het startprogramma staat op de site en kan gekopieerd worden.", IMG_SITE)

# ================================================================ DEEL 1
deel(L_DEEL_A, "Deel 1", "De robot besturen met de afstandsbediening",
     "Start deel 1 (12:45). Robot klaarzetten, Thonny verbonden. Per groepje een afstandsbediening met werkende batterijen.")

tech_ir()

# ---------------------------------------------------------------- startprogramma
s = new(L_TITLE_ONLY, "Startprogramma: vooruit en achteruit",
        "Startprogramma (±5 min). Staat op de website om te kopiëren.\n"
        "Zolang je de knop ingedrukt houdt, rijdt de robot. Laat je los, dan geeft Getir() None en stopt de robot.\n"
        "De knopnummers 1 en 9 komen uit de voorbeeldcode van de leverancier. Klopt het niet, dan zoeken de studenten in opdracht 1 de goede nummers op.")
code(s, 0.8, 1.65, 6.6, "import time\nfrom pico_car import pico_car, ir\n\nMotor = pico_car()\nIr = ir()\n\nVOORUIT = 1\nACHTERUIT = 9\n\nwhile True:\n    knop = Ir.Getir()\n    if knop == VOORUIT:\n        Motor.Car_Run(150, 150)\n    elif knop == ACHTERUIT:\n        Motor.Car_Back(150, 150)\n    elif knop == None:\n        Motor.Car_Stop()\n    time.sleep(0.01)", size=13, h=4.85)
uitleg_rijen(s, 7.7, 1.65, 4.9, [
    ("Ir.Getir()", "welke knop is ingedrukt?"),
    ("VOORUIT = 1", "een naam voor een knopnummer"),
    ("elif", "anders: kijk naar de volgende knop"),
    ("None", "geen knop: robot stopt"),
    ("sleep(0.01)", "kort wachten, niets missen"),
])
next_step(s, "opdracht 1 en 2")
strip_empty(s)

tech_lus()

doen("Aan de slag: opdracht 1 en 2", [
    ("Start  ", "Kopieer het startprogramma en test vooruit en achteruit"),
    ("Opdracht 1  ", "Knoppen ontdekken: print het nummer van elke knop en maak een tabel"),
    ("Opdracht 2  ", "Links en rechts: Car_Left(130, 130) en Car_Right(130, 130)"),
], "Opdracht 1 en 2 (±30 min). Let op: robot op de grond of vasthouden. Afstandsbediening op de voorkant van de robot richten.",
    foot="Lesmateriaal: les 6, deel 1")

doen("Aan de slag: opdracht 3 en 4", [
    ("Opdracht 3  ", "Kies er twee: toeteren met piep(), NeoPixels als richtingaanwijzer, tekst op het OLED-scherm"),
    ("Next level  ", "Een knop om te wisselen tussen langzaam en snel (variabele snelheid)"),
    ("Next level  ", "Veiligheidsrem: niet vooruit als de ultrasone sensor < 15 cm meet"),
], "Opdracht 3 en 4 (±30 min). Snelle groepjes: de veiligheidsrem combineert de afstandsbediening met de ultrasone sensor uit les 5.",
    foot="Lesmateriaal: les 6, deel 1")

pauze("Pauze\n14:15 verder met deel 2",
      "Pauze (14:00–14:15). Robot uit (schakelaar OFF). Zet in de pauze de blokjes, de vaten en de afleverplekken klaar.")

# ================================================================ DEEL 2
deel(L_DEEL_B, "Deel 2", "Een voorwerp verplaatsen met een werktuig",
     "Start deel 2 (14:15). Werktuigen uitdelen. Wijs per groepje aan waar het blokje en het vat staan en waar ze naartoe moeten.")

s = new(L_TITLE_ONLY, "Het werktuig",
        "Uitleg (±3 min). Er is een werktuig voor de voorkant en een voor de achterkant. Een werktuig heeft geen eigen motor: de robot verplaatst het voorwerp door te rijden.\n"
        "Eerst met de afstandsbediening (je programma uit deel 1), daarna eventueel automatisch.")
pic(s, IMG + "werktuig/Pico_w_WerktuigVoor.png", 0.8, 1.7, 3.6, 2.75)
text(s, 0.8, 4.5, 3.6, 0.4, "voorkant", size=14, italic=True, color=MUTED, align=PP_ALIGN.CENTER)
pic(s, IMG + "werktuig/Pico_w_WerktuigAchter.png", 4.55, 1.7, 3.6, 2.75)
text(s, 4.55, 4.5, 3.6, 0.4, "achterkant", size=14, italic=True, color=MUTED, align=PP_ALIGN.CENTER)
card(s, 8.45, 1.65, 4.15, 2.1, "Rechthoekig blokje", ["ophalen met het werktuig", "wegzetten op de afleverplek"], fill=BLUE_T, size=16)
card(s, 8.45, 3.95, 4.15, 2.2, "Cilinder (vat)", ["hetzelfde, maar…", "let op wat er gebeurt!"], fill=RED_T, head_color=RED, size=16)
strip_empty(s)

doen("Aan de slag: opdracht 5 en 6", [
    ("Opdracht 5  ", "Breng het blokje met de afstandsbediening naar de afleverplek"),
    ("Opdracht 6  ", "Doe hetzelfde met het vat"),
    ("Let op  ", "Wanneer gaat het mis: oppakken, rechtuit, bocht of stoppen?"),
], "Opdracht 5 en 6 (±20 min). Het vat zal waarschijnlijk uit het werktuig rollen. Dat is de bedoeling: laat ze het zelf ontdekken en opschrijven wanneer het gebeurt.",
    foot="Lesmateriaal: les 6, deel 2")

tech_vat()

doen("Opdracht 7: een oplossing", [
    ("Rijden  ", "Kun je het oplossen met je programma of je manier van rijden?"),
    ("Werktuig  ", "Hoe moet de schep eruitzien om het vat vast te houden?"),
    ("Schets  ", "Teken je beste idee en leg uit waarom het werkt"),
    ("Testen  ", "Tijd over? Probeer je idee uit met karton en tape"),
], "Opdracht 7 (±30 min). Laat elk groepje het idee in 1 minuut presenteren. Mogelijke richtingen (niet voorzeggen): langzamer rijden, rustig optrekken en afremmen, eerst richten en dan rechtuit duwen, een V-vorm of holle schep, opstaande randen.",
    foot="Lesmateriaal: les 6, deel 2")

doen("Next level: opdracht 8", [
    ("Opdracht 8  ", "Duw een voorwerp 50 cm rechtuit en stop"),
    ("Opdracht 8  ", "Breng een voorwerp langs de zwarte lijn (lijnvolgen uit les 5)"),
    ("Opdracht 8  ", "Stop met een piepje als er iets in de weg staat. Meet de sensor de schep?"),
], "Opdracht 8 (rest van de tijd). Dit lijkt op de examenopdracht in les 7.",
    foot="Lesmateriaal: les 6, deel 2")

# ---------------------------------------------------------------- hulpkaart
s = new(L_TITLE_ONLY, "Hulpkaart: het werkt niet",
        "Kan blijven staan tijdens het werken.")
kaartgrid(s, [
    ("Robot reageert niet", ["Richt op de voorkant", "Batterijen afstandsbediening?"]),
    ("Robot stopt niet", ["Ontbreekt elif knop == None?", "Dan Motor.Car_Stop()"]),
    ("Reageert traag", ["Lange sleep in de lus?", "Gebruik time.sleep(0.01)"]),
    ("Verkeerde knop", ["Zoek de nummers op", "met opdracht 1"]),
    ("Vat rolt weg", ["Dat klopt!", "Zie opdracht 7"]),
    ("Afstand klopt niet", ["Meet de sensor de schep?", "Kijk waar het werktuig zit"]),
])
strip_empty(s)

# ---------------------------------------------------------------- afsluiting
s = new(L_TITLE_ONLY, "Afsluiting: wat kun je nu?",
        "Afsluiting (15:30, ±10 min). Laat twee of drie groepjes hun oplossing voor het vat laten zien.\n"
        "Vooruitblik: in les 7 (11 januari, Avans Breda) krijg je de examenopdracht. Schakelaar op OFF.")
checklist(s, 0.8, 1.75, ["Uitleggen hoe IR werkt", "De robot op afstand besturen", "Een programma zelf uitbreiden",
                         "Voorwerpen verplaatsen", "Een probleem analyseren", "Een oplossing bedenken"])
box(s, 6.9, 1.7, 5.7, 4.5, BLUE_T)
text(s, 7.15, 1.85, 5.2, 0.5, "Volgende keer: les 7", size=20, bold=True, color=NAVY)
text(s, 7.15, 2.5, 5.2, 1.0, "De examenopdracht", size=24, bold=True, color=RED)
text(s, 7.15, 3.6, 5.2, 2.0, ["Bij Avans in Breda. Alles wat je", "tot nu toe hebt geleerd komt samen:", "sensoren, actoren en een werktuig."], size=17)
strip_empty(s)

afronden(OUT, "Vragen? Schakelaar op OFF en de robot veilig opbergen.")
