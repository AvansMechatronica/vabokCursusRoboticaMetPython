"""Bouwt de presentatie voor les 4: Programmeren van actoren.
Gebruik: python build_les4.py <repo-root> <uitvoer.pptx> <screenshot-website.png>"""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "helpers.py"), encoding="utf-8").read())

IMG = ROOT + "/documentation/images/"
IMG_SITE = sys.argv[3]


# ================================================================ techniek: "Hoe werkt het?"-dia's met animaties
GLOED = RGBColor(0xFF, 0xE8, 0x80)
BLAUW = RGBColor(0x20, 0x60, 0xE0)


def tech_microcontroller():
    s = new(L_TITLE_ONLY, "Hoe werkt het? De microcontroller",
            "Achtergrond (±4 min). De Raspberry Pi Pico 2 is een microcontroller: een complete kleine computer op één chip (RP2350). Klik per onderdeel.\n"
            "Klik 1 CPU: 2 rekenkernen op 150 MHz, ruim 100 miljoen stappen per seconde. Hij voert jouw programma stap voor stap uit.\n"
            "Klik 2 geheugen: RAM (520 kB) is het werkgeheugen (variabelen, het framebuffer van het OLED-scherm) en is leeg na uitzetten. "
            "Flash (4 MB) bewaart bestanden ook zonder stroom: MicroPython, pico_car.py en main.py.\n"
            "Klik 3 I/O-pinnen: de pootjes (GP0 t/m GP28) waarmee de chip met de buitenwereld praat: digitaal aan/uit, PWM, ADC en I2C.\n"
            "Klik 4 en 5: op de Pico-robot zitten aan die pinnen de sensoren (input, les 5) en de actoren (output, vandaag).\n"
            "Klik 6: elk robotprogramma doet steeds hetzelfde rondje: input lezen, beslissen, output sturen.")
    box(s, 3.75, 1.65, 5.0, 4.45, NAVY, radius=0.05)
    text(s, 3.95, 1.72, 4.6, 0.4, "Raspberry Pi Pico 2 (microcontroller)", size=15, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    cpu = lbox(s, 4.05, 2.25, 4.4, 1.0, RED, "CPU: 2 rekenkernen, 150 MHz\nvoert je programma regel voor regel uit", size=14)
    ram = lbox(s, 4.05, 3.4, 2.15, 1.25, LILAC_T, "RAM  520 kB\nwerkgeheugen:\nvariabelen\n(leeg na uitzetten)", color=NAVY, size=12)
    flash = lbox(s, 6.3, 3.4, 2.15, 1.25, LILAC_T, "Flash  4 MB\nbestanden:\nmain.py, pico_car.py\n(blijft bewaard)", color=NAVY, size=12)
    io = lbox(s, 4.05, 4.8, 4.4, 1.1, BLUE_T, "I/O-pinnen (GP0 – GP28)\naan/uit · PWM · ADC · I2C", color=NAVY, size=14)
    inp = [("Ultrasoon", "GP0, GP1"), ("Tracking", "GP2 – GP5"), ("Licht (ADC)", "GP26, GP27")]
    outp = [("Motoren (PWM)", "GP10 – GP13"), ("NeoPixels", "GP6"), ("OLED (I2C)", "GP14, GP15"),
            ("Buzzer (PWM)", "GP22"), ("LED", "GP25")]
    in_sh = [text(s, 0.8, 1.65, 2.6, 0.4, "Input: sensoren", size=17, bold=True, color=NAVY)]
    y = 2.15
    for h_, p_ in inp:
        in_sh.append(lbox(s, 0.8, y, 2.4, 0.75, GREY, h_ + "\n" + p_, color=NAVY, size=13))
        y += 0.9
    in_sh.append(text(s, 0.8, y, 2.4, 0.4, "les 5", size=13, italic=True, color=MUTED))
    pin = lijn(s, 3.25, 3.9, 4.0, 5.2, color=RED, w=3, pijl=True)
    out_sh = [text(s, 9.35, 1.65, 3.3, 0.4, "Output: actoren", size=17, bold=True, color=NAVY)]
    y = 2.1
    for h_, p_ in outp:
        out_sh.append(lbox(s, 9.35, y, 3.25, 0.62, GREY, h_ + "  ·  " + p_, color=NAVY, size=13))
        y += 0.72
    out_sh.append(text(s, 9.35, y, 3.0, 0.4, "vandaag", size=13, italic=True, color=MUTED))
    pout = lijn(s, 8.5, 5.2, 9.3, 3.9, color=RED, w=3, pijl=True)
    rondje = pill(s, 3.25, 6.3, 6.0, "input lezen  →  beslissen  →  output sturen  ↻", fill=RED)
    animeer(s, [
        [(cpu, "in", {})],
        [(ram, "in", {}), (flash, "in", {"delay": 300})],
        [(io, "in", {})],
        [(sh, "in", {"delay": k * 150}) for k, sh in enumerate(in_sh)] + [(pin, "in", {"delay": 500})],
        [(sh, "in", {"delay": k * 150}) for k, sh in enumerate(out_sh)] + [(pout, "in", {"delay": 500})],
        [(rondje, "in", {})],
    ])
    strip_empty(s)


def tech_pinout():
    s = new(L_TITLE_ONLY, "Hoe werkt het? De pinnen van de Pico",
            "Achtergrond (±3 min). Het pinout-schema van de Pico. De Pico 2 op de robot heeft dezelfde indeling.\n"
            "Elke pin heeft een GP-nummer (GPIO = general purpose input/output). Dat nummer gebruik je in de code, bijvoorbeeld Pin(25) of ADC(27).\n"
            "Veel pinnen kunnen meer: de gekleurde labels laten zien welke extra functie (I2C, SPI, UART, ADC) erop kan.\n"
            "Klik 1: de pinnen van de sensoren (rood). Klik 2: de pinnen van de actoren (blauw). Laat zien dat de OLED op GP14/GP15 = I2C1 SDA/SCL zit en de lichtsensoren op ADC0/ADC1.")
    x0, y0, h = 0.8, 1.55, 4.95
    f = h / 595.0
    pic(s, ROOT + "/documentation/images/pico-pinout.png", x0, y0, 842 * f, h)

    def kader(pin, kleur):
        if pin <= 20:
            px, py = 179, 121 + (pin - 1) * 18.77
        else:
            px, py = 440, 121 + (40 - pin) * 18.77
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x0 + (px - 3) * f), Inches(y0 + (py - 10) * f),
                               Inches(60 * f), Inches(20 * f))
        b.fill.background(); b.line.color.rgb = kleur; b.line.width = Pt(2.5); b.shadow.inherit = False
        return b
    sens = [kader(p, RED) for p in (1, 2, 4, 5, 6, 7, 31, 32)]
    acts = [kader(p, BLAUW) for p in (9, 14, 15, 16, 17, 19, 20, 29)]
    led = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x0 + 280 * f), Inches(y0 + 22 * f), Inches(24 * f), Inches(72 * f))
    led.fill.background(); led.line.color.rgb = BLAUW; led.line.width = Pt(2.5); led.shadow.inherit = False
    acts.append(led)
    k1 = card(s, 8.2, 1.6, 4.4, 2.2, "Sensoren (input)", [
        "GP0, GP1  ultrasoon", "GP2 – GP5  tracking", "GP26, GP27  licht (ADC)"], fill=RED_T, head_color=RED, size=14, head_size=17)
    k2 = card(s, 8.2, 3.95, 4.4, 2.55, "Actoren (output)", [
        "GP6  NeoPixels", "GP10 – GP13  motoren (PWM)", "GP14, GP15  OLED (I2C)", "GP22  buzzer · GP25  LED"],
        fill=BLUE_T, size=14, head_size=17)
    animeer(s, [[(b, "in", {"delay": k * 80}) for k, b in enumerate(sens)],
                [(b, "in", {"delay": k * 80}) for k, b in enumerate(acts)]])
    strip_empty(s)


def tech_usb():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Programmeren via USB",
            "Achtergrond (±3 min). Klik per stap.\n"
            "Klik 1: op de Pico staat MicroPython (firmware, eenmalig door de docent geïnstalleerd via de BOOTSEL-knop). MicroPython is een programma dat Python-regels begrijpt en uitvoert.\n"
            "Klik 2: Thonny op de laptop stuurt jouw code als tekst via de USB-kabel naar de Pico. Dezelfde kabel geeft ook stroom.\n"
            "Klik 3: Run (F5): de code komt in het RAM en MicroPython voert hem direct uit. print() gaat via USB terug naar de Shell in Thonny.\n"
            "Klik 4: Opslaan op de Pico: het bestand komt in het flashgeheugen. main.py start automatisch bij aanzetten, ook op batterij zonder laptop.\n"
            "Koppel aan les 3: daarom werkt de robot zonder USB alleen als je code als main.py is opgeslagen.")
    lbox(s, 0.8, 1.9, 3.0, 1.9, GREY, "Laptop\nThonny", color=NAVY, size=20)
    code(s, 0.95, 4.0, 2.7, 'Motor.Car_Run(255, 255)', size=11)
    box(s, 7.0, 1.7, 5.6, 4.4, NAVY, radius=0.05)
    text(s, 7.2, 1.8, 5.2, 0.4, "Pico 2 op de robot", size=17, bold=True, color=WHITE)
    mp = lbox(s, 7.25, 2.3, 5.1, 0.85, RED, "MicroPython (firmware)\nbegrijpt en voert Python uit", size=14)
    ram = lbox(s, 7.25, 3.35, 2.45, 1.4, LILAC_T, "RAM\nRun (F5):\nmeteen uitvoeren", color=NAVY, size=13)
    fl = lbox(s, 9.9, 3.35, 2.45, 1.4, LILAC_T, "Flash\nOpslaan:\nmain.py, pico_car.py", color=NAVY, size=13)
    auto = text(s, 7.25, 4.9, 5.1, 1.0, "main.py start vanzelf bij aanzetten, ook op batterij zonder laptop.",
                size=14, bold=True, color=WHITE)
    lijn(s, 3.8, 2.85, 7.0, 2.85, color=BLACK, w=5)
    text(s, 4.1, 2.95, 2.6, 0.4, "USB-kabel: data + stroom", size=13, color=MUTED, align=PP_ALIGN.CENTER)
    heen = lijn(s, 3.9, 2.55, 6.9, 2.55, color=RED, w=3, pijl=True)
    heen_t = text(s, 3.9, 2.1, 3.0, 0.4, "jouw code", size=14, bold=True, color=RED, align=PP_ALIGN.CENTER)
    terug = lijn(s, 6.9, 3.45, 3.9, 3.45, color=BLAUW, w=3, pijl=True)
    terug_t = text(s, 3.9, 3.5, 3.0, 0.4, "print() → Shell", size=14, bold=True, color=BLAUW, align=PP_ALIGN.CENTER)
    stappen_t = text(s, 0.8, 4.9, 5.8, 1.3, [
        [("Run (F5): ", {"bold": True, "color": RED}), ("testen met de kabel eraan", {})],
        [("Opslaan als main.py: ", {"bold": True, "color": RED}), ("de robot rijdt zelfstandig", {})]], size=15)
    animeer(s, [
        [(mp, "in", {})],
        [(heen, "in", {}), (heen_t, "in", {})],
        [(ram, "in", {}), (terug, "in", {"delay": 500}), (terug_t, "in", {"delay": 500})],
        [(fl, "in", {}), (auto, "in", {"delay": 400}), (stappen_t, "in", {"delay": 400})],
    ])
    strip_empty(s)


def tech_pwm():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Snelheid met PWM",
            "Achtergrond (±4 min). Klik drie keer: per klik verschijnt een signaal en gaat het tandwiel (de motor) met de bijbehorende snelheid draaien.\n"
            "PWM = pulsbreedtemodulatie. De Pico zet de motorspanning 1000 keer per seconde aan en uit. Een motor is te traag om dat te volgen en reageert op het gemiddelde (rode stippellijn).\n"
            "In pico_car zet Car_Run(snelheid) de duty cycle: 255 = 100% (altijd aan), 128 = 50%, 64 = 25%.\n"
            "Koppel aan les 3: bij een te lage snelheid blijft de robot staan, want de gemiddelde spanning is dan te laag om de wrijving te overwinnen.")
    rijen = [("Car_Run(64, 64)", "25% aan", 0.25, 4000), ("Car_Run(128, 128)", "50% aan", 0.5, 2000),
             ("Car_Run(255, 255)", "100% aan", 1.0, 700)]
    stappen, y = [], 1.65
    for c_, pct, d, dur in rijen:
        lbl = text(s, 0.8, y, 4.8, 0.4, [[(c_, {"font": "Courier New", "bold": True, "color": RED}), ("   " + pct, {"bold": True})]], size=15)
        gl = golf(s, 0.8, y + 0.5, 4.6, 0.75, duty=d, n=4, color=NAVY)
        ya = y + 0.5 + 0.75 * (1 - d)
        gem = lijn(s, 0.8, ya, 5.4, ya, color=RED, w=1.75, dash=True)
        tw = tandwiel(s, 5.8, y + 0.3, 1.0)
        stappen.append([(lbl, "in", {}), (gl, "in", {}), (gem, "in", {"delay": 400}), (tw, "in", {}), (tw, "draai", {"dur": dur})])
        y += 1.45
    text(s, 0.8, 6.0, 6.2, 0.4, [[("━  ", {"bold": True, "color": NAVY}), ("signaal van de pin      ", {}),
                                  ("- -  ", {"bold": True, "color": RED}), ("gemiddelde spanning", {})]], size=13, color=MUTED)
    card(s, 7.3, 1.7, 5.3, 4.4, "PWM: heel snel aan en uit", [
        "Een pin kan alleen aan (1) of uit (0).", "",
        "Daarom schakelt de Pico heel snel: 1000 keer per seconde.", "",
        "Hoe langer 'aan' per keer, hoe hoger de gemiddelde spanning.", "",
        "De motor is te traag om het knipperen te volgen: hij draait op het gemiddelde."], fill=BLUE_T, size=15)
    animeer(s, stappen)
    strip_empty(s)


def tech_hbrug():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Richting met een H-brug",
            "Achtergrond (±3 min). Klik 1: schakelaars A dicht, de stroom gaat van links naar rechts door de motor (rood): vooruit.\n"
            "Klik 2: schakelaars B dicht, de stroom gaat andersom (blauw): de motor draait de andere kant op.\n"
            "Een H-brug is een chip met vier elektronische schakelaars. De vorm van de schakeling lijkt op de letter H.\n"
            "In pico_car heeft elke motor twee PWM-pinnen (bijv. L_A en L_B). Car_Run zet PWM op de ene pin, Car_Back op de andere.\n"
            "Nooit A en B tegelijk: dan is er kortsluiting. Daarom zet de bibliotheek altijd één van de twee op 0.")
    for a in ((1.6, 2.0, 5.6, 2.0), (1.6, 5.9, 5.6, 5.9), (1.6, 2.0, 1.6, 5.9), (5.6, 2.0, 5.6, 5.9), (1.6, 3.95, 5.6, 3.95)):
        lijn(s, *a, color=BLACK, w=2)
    rood = polylijn(s, [(1.6, 2.0), (1.6, 3.95), (5.6, 3.95), (5.6, 5.9)], color=RED, w=6, pijl=True)
    blauw = polylijn(s, [(5.6, 2.0), (5.6, 3.95), (1.6, 3.95), (1.6, 5.9)], color=BLAUW, w=6, pijl=True)
    for x, yy, l in ((1.6, 2.55, "A"), (5.6, 2.55, "B"), (1.6, 4.75, "B"), (5.6, 4.75, "A")):
        lbox(s, x - 0.32, yy, 0.64, 0.6, GREY, l, color=NAVY, size=16)
    m = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(3.1), Inches(3.45), Inches(1.0), Inches(1.0))
    m.fill.solid(); m.fill.fore_color.rgb = WHITE; m.line.color.rgb = NAVY; m.line.width = Pt(2.5); m.shadow.inherit = False
    tf = m.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "M"; r.font.size = Pt(24); r.font.bold = True; r.font.color.rgb = NAVY
    tw1 = tandwiel(s, 3.2, 4.6, 0.8, fill=RED)
    tw2 = tandwiel(s, 3.2, 4.6, 0.8, fill=BLAUW)
    text(s, 2.6, 1.55, 2.0, 0.4, "+ batterij", size=14, bold=True, align=PP_ALIGN.CENTER)
    text(s, 2.6, 5.95, 2.0, 0.4, "− (GND)", size=14, bold=True, align=PP_ALIGN.CENTER)
    v = pill(s, 0.8, 6.4, 4.0, "A dicht  →  vooruit", fill=RED)
    a_ = pill(s, 0.8, 6.4, 4.0, "B dicht  →  achteruit", fill=BLAUW)
    text(s, 7.0, 1.6, 5.6, 0.5, "De Pico stuurt de H-brug aan", size=19, bold=True, color=NAVY)
    uitleg_rijen(s, 7.0, 2.2, 5.6, [
        ("Car_Run(l, r)", "pin A = PWM, pin B = 0  →  vooruit"),
        ("Car_Back(l, r)", "pin A = 0, pin B = PWM  →  achteruit"),
        ("Car_Stop()", "A = 0 en B = 0  →  motor staat stil"),
    ])
    text(s, 7.0, 5.1, 5.6, 1.2, "Een motor vraagt veel meer stroom dan een pin kan leveren. De H-brug schakelt de stroom van de batterij; de Pico geeft alleen de opdracht.",
         size=14, color=MUTED)
    animeer(s, [
        [(rood, "in", {}), (v, "in", {}), (tw1, "in", {}), (tw1, "draai", {"dur": 1500})],
        [(rood, "uit", {}), (v, "uit", {}), (tw1, "uit", {}), (blauw, "in", {"delay": 300}), (a_, "in", {"delay": 300}),
         (tw2, "in", {"delay": 300}), (tw2, "draai", {"dur": 1500, "links": True, "delay": 300})],
    ])
    strip_empty(s)


def tech_led():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Een LED aan een pin",
            "Achtergrond (±3 min). Klik 1: led.value(1) zet 3,3 V op de pin, er loopt stroom en de LED geeft licht.\n"
            "Klik 2: led.value(0) zet 0 V op de pin, er loopt geen stroom.\n"
            "Een diode laat stroom maar in één richting door. Andersom aangesloten brandt een LED dus niet.\n"
            "De weerstand beperkt de stroom tot enkele milliampère. Op de Pico zitten LED en weerstand al op het bordje.")
    lbox(s, 0.8, 2.45, 1.8, 1.1, NAVY, "Pico\npin 25", size=16)
    lijn(s, 2.6, 3.0, 3.4, 3.0, w=2.5)
    lbox(s, 3.4, 2.75, 1.0, 0.5, GREY, "R", color=NAVY, size=16, radius=0.05)
    lijn(s, 4.4, 3.0, 5.2, 3.0, w=2.5)
    gloed = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(4.85), Inches(2.35), Inches(1.3), Inches(1.3))
    gloed.fill.solid(); gloed.fill.fore_color.rgb = GLOED; gloed.line.fill.background(); gloed.shadow.inherit = False
    d = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, Inches(5.2), Inches(2.7), Inches(0.6), Inches(0.6))
    d.rotation = 90
    d.fill.solid(); d.fill.fore_color.rgb = RED; d.line.fill.background(); d.shadow.inherit = False
    lijn(s, 5.82, 2.7, 5.82, 3.3, color=RED, w=3.5)
    lijn(s, 5.82, 3.0, 6.6, 3.0, w=2.5)
    lijn(s, 6.6, 3.0, 6.6, 3.8, w=2.5)
    for x1, x2, yy in ((6.3, 6.9, 3.8), (6.4, 6.8, 3.93), (6.5, 6.7, 4.06)):
        lijn(s, x1, yy, x2, yy, w=2.5)
    text(s, 3.2, 3.35, 1.4, 0.4, "weerstand", size=13, align=PP_ALIGN.CENTER, color=MUTED)
    text(s, 4.9, 3.75, 1.2, 0.4, "LED", size=13, align=PP_ALIGN.CENTER, color=MUTED)
    text(s, 6.2, 4.15, 0.8, 0.4, "GND", size=13, align=PP_ALIGN.CENTER, color=MUTED)
    stroom = lijn(s, 2.8, 2.0, 6.4, 2.0, color=RED, w=3, pijl=True)
    stroom_t = text(s, 2.8, 1.6, 3.0, 0.4, "stroom", size=14, bold=True, color=RED)
    aan = pill(s, 0.8, 4.6, 4.2, "led.value(1)  →  3,3 V", fill=RED)
    uit = pill(s, 0.8, 4.6, 4.2, "led.value(0)  →  0 V", fill=NAVY)
    text(s, 0.8, 5.3, 6.3, 1.0, "De weerstand (R) beperkt de stroom tot een paar milliampère. Zonder weerstand gaat de LED of de pin kapot.",
         size=14, color=MUTED)
    card(s, 7.6, 1.7, 5.0, 4.4, "Wat is een LED?", [
        "LED = Light Emitting Diode.", "",
        "Een diode laat stroom maar in één richting door, van + naar −.", "",
        "Loopt er stroom door de LED, dan geeft hij licht.", "",
        "Pin.OUT maakt van de pin een uitgang: 1 = 3,3 V, 0 = 0 V."], fill=BLUE_T, size=15)
    animeer(s, [
        [(aan, "in", {}), (stroom, "in", {"delay": 200}), (stroom_t, "in", {"delay": 200}), (gloed, "in", {"delay": 500})],
        [(aan, "uit", {}), (stroom, "uit", {}), (stroom_t, "uit", {}), (gloed, "uit", {}), (uit, "in", {"delay": 300})],
    ])
    strip_empty(s)


def tech_i2c():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Het OLED-scherm en I2C",
            "Achtergrond (±4 min). Klik 1: de klok (SCL) tikt. Klik 2: op elke tik zet de Pico één bit op de datadraad (SDA); eerst het adres van het scherm.\n"
            "Klik 3: oled.text() tekent in het geheugen van de Pico, het framebuffer. Je ziet nog niets.\n"
            "Klik 4: oled.show() stuurt alle 512 bytes via I2C naar het scherm; nu verschijnt de tekst.\n"
            "Rekenvoorbeeld: 512 bytes x 9 bits / 100 000 tikken per seconde = ongeveer 0,05 seconde per show().\n"
            "Het getekende adres 0111100 is 0x3C; het laatste bit 0 betekent 'schrijven'.")
    lbox(s, 0.8, 1.8, 1.9, 1.5, NAVY, "Pico", size=20)
    scherm = box(s, 5.4, 1.8, 2.0, 1.5, BLACK, radius=0.05)
    hello = text(s, 5.55, 1.9, 1.8, 0.4, "Hello", size=18, bold=True, color=COMMENT, font="Courier New")
    text(s, 5.2, 3.35, 2.4, 0.4, "OLED (adres 0x3C)", size=13, align=PP_ALIGN.CENTER, color=MUTED)
    lijn(s, 2.7, 2.25, 5.4, 2.25, color=NAVY, w=2.5)
    lijn(s, 2.7, 3.0, 5.4, 3.0, color=RED, w=2.5)
    text(s, 2.8, 2.3, 2.6, 0.3, "SDA · pin 14 · data", size=12, color=NAVY, bold=True)
    text(s, 2.8, 3.05, 2.6, 0.3, "SCL · pin 15 · klok", size=12, color=RED, bold=True)
    klok = golf(s, 3.0, 2.62, 2.2, 0.3, duty=0.5, n=8, color=RED, dikte=2)
    data = golf(s, 3.0, 1.88, 2.2, 0.3, bits=[0, 1, 1, 1, 1, 0, 0, 0], color=NAVY, dikte=2)
    fb = box(s, 0.8, 4.05, 6.6, 1.3, LILAC_T)
    fb1 = text(s, 1.05, 4.15, 6.2, 0.45, "Framebuffer: het geheugen van de Pico", size=17, bold=True, color=NAVY)
    fb2 = text(s, 1.05, 4.65, 6.2, 0.6, [[("oled.text(\"Hello\", 0, 0)", {"font": "Courier New", "bold": True, "color": RED}),
                                          ("  tekent hier eerst: 128 × 32 pixels = 512 bytes", {})]], size=14)
    pijl = lijn(s, 1.75, 4.0, 1.75, 3.35, color=RED, w=3, pijl=True)
    show = pill(s, 0.8, 5.6, 6.6, "oled.show()  →  512 bytes via I2C naar het scherm", fill=RED)
    card(s, 7.9, 1.7, 4.7, 4.4, "I2C: praten over twee draden", [
        "SCL (klok): de Pico geeft het tempo aan, 100 000 tikken per seconde (freq=100000).", "",
        "SDA (data): bij elke tik leest het scherm één bit, 0 of 1.", "",
        "Eerst komt het adres (0x3C): 'scherm, luister!'. Zo kunnen meerdere apparaten dezelfde twee draden delen."],
        fill=BLUE_T, size=14)
    animeer(s, [
        [(klok, "in", {})],
        [(data, "in", {})],
        [(fb, "in", {}), (fb1, "in", {}), (fb2, "in", {})],
        [(pijl, "in", {}), (show, "in", {}), (hello, "in", {"delay": 700})],
    ])
    strip_empty(s)


def tech_buzzer():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Toonhoogte met PWM",
            "Achtergrond (±3 min). Klik per regel. In de buzzer zit een piëzo-plaatje dat bij elke puls even buigt: één tik.\n"
            "262 tikken per seconde hoor je als een lage toon (do), 1047 per seconde als een hoge toon: 4 keer zo vaak = 2 octaven hoger.\n"
            "duty_u16(500) betekent: elke puls is maar 500/65535 = ongeveer 1% van de tijd aan. In de tekening zijn de pulsen breder getekend.\n"
            "Verschil met de motor: bij de motor bepaalt de duty cycle de snelheid, bij de buzzer bepaalt de frequentie de toon.")
    rijen = [("BZ.freq(262)", "lage toon (do)", 3, 0.15, ")))"), ("BZ.freq(1047)", "hoge toon", 12, 0.15, ")))"),
             ("BZ.duty_u16(0)", "stil", 4, 0.0, "")]
    stappen, y = [], 1.7
    for c_, uitleg, n, d, geluid in rijen:
        lbl = text(s, 0.8, y, 5.6, 0.4, [[(c_, {"font": "Courier New", "bold": True, "color": RED}), ("   " + uitleg, {"bold": True})]], size=15)
        gl = golf(s, 0.8, y + 0.5, 4.6, 0.7, duty=d, n=n, color=NAVY)
        stap = [(lbl, "in", {}), (gl, "in", {})]
        if geluid:
            gt = text(s, 5.7, y + 0.3, 1.3, 0.9, geluid, size=30 if n < 10 else 40, bold=True, color=RED)
            stap.append((gt, "in", {"delay": 400}))
        stappen.append(stap)
        y += 1.45
    card(s, 7.3, 1.7, 5.3, 4.4, "Toonhoogte = hoe vaak per seconde", [
        "In de buzzer zit een plaatje dat bij elke puls even buigt: één tik.", "",
        "freq(262): 262 tikken per seconde → lage toon.", "",
        "freq(1047): 4 keer zo vaak → hoge toon.", "",
        "duty_u16(0): geen pulsen, dus stil."], fill=BLUE_T, size=15)
    animeer(s, stappen)
    strip_empty(s)


def tech_neopixel():
    s = new(L_TITLE_ONLY, "Hoe werkt het? Acht leds aan één draad",
            "Achtergrond (±3 min). Klik 1: elke NeoPixel krijgt 24 bits: 8 voor groen, 8 voor rood en 8 voor blauw (0–255 per kleur).\n"
            "Klik 2: pixels.show() stuurt alles na elkaar. De eerste led houdt de eerste 24 bits zelf en geeft de rest door, enzovoort.\n"
            "In het echt gaat dit met 800 000 bits per seconde: 8 x 24 = 192 bits duurt maar 0,24 ms. De animatie is sterk vertraagd.\n"
            "Net als bij het OLED-scherm: set_pixel() en fill() veranderen alleen het geheugen, pas show() verstuurt het.")
    lbox(s, 0.8, 1.9, 1.5, 1.0, NAVY, "Pico\npin 6", size=16)
    xs = [2.9 + k * 1.22 for k in range(8)]
    lijn(s, 2.3, 2.4, xs[-1] + 0.4, 2.4, color=NAVY, w=2.5)
    kleuren = [RGBColor(0xE0, 0x20, 0x20), RGBColor(0x20, 0xA0, 0x40), BLAUW, RGBColor(0xE8, 0xC0, 0x10),
               RGBColor(0x90, 0x30, 0xC0), RGBColor(0x10, 0xB0, 0xC0), RGBColor(0xFF, 0x80, 0x00), RGBColor(0xE0, 0x20, 0x20)]
    lichtjes = []
    for k, x in enumerate(xs):
        b = box(s, x, 2.0, 0.8, 0.8, GREY, radius=0.1)
        b.line.color.rgb = RGBColor(0x99, 0x99, 0x99); b.line.width = Pt(1)
        text(s, x, 2.85, 0.8, 0.35, str(k), size=13, align=PP_ALIGN.CENTER, color=MUTED)
        c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.12), Inches(2.12), Inches(0.56), Inches(0.56))
        c.fill.solid(); c.fill.fore_color.rgb = kleuren[k]; c.line.fill.background(); c.shadow.inherit = False
        lichtjes.append(c)
    bits_t = text(s, 0.8, 3.75, 2.5, 0.5, "Per led 24 bits:", size=17, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    g = lbox(s, 3.4, 3.7, 2.4, 0.6, RGBColor(0x20, 0xA0, 0x40), "8 bits groen")
    r_ = lbox(s, 5.9, 3.7, 2.4, 0.6, RGBColor(0xE0, 0x20, 0x20), "8 bits rood")
    b_ = lbox(s, 8.4, 3.7, 2.4, 0.6, BLAUW, "8 bits blauw")
    show = pill(s, 0.8, 4.55, 5.2, "pixels.show()  →  192 bits, één voor één", fill=RED)
    text(s, 0.8, 5.25, 11.8, 1.2, [
        "• De eerste led houdt de eerste 24 bits zelf en stuurt de rest door naar de volgende.",
        "• 800 000 bits per seconde: alle 8 leds zijn in een kwart milliseconde bijgewerkt (de animatie is vertraagd).",
        "• set_pixel() verandert alleen het geheugen; pas show() verstuurt alles, net als bij het OLED-scherm."], size=15)
    animeer(s, [
        [(bits_t, "in", {}), (g, "in", {}), (r_, "in", {"delay": 250}), (b_, "in", {"delay": 500})],
        [(show, "in", {})] + [(c, "in", {"delay": 400 + k * 350, "dur": 300}) for k, c in enumerate(lichtjes)],
    ])
    strip_empty(s)

# ---------------------------------------------------------------- titel + planning
titel("4: Programmeren van actoren",
      "Welkom. Vandaag laat je de robot dingen doen: rijden, licht geven, tekst tonen en geluid maken.\n"
      "Zoals altijd: korte uitleg op het juiste moment, de rest werk je zelfstandig uit met de online handleiding.")

agenda([
    ("12:30  ", "Introductie en terugblik"),
    ("12:45  ", "Motoren: opwarmer"),
    ("13:00  ", "LED"),
    ("13:25  ", "OLED-display"),
    ("14:00  ", "Pauze"),
    ("14:15  ", "Buzzer en functies"),
    ("14:50  ", "Alles combineren + NeoPixels (next level)"),
    ("15:30  ", "Afsluiting en vooruitblik"),
], "De tijden zijn richtlijnen. Wie sneller is, gaat door; NeoPixels is voor wie de rest af heeft.")

# ---------------------------------------------------------------- terugblik
s = new(L_TITLE_ONLY, "Opwarmer: wat doet de robot?",
        "Terugblik op les 3 (±3 min). Eerst voorspellen, dan pas vertellen.\n"
        "Antwoorden: 1) 2 seconden een bocht naar rechts (links sneller), daarna stop.\n"
        "2) Vier keer vooruit + draaien: een vierkant (als de draaitijd klopt).\n"
        "3) Hij stopt nooit: Car_Stop() ontbreekt. Noodstop = schakelaar op OFF.")
qs = ["Motor.Car_Run(200, 100)\ntime.sleep(2)\nMotor.Car_Stop()",
      "for i in range(4):\n    Motor.Car_Run(200, 200)\n    time.sleep(1)\n    Motor.Car_Right(200, 200)\n    time.sleep(0.5)\nMotor.Car_Stop()",
      "Motor.Car_Run(255, 255)\nprint(\"Klaar!\")"]
x = 0.8
for k, q in enumerate(qs):
    circle_num(s, x, 1.65, k + 1)
    code(s, x, 2.4, 3.75, q, size=13, h=2.4)
    box(s, x, 5.0, 3.75, 0.9, GREY)
    text(s, x + 0.2, 5.0, 3.35, 0.9, "Wat doet de robot? …", size=16, color=MUTED, italic=True, anchor=MSO_ANCHOR.MIDDLE)
    x += 4.02
strip_empty(s)

tech_microcontroller()
tech_pinout()
tech_usb()

# ---------------------------------------------------------------- wat is een actor
s = new(L_TITLE_ONLY, "Wat is een actor?",
        "Kernbegrip (±3 min). Een actor zet een signaal van de computer om in een fysieke actie: beweging, licht, geluid.\n"
        "Koppel aan het schema uit les 2: invoer (sensor) → beslissen (Pico) → uitvoer (actor). Les 4 = uitvoer, les 5 = invoer.")
flow = [("Sensor", "neemt waar", "les 5", LILAC_T, NAVY),
        ("Pico", "beslist met jouw code", "les 2 en 3", BLUE_T, NAVY),
        ("Actor", "voert een actie uit", "vandaag", RED_T, RED)]
x = 0.8
for k, (h, b, l, f, c) in enumerate(flow):
    box(s, x, 1.75, 3.6, 1.9, f)
    text(s, x + 0.3, 1.9, 3.0, 0.55, h, size=24, bold=True, color=c)
    text(s, x + 0.3, 2.5, 3.0, 0.5, b, size=17)
    text(s, x + 0.3, 3.05, 3.0, 0.45, l, size=15, italic=True, color=MUTED)
    if k < 2:
        text(s, x + 3.62, 2.25, 0.5, 0.8, "→", size=36, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
    x += 4.1
text(s, 0.8, 4.0, 11.8, 0.5, "Actoren op de Pico-robot", size=20, bold=True, color=NAVY)
acts = [("Motoren", "rijden en draaien"), ("LED", "aan en uit"), ("OLED-display", "tekst en pixels"),
        ("Buzzer", "piepjes en muziek"), ("NeoPixels", "8 kleuren-leds")]
x = 0.8
for k, (h, b) in enumerate(acts):
    box(s, x, 4.6, 2.2, 1.5, GREY)
    text(s, x + 0.2, 4.75, 1.9, 0.45, h, size=17, bold=True, color=RED if k < 4 else NAVY)
    text(s, x + 0.2, 5.25, 1.9, 0.7, b, size=14)
    x += 2.4
strip_empty(s)

# ---------------------------------------------------------------- leerdoelen
s = new(L_TITLE_ONLY, "Leerdoelen van vandaag",
        "Noem de vier actoren. NeoPixels is extra voor snelle studenten. Nieuw programmeerbegrip vandaag: de functie (def).")
card(s, 0.8, 1.7, 5.7, 4.4, "Je kunt…", [
    "• de motoren aansturen in een reeks bewegingen", "• een LED aan- en uitzetten",
    "• tekst tonen op het OLED-display", "• tonen en melodietjes spelen met de buzzer",
    "• actoren combineren in één programma"], fill=LILAC_T, size=19)
card(s, 6.9, 1.7, 5.7, 4.4, "Nieuw in Python", [
    [("def", {"font": "Courier New", "bold": True, "color": RED}), ("  een eigen functie maken", {})],
    [("while True:", {"font": "Courier New", "bold": True, "color": RED}), ("  blijven herhalen", {})],
    [("Pin, PWM", {"font": "Courier New", "bold": True, "color": RED}), ("  aansluitingen van de Pico", {})],
    "", "Next level: NeoPixels in alle kleuren"], fill=BLUE_T, size=19)
strip_empty(s)

website(["Open de website (link hieronder)", "Kies in het menu links Les 4",
         "Per actor: voorbeeldcode + opdracht", "Uitleg van de code via de link onder elk voorbeeld"],
        "Laat de website zien. Bij elk codevoorbeeld staat een link naar een pagina met regel-voor-regel uitleg.", IMG_SITE)

# ================================================================ DEEL 1
deel(L_DEEL_A, "Deel 1", "Motoren, LED en display",
     "Start deel 1 (12:45). Robot klaarzetten: batterijen, schakelaar, USB-kabel, Thonny verbonden.")

# ---------------------------------------------------------------- motoren
s = new(L_TITLE_ONLY, "Motoren: een reeks bewegingen",
        "Korte herhaling (±3 min). Een programma is een reeks opdrachten die van boven naar beneden wordt uitgevoerd.\n"
        "time.sleep() bepaalt hoe lang een beweging duurt. In de opwarmer schrijven ze dit programma zelf: het is de basis voor LED, display en buzzer.\n"
        "Veiligheid: robot op de grond of vasthouden.")
_, y2 = code(s, 0.8, 1.7, 6.2, "from pico_car import pico_car\nimport time\n\nMotor = pico_car()\n\nMotor.Car_Run(255, 255)   # vooruit\ntime.sleep(3)             # 3 seconden\nMotor.Car_Run(255, 120)   # bocht rechts\ntime.sleep(2)\nMotor.Car_Stop()", size=15)
uitleg_rijen(s, 7.3, 1.7, 5.3, [
    ("Car_Run(l, r)", "vooruit; snelheid 0–255 per motor"),
    ("Car_Back(l, r)", "achteruit"),
    ("Car_Run(255, 120)", "links sneller: bocht naar rechts"),
    ("Car_Stop()", "stoppen; ook tussendoor, met sleep"),
])
next_step(s, "opwarmer: motoren")
strip_empty(s)

tech_pwm()
tech_hbrug()

doen("Aan de slag: opwarmer motoren", [
    ("Opwarmer  ", "3 s vooruit, 2 s bocht naar rechts, stop"),
    ("Of  ", "gebruik je programma van les 3, opdracht 1"),
    ("Tip: ", "zet bij elke stap een # comment"),
], "Opwarmer motoren (±5–10 min). Robot op de grond. Dit programma breiden ze straks uit met de LED, het display en de buzzer.",
    foot="Lesmateriaal: les 4, Motoren")

# ---------------------------------------------------------------- LED
s = new(L_TITLE_ONLY, "LED: aan en uit",
        "Just-in-time uitleg (±4 min). Een Pin is een aansluitpunt van de Pico. Pin 25 is de LED op de Pico zelf.\n"
        "value(1) = aan, value(0) = uit. while True herhaalt eindeloos; stoppen met de Stop-knop in Thonny.\n"
        "Checkvraag: 'Hoe laat je de LED sneller knipperen?'")
_, y2 = code(s, 0.8, 1.7, 6.2, "import machine\nimport time\n\nled = machine.Pin(25, machine.Pin.OUT)\n\nwhile True:\n    led.value(1)      # aan\n    time.sleep(1)\n    led.value(0)      # uit\n    time.sleep(1)", size=16)
uitleg_rijen(s, 7.3, 1.7, 5.3, [
    ("Pin(25, Pin.OUT)", "aansluiting 25 als uitgang"),
    ("led.value(1)", "stroom aan: LED brandt"),
    ("led.value(0)", "stroom uit: LED uit"),
    ("while True:", "blijf herhalen tot je op Stop drukt"),
])
next_step(s, "opdracht LED")
strip_empty(s)

tech_led()

doen("Aan de slag: LED", [
    ("Opdracht  ", "Breid je motorprogramma uit: LED aan als de robot rijdt, uit als hij stopt"),
    ("Extra  ", "Laat de LED knipperen terwijl de robot achteruit rijdt"),
], "Opdracht LED (±15 min). Hint: zet led.value(1) vlak voor Car_Run en led.value(0) vlak na Car_Stop.\n"
   "Knipperen tijdens rijden: een for-loop met korte sleeps terwijl de motoren draaien.",
    foot="Lesmateriaal: les 4, LED")

# ---------------------------------------------------------------- display
s = new(L_TITLE_ONLY, "OLED-display: tekst op het scherm",
        "Just-in-time uitleg (±5 min). Het scherm is 128 x 32 pixels. Positie (0, 0) is linksboven; y gaat naar beneden.\n"
        "Belangrijk: oled.text() tekent eerst in het geheugen, pas oled.show() zet het op het scherm. oled.fill(0) maakt alles zwart.\n"
        "Checkvraag: 'Waarom zie je niets als je show() vergeet?'")
# schermpje
box(s, 0.8, 1.75, 5.6, 1.6, BLACK, radius=0.04)
text(s, 1.0, 1.85, 5.2, 0.5, "Hello", size=22, color=COMMENT, font="Courier New", bold=True)
text(s, 1.0, 2.45, 5.2, 0.5, "World", size=22, color=COMMENT, font="Courier New", bold=True)
text(s, 0.8, 3.45, 5.6, 0.4, [[("(0, 0)", {"bold": True, "font": "Courier New"}), (" linksboven  ·  x → 128  ·  y ↓ 32", {})]], size=14, color=MUTED)
code(s, 0.8, 4.0, 5.6, "oled.text(\"Hello\", 0, 0)\noled.text(\"World\", 0, 10)\noled.show()\noled.fill(0)   # scherm wissen", size=15)
uitleg_rijen(s, 6.9, 1.7, 5.7, [
    ("I2C(1, scl=15, sda=14)", "de verbinding met het scherm"),
    ("SSD1306_I2C(128, 32, i2c)", "het scherm: 128 x 32 pixels"),
    ("oled.text(tekst, x, y)", "tekst tekenen op positie x, y"),
    ("oled.show()", "pas nu verschijnt het op het scherm"),
    ("oled.fill(0)", "alles wissen (zwart)"),
])
next_step(s, "opdracht display")
strip_empty(s)

tech_i2c()

doen("Aan de slag: display", [
    ("Opdracht  ", "Toon \"Pico Robot\" als de robot rijdt en \"Stopped\" als hij stopt"),
    ("Extra  ", "Laat een getal aftellen op het scherm: 3, 2, 1, start!"),
], "Opdracht display (±15 min). Veelgemaakte fout: oude tekst blijft staan. Oplossing: eerst oled.fill(0), dan text(), dan show().\n"
   "Getallen tonen: oled.text(str(i), 0, 0).",
    foot="Lesmateriaal: les 4, Display")

pauze("Pauze\n14:15 verder met deel 2",
      "Pauze (14:00–14:15). Robot uitzetten (schakelaar OFF) zodat de batterijen niet leeglopen.")

# ================================================================ DEEL 2
deel(L_DEEL_B, "Deel 2", "Buzzer, functies en alles combineren",
     "Start deel 2 (14:15). Waarschuw: met 20 piepende robots wordt het luid. Spreek af: korte tonen testen.")

# ---------------------------------------------------------------- buzzer
s = new(L_TITLE_ONLY, "Buzzer: tonen maken",
        "Just-in-time uitleg (±5 min). De frequentie (Hz) bepaalt de toonhoogte: hoger getal = hogere toon.\n"
        "duty_u16 zet het geluid aan (500) of uit (0). Vergeet je duty_u16(0), dan blijft de buzzer piepen.\n"
        "Probeer samen: 262 Hz (do) en 523 Hz (do, een octaaf hoger).")
_, y2 = code(s, 0.8, 1.7, 6.2, "from machine import Pin, PWM\nimport time\n\nBZ = PWM(Pin(22))      # buzzer op pin 22\n\nBZ.freq(1000)          # toonhoogte in Hz\nBZ.duty_u16(500)       # geluid aan\ntime.sleep(0.2)        # 0,2 seconde\nBZ.duty_u16(0)         # geluid uit!", size=15)
uitleg_rijen(s, 7.3, 1.7, 5.3, [
    ("PWM(Pin(22))", "aan/uit schakelen, heel snel"),
    ("BZ.freq(1000)", "toonhoogte: 1000 trillingen per seconde"),
    ("BZ.duty_u16(500)", "geluid aan"),
    ("BZ.duty_u16(0)", "geluid uit, anders blijft hij piepen"),
])
box(s, 0.8, y2 + 0.25, 6.2, 0.75, BLUE_T)
text(s, 1.0, y2 + 0.25, 5.8, 0.75, [[("Lage toon ", {"bold": True}), ("262 Hz    ", {"font": "Courier New"}),
                                    ("Hoge toon ", {"bold": True}), ("1047 Hz", {"font": "Courier New"})]],
     size=16, anchor=MSO_ANCHOR.MIDDLE)
next_step(s, "opdracht buzzer")
strip_empty(s)

tech_buzzer()

# ---------------------------------------------------------------- functies
s = new(L_TITLE_ONLY, "Nieuw: een eigen functie met def",
        "Just-in-time uitleg (±5 min). De handleiding begint met def piep(); het liedje met def music() is een extra. Een functie is een blokje code met een naam\n"
        "dat je zo vaak kunt aanroepen als je wilt. Net als print(), maar dan zelfgemaakt.\n"
        "Laat zien: definiëren (def) doet nog niets; pas aanroepen (piep()) voert de code uit.")
code(s, 0.8, 1.7, 6.2, "def piep():\n    BZ.freq(1000)\n    BZ.duty_u16(500)\n    time.sleep(0.2)\n    BZ.duty_u16(0)\n\n# gebruiken:\nMotor.Car_Run(200, 200)\npiep()\ntime.sleep(2)\nMotor.Car_Stop()\npiep()\npiep()", size=15)
card(s, 7.3, 1.7, 5.3, 2.0, "def  =  maken", ["Je geeft een stukje code een naam.", "Er gebeurt nog niets."],
     fill=LILAC_T, size=16)
card(s, 7.3, 3.9, 5.3, 2.0, "piep()  =  gebruiken", ["Elke keer dat je piep() schrijft,", "wordt de code uitgevoerd."],
     fill=BLUE_T, size=16)
next_step(s, "opdracht buzzer")
strip_empty(s)

doen("Aan de slag: buzzer", [
    ("1  ", "Schrijf de functie piep() en roep hem twee keer aan"),
    ("2  ", "Opdracht: piep() als de robot gaat rijden en als hij stopt"),
    ("Extra  ", "Speel het liedje af met music() (lijst met tonen, les 2b)"),
    ("Extra  ", "Maak een eigen functie, bijvoorbeeld sirene() of toeter()"),
], "Opdracht buzzer (±20 min). Laat studenten de functie piep() zelf schrijven in plaats van overtypen.",
    foot="Lesmateriaal: les 4, Buzzer")

# ---------------------------------------------------------------- neopixels
s = new(L_TITLE_ONLY, "Next level: NeoPixels",
        "Voor wie klaar is (±3 min uitleg, of laten lezen). Elke NeoPixel heeft drie kleine leds: rood, groen en blauw.\n"
        "Door ze te mengen maak je elke kleur. Gebruik kleine waarden (0–30): ze zijn erg fel en de batterij loopt snel leeg.")
code(s, 0.8, 1.7, 6.2, "from pico_car import ws2812b\nimport time\n\npixels = ws2812b(8, 0)        # 8 leds\n\npixels.fill(10, 0, 0)         # alles rood\npixels.show()\ntime.sleep(1)\n\npixels.set_pixel(0, 0, 0, 20) # led 0 blauw\npixels.show()", size=15)
kleuren = [("rood", (10, 0, 0), RGBColor(0xE0, 0x20, 0x20)), ("groen", (0, 10, 0), RGBColor(0x20, 0xA0, 0x40)),
           ("blauw", (0, 0, 10), RGBColor(0x20, 0x60, 0xE0)), ("geel", (10, 10, 0), RGBColor(0xE8, 0xC0, 0x10)),
           ("paars", (10, 0, 10), RGBColor(0x90, 0x30, 0xC0)), ("wit", (10, 10, 10), RGBColor(0xCC, 0xCC, 0xCC))]
y = 1.7
for k, (naam, rgb, col) in enumerate(kleuren):
    cx = 7.3 + (k % 2) * 2.7
    cy = 1.7 + (k // 2) * 1.05
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx), Inches(cy + 0.1), Inches(0.6), Inches(0.6))
    c.fill.solid(); c.fill.fore_color.rgb = col; c.line.fill.background(); c.shadow.inherit = False
    text(s, cx + 0.75, cy + 0.05, 1.9, 0.35, naam, size=15, bold=True, color=NAVY)
    text(s, cx + 0.75, cy + 0.4, 1.9, 0.35, "%d, %d, %d" % rgb, size=14, font="Courier New")
box(s, 7.3, 4.95, 5.3, 1.15, RED_T)
text(s, 7.5, 4.95, 4.9, 1.15, [[("Tip: ", {"bold": True, "color": RED}), ("houd de waarden laag (0–30). NeoPixels zijn fel en zuigen de batterij leeg.", {})]],
     size=15, anchor=MSO_ANCHOR.MIDDLE)
strip_empty(s)

tech_neopixel()

doen("Aan de slag: alles samen", [
    ("Combineer  ", "minimaal drie actoren in één programma"),
    ("Bijvoorbeeld  ", "rijden + tekst op het display + piepje bij elke bocht"),
    ("Next level  ", "NeoPixels in een kleur die past bij de richting"),
    ("Gebruik  ", "eigen functies: vooruit(), bocht(), piep()"),
], "Eindopdracht (tot ±15:30). Moedig het gebruik van functies aan: dat maakt de code overzichtelijk.\n"
   "Laat aan het eind 1 of 2 robotshows zien.",
    foot="Lesmateriaal: les 4, alle onderdelen")

# ---------------------------------------------------------------- hulpkaart
s = new(L_TITLE_ONLY, "Hulpkaart: het werkt niet, wat nu?",
        "Kan blijven staan tijdens het werken.")
kaartgrid(s, [
    ("Display blijft leeg", ["oled.show() vergeten?", "Tekst buiten beeld (y > 24)?"]),
    ("Oude tekst blijft staan", ["Eerst oled.fill(0)", "dan text() en show()"]),
    ("Buzzer blijft piepen", ["BZ.duty_u16(0) vergeten", "Noodstop: Stop in Thonny"]),
    ("Programma stopt niet", ["while True stopt nooit", "Stop-knop of Ctrl+C"]),
    ("ImportError", ["pico_car met kleine letters", "pico_car.py op de Pico?"]),
    ("Functie doet niets", ["Alleen def geschreven?", "Ook aanroepen: piep()"]),
])
strip_empty(s)

# ---------------------------------------------------------------- afsluiting
s = new(L_TITLE_ONLY, "Afsluiting: wat kun je nu?",
        "Afsluiting (15:30, ±10 min). Laat 1 of 2 robotshows zien. Schakelaar op OFF.\n"
        "Vooruitblik: in les 5 laat je de robot waarnemen met sensoren en daarop reageren.")
checklist(s, 0.8, 1.75, ["Motoren in een reeks bewegingen", "LED aan en uit", "Tekst op het OLED-display",
                         "Tonen met de buzzer", "Eigen functies met def", "Actoren combineren"])
box(s, 6.9, 1.7, 5.7, 4.5, BLUE_T)
text(s, 7.15, 1.85, 5.2, 0.5, "Volgende week: sensoren", size=20, bold=True, color=NAVY)
y = 2.55
for h_, b in [("Ultrasoon", "hoe ver is de muur?"), ("Trackingsensoren", "zie ik een zwarte lijn?"),
              ("Lichtsensoren", "hoe licht is het? (extra)")]:
    circle_num(s, 7.15, y, "→", fill=RED, d=0.45, size=14)
    text(s, 7.8, y - 0.05, 4.6, 0.55, [[(h_ + "  ", {"bold": True}), (b, {})]], size=17, anchor=MSO_ANCHOR.MIDDLE)
    y += 0.8
text(s, 7.15, 5.0, 5.2, 0.9, "Dan reageert de robot zelf op zijn omgeving: sensor → beslissen → actor.", size=16, italic=True, color=MUTED)
strip_empty(s)

afronden(OUT, "Vragen? Schakelaar op OFF en de robot veilig opbergen.")
