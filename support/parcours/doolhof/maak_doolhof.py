"""Magazijn-doolhof voor de ultrasoon-versie van de Vabok Pico-robot.

Grid 4 x 7 vakken van 210 x 210 mm (840 x 1470 mm). Wanden staan op de
vakgrenzen (MDF tussen aluminium profielen), de robot rijdt door de vakken en
meet met de ultrasone sensor de afstand tot de wand voor hem. Een doorlopend
raster van zwarte lijnen (18 mm) door het midden van alle vakken vormt in elk
vak een kruispunt: de IR-sensoren kunnen er vakken mee tellen.

Uitvoer:
  doolhof_840x1470.pdf    - ware grootte op één vel (rolprinter / plotter)
  doolhof_4xA1.pdf        - vier A1-vellen liggend, elk 2 rijen (laatste 1 rij); langs de snijlijn knippen en aan elkaar plakken
  doolhof_preview_A4.pdf  - verkleinde preview
  wandenlijst.txt         - welke wanden waar staan

Gebruik: python maak_doolhof.py
"""
import random
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import Color, black, white

KOLOMMEN, RIJEN, VAK = 4, 7, 210.0
W, H = KOLOMMEN * VAK, RIJEN * VAK      # 840 x 1470 mm
LIJN = 18.0                             # spoorbreedte middenlijnen
SQ = 40.0                               # stellingvak 40 x 40 mm
STOP_L = 80.0                           # stopbalk 18 x 80 mm
WAND_DIK = 12.0                         # getekende wanddikte (MDF + speling)
PROFIEL = 20.0                          # aluminium profiel 20 x 20

# Vakken: (kolom, rij), rij 0 = boven. Letters:
#   R = stelling (dummy, niet berijdbaar)   P = gangpad   D = doodlopend (misleiding)
#   E = expeditie (start)   1/2/3 = ST1/ST2/ST3   T = titelblok (niet berijdbaar)
PLATTEGROND = [
    "RPP1",
    "RPP2",
    "RPDR",
    "PPP3",
    "PRRR",
    "PRRR",
    "ERTT",
]

# Open doorgangen tussen buurvakken; alle andere grenzen zijn wanden.
DOORGANGEN = [
    ((0, 6), (0, 5)), ((0, 5), (0, 4)), ((0, 4), (0, 3)),
    ((0, 3), (1, 3)), ((1, 3), (2, 3)),
    ((2, 3), (3, 3)),                       # naar ST3
    ((1, 3), (1, 2)), ((1, 2), (2, 2)),     # doodlopend D1 (misleiding)
    ((1, 2), (1, 1)), ((1, 1), (2, 1)), ((2, 1), (3, 1)),   # naar ST2
    ((1, 1), (1, 0)), ((1, 0), (2, 0)), ((2, 0), (3, 0)),   # naar ST1
]

ORANJE = Color(0.93, 0.42, 0.10)
GEEL = Color(0.98, 0.80, 0.10)
BLAUW = Color(0.13, 0.40, 0.75)
MDF = Color(0.72, 0.55, 0.38)
ALU = Color(0.55, 0.57, 0.60)


def soort(c, r):
    return PLATTEGROND[r][c]


def berijdbaar(c, r):
    return soort(c, r) not in "RT"


def midden(c, r):
    return (VAK * (c + 0.5), VAK * (r + 0.5))


def open_tussen(a, b):
    return (a, b) in DOORGANGEN or (b, a) in DOORGANGEN


def controleer_bereikbaar():
    """BFS vanuit de expeditie: elk berijdbaar vak (en zeker ST1-ST3) moet bereikbaar zijn."""
    start = [(c, r) for r in range(RIJEN) for c in range(KOLOMMEN) if soort(c, r) == "E"][0]
    gezien, rij = {start: None}, [start]
    while rij:
        a = rij.pop(0)
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            b = (a[0] + d[0], a[1] + d[1])
            if 0 <= b[0] < KOLOMMEN and 0 <= b[1] < RIJEN and b not in gezien \
                    and berijdbaar(*b) and open_tussen(a, b):
                gezien[b] = a
                rij.append(b)
    for (a, b) in DOORGANGEN:
        assert berijdbaar(*a) and berijdbaar(*b), "doorgang naar stelling/titel: %s-%s" % (a, b)
        assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1, "geen buurvakken: %s-%s" % (a, b)
    missend = [(c, r) for r in range(RIJEN) for c in range(KOLOMMEN)
               if berijdbaar(c, r) and (c, r) not in gezien]
    if missend:
        raise SystemExit("Niet bereikbaar vanuit de expeditie: %s" % missend)
    routes = {}
    for (c, r), v in gezien.items():
        if soort(c, r) in "123":
            pad, n = [], (c, r)
            while n:
                pad.append(n)
                n = gezien[n]
            routes["ST" + soort(c, r)] = pad[::-1]
    return routes


def wanden():
    """Lijst van wanden als ((x0, y0), (x1, y1)) op vakgrenzen."""
    lijst = []
    for r in range(RIJEN):
        for c in range(KOLOMMEN):
            # rechtergrens
            if c + 1 < KOLOMMEN:
                a, b = (c, r), (c + 1, r)
                if (berijdbaar(*a) or berijdbaar(*b)) and not open_tussen(a, b):
                    lijst.append((((c + 1) * VAK, r * VAK), ((c + 1) * VAK, (r + 1) * VAK)))
            # ondergrens
            if r + 1 < RIJEN:
                a, b = (c, r), (c, r + 1)
                if (berijdbaar(*a) or berijdbaar(*b)) and not open_tussen(a, b):
                    lijst.append(((c * VAK, (r + 1) * VAK), ((c + 1) * VAK, (r + 1) * VAK)))
    # buitenrand
    for c in range(KOLOMMEN):
        lijst.append(((c * VAK, 0), ((c + 1) * VAK, 0)))
        lijst.append(((c * VAK, H), ((c + 1) * VAK, H)))
    for r in range(RIJEN):
        lijst.append(((0, r * VAK), (0, (r + 1) * VAK)))
        lijst.append(((W, r * VAK), (W, (r + 1) * VAK)))
    return lijst


def teken(c, s, ox=0.0, oy=0.0, met_wanden=True, schaalbalk=True):
    """Teken het doolhof. s = schaal, (ox, oy) = verschuiving in mm (voor de A1-delen)."""
    k = mm * s
    rnd = random.Random(11)

    def X(x):
        return (x - ox) * k

    def Y(y):
        return (H - y - oy) * k

    def rect(x0, y0, x1, y1, fill, stroke=None, lw=1.0, r=0):
        if fill:
            c.setFillColor(fill)
        if stroke:
            c.setStrokeColor(stroke)
            c.setLineWidth(lw * k)
        args = dict(fill=1 if fill else 0, stroke=1 if stroke else 0)
        if r:
            c.roundRect(X(x0), Y(y1), (x1 - x0) * k, (y1 - y0) * k, r * k, **args)
        else:
            c.rect(X(x0), Y(y1), (x1 - x0) * k, (y1 - y0) * k, **args)

    def lijn(x0, y0, x1, y1, kleur, lw):
        c.setStrokeColor(kleur)
        c.setLineWidth(lw * k)
        c.line(X(x0), Y(y0), X(x1), Y(y1))

    def tekst(x, y, t, size, kleur, font="Helvetica-Bold", centreer=True, rot=0):
        c.saveState()
        c.setFillColor(kleur)
        c.setFont(font, size * k)
        c.translate(X(x), Y(y))
        c.rotate(rot)
        (c.drawCentredString if centreer else c.drawString)(0, -size * k * 0.35, t)
        c.restoreState()

    def doos(x0, y0, x1, y1):
        t = rnd.uniform(-0.05, 0.05)
        rect(x0, y0, x1, y1, Color(0.80 + t, 0.62 + t, 0.42 + t), Color(0.55 + t, 0.40 + t, 0.25 + t), 0.5)
        if (x1 - x0) >= (y1 - y0):
            ym = (y0 + y1) / 2
            rect(x0 + 1, ym - 1.5, x1 - 1, ym + 1.5, Color(0.88 + t, 0.74 + t, 0.55 + t))
        else:
            xm = (x0 + x1) / 2
            rect(xm - 1.5, y0 + 1, xm + 1.5, y1 - 1, Color(0.88 + t, 0.74 + t, 0.55 + t))

    def pallet(x0, y0, x1, y1):
        hout = Color(0.78, 0.60, 0.38)
        rect(x0, y0, x1, y1, Color(0.86, 0.70, 0.48), hout, 0.6)
        for i in range(5):
            yy = y0 + (y1 - y0) * (i + 0.5) / 5
            lijn(x0 + 0.5, yy, x1 - 0.5, yy, hout, (y1 - y0) / 5 * 0.55)
        m = 2.5
        if rnd.random() < 0.2:   # krimpfolie
            rect(x0 + m, y0 + m, x1 - m, y1 - m, Color(0.80, 0.82, 0.85), Color(0.62, 0.64, 0.68), 0.5)
            for i in range(1, 4):
                yy = y0 + (y1 - y0) * i / 4
                lijn(x0 + m + 1, yy, x1 - m - 1, yy, Color(0.92, 0.93, 0.95), 0.8)
            return
        nx, ny = 3, 2
        bw, bh = (x1 - x0 - 2 * m) / nx, (y1 - y0 - 2 * m) / ny
        for i in range(nx):
            for j in range(ny):
                if rnd.random() < 0.08:
                    continue
                doos(x0 + m + i * bw + 0.6, y0 + m + j * bh + 0.6,
                     x0 + m + (i + 1) * bw - 0.6, y0 + m + (j + 1) * bh - 0.6)

    def stellingvak(col, row):
        """Palletstelling van bovenaf in één vak."""
        x0, y0 = col * VAK + 16, row * VAK + 16
        x1, y1 = (col + 1) * VAK - 16, (row + 1) * VAK - 16
        rect(x0, y0, x1, y1, Color(0.85, 0.85, 0.84))
        bh = (y1 - y0) / 2
        for j in range(2):
            pallet(x0 + 5, y0 + j * bh + 5, x1 - 5, y0 + (j + 1) * bh - 5)
        oranje = Color(0.93, 0.47, 0.10)
        staal = Color(0.16, 0.20, 0.28)
        for j in range(3):
            lijn(x0, y0 + j * bh, x1, y0 + j * bh, oranje, 2.5)
        for j in range(3):
            for xx in (x0, x1):
                rect(xx - 2.5, y0 + j * bh - 2.5, xx + 2.5, y0 + j * bh + 2.5, staal)

    # ---- witte vloer + dunne vakgrenzen (hulp bij het plaatsen van wanden)
    rect(0, 0, W, H, white, Color(0.75, 0.75, 0.75), 0.5)
    for col in range(1, KOLOMMEN):
        lijn(col * VAK, 0, col * VAK, H, Color(0.82, 0.82, 0.82), 0.6)
    for row in range(1, RIJEN):
        lijn(0, row * VAK, W, row * VAK, Color(0.82, 0.82, 0.82), 0.6)

    # ---- vakken
    for row in range(RIJEN):
        for col in range(KOLOMMEN):
            t = soort(col, row)
            cx, cy = midden(col, row)
            if t == "E":
                rect(col * VAK + 8, row * VAK + 8, (col + 1) * VAK - 8, (row + 1) * VAK - 8,
                     Color(1.0, 0.90, 0.80))
                tekst(cx - 52, row * VAK + 160, "EXPEDITIE", 10, ORANJE)
                tekst(cx - 52, row * VAK + 174, "start", 9, ORANJE, font="Helvetica")
            elif t in "123":
                rect(col * VAK + 8, row * VAK + 8, (col + 1) * VAK - 8, (row + 1) * VAK - 8,
                     Color(0.90, 0.94, 1.0))
            elif t == "D":
                tekst(cx + 52, row * VAK + 40, "doodlopend", 8, Color(0.75, 0.75, 0.75), font="Helvetica")

    # ---- doorlopend lijnenraster door het midden van alle vakken (zoals op de foto)
    for col in range(KOLOMMEN):
        x = VAK * (col + 0.5)
        rect(x - LIJN / 2, 0, x + LIJN / 2, H, black)
    for row in range(RIJEN):
        y = VAK * (row + 0.5)
        rect(0, y - LIJN / 2, W, y + LIJN / 2, black)

    # ---- stellingen en titelvakken bedekken het raster (niet berijdbaar)
    for row in range(RIJEN):
        for col in range(KOLOMMEN):
            if soort(col, row) in "RT":
                rect(col * VAK, row * VAK, (col + 1) * VAK, (row + 1) * VAK, white)
            if soort(col, row) == "R":
                stellingvak(col, row)

    # ---- stellingvakken 40 x 40 (blokje) met label
    for row in range(RIJEN):
        for col in range(KOLOMMEN):
            t = soort(col, row)
            if t in "123":
                cx, cy = midden(col, row)
                rect(cx - SQ / 2, cy - SQ / 2, cx + SQ / 2, cy + SQ / 2, Color(1.0, 0.97, 0.85), GEEL, 3)
                lijn(cx - 5, cy, cx + 5, cy, Color(0.5, 0.5, 0.5), 0.6)
                lijn(cx, cy - 5, cx, cy + 5, Color(0.5, 0.5, 0.5), 0.6)
                rect(cx + 27, row * VAK + 22, cx + 77, row * VAK + 42, BLAUW, r=3)
                tekst(cx + 52, row * VAK + 32, "ST" + t, 12, white)

    # ---- wanden (MDF) en profielen (alu), zodat je ziet waar ze moeten staan
    lijst = wanden()
    hoeken = set()
    for (p, q) in lijst:
        hoeken.update((p, q))
        if not met_wanden:
            continue
        (x0, y0), (x1, y1) = p, q
        if x0 == x1:
            rect(x0 - WAND_DIK / 2, y0, x0 + WAND_DIK / 2, y1, MDF)
        else:
            rect(x0, y0 - WAND_DIK / 2, x1, y0 + WAND_DIK / 2, MDF)
    for (x, y) in (hoeken if met_wanden else []):
        rect(max(0, x - PROFIEL / 2), max(0, y - PROFIEL / 2),
             min(W, x + PROFIEL / 2), min(H, y + PROFIEL / 2), ALU)

    # ---- titelblok in de vakken T
    tx0, ty0 = 2 * VAK + 16, (RIJEN - 1) * VAK + 16
    tx1, ty1 = 4 * VAK - 16, RIJEN * VAK - 16
    rect(tx0, ty0, tx1, ty1, white, Color(0.75, 0.75, 0.75), 0.8, r=5)
    donker, grijs = Color(0.25, 0.25, 0.28), Color(0.4, 0.4, 0.4)
    tekst(tx0 + 12, ty0 + 22, "Magazijn - doolhof (ultrasoon)", 15, donker, centreer=False)
    regels = [
        "Vabok Robotica met Python  |  %d x %d mm, schaal 1:1" % (W, H),
        "Grid %d x %d vakken van 210 x 210 mm" % (KOLOMMEN, RIJEN),
        "Bruin = MDF-wand, grijs = aluminium profiel",
        "Lijnenraster 18 mm: kruispunt in elk vak, om te tellen",
        "Wanden: %d stuks van 210 mm, profielen: %d" % (len(lijst), len(hoeken)),
    ]
    for i, t in enumerate(regels):
        tekst(tx0 + 12, ty0 + 42 + i * 13, t, 8.5, grijs, font="Helvetica", centreer=False)
    if schaalbalk:
        sx, sy = tx0 + 12, ty1 - 24
        c.setFillColor(grijs)
        c.rect(X(sx), Y(sy + 3), 100 * k, 3 * k, fill=1, stroke=0)
        for i in range(0, 101, 50):
            c.rect(X(sx + i) - 0.3 * k, Y(sy + 6), 0.6 * k, 6 * k, fill=1, stroke=0)
        tekst(sx + 105, sy + 1, "100 mm (controleer na printen)", 7, grijs, font="Helvetica", centreer=False)

    return lijst, hoeken


def wandenlijst(lijst, hoeken, bestand):
    def vaknaam(x, y):
        return "%s%d" % ("ABCD"[int(x // VAK)] if x < W else "D", int(y // VAK) + 1 if y < H else RIJEN)
    regels = ["Wandenlijst magazijn-doolhof (grid %d x %d, vak 210 mm)" % (KOLOMMEN, RIJEN),
              "Expeditie (start) = vak linksonder.",
              "Coördinaten in mm vanaf de linkerbovenhoek.", ""]
    binnen = [w for w in lijst if not (w[0][0] == w[1][0] in (0, W) or w[0][1] == w[1][1] in (0, H))]
    regels.append("Buitenrand: %d wanden" % (len(lijst) - len(binnen)))
    regels.append("Binnenwanden: %d" % len(binnen))
    for (p, q) in binnen:
        richting = "verticaal " if p[0] == q[0] else "horizontaal"
        regels.append("  %s  van (%4d, %4d) naar (%4d, %4d)" % (richting, p[0], p[1], q[0], q[1]))
    regels += ["", "Totaal: %d wanden van 210 mm, %d profielen" % (len(lijst), len(hoeken))]
    open(bestand, "w", encoding="utf-8").write("\n".join(regels) + "\n")


def maak():
    routes = controleer_bereikbaar()
    for naam in sorted(routes):
        print("%s: %s" % (naam, " -> ".join("%s%d" % ("ABCD"[c], r + 1) for c, r in routes[naam])))
    # ware grootte op één vel
    c = canvas.Canvas("doolhof_%dx%d.pdf" % (W, H), pagesize=(W * mm, H * mm))
    c.setTitle("Vabok magazijn-doolhof")
    lijst, hoeken = teken(c, 1.0)
    c.showPage()
    c.save()
    # drie A1-vellen liggend, elk twee rijen
    a1w, a1h = 841.0, 594.0
    ndelen = (RIJEN + 1) // 2
    c = canvas.Canvas("doolhof_%dxA1.pdf" % ndelen, pagesize=(a1w * mm, a1h * mm))
    c.setTitle("Vabok magazijn-doolhof (%d x A1)" % ndelen)
    for deel in range(ndelen):
        nrij = min(2, RIJEN - 2 * deel)
        c.saveState()
        bx, by = (a1w - W) / 2, (a1h - nrij * VAK) / 2    # plaats van de strook op het vel
        c.translate(bx * mm, by * mm)
        p = c.beginPath()
        p.rect(0, 0, W * mm, nrij * VAK * mm)
        c.clipPath(p, stroke=0, fill=0)
        # teken met verschuiving: strook = rijen 2*deel en 2*deel+1
        oy = H - nrij * VAK - deel * 2 * VAK
        teken(c, 1.0, 0, oy)
        c.restoreState()
        # snijlijnen en tekst
        c.setStrokeColor(Color(0.6, 0.6, 0.6))
        c.setLineWidth(0.3)
        c.setDash([4, 3])
        for yy in (by, by + nrij * VAK):
            c.line(0, yy * mm, a1w * mm, yy * mm)
        c.setDash([])
        c.setFillColor(Color(0.4, 0.4, 0.4))
        c.setFont("Helvetica", 9)
        c.drawString(10 * mm, (by + nrij * VAK + 6) * mm,
                     "Deel %d van %d (rij %d-%d)  -  knip langs de stippellijnen, deel 1 boven, deel %d onder"
                     % (deel + 1, ndelen, 2 * deel + 1, 2 * deel + nrij, ndelen))
        c.showPage()
    c.save()
    # preview
    s = 297.0 / H
    c = canvas.Canvas("doolhof_preview_A4.pdf", pagesize=(210 * mm, 297 * mm))
    c.translate((210 - W * s) / 2 * mm, 0)
    teken(c, s)
    c.showPage()
    c.save()
    wandenlijst(lijst, hoeken, "wandenlijst.txt")
    print("Klaar: %d wanden, %d profielen" % (len(lijst), len(hoeken)))


NAMEN = {"R": "stelling", "P": "gangpad", "D": "doodlopend", "E": "expeditie (start)",
         "1": "ST1", "2": "ST2", "3": "ST3", "T": "titelblok"}


def maak_vakken(map_="vakken"):
    """Elk vak als los A3-vel met snijkader 210 x 210 mm (ware grootte) en vaklabel."""
    import os
    os.makedirs(map_, exist_ok=True)
    pw, ph = 297.0, 420.0                       # A3 staand
    px0, py0 = (pw - VAK) / 2, (ph - VAK) / 2   # linksonder van het kader (pdf-coördinaten)
    alles = canvas.Canvas(os.path.join(map_, "alle_vakken_A3.pdf"), pagesize=(pw * mm, ph * mm))
    alles.setTitle("Vabok doolhof - alle vakken")
    for r in range(RIJEN):
        for col in range(KOLOMMEN):
            label = "%s%d" % ("ABCD"[col], r + 1)
            if soort(col, r) == "T":
                continue                # C7 + D7 = titelblok, apart als één deel (maak_titeldeel)
            los = canvas.Canvas(os.path.join(map_, "vak_%s.pdf" % label), pagesize=(pw * mm, ph * mm))
            los.setTitle("Vabok doolhof - vak %s" % label)
            for c in (los, alles):
                c.saveState()
                c.translate((px0 - col * VAK) * mm, (py0 - (H - (r + 1) * VAK)) * mm)
                p = c.beginPath()
                p.rect(col * VAK * mm, (H - (r + 1) * VAK) * mm, VAK * mm, VAK * mm)
                c.clipPath(p, stroke=0, fill=0)
                teken(c, 1.0, met_wanden=False)   # alleen de vloer, geen wanden/profielen
                c.restoreState()
                # snijkader + snijmerken
                c.setStrokeColor(Color(0.5, 0.5, 0.5))
                c.setLineWidth(0.25)
                c.rect(px0 * mm, py0 * mm, VAK * mm, VAK * mm, fill=0, stroke=1)
                c.setStrokeColor(black)
                c.setLineWidth(0.4)
                for x in (px0, px0 + VAK):
                    for y in (py0, py0 + VAK):
                        sx = -1 if x == px0 else 1
                        sy = -1 if y == py0 else 1
                        c.line((x + sx * 3) * mm, y * mm, (x + sx * 13) * mm, y * mm)
                        c.line(x * mm, (y + sy * 3) * mm, x * mm, (y + sy * 13) * mm)
                # labels buiten het kader
                c.setFillColor(Color(0.2, 0.2, 0.2))
                c.setFont("Helvetica-Bold", 40)
                c.drawCentredString(pw / 2 * mm, (py0 + VAK + 40) * mm, "Vak %s" % label)
                c.setFont("Helvetica", 14)
                c.drawCentredString(pw / 2 * mm, (py0 + VAK + 28) * mm, NAMEN[soort(col, r)])
                c.setFont("Helvetica", 10)
                c.drawCentredString(pw / 2 * mm, (py0 + VAK + 18) * mm,
                                    "^ deze kant naar rij 1 (boven, ST1)  -  kolom A links, D rechts")
                c.setFont("Helvetica", 9)
                c.drawCentredString(pw / 2 * mm, (py0 - 22) * mm,
                                    "Snijkader 210 x 210 mm - print op A3, schaal 100% / werkelijke grootte")
                c.drawCentredString(pw / 2 * mm, (py0 - 32) * mm,
                                    "Vabok magazijn-doolhof, grid %d x %d" % (KOLOMMEN, RIJEN))
                c.showPage()
            los.save()
    maak_titeldeel(alles, map_)
    alles.save()


def maak_titeldeel(alles, map_):
    """C7 + D7 (titelblok) als één deel van 420 x 210 mm.
    A4 liggend, verkleind tot 66%: er staat alleen tekst op (afgesproken met Gerard)."""
    import os
    cols = [col for col in range(KOLOMMEN) if soort(col, RIJEN - 1) == "T"]
    c0, nb = cols[0], len(cols)
    labels = "+".join("%s%d" % ("ABCD"[c], RIJEN) for c in cols)
    for (naam, pw, ph, sc, uitleg) in (
            ("vak_%s_A4.pdf" % labels.replace("+", "_"), 297.0, 210.0, 277.0 / (nb * VAK),
             "Verkleind tot %d%% - knip uit en plak midden op vak %s"),):
        bw, bh = nb * VAK * sc, VAK * sc
        px0, py0 = (pw - bw) / 2, (ph - bh) / 2 - 8
        los = canvas.Canvas(os.path.join(map_, naam), pagesize=(pw * mm, ph * mm))
        los.setTitle("Vabok doolhof - deel %s" % labels)
        for c in (los, alles):
            c.setPageSize((pw * mm, ph * mm))
            c.saveState()
            c.translate(px0 * mm, py0 * mm)
            c.scale(sc, sc)
            c.translate(-c0 * VAK * mm, -(H - RIJEN * VAK) * mm)
            p = c.beginPath()
            p.rect(c0 * VAK * mm, 0, nb * VAK * mm, VAK * mm)
            c.clipPath(p, stroke=0, fill=0)
            teken(c, 1.0, met_wanden=False, schaalbalk=False)
            c.restoreState()
            c.setStrokeColor(Color(0.5, 0.5, 0.5))
            c.setLineWidth(0.25)
            c.rect(px0 * mm, py0 * mm, bw * mm, bh * mm, fill=0, stroke=1)
            c.setFillColor(Color(0.2, 0.2, 0.2))
            c.setFont("Helvetica-Bold", 22)
            c.drawCentredString(pw / 2 * mm, (py0 + bh + 18) * mm, "Vak %s (titelblok)" % labels)
            c.setFont("Helvetica", 9)
            c.drawCentredString(pw / 2 * mm, (py0 + bh + 9) * mm, uitleg % (round(sc * 100), labels))
            c.showPage()
        los.save()


def maak_overzicht(bestand="vakken/overzicht_legplan_A4.pdf"):
    """A4-legplan: het hele doolhof verkleind, met vaklabel en soort in elk vak."""
    pw, ph = 210.0, 297.0
    sc = 245.0 / H                                  # schaal
    bw, bh = W * sc, H * sc
    ox, oy = (pw - bw) / 2 + 4, 18.0                # linksonder van de tekening (mm)
    c = canvas.Canvas(bestand, pagesize=(pw * mm, ph * mm))
    c.setTitle("Vabok doolhof - legplan")
    c.saveState()
    c.translate(ox * mm, oy * mm)
    teken(c, sc)
    c.restoreState()
    donker = Color(0.15, 0.15, 0.18)
    for r in range(RIJEN):
        for col in range(KOLOMMEN):
            label = "%s%d" % ("ABCD"[col], r + 1)
            # linksboven in het vak, buiten het lijnkruis
            x = ox + (col * VAK + 12) * sc
            y = oy + (H - r * VAK - 12) * sc
            c.setFillColor(white)
            c.setStrokeColor(donker)
            c.setLineWidth(0.5)
            c.roundRect(x * mm, (y - 9) * mm, 15 * mm, 9 * mm, 1.2 * mm, fill=1, stroke=1)
            c.setFillColor(donker)
            c.setFont("Helvetica-Bold", 11)
            c.drawCentredString((x + 7.5) * mm, (y - 5.2) * mm, label)
            c.setFont("Helvetica", 5.5)
            c.drawCentredString((x + 7.5) * mm, (y - 8.0) * mm, NAMEN[soort(col, r)])
    # kolomletters en rijnummers
    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(Color(0.4, 0.4, 0.4))
    for col in range(KOLOMMEN):
        c.drawCentredString((ox + (col + 0.5) * VAK * sc) * mm, (oy + bh + 3) * mm, "ABCD"[col])
    for r in range(RIJEN):
        c.drawRightString((ox - 3) * mm, (oy + (H - (r + 0.5) * VAK) * sc - 1.5) * mm, str(r + 1))
    c.setFillColor(donker)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(15 * mm, (ph - 12) * mm, "Legplan magazijn-doolhof (%d x %d vakken van 21 x 21 cm)" % (KOLOMMEN, RIJEN))
    c.setFont("Helvetica", 8)
    c.drawString(15 * mm, (ph - 18) * mm,
                 "Plak elk vel vak_XX.pdf op zijn plek. Pijl op de vellen wijst naar rij 1. Bruin = wand, grijs = profiel (zie wandenlijst.txt).")
    c.drawString(15 * mm, 8 * mm, "Routes: " + "   ".join(
        "%s: %s" % (n, "-".join("%s%d" % ("ABCD"[a], b + 1) for a, b in p))
        for n, p in sorted(controleer_bereikbaar().items())))
    c.showPage()
    c.save()


if __name__ == "__main__":
    import os
    os.chdir(os.path.dirname(os.path.abspath(__file__)))   # uitvoer altijd naast het script
    maak()
    maak_vakken()
    maak_overzicht()
