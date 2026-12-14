"""Genereert het magazijnparcours voor de Vabok Pico-robot.

Uitvoer:
  magazijn_A0.pdf            - ware grootte, A0 staand (841 x 1189 mm)
  magazijn_A0_preview_A4.pdf - verkleinde preview op A4
  magazijn_A1.pdf            - zelfde parcours op A1 (594 x 841 mm)
  magazijn_A1_preview_A4.pdf

De indeling is getekend in "tekeneenheden" (A1 = 1 mm). Voor A0 wordt de
indeling met F = 1189/841 vergroot, maar spoorbreedte, stopbalken, stellingvakken
en de wandvoet houden hun echte maat in mm (zie set_formaat).

Alle maten in mm, oorsprong linksboven, y naar beneden (zoals in de schets).
Gebruik: python maak_magazijn.py
"""
import math
import random
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import Color, black, white

W, H = 594.0, 841.0          # A1 staand
LIJN_MM = 18.0               # spoorbreedte (echte mm), voor de 4 IR-lijnsensoren
SQ_MM = 40.0                 # stellingvak 40 x 40 mm (echt)
STOP_MM = 80.0               # lengte stopbalk (echt)
WAND_MM = (150.0, 40.0, 6.0) # wand: lengte, voetbreedte, dikte (echt, zie wand.FCMacro)
F = 1.0                      # vergroting indeling (1 = A1)
TRUNK_X = 290.0              # hoofdgang
R = 100.0                    # bochtstraal hartlijn afslagen
STOP_X = 490.0               # einde lijn bij stellingen
DOOD_X = 360.0               # einde van de misleidende (doodlopende) afslag
WAND_X = 385.0               # voorkant voet van de 3D-geprinte wand


def set_formaat(f):
    """Zet vergroting f en reken echte maten om naar tekeneenheden."""
    global F, LIJN, SQ, STOP_L, WAND_L, WAND_VOET, WAND_DIK, ZONE, _PTS
    F = f
    LIJN = LIJN_MM / f
    SQ = SQ_MM / f
    STOP_L = STOP_MM / f
    WAND_L, WAND_VOET, WAND_DIK = (m / f for m in WAND_MM)
    ZONE = LIJN / 2 + 30.0
    _PTS = None

GRIJS_VULLING = Color(0.93, 0.93, 0.93)
GRIJS_LIJN = Color(0.70, 0.70, 0.70)
GRIJS_TEKST = Color(0.62, 0.62, 0.62)
BLAUW = Color(0.13, 0.40, 0.75)
BLAUW_LICHT = Color(0.86, 0.92, 0.99)
ORANJE = Color(0.90, 0.45, 0.05)
ORANJE_LICHT = Color(1.0, 0.94, 0.86)

STELLINGEN = {"ST1": 90.0, "ST2": 220.0, "ST3": 340.0}  # y van de hartlijn


def arc_pts(cx, cy, r, a0, a1, n=60):
    """Punten op een cirkelboog (graden, schermcoördinaten met y omlaag)."""
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def routes():
    """Lijst van polylijnen (hartlijn van de zwarte lijn)."""
    paden = []
    # Hoofdgang + bocht naar ST1
    y1 = STELLINGEN["ST1"]
    hoofd = [(STOP_X, y1)]
    hoofd += list(reversed(arc_pts(TRUNK_X + R, y1 + R, R, 180, 270)))  # van (390,y1) naar (290,y1+R)
    # hoofdgang omlaag tot boven de S-bocht
    y_s = 500.0
    hoofd.append((TRUNK_X, y_s))
    # S-bocht naar verzending: eerst naar west, dan naar zuid (R = 90)
    rs = 90.0
    hoofd += arc_pts(TRUNK_X - rs, y_s, rs, 0, 90)[1:]               # eindigt (200, 590) richting west
    hoofd += arc_pts(TRUNK_X - rs, y_s + 2 * rs, rs, 270, 180)[1:]   # eindigt (110, 680) richting zuid
    x_v = TRUNK_X - 2 * rs
    hoofd.append((x_v, 750.0))
    paden.append(hoofd)
    # Afslagen naar ST2 en ST3: bocht ligt aan de verzendkant, zodat de robot
    # vanaf de verzending rechtsaf slaat en op de terugweg linksaf naar beneden.
    for naam in ("ST2", "ST3"):
        y = STELLINGEN[naam]
        p = list(reversed(arc_pts(TRUNK_X + R, y + R, R, 180, 270)))
        p = [(STOP_X, y)] + p
        paden.append(p)
    # Misleidende afslag: rechtdoor na de onderste S-bocht, loopt dood op een wand.
    paden.append([(TRUNK_X - rs, y_s + rs), (DOOD_X, y_s + rs)])
    return paden, x_v


# ---------------------------------------------------------------------------
# Vrije zone rond de rijlijnen: hier komt geen decoratie, zodat de IR-sensoren
# alleen de zwarte lijn op lichte betonvloer zien.
VLOER = Color(0.91, 0.91, 0.90)


def route_punten():
    paden, x_v = routes()
    pts = []
    for p in paden:
        for (a, b) in zip(p, p[1:]):
            n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 2))
            pts += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]
    for y in STELLINGEN.values():          # stopbalken stellingen
        pts += [(STOP_X - LIJN / 2, y + d * STOP_L / 80) for d in range(-40, 41, 2)]
    pts += [(x_v + d * STOP_L / 80, 750 - LIJN / 2) for d in range(-40, 41, 2)]  # stopbalk expeditie
    return pts


_PTS = None


def vrij(x0, y0, x1, y1):
    """True als rechthoek minstens ZONE van elke lijn-hartlijn af ligt."""
    global _PTS
    if _PTS is None:
        _PTS = route_punten()
    for (px, py) in _PTS:
        dx = max(x0 - px, 0, px - x1)
        dy = max(y0 - py, 0, py - y1)
        if dx * dx + dy * dy < ZONE * ZONE:
            return False
    return True


def teken(c, s):
    """Teken het hele magazijn op canvas c met schaalfactor s (mm -> pt * s)."""
    k = mm * s * F
    rnd = random.Random(7)   # vaste seed: elke keer dezelfde tekening

    def X(x):
        return x * k

    def Y(y):
        return (H - y) * k

    def rect(x0, y0, x1, y1, fill, stroke, lw=1.0, dash=None, r=0):
        if fill: c.setFillColor(fill)
        if stroke: c.setStrokeColor(stroke)
        c.setLineWidth(lw * k)
        c.setDash([d * k for d in dash] if dash else [])
        if r:
            c.roundRect(X(x0), Y(y1), (x1 - x0) * k, (y1 - y0) * k, r * k,
                        fill=1 if fill else 0, stroke=1 if stroke else 0)
        else:
            c.rect(X(x0), Y(y1), (x1 - x0) * k, (y1 - y0) * k,
                   fill=1 if fill else 0, stroke=1 if stroke else 0)
        c.setDash([])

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
        if centreer:
            c.drawCentredString(0, -size * k * 0.35, t)
        else:
            c.drawString(0, -size * k * 0.35, t)
        c.restoreState()

    def check(naam, x0, y0, x1, y1):
        if not vrij(x0, y0, x1, y1):
            raise SystemExit("Decoratie '%s' ligt te dicht bij een rijlijn" % naam)

    # ---------------- bouwstenen ----------------
    def doos(x0, y0, x1, y1):
        t = rnd.uniform(-0.05, 0.05)
        kleur = Color(0.80 + t, 0.62 + t, 0.42 + t)
        rect(x0, y0, x1, y1, kleur, Color(0.55 + t, 0.40 + t, 0.25 + t), 0.5)
        # flappen / plakband
        if (x1 - x0) >= (y1 - y0):
            ym = (y0 + y1) / 2
            lijn(x0 + 1, ym, x1 - 1, ym, Color(0.62 + t, 0.46 + t, 0.30 + t), 0.4)
            rect(x0 + 1, ym - 1.2, x1 - 1, ym + 1.2, Color(0.88 + t, 0.74 + t, 0.55 + t), None)
        else:
            xm = (x0 + x1) / 2
            lijn(xm, y0 + 1, xm, y1 - 1, Color(0.62 + t, 0.46 + t, 0.30 + t), 0.4)
            rect(xm - 1.2, y0 + 1, xm + 1.2, y1 - 1, Color(0.88 + t, 0.74 + t, 0.55 + t), None)

    def folie(x0, y0, x1, y1):
        """Pallet in krimpfolie (grijs-blauw zoals op de foto)."""
        rect(x0, y0, x1, y1, Color(0.80, 0.82, 0.85), Color(0.62, 0.64, 0.68), 0.5)
        for i in range(1, 4):
            yy = y0 + (y1 - y0) * i / 4
            lijn(x0 + 1, yy, x1 - 1, yy, Color(0.92, 0.93, 0.95), 0.8)

    def pallet(x0, y0, x1, y1, lading=True):
        hout = Color(0.78, 0.60, 0.38)
        rect(x0, y0, x1, y1, Color(0.86, 0.70, 0.48), hout, 0.6)
        n = 5
        for i in range(n):
            yy = y0 + (y1 - y0) * (i + 0.5) / n
            lijn(x0 + 0.5, yy, x1 - 0.5, yy, hout, (y1 - y0) / n * 0.55)
        if not lading:
            return
        m = 2.0
        soort = rnd.random()
        if soort < 0.18:
            folie(x0 + m, y0 + m, x1 - m, y1 - m)
            return
        nx = 2 if (x1 - x0) < 60 else 3
        ny = 2 if (y1 - y0) < 60 else 3
        bw = (x1 - x0 - 2 * m) / nx
        bh = (y1 - y0 - 2 * m) / ny
        for i in range(nx):
            for j in range(ny):
                if rnd.random() < 0.08:
                    continue
                doos(x0 + m + i * bw + 0.6, y0 + m + j * bh + 0.6,
                     x0 + m + (i + 1) * bw - 0.6, y0 + m + (j + 1) * bh - 0.6)

    def stelling(naam, x0, y0, x1, y1, rijen=2, langs="y", vak=95.0, label=None):
        """Palletstelling van bovenaf: oranje liggers, donkere staanders, pallets met dozen."""
        check(naam, x0, y0, x1, y1)
        rect(x0, y0, x1, y1, Color(0.80, 0.80, 0.79), None)  # schaduw onder de stelling
        if langs == "y":
            lengte, a0 = y1 - y0, y0
            breed = (x1 - x0) / rijen
        else:
            lengte, a0 = x1 - x0, x0
            breed = (y1 - y0) / rijen
        nvak = max(1, int(round(lengte / vak)))
        v = lengte / nvak
        for r in range(rijen):
            for i in range(nvak):
                if langs == "y":
                    px0, px1 = x0 + r * breed + 4, x0 + (r + 1) * breed - 4
                    py0, py1 = a0 + i * v + 5, a0 + (i + 1) * v - 5
                else:
                    px0, px1 = a0 + i * v + 5, a0 + (i + 1) * v - 5
                    py0, py1 = y0 + r * breed + 4, y0 + (r + 1) * breed - 4
                if rnd.random() < 0.07:
                    continue  # leeg vak
                pallet(px0, py0, px1, py1)
        # liggers (oranje) en staanders (donker)
        oranje = Color(0.93, 0.47, 0.10)
        staal = Color(0.16, 0.20, 0.28)
        for r in range(rijen + 1):
            if langs == "y":
                xx = x0 + r * breed
                lijn(xx, y0, xx, y1, oranje, 2.5)
            else:
                yy = y0 + r * breed
                lijn(x0, yy, x1, yy, oranje, 2.5)
        for r in range(rijen + 1):
            for i in range(nvak + 1):
                if langs == "y":
                    cx, cy = x0 + r * breed, a0 + i * v
                else:
                    cx, cy = a0 + i * v, y0 + r * breed
                rect(cx - 2.5, cy - 2.5, cx + 2.5, cy + 2.5, staal, None)
        if label:
            # bordje aan de kop van de stelling
            if langs == "y":
                bx, by = (x0 + x1) / 2, y0 - 7
            else:
                bx, by = x0 - 9, (y0 + y1) / 2
            rect(bx - 9, by - 5, bx + 9, by + 5, white, staal, 0.6, r=1.5)
            tekst(bx, by, label, 7, staal)

    def heftruck(naam, x, y, hoek):
        """Heftruck van bovenaf; (x, y) = midden, hoek in graden (0 = vorken naar rechts)."""
        L, B = 70.0, 42.0
        # controleer met de gedraaide omhullende rechthoek (incl. vorken)
        th = math.radians(hoek)
        hk = [(px * math.cos(th) - py * math.sin(th), px * math.sin(th) + py * math.cos(th))
              for (px, py) in ((-L / 2, -27), (L / 2 + 38, -27), (L / 2 + 38, 27), (-L / 2, 27))]
        check(naam, x + min(p[0] for p in hk), y + min(p[1] for p in hk),
              x + max(p[0] for p in hk), y + max(p[1] for p in hk))
        c.saveState()
        c.translate(X(x), Y(y))
        c.rotate(-hoek)
        u = k
        zwart = Color(0.12, 0.12, 0.13)
        geel = Color(0.98, 0.72, 0.10)
        # vorken
        c.setFillColor(Color(0.35, 0.35, 0.37))
        c.rect(L / 2 * u, 8 * u, 38 * u, 5 * u, fill=1, stroke=0)
        c.rect(L / 2 * u, -13 * u, 38 * u, 5 * u, fill=1, stroke=0)
        c.setFillColor(zwart)
        c.rect((L / 2 - 4) * u, -B / 2 * u, 5 * u, B * u, fill=1, stroke=0)  # mast
        # wielen
        for (wx, wy) in ((L / 2 - 16, B / 2), (L / 2 - 16, -B / 2 - 6), (-L / 2 + 6, B / 2), (-L / 2 + 6, -B / 2 - 6)):
            c.roundRect((wx - 7) * u, wy * u, 14 * u, 6 * u, 2 * u, fill=1, stroke=0)
        # carrosserie
        c.setFillColor(geel)
        c.setStrokeColor(Color(0.70, 0.48, 0.02))
        c.setLineWidth(0.6 * u)
        c.roundRect(-L / 2 * u, -B / 2 * u, (L - 4) * u, B * u, 6 * u, fill=1, stroke=1)
        # contragewicht
        c.setFillColor(Color(0.25, 0.25, 0.27))
        c.roundRect(-L / 2 * u, -B / 2 * u, 12 * u, B * u, 5 * u, fill=1, stroke=0)
        # cabine / veiligheidskooi
        c.setStrokeColor(zwart)
        c.setLineWidth(1.6 * u)
        c.rect(-14 * u, -16 * u, 32 * u, 32 * u, fill=0, stroke=1)
        c.setLineWidth(0.8 * u)
        for d in (-8, 0, 8):
            c.line(-14 * u, d * u, 18 * u, d * u)
        c.setFillColor(Color(0.20, 0.20, 0.22))
        c.circle(-4 * u, 0, 5 * u, fill=1, stroke=0)   # stoel
        c.restoreState()

    def los_pallet(naam, x0, y0, x1, y1, lading=True):
        check(naam, x0, y0, x1, y1)
        pallet(x0, y0, x1, y1, lading)

    # ---------------- vloer: wit (beste contrast voor de IR-sensoren) ----------------
    rect(0, 0, W, H, None, Color(0.80, 0.80, 0.80), 0.5)   # dunne snijrand

    paden, x_v = routes()

    # ---------------- stellingen (opvulling) ----------------
    stelling("A", 15, 112, 170, 470, rijen=2, langs="y", label="A")
    stelling("B", 430, 432, 579, 826, rijen=2, langs="y", label="B")
    stelling("C", 547, 15, 579, 395, rijen=1, langs="y", vak=60.0)
    stelling("D", 232, 724, 402, 826, rijen=1, langs="x")
    stelling("E", 15, 492, 45, 698, rijen=1, langs="y", vak=60.0)

    # gele looppadmarkering langs de stellingkoppen (alleen waar vrij)
    geel = Color(0.98, 0.80, 0.10)
    for (x0, y0, x1, y1) in ((176, 112, 179, 470), (232, 717, 402, 720)):
        if vrij(x0, y0, x1, y1):
            rect(x0, y0, x1, y1, geel, None)

    # ---------------- losse pallets en heftrucks ----------------
    los_pallet("pallet 1", 398, 135, 438, 175)
    los_pallet("pallet 2", 398, 262, 438, 298)
    los_pallet("pallet expeditie", 188, 768, 226, 818)
    heftruck("heftruck 1", 380, 470, 90)     # rijdt omhoog in het gangpad
    heftruck("heftruck 2", 210, 235, -90)    # links van de hoofdgang
    heftruck("heftruck 3", 290, 675, 180)    # onder de doodlopende afslag

    # ---------------- plek voor de 3D-geprinte wand ----------------
    yw = 590.0
    rect(WAND_X, yw - WAND_L / 2, WAND_X + WAND_VOET, yw + WAND_L / 2,
         Color(1.0, 0.92, 0.92), Color(0.80, 0.15, 0.15), 1.5, dash=[6, 4])
    xm = WAND_X + WAND_VOET / 2
    rect(xm - WAND_DIK / 2, yw - WAND_L / 2, xm + WAND_DIK / 2, yw + WAND_L / 2,
         Color(0.95, 0.70, 0.70), None)
    tekst(xm, yw, "WAND", 10, Color(0.80, 0.15, 0.15), rot=90)

    # ---------------- expeditie / laaddock ----------------
    exp = (x_v - 70, 758, x_v + 70, 826)
    rect(*exp, Color(0.95, 0.95, 0.94), None)
    # geel-zwarte arcering langs de rand (buiten de vrije zone van de stopbalk)
    c.saveState()
    p = c.beginPath()
    p.rect(X(exp[0]), Y(exp[3]), (exp[2] - exp[0]) * k, (exp[3] - exp[1]) * k)
    c.clipPath(p, stroke=0, fill=0)
    for i in range(-10, 30):
        x0 = exp[0] + i * 10
        c.setStrokeColor(geel if i % 2 else Color(0.25, 0.25, 0.25))
        c.setLineWidth(5 * k)
        c.line(X(x0), Y(826), X(x0 + 12), Y(814))
    c.restoreState()
    rect(exp[0], exp[1], exp[2], exp[3], None, geel, 3.0)
    # laaddeuren aan de onderrand
    for dx in (-45, 0, 45):
        rect(x_v + dx - 17, 820, x_v + dx + 17, 826, Color(0.55, 0.58, 0.62), None)
    tekst(x_v, 780, "EXPEDITIE", 13, Color(0.85, 0.40, 0.02))
    tekst(x_v, 797, "verzending", 9, Color(0.85, 0.40, 0.02), font="Helvetica")

    # ---------------- stellingvakken ST1-ST3 (40 x 40 mm) ----------------
    for naam, y in STELLINGEN.items():
        x0 = STOP_X + 10
        rect(x0, y - SQ / 2, x0 + SQ, y + SQ / 2, Color(1.0, 0.97, 0.85), None)
        # gele vloertape-hoeken
        for (cx, cy, sx, sy) in ((x0, y - SQ / 2, 1, 1), (x0 + SQ, y - SQ / 2, -1, 1),
                                 (x0, y + SQ / 2, 1, -1), (x0 + SQ, y + SQ / 2, -1, -1)):
            rect(min(cx, cx + 12 * sx), min(cy, cy + 3 * sy), max(cx, cx + 12 * sx), max(cy, cy + 3 * sy), geel, None)
            rect(min(cx, cx + 3 * sx), min(cy, cy + 12 * sy), max(cx, cx + 3 * sx), max(cy, cy + 12 * sy), geel, None)
        lijn(x0 + SQ / 2 - 5, y, x0 + SQ / 2 + 5, y, Color(0.5, 0.5, 0.5), 0.6)
        lijn(x0 + SQ / 2, y - 5, x0 + SQ / 2, y + 5, Color(0.5, 0.5, 0.5), 0.6)
        rect(x0 + 2, y - SQ / 2 - 15, x0 + SQ - 2, y - SQ / 2 - 3, Color(0.13, 0.40, 0.75), None, r=2)
        tekst(x0 + SQ / 2, y - SQ / 2 - 9, naam, 9, white)

    # ---------------- zwarte volglijnen ----------------
    c.setStrokeColor(black)
    c.setLineWidth(LIJN * k)
    c.setLineCap(0)
    c.setLineJoin(1)
    for p in paden:
        path = c.beginPath()
        path.moveTo(X(p[0][0]), Y(p[0][1]))
        for (x, y) in p[1:]:
            path.lineTo(X(x), Y(y))
        c.drawPath(path, stroke=1, fill=0)

    # stopbalken (dwars op de lijn, 20 x 80 mm)
    c.setFillColor(black)
    for y in STELLINGEN.values():
        c.rect(X(STOP_X - LIJN), Y(y + STOP_L / 2), LIJN * k, STOP_L * k, fill=1, stroke=0)
    c.rect(X(x_v - STOP_L / 2), Y(750), STOP_L * k, LIJN * k, fill=1, stroke=0)
    tekst(x_v + 58, 735, "START", 9, Color(0.85, 0.40, 0.02))

    # ---------------- titelblok ----------------
    c.saveState()
    c.setFillAlpha(0.92)
    rect(10, 8, 252, 92, white, Color(0.75, 0.75, 0.75), 0.8, r=4)
    c.restoreState()
    donker = Color(0.25, 0.25, 0.28)
    tekst(18, 22, "Magazijn - robotparcours", 16, donker, centreer=False)
    tekst(18, 36, "Vabok Robotica met Python  |  %s, schaal 1:1" % ("A0" if F > 1 else "A1"), 8.5, Color(0.4, 0.4, 0.4), font="Helvetica", centreer=False)
    tekst(18, 47, "Spoor %d mm zwart  |  bochtstraal hartlijn %d-%d mm" % (LIJN_MM, round(90 * F), round(100 * F)), 8.5, Color(0.4, 0.4, 0.4), font="Helvetica", centreer=False)
    tekst(18, 58, "Stopbalk = alle 4 sensoren zwart = bestemming bereikt", 8.5, Color(0.4, 0.4, 0.4), font="Helvetica", centreer=False)
    sx, sy = 18, 74
    c.setFillColor(Color(0.4, 0.4, 0.4))
    c.rect(X(sx), Y(sy + 3), 100 / F * k, 3 * k, fill=1, stroke=0)
    for i in range(0, 101, 50):
        c.rect(X(sx + i / F) - 0.3 * k, Y(sy + 6), 0.6 * k, 6 * k, fill=1, stroke=0)
    tekst(sx + 100 / F + 5, sy + 1, "100 mm (controleer na printen)", 7, Color(0.4, 0.4, 0.4), font="Helvetica", centreer=False)


def maak(bestand, pw, ph, s, f):
    """pw x ph = papier in mm, s = verkleining (1 = ware grootte), f = vergroting indeling."""
    set_formaat(f)
    c = canvas.Canvas(bestand, pagesize=(pw * mm, ph * mm))
    # indeling horizontaal centreren (A0 is iets breder dan 594 * F)
    c.translate((pw - W * f * s) / 2 * mm, 0)
    c.setTitle("Vabok magazijnparcours")
    c.setAuthor("Vabok Robotica met Python")
    teken(c, s)
    c.showPage()
    c.save()


if __name__ == "__main__":
    import os
    os.chdir(os.path.dirname(os.path.abspath(__file__)))   # uitvoer altijd naast het script
    FA0 = 1189.0 / 841.0
    maak("magazijn_A0.pdf", 841, 1189, 1.0, FA0)
    maak("magazijn_A0_preview_A4.pdf", 210, 297, 297 / 1189, FA0)
    maak("magazijn_A1.pdf", 594, 841, 1.0, 1.0)
    maak("magazijn_A1_preview_A4.pdf", 210, 297, 297 / 841, 1.0)
    print("Klaar: A0 en A1 (met A4-previews)")
