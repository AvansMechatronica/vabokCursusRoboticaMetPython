"""Bouwt de presentatie voor les 7: De eindopdracht (magazijnrobot).
Gebruik: python build_les7.py <repo-root> <uitvoer.pptx> <screenshot-website.png>"""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "helpers.py"), encoding="utf-8").read())

IMG = ROOT + "/documentation/images/eindopdracht/"
GEEL = RGBColor(0xFF, 0xD3, 0x4D)
GEEL_T = RGBColor(0xFF, 0xF6, 0xD6)


def ovaal(s, x, y, d, fill):
    o = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    o.fill.solid(); o.fill.fore_color.rgb = fill; o.line.fill.background(); o.shadow.inherit = False
    return o


# ================================================================ techniek: "Hoe werkt het?"-dia's met animaties
def tech_magneet():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Oppakken met een magneet",
            "Achtergrond (±3 min). Bovenaanzicht van werktuig (plaatje met schroefje) en product (blokje met magneetje). Klik per stap.\n"
            "Klik 1 oppakken: de robot rijdt met het werktuig tegen het blokje. Magneet en schroefje trekken elkaar aan: het blokje plakt vast.\n"
            "Klik 2 rijden: het blokje rijdt mee, ook in bochten. Het rolprobleem van het vat in les 6 is hiermee opgelost.\n"
            "Klik 3 afleveren: de robot stopt in de Expeditie en piept. Het blokje mag er met de hand af worden gehaald. Daarna rijdt de robot zelf verder (bijvoorbeeld na een paar seconden wachten).\n"
            "Let op: alleen het product mag met de hand worden aangeraakt, niet de robot. Pak je de robot op, dan stopt de run.")
    panelen = [(0.8, "1  Oppakken"), (4.85, "2  Rijden"), (8.9, "3  Afleveren")]
    stappen = []
    for k, (px, kop) in enumerate(panelen):
        box(s, px, 1.65, 3.7, 4.35, GREY)
        text(s, px + 0.2, 1.72, 3.3, 0.45, kop, size=18, bold=True, color=NAVY)
    # paneel 1: werktuig en blokje nog los
    def werktuig(px, y=2.65):
        p = lbox(s, px + 0.55, y, 0.3, 1.6, LILAC, "", radius=0.1)
        sc = ovaal(s, px + 0.62, y + 0.72, 0.16, MUTED)
        return p, sc
    werktuig(0.8)
    b1 = lbox(s, 2.55, 2.95, 1.0, 1.0, NAVY, "", radius=0.05)
    m1 = ovaal(s, 2.62, 3.37, 0.16, RED)
    pijl1 = lijn(s, 1.9, 3.45, 2.45, 3.45, color=RED, w=3, pijl=True)
    t1 = text(s, 0.95, 4.5, 3.4, 1.3, "rij tegen het blokje: magneetje en schroefje trekken elkaar aan", size=14, color=NAVY)
    stappen.append([(pijl1, "in", {}), (t1, "in", {"delay": 300})])
    # paneel 2: vast, rijdt mee
    werktuig(4.85)
    b2 = lbox(s, 5.7, 2.95, 1.0, 1.0, NAVY, "", radius=0.05)
    klik = text(s, 5.3, 2.4, 1.6, 0.45, "klik!", size=16, bold=True, color=RED)
    pijl2 = polylijn(s, [(5.4, 4.45), (6.4, 4.45), (7.6, 3.6)], color=RED, w=3, pijl=True)
    t2 = text(s, 5.0, 4.75, 3.4, 1.1, "het blokje plakt vast en rijdt mee, ook in bochten", size=14, color=NAVY)
    stappen.append([(klik, "in", {}), (pijl2, "in", {"delay": 300}), (t2, "in", {"delay": 600})])
    # paneel 3: in de Expeditie, met de hand eraf
    zone = box(s, 9.2, 2.35, 3.1, 1.95, GEEL_T, radius=0.03)
    zone.line.color.rgb = GEEL; zone.line.width = Pt(3)
    text(s, 9.3, 3.85, 2.9, 0.4, "EXPEDITIE", size=12, bold=True, color=ORANGE, align=PP_ALIGN.RIGHT)
    werktuig(8.9)
    lbox(s, 9.75, 2.95, 1.0, 1.0, NAVY, "", radius=0.05)
    vraag = text(s, 10.75, 3.0, 1.5, 0.6, "eraf!", size=20, bold=True, color=RED, align=PP_ALIGN.CENTER)
    t3 = text(s, 9.05, 4.5, 3.4, 1.3, "robot stopt en piept: haal het blokje er met de hand af", size=14, bold=True, color=RED)
    stappen.append([(vraag, "in", {}), (t3, "in", {"delay": 300})])
    text(s, 0.8, 6.1, 11.8, 0.45, "Bovenaanzicht: paars = plaatje van het werktuig met schroefje, blauw = product met magneetje (rood).",
         size=13, color=MUTED)
    animeer(s, stappen)
    strip_empty(s)


def sensorrij(s, x, y, bits, w=0.42):
    vs = []
    for k, b in enumerate(bits):
        bx = lbox(s, x + k * (w + 0.08), y, w, w, WHITE if b else BLACK, str(b), color=NAVY if b else WHITE, size=14, radius=0.05)
        bx.line.color.rgb = MUTED; bx.line.width = Pt(1)
        vs.append(bx)
    return vs


def tech_waar():
    s = new(L_TITLE_ONLY, "Welke sensoren kies je?",
            "Plan maken (±4 min). De sensorkeuze is aan de studenten: zeg niet welke sensor bij welk magazijn hoort.\n"
            "Klik 1 tot en met 3: de vragen die elk tweetal voor zijn eigen magazijn moet beantwoorden.\n"
            "Klik 4: de sensoren die ze kennen uit les 5, met wat ze meten. Laat het tweetal zelf de koppeling maken en die in het verslag uitleggen.")
    box(s, 0.8, 1.65, 5.7, 4.4, GREY)
    text(s, 1.05, 1.72, 5.2, 0.45, "Vragen voor jullie magazijn", size=18, bold=True, color=NAVY)
    vragen = ["Hoe weet de robot waar hij is?", "Hoe weet hij dat hij bij een stelling is?", "Hoe voorkomt hij dat hij ergens tegenaan rijdt?"]
    stappen = []
    y = 2.35
    for k, v in enumerate(vragen):
        circle_num(s, 1.05, y + 0.05, k + 1, d=0.55)
        c = s.shapes[-1]
        t_ = text(s, 1.8, y, 4.5, 0.65, v, size=17, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
        stappen.append([(c, "in", {}), (t_, "in", {"delay": 200})])
        y += 1.15
    card(s, 6.9, 1.65, 5.7, 4.4, "Sensoren die je kent (les 5)", [
        "Trackingsensoren: zwart of wit onder de robot", "",
        "Ultrasone sensor: afstand tot iets vóór de robot", "",
        "Lichtsensoren: hoeveel licht er is"], fill=BLUE_T, size=16)
    stappen.append([(sh, "in", {}) for sh in list(s.shapes)[-3:]])
    pill(s, 0.8, 6.25, 11.8, "Jullie kiezen zelf de sensoren  →  leg je keuze uit in het verslag", fill=RED)
    animeer(s, stappen)
    strip_empty(s)


def tech_stappen():
    s = new(L_TITLE_ONLY, "Hoe pak je het aan? Begin klein",
            "Aanpak (±3 min). Een groot programma in één keer schrijven werkt bijna nooit. Laat de studenten in kleine stappen werken en elke stap testen.\n"
            "Elke klik een stap. Maak van elke stap een eigen functie (def), dan kun je ze later achter elkaar aanroepen.\n"
            "Stap 5: daarna ook het product uit de tweede stelling (ST1 en ST3 zijn gevuld).")
    stappen_ = [("1", "Van de Expeditie naar\néén stelling rijden"), ("2", "Het product\noppakken"),
                ("3", "Terugrijden naar\nde Expeditie"), ("4", "Stoppen en piepen,\nproduct eraf (hand)"), ("5", "De tweede\nstelling")]
    clicks = []
    x = 0.8
    for k, (n, lab) in enumerate(stappen_):
        b = lbox(s, x, 2.3, 2.05, 1.9, BLUE_T if k < 4 else LILAC_T, lab, color=NAVY, size=15)
        circle_num(s, x + 0.72, 1.6, k + 1, d=0.6)
        c = s.shapes[-1]
        sh = [(b, "in", {}), (c, "in", {})]
        if k < 4:
            p = lijn(s, x + 2.08, 3.25, x + 2.4, 3.25, color=RED, w=3, pijl=True)
            sh.append((p, "in", {"delay": 200}))
        clicks.append(sh)
        x += 2.42
    tip = pill(s, 0.8, 4.7, 11.8, "Na elke stap: testen!  Werkt het?  Dan pas de volgende stap.", fill=RED)
    code_ = code(s, 3.3, 5.35, 6.8, "def naar_stelling(nummer):\n    ...", size=13, h=0.9)[0]
    clicks.append([(tip, "in", {}), (code_, "in", {"delay": 300})])
    animeer(s, clicks)
    strip_empty(s)


# ---------------------------------------------------------------- titel + planning
titel("7: De eindopdracht",
      "Welkom in Breda. Vandaag krijg je de eindopdracht: een magazijnrobot die producten ophaalt en naar de Expeditie brengt.\n"
      "Alles wat je in les 3 tot en met 6 hebt geleerd komt samen: motoren, sensoren en een werktuig. De afstandsbediening gebruik je bij de eindopdracht niet.")

agenda([
    ("8:45  ", "Inloop"),
    ("9:00  ", "De eindopdracht: het magazijn en de eisen"),
    ("9:30  ", "Tweetallen, magazijn en werktuig kiezen"),
    ("9:45  ", "Plan maken: welke sensoren, welke route?"),
    ("10:15  ", "Pauze"),
    ("10:30  ", "Aan de slag: stap 1 en 2"),
    ("12:00  ", "Afsluiting: waar staan jullie?"),
], "De tijden zijn richtlijnen. Na de pauze moet elk tweetal een robot hebben die al iets in het magazijn doet.")

# ---------------------------------------------------------------- de opdracht
s = new(L_TITLE_ONLY, "De opdracht: een magazijnrobot",
        "Het verhaal (±3 min). Je bent junior-robotengineer bij een internetwinkel.\n"
        "Drie stellingen ST1, ST2 en ST3. Bij de start zijn ST1 en ST3 gevuld met een product (blokje); ST2 is leeg. De robot haalt ze op en brengt ze naar de Expeditie, helemaal zelfstandig.")
pic(s, IMG + "magazijn_3d.jpg", 0.8, 1.6, 6.3, 4.7)
card(s, 7.4, 1.65, 5.2, 4.5, "Wat moet de robot doen?", [
    "• start in de Expeditie", "• ST1 en ST3 zijn gevuld", "• haal beide producten op",
    "• breng ze naar de Expeditie", "• helemaal zelfstandig"], fill=LILAC_T, size=18)
strip_empty(s)

# ---------------------------------------------------------------- twee magazijnen
s = new(L_TITLE_ONLY, "Twee magazijnen",
        "Uitleg (±3 min). De docent wijst elk tweetal een magazijn toe.\n"
        "Lijnmagazijn: zwarte lijn naar de stellingen, een dwarse balk bij elke stelling, één doodlopende afslag.\n"
        "Doolhofmagazijn: 4 x 7 vakken van 21 cm met wanden en zwarte lijnen op de vloer.\n"
        "Noem hier geen sensoren: welke sensoren ze gebruiken kiezen de studenten zelf.")
for px, img, kop, regels in ((0.8, "magazijn_3d.jpg", "Lijnmagazijn", ["zwarte lijn naar de stellingen", "dwarse balk bij elke stelling", "pas op: doodlopende afslag"]),
                             (6.9, "doolhof_3d.jpg", "Doolhofmagazijn", ["4 × 7 vakken van 21 cm", "wanden tussen de vakken", "zwarte lijnen op de vloer"])):
    text(s, px, 1.6, 5.7, 0.45, kop, size=19, bold=True, color=NAVY)
    pic(s, IMG + img, px, 2.1, 5.7, 2.75)
    text(s, px, 4.95, 5.7, 1.3, regels, size=16)
strip_empty(s)

s = new(L_TITLE_ONLY, "De plattegronden",
        "Laat de plattegronden zien. Wijs de Expeditie (start), de stellingen ST1, ST2 en ST3 en bij het lijnmagazijn de doodlopende afslag en de wand aan.")
pic(s, IMG + "magazijn_plattegrond.png", 0.8, 1.55, 5.7, 4.75, border=True)
pic(s, IMG + "doolhof_plattegrond.png", 6.9, 1.55, 5.7, 4.75, border=True)
text(s, 0.8, 6.35, 5.7, 0.4, "Lijnmagazijn", size=14, italic=True, color=MUTED, align=PP_ALIGN.CENTER)
text(s, 6.9, 6.35, 5.7, 0.4, "Doolhofmagazijn", size=14, italic=True, color=MUTED, align=PP_ALIGN.CENTER)
strip_empty(s)

# ---------------------------------------------------------------- werktuig
s = new(L_TITLE_ONLY, "Het werktuig",
        "Uitleg (±3 min). Twee nieuwe werktuigen: een voor de voorkant en een voor de achterkant. Elk tweetal kiest er een.\n"
        "In het gat van het plaatje zit een metalen schroefje, in het product een magneetje. Aanpassen mag, maar leg uit waarom.")
pic(s, IMG + "eind_werktuig_voor.png", 0.8, 1.6, 3.8, 3.0)
text(s, 0.8, 4.65, 3.8, 0.4, "voorkant", size=14, italic=True, color=MUTED, align=PP_ALIGN.CENTER)
pic(s, IMG + "eind_werktuig_achter.png", 4.8, 1.6, 3.8, 3.0)
text(s, 4.8, 4.65, 3.8, 0.4, "achterkant", size=14, italic=True, color=MUTED, align=PP_ALIGN.CENTER)
card(s, 8.9, 1.65, 3.7, 4.45, "Magneet", ["In het product zit een magneetje,", "in het werktuig een schroefje.",
                                         "Het product plakt vast.", "", "In de Expeditie: met de hand eraf."],
     fill=RED_T, head_color=RED, size=15)
strip_empty(s)

tech_magneet()

# ---------------------------------------------------------------- eisen
s = new(L_TITLE_ONLY, "Pakket van eisen",
        "De eisen (±5 min). Dit moet de robot kunnen. Bij E2: de afstandsbediening mag niet gebruikt worden, ook niet om te starten (bijvoorbeeld starten door de robot aan te zetten). Bij E3: ST1 en ST3 zijn altijd gevuld, ST2 is leeg.")
eisen = [("E1", "Start volledig in de Expeditie"),
         ("E2", "Geen afstandsbediening: de robot start en rijdt zelfstandig"),
         ("E3", "Haalt de producten uit ST1 en ST3 (ST2 is leeg)"),
         ("E4", "Stopt met elk product in de Expeditie en piept (product met de hand eraf)"),
         ("E5", "Nergens hard tegenaan: wanden, stellingen, voorwerpen"),
         ("E6", "Maximaal 5 minuten, eindigt stil in de Expeditie met een piepje"),
         ("E7", "MicroPython met pico_car, eigen functies, commentaar, als main.py")]
y = 1.6
for nr, e in eisen:
    lbox(s, 0.8, y, 0.8, 0.58, RED, nr, size=16)
    box(s, 1.7, y, 10.9, 0.58, GREY)
    text(s, 1.9, y, 10.5, 0.58, e, size=17, anchor=MSO_ANCHOR.MIDDLE)
    y += 0.67
strip_empty(s)

s = new(L_TITLE_ONLY, "Wensen, testen en demonstratie",
        "Wensen zijn extra. Benadruk: testen mag onbeperkt, maar bij de demonstratie aan de examinator is er maar één run.")
card(s, 0.8, 1.65, 5.7, 4.5, "Wensen (mag)", [
    "W1  OLED-scherm toont wat de robot doet", "W2  NeoPixels geven de status aan",
    "W3  beide producten in één keer, of extra snel"], fill=BLUE_T, size=16)
card(s, 6.9, 1.65, 5.7, 4.5, "Testen en demonstratie", [
    "Testen: onbeperkt, zo vaak je wilt", "", "Demonstratie: één run, geen tweede kans",
    "", "Test vaak, ook met een bijna lege batterij!"], fill=RED_T, head_color=RED, size=16)
strip_empty(s)

tech_waar()
tech_stappen()

# ---------------------------------------------------------------- planning + inleveren
s = new(L_TITLE_ONLY, "Planning en inleveren",
        "Planning les 7 tot en met 10. De demonstratie is in les 9, samen met het CGI.")
uitleg_rijen(s, 0.8, 1.65, 6.0, [
    ("Les 7", "uitleg, kiezen, plan, stap 1 en 2"), ("Les 8", "bouwen en testen, proefrun"),
    ("Les 9", "CGI en demonstratie: één run"), ("Les 10", "presentatie van jullie robot")], rh=0.95)
card(s, 7.2, 1.65, 5.4, 4.45, "Inleveren", [
    "• je code (main.py)", "• kort verslag, 1 tot 2 A4:", "   aanpak: hoe vindt de robot de weg?",
    "   keuze sensoren en werktuig", "   problemen en oplossingen", "   wie heeft wat gedaan"], fill=LILAC_T, size=16)
strip_empty(s)

pauze("Pauze\n10:30 aan de slag",
      "Pauze (10:15–10:30). Zet de magazijnen klaar en leg de werktuigen en de producten neer.")

doen("Aan de slag", [
    ("Kiezen  ", "Tweetal, magazijn (docent) en werktuig (voor of achter)"),
    ("Plan  ", "Kies jullie sensoren en schets de weg naar ST1, ST2 en ST3"),
    ("Stap 1  ", "Van de Expeditie naar één stelling rijden en stoppen"),
    ("Stap 2  ", "Het product oppakken"),
], "Aan de slag (10:30–12:00). Loop rond en vraag elk tweetal naar het plan. Ga pas programmeren als er een schets is.",
    foot="Opdracht: les 7, de eindopdracht")

# ---------------------------------------------------------------- afsluiting
s = new(L_TITLE_ONLY, "Afsluiting: waar staan jullie?",
        "Afsluiting (12:00, ±10 min). Elk tweetal vertelt in één zin hoe ver de robot is en wat het volgende probleem is.\n"
        "Vooruitblik: vanmiddag in les 8 verder bouwen en testen, met aan het einde een proefrun.")
checklist(s, 0.8, 1.75, ["Tweetal en magazijn bekend", "Werktuig gekozen", "Sensoren gekozen, plan geschetst",
                         "Stap 1: naar een stelling", "Stap 2: product oppakken"])
box(s, 6.9, 1.7, 5.7, 4.5, BLUE_T)
text(s, 7.15, 1.85, 5.2, 0.5, "Vanmiddag: les 8", size=20, bold=True, color=NAVY)
text(s, 7.15, 2.5, 5.2, 1.0, "Bouwen en testen", size=24, bold=True, color=RED)
text(s, 7.15, 3.6, 5.2, 2.0, ["Terugrijden naar de Expeditie", "en de tweede stelling.", "Aan het einde: een proefrun."], size=17)
strip_empty(s)

afronden(OUT, "Vragen? Robot uit (schakelaar OFF) tijdens de lunch.")
