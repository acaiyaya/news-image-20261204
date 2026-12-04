"""Render the 4 December edition using Pillow and DejaVu Sans."""

from functools import cache
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


SIZE = 1024
PAPER = "#fbf8ef"
INK = "#20211f"
ACCENT = "#a52424"
DARK_RED = "#671d22"
GRAY = "#514941"
LINE = "#bbb0a0"
SHADE = "#dfd5c6"
PALE = "#eee7d9"
WASH = "#f6f0e3"
WHITE = "#fffdf6"
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")

LEADS = (
    (1, "Europe", "KYIV MOURNS", "13 killed in two days", "City lowers its flags", "kyiv"),
    (2, "East Asia", "KIM RETURNS", "Rare China visit ends", "Homebound by train", "bridge"),
    (3, "Europe", "ITALY STRIKES", "Trains and flights hit", "Unions seek higher pay", "strike"),
    (4, "N. America", "US JOBS DUE", "November jobs report", "92,000 forecast", "jobs"),
    (5, "Middle East", "HORMUZ MINES", "Iran claims tankers hit", "U.S. escorts in strait", "tanker"),
)

GRID = (
    (6, "Europe", "NOBEL ROW", "Trump reacts to chair’s ouster"),
    (7, "Middle East", "ISRAEL COALITION", "Eisenkot edges toward power"),
    (8, "Europe", "UK RANSOM BAN", "Schools, hospitals face ban"),
    (9, "Europe", "GERMAN EV BOOM", "Pure EVs outsell hybrids"),
    (10, "Europe", "TURKEY QUAKE", "5.5 quake shakes Çorum"),
    (11, "Europe", "CHESS DRAW", "Gukesh draws game seven"),
    (12, "Europe", "TORINO TURNS 120", "Film links Italy, S. America"),
    (13, "Middle East", "UAE QUITS QUAD", "Rift over Sudan peace talks"),
    (14, "South Asia", "INDIA QUOTA BILLS", "Women’s quota bills pass"),
    (15, "South Asia", "HASINA DELAYS", "Ex-PM puts off return"),
    (16, "South Asia", "NEPAL TOLL 5,366", "August flood toll revised"),
    (17, "South Asia", "KATHMANDU 2040", "Valley unveils clean-city plan"),
    (18, "South Asia", "ADB FUNDS SCHOOLS", "$350m for Bangladesh"),
    (19, "South Asia", "INDIA CAT KEY", "Exam answer key released"),
    (20, "South Asia", "NARANG TO LEAD IOA", "India’s Olympic body elects"),
    (21, "South Asia", "SENSEX RISES", "Thu open up 500 points"),
    (22, "East Asia", "KOREA EV DRIVE", "Targets 2m a year by 2030"),
    (23, "East Asia", "KOREA CAR RECALL", "Over 94,000 vehicles"),
    (24, "Global", "RIEMANN PRIZE", "$1m AI-proof award in doubt"),
    (25, "East Asia", "KOREA COURT", "Ex-first lady’s term stands"),
    (26, "SE Asia", "INDONESIA GRAFT", "Five provinces to host events"),
    (27, "SE Asia", "BULLYING IN SCHOOLS", "Experts cite systemic roots"),
    (28, "Africa", "UN HUNGER APPEAL", "$2.8bn sought for the Horn"),
    (29, "N. America", "EPSTEIN BILL II", "Second bill clears Senate"),
    (30, "N. America", "HUANG ON CHIPS", "CEO tells Senate of smuggling"),
    (31, "N. America", "QUEBEC EVICTIONS", "Québec solidaire tables bill"),
    (32, "N. America", "WELLS PROBE CALL", "Family asks Congress to act"),
    (33, "N. America", "HASAN APPEALS", "Execution set for Saturday"),
    (34, "N. America", "ENCRYPT NOW", "Tech firms urge migration"),
    (35, "Global", "EL NIÑO NEARS PEAK", "WMO sees peak in Dec–Jan"),
    (36, "Global", "NOVEMBER TOPS 2°C", "First month over the mark"),
    (37, "Global", "BITCOIN 2-YR LOW", "Drops below $50,800"),
    (38, "W. Europe", "UK ASYLUM COST", "Charity warns of £1bn bill"),
    (39, "W. Europe", "SWEDEN–INDIA", "PM signals continued ties"),
    (40, "W. Europe", "DOLOMITES OPEN", "Ski season gets under way"),
    (41, "India", "RAJYA SABHA UPROAR", "Rijiju’s quota remarks draw ire"),
    (42, "India", "DELHI GRAFFITI", "Two held after homes targeted"),
)

REGION_TAGS = {
    "Europe": "EUR", "Middle East": "MIDEAST", "South Asia": "S ASIA",
    "East Asia": "E ASIA", "Global": "GLOBAL", "SE Asia": "SE ASIA",
    "Africa": "AFRICA", "N. America": "N AM", "W. Europe": "W EUR",
    "India": "INDIA",
}

# Geographic coordinates locate the pin; offsets make room for the story numbers.
MAP_POINTS = (
    ("Kyiv", (1,), 30.52, 50.45, 6, 10),
    ("Moscow", (1,), 37.62, 55.76, 19, -11),
    ("Pyongyang", (2,), 125.76, 39.04, 14, -11),
    ("Beijing", (2,), 116.41, 39.90, -15, -11),
    ("Rome", (3,), 12.50, 41.90, -16, 11),
    ("Washington", (4,), -77.04, 38.91, -13, 12),
    ("Hormuz", (5,), 56.36, 26.57, -5, 23),
    ("Oslo", (6,), 10.75, 59.91, 1, -14),
    ("London", (8, 38), -0.13, 51.51, -29, -11),
    ("Çorum", (10,), 34.95, 40.55, 22, 12),
    ("New Delhi", (14,), 77.21, 28.61, -12, 15),
    ("Kathmandu", (16,), 85.32, 27.72, 12, 14),
    ("Seoul", (22,), 126.98, 37.57, 19, 10),
    ("Ottawa", (31,), -75.70, 45.42, 7, -12),
)

SMALL_SCENES = (
    (11, "CHESS", "chess"), (10, "QUAKE", "quake"), (9, "EVS", "ev"),
    (16, "AUGUST FLOODS", "flood"), (37, "BITCOIN", "bitcoin"),
    (36, "HEAT", "heat"), (6, "NOBEL", "nobel"),
)

TIMELINE = (
    ("00:00", "Kyiv mourning", "underway"),
    ("01:00", "Kyiv toll at 13", "Berlin calls envoy"),
    ("04:58", "Thu mall strike", "4 killed"),
    ("08:00", "Kim return", "report slot"),
    ("12:00", "Italy strike", "midday check"),
    ("13:30", "U.S. jobs due", "92,000 forecast"),
    ("20:00", "Italy rail strike", "set to end"),
    ("23:59", "Friday closes", "on UTC clock"),
)


@cache
def font(size, style):
    suffix = {"bold": "-Bold", "regular": "", "mono": "Mono-Bold"}[style]
    return ImageFont.truetype(str(FONT_DIR / f"DejaVuSans{suffix}.ttf"), size)


def label(draw, value, x, y, width, height, size, *, style="bold", fill=INK,
          align="left", minimum=None):
    """Fit a single line and check both advance width and painted bounds."""
    minimum = size if minimum is None else minimum
    if "\n" in value:
        raise ValueError(f"Expected a single line: {value!r}")
    for point_size in range(size, minimum - 1, -1):
        face = font(point_size, style)
        left, top, right, bottom = face.getbbox(value)
        extent = max(right, face.getlength(value)) - min(left, 0)
        if extent <= width and bottom - top <= height:
            break
    else:
        raise ValueError(f"Text does not fit {width}×{height} at {minimum}px: {value!r}")

    padding = {"left": 0, "center": (width - extent) / 2, "right": width - extent}
    start = x + int(padding[align]) - min(left, 0)
    draw.text((start, y + (height - (bottom - top)) // 2 - top), value,
              font=face, fill=fill)
    return point_size


def stroke(draw, points, fill=INK, width=2):
    draw.line(points, fill=fill, width=width, joint="curve")


def box(draw, bounds, fill=INK, outline=None, width=1):
    draw.rectangle(bounds, fill=fill, outline=outline, width=width)


def disk(draw, x, y, radius, fill=INK, outline=None, width=1):
    draw.ellipse((x-radius, y-radius, x+radius, y+radius), fill=fill,
                 outline=outline, width=width)


def poly(draw, points, fill=INK):
    draw.polygon(points, fill=fill)


def train(draw, x, y, color):
    draw.rounded_rectangle((x, y, x + 105, y + 23), radius=8, fill=color)
    poly(draw, ((x+96, y+3), (x+105, y+6), (x+116, y+20), (x+103, y+20)), color)
    box(draw, (x+4, y+15, x+105, y+18), DARK_RED if color == INK else PALE)
    for offset in range(10, 92, 17):
        box(draw, (x+offset, y+4, x+offset+9, y+10), WHITE)
    for offset in (14, 30, 76, 92):
        disk(draw, x+offset, y+23, 4)


def kyiv(draw):
    for x, y, w in ((5, 70, 24), (29, 58, 21), (52, 68, 25), (97, 69, 27),
                    (122, 63, 18), (150, 69, 29)):
        box(draw, (x, y, x+w, 96), GRAY)
    for x, y, r in ((37, 48, 9), (78, 36, 12), (98, 50, 6), (130, 53, 7)):
        box(draw, (x-r, y+7, x+r, 94), INK)
        poly(draw, ((x-r-2,y+8),(x-r,y),(x-5,y-4),(x,y-13),
                    (x+5,y-4),(x+r,y),(x+r+2,y+8)))
        stroke(draw, ((x,y-13),(x,y-19)), ACCENT, 2)
    stroke(draw, ((154, 31), (154, 69)), INK)
    poly(draw, ((155, 43), (173, 39), (173, 48), (155, 52)), ACCENT)
    box(draw, (0, 94, 183, 103), INK)
    for x, y, w in ((23, 74, 12), (60, 66, 17), (115, 71, 14), (151, 80, 10)):
        disk(draw, x, y-9, 12, None, LINE)
        poly(draw, ((x, y-20), (x+5, y-10), (x+3, y-5), (x-3, y-5), (x-5, y-10)), ACCENT)
        box(draw, (x-w//2, y, x+w//2, 98), WHITE)
        stroke(draw, ((x+w//2-2, y), (x+w//2-2, 96)), LINE)


def bridge(draw):
    disk(draw, 142, 28, 19, SHADE)
    poly(draw, ((0,63),(25,42),(45,50),(67,31),(93,56),(121,47),
                (147,61),(167,46),(184,60),(184,102),(0,102)), SHADE)
    poly(draw, ((0,83),(36,73),(71,80),(117,68),(149,74),
                (184,62),(184,102),(0,102)), PALE)
    for x in range(0, 185, 13):
        stroke(draw, ((x, 97), (x+7, 93)), LINE, 1)
    stroke(draw, ((2, 69), (181, 69)), INK, 4)
    stroke(draw, ((2, 84), (181, 84)), INK, 2)
    for x in (6, 48, 90, 132):
        stroke(draw, ((x, 83), (x+19, 70), (x+40, 83)), ACCENT)
        stroke(draw, ((x, 86), (x, 99)), INK, 3)
    for y in range(7, 42, 6):
        stroke(draw, ((145,y), (145,y+3)), ACCENT, 1)
    train(draw, 27, 41, INK)


def strike(draw):
    for x in (5, 47, 91, 135):
        stroke(draw, ((x, 96), (x+20, 88)), LINE)
    train(draw, 54, 22, GRAY)
    stroke(draw, ((41, 50), (178, 50)), INK, 3)
    for x, y in ((32, 53), (78, 60), (125, 50), (159, 61)):
        stroke(draw, ((x-7,y-1),(x-7,94)), INK)
        disk(draw, x+7, y+8, 6)
        poly(draw, ((x+3,y+15),(x+12,y+15),(x+17,95),(x,95)))
        box(draw, (x-18,y-15,x+4,y+1), ACCENT)
        stroke(draw, ((x-14,y-10),(x,y-10)), WHITE)
        stroke(draw, ((x-14,y-6),(x-4,y-6)), WHITE, 1)
    stroke(draw, ((1, 97), (182, 97)), INK, 2)


def jobs(draw):
    for y in (21, 40, 59, 78):
        stroke(draw, ((15,y),(166,y)), LINE, 1)
    stroke(draw, ((15, 16),(15, 89),(166, 89)), INK, 2)
    for x, height in ((24,25),(46,39),(68,32),(90,64),(112,51),(134,58)):
        box(draw, (x, 88-height, x+12, 88), GRAY if x < 134 else ACCENT)
    disk(draw, 137, 40, 29, PAPER, INK, 2)
    for tick in range(12):
        angle = tick * pi / 6
        stroke(draw, ((137+21*sin(angle),40-21*cos(angle)),
                      (137+24*sin(angle),40-24*cos(angle))), GRAY, 1)
    stroke(draw, ((137, 21), (137, 40), (149, 47)), ACCENT, 3)
    disk(draw, 137, 40, 2, ACCENT)


def tanker(draw):
    poly(draw, ((0,13),(43,9),(88,22),(99,37),(56,30),(25,46),(0,50)), SHADE)
    poly(draw, ((184,30),(166,48),(138,50),(121,44),(135,73),(166,84),
                (184,86)), SHADE)
    for y in (62, 77, 92):
        for x in range(7, 181, 25):
            stroke(draw, ((x,y),(x+13,y)), LINE, 1)
    poly(draw, ((9,65),(129,65),(147,58),(140,77),(124,84),(24,84)))
    poly(draw, ((25,77),(141,74),(124,84),(24,84)), ACCENT)
    box(draw, (25, 45, 47, 64), GRAY)
    box(draw, (28, 47, 44, 52), PAPER)
    box(draw, (31, 39, 36, 46), INK)
    for x in (55, 72, 89, 106):
        box(draw, (x, 59, x+13, 64), GRAY)
    for i in range(8):
        angle = i * pi / 4
        stroke(draw, ((158+5*cos(angle),92+5*sin(angle)),
                      (158+11*cos(angle),92+11*sin(angle))), ACCENT, 2)
    disk(draw, 158, 92, 7, ACCENT)


LEAD_ART = {"kyiv": kyiv, "bridge": bridge, "strike": strike, "jobs": jobs, "tanker": tanker}


def chess(draw):
    poly(draw, ((14,43),(28,9),(96,9),(115,43)), GRAY)
    for row in range(4):
        for col in range(8):
            if (row + col) % 2:
                continue
            top = 9 + row * 8
            bottom = top + 8
            a, b = 28-(top-9)*0.4, 96+(top-9)*0.55
            c, d = 28-(bottom-9)*0.4, 96+(bottom-9)*0.55
            poly(draw, ((a+col*(b-a)/8,top),(a+(col+1)*(b-a)/8,top),
                        (c+(col+1)*(d-c)/8,bottom),(c+col*(d-c)/8,bottom)), SHADE)
    box(draw, (14, 43, 115, 46), INK)
    for x, y, color in ((42,30,INK),(69,31,ACCENT),(81,25,INK)):
        disk(draw, x, y-11, 4, color)
        poly(draw, ((x-2,y-10),(x+2,y-10),(x+6,y),(x-6,y)), color)
        box(draw, (x-8, y, x+8, y+3), color)
    disk(draw, 62, 6, 4, ACCENT)
    poly(draw, ((58,7),(66,7),(69,21),(55,21)), ACCENT)
    box(draw, (53, 21, 71, 24), ACCENT)


def quake(draw):
    for x in range(10, 121, 10):
        stroke(draw, ((x,5),(x,44)), LINE, 1)
    for y in range(5, 45, 8):
        stroke(draw, ((10,y),(120,y)), LINE, 1)
    stroke(draw, ((9,28),(30,28),(39,25),(45,34),(51,17),(57,39),(63,7),
                  (69,43),(77,19),(84,33),(92,24),(100,28),(121,28)), ACCENT, 2)


def ev(draw):
    poly(draw, ((11,30),(15,23),(29,20),(42,10),(90,10),(109,24),
                (118,27),(121,36),(113,39),(16,39),(9,36)), INK)
    poly(draw, ((36,21),(46,13),(68,13),(68,21)), SHADE)
    poly(draw, ((73,13),(88,13),(102,22),(73,21)), SHADE)
    box(draw, (65, 25, 79, 29), ACCENT)
    box(draw, (70, 27, 77, 29), PAPER)
    for x in (33, 99):
        disk(draw, x, 37, 8, INK)
        disk(draw, x, 37, 4, SHADE)
    stroke(draw, ((10,44),(120,44)), LINE, 1)


def flood(draw):
    poly(draw, ((0,28),(27,6),(47,21),(65,4),(100,35),(115,19),(137,30),
                (137,46),(0,46)), GRAY)
    poly(draw, ((13,17),(27,6),(40,16),(27,13),(24,18)), PAPER)
    poly(draw, ((53,16),(65,4),(78,17),(67,13),(62,17)), PAPER)
    poly(draw, ((0,41),(28,38),(58,27),(65,30),(45,38),(87,41),(104,46),
                (58,48),(0,48)), SHADE)
    stroke(draw, ((3,44),(35,41),(61,31)), WHITE, 2)
    stroke(draw, ((63,44),(45,41),(54,37)), WHITE, 1)
    box(draw, (100, 34, 113, 44), WHITE)
    poly(draw, ((97,35),(107,27),(116,35)), ACCENT)


def bitcoin(draw):
    for y in (11, 23, 35, 46):
        stroke(draw, ((10,y),(125,y)), LINE, 1)
    stroke(draw, ((9,14),(31,18),(45,12),(62,27),(77,24),(105,44)), ACCENT, 3)
    poly(draw, ((105,36),(112,48),(98,46)), ACCENT)
    disk(draw, 36, 23, 16, PALE, INK, 2)
    disk(draw, 36, 23, 13, None, LINE)
    stroke(draw, ((32,12),(32,34)), INK, 2)
    stroke(draw, ((37,12),(37,33)), INK, 2)
    draw.arc((29, 15, 43, 23), 260, 85, fill=INK, width=2)
    draw.arc((29, 21, 44, 30), 260, 85, fill=INK, width=2)
    stroke(draw, ((28,15),(36,15)), INK, 2)
    stroke(draw, ((28,30),(36,30)), INK, 2)


def heat(draw):
    disk(draw, 47, 24, 20, PALE, INK, 2)
    draw.ellipse((37, 4, 57, 44), outline=GRAY)
    draw.arc((27, 15, 67, 34), 0, 180, fill=GRAY)
    draw.arc((27, 12, 67, 31), 180, 360, fill=GRAY)
    stroke(draw, ((28,24),(67,24)), GRAY, 1)
    draw.rounded_rectangle((67, 7, 76, 39), radius=5, fill=WHITE, outline=INK, width=2)
    disk(draw, 71, 38, 8, WHITE, INK, 2)
    stroke(draw, ((71, 17),(71, 39)), ACCENT, 3)
    disk(draw, 71, 38, 4, ACCENT)
    label(draw, "2°C", 85, 12, 38, 24, 18, fill=ACCENT)


def nobel(draw):
    poly(draw, ((43,3),(61,3),(70,24),(55,29)), DARK_RED)
    poly(draw, ((84,3),(69,3),(60,24),(75,29)), ACCENT)
    disk(draw, 65, 30, 17, WHITE, INK, 2)
    disk(draw, 65, 30, 13, SHADE, LINE)
    poly(draw, ((61,22),(68,20),(70,24),(73,28),(70,30),(70,33),
                (67,34),(68,39),(56,39),(61,34)), GRAY)
    for x in (23, 106):
        stroke(draw, ((x-7,26),(x+7,26)), LINE, 1)
        stroke(draw, ((x,19),(x,33)), ACCENT, 1)


SCENE_ART = {"chess": chess, "quake": quake, "ev": ev, "flood": flood,
             "bitcoin": bitcoin, "heat": heat, "nobel": nobel}

# Continental silhouettes in longitude and latitude, simplified for this scale.
LAND = (
    ((-168,65),(-154,70),(-139,68),(-126,71),(-101,76),(-82,74),(-61,69),
     (-60,60),(-72,53),(-60,49),(-65,44),(-81,26),(-98,18),(-88,16),
     (-77,8),(-83,9),(-99,20),(-116,29),(-125,48),(-140,58),(-151,58),(-168,53)),
    ((-74,61),(-56,60),(-40,66),(-21,76),(-26,82),(-57,82)),
    ((-80,9),(-70,12),(-61,8),(-49,4),(-34,-7),(-40,-22),(-51,-30),
     (-58,-42),(-66,-56),(-72,-51),(-73,-31),(-80,-10)),
    ((-12,36),(-9,45),(-1,48),(7,53),(12,57),(5,61),(16,71),(29,71),
     (43,67),(55,70),(71,71),(88,77),(106,74),(123,73),(141,73),(157,69),
     (179,67),(168,59),(155,56),(163,47),(151,44),(144,52),(134,43),(127,37),
     (121,25),(111,20),(104,6),(100,13),(92,22),(83,18),(78,8),(71,21),
     (62,25),(56,24),(48,14),(43,13),(35,27),(34,31),(27,36),(20,39),
     (14,38),(13,44),(8,44),(2,42),(-6,36)),
    ((-17,23),(-12,33),(1,36),(11,34),(18,30),(31,30),(35,21),(43,12),
     (51,11),(44,1),(39,-7),(35,-19),(29,-29),(19,-35),(12,-28),(10,-13),
     (7,4),(-5,4),(-13,9)),
    ((-9,51),(-6,58),(-2,59),(1,53),(-3,50)),
    ((44,-13),(51,-13),(47,-25),(43,-25)),
    ((131,31),(136,34),(141,40),(145,45),(145,39),(140,32)),
    ((96,4),(107,-2),(119,-3),(132,-4),(149,-8),(146,-11),(130,-8),(112,-7),(106,-5)),
    ((113,-22),(120,-16),(132,-13),(137,-16),(143,-11),(147,-20),(154,-26),
     (151,-37),(141,-39),(132,-32),(116,-35)),
    ((167,-45),(169,-40),(177,-35),(175,-42),(170,-47)),
)


def masthead(draw):
    box(draw, (0, 0, SIZE-1, 9), ACCENT)
    label(draw, "WORLD NEWS", 30, 17, 253, 19, 15, style="mono", fill=ACCENT)
    label(draw, "FRIDAY 4 DECEMBER 2026", 423, 15, 570, 22, 21, align="right")
    stroke(draw, ((30, 42), (994, 42)), LINE, 1)
    label(draw, "THE WORLD IN ONE DAY", 27, 45, 970, 56, 66, minimum=59)
    label(draw, "42 stories · 10 regions · 12 drawn scenes — Kim returns · Kyiv mourns · Italy strikes · US jobs due",
          31, 107, 962, 19, 16, style="regular")
    stroke(draw, ((28, 133), (996, 133)), INK, 3)


def lead_band(image, draw):
    for index, (story_id, region, headline, first_line, second_line, key) in enumerate(LEADS):
        x = 28 + 195 * index
        art = Image.new("RGB", (184, 104), PALE)
        art_draw = ImageDraw.Draw(art)
        LEAD_ART[key](art_draw)
        box(art_draw, (0,0,29,19), DARK_RED)
        label(art_draw, f"{story_id:02}", 1, 0, 27, 19, 13, style="mono",
              fill=WHITE, align="center")
        image.paste(art, (x, 141))
        label(draw, headline, x, 248, 187, 27, 25, minimum=20)
        label(draw, first_line, x, 278, 184, 15, 15, minimum=13)
        label(draw, second_line, x, 296, 184, 14, 14, style="regular")
        label(draw, f"{REGION_TAGS[region]} · 4 DEC", x, 313, 184, 10, 10,
              style="mono", fill=ACCENT)
        if index < len(LEADS)-1:
            stroke(draw, ((x+189, 141), (x+189, 323)), LINE, 1)


def project(longitude, latitude):
    return (30 + (longitude+178)*1.40, 357 + (82-latitude)*0.47)


def map_strip(draw):
    box(draw, (28, 332, 995, 432), WASH)
    stroke(draw, ((28,332),(996,332)), INK)
    label(draw, "THE WORLD MAP", 36, 337, 350, 15, 14, fill=ACCENT)
    label(draw, "STORY LOCATIONS", 545, 337, 400, 14, 12, style="mono", fill=ACCENT)
    for latitude in (0, 30, 60):
        x1, y = project(-170, latitude)
        x2, _ = project(177, latitude)
        stroke(draw, ((x1, y), (x2, y)), SHADE, 1)
    for longitude in (-120, -60, 0, 60, 120):
        x, y1 = project(longitude, 75)
        _, y2 = project(longitude, -55)
        stroke(draw, ((x, y1), (x, y2)), SHADE, 1)
    for continent in LAND:
        points = [project(*coordinate) for coordinate in continent]
        poly(draw, points, SHADE)
        stroke(draw, points + points[:1], LINE, 1)

    number_boxes = []
    pins = []
    pin_offsets = {"Ottawa": (1, -2), "Pyongyang": (0, -3), "Seoul": (0, 3)}
    for index, (city, ids, longitude, latitude, dx, dy) in enumerate(MAP_POINTS):
        number = "/".join(f"{story_id:02}" for story_id in ids)
        x, y = project(longitude, latitude)
        bx, by = round(x+dx), round(y+dy)
        w = 30 if len(ids) > 1 else 17
        px, py = pin_offsets.get(city, (0, 0))
        x, y = x + px, y + py
        stroke(draw, ((x,y),(bx,by+4)), ACCENT, 1)
        pins.append((x, y))
        number_boxes.append((number, bx-w//2, by, w))
        column, row = divmod(index, 5)
        kx, ky = 545 + 149 * column, 354 + 14 * row
        label(draw, number, kx, ky, 37, 12, 10, style="mono", fill=ACCENT)
        label(draw, city, kx+39, ky, 106, 14, 12)
    for x, y in pins:
        disk(draw, x, y, 2.5, ACCENT, WHITE)
    for number, x, y, w in number_boxes:
        assert 28 <= x and x+w <= 532 and 352 <= y and y+11 <= 429
        for other_number, other_x, other_y, other_w in number_boxes:
            if (number, x, y) == (other_number, other_x, other_y):
                continue
            assert (x+w <= other_x or other_x+other_w <= x or y+11 <= other_y
                    or other_y+11 <= y), (number, other_number)
        box(draw, (x, y, x+w-1, y+10), WHITE)
        label(draw, number, x, y, w, 11, 9, style="mono", fill=ACCENT, align="center")


def story_grid(draw):
    for row in range(13):
        y = 439 + row * 32
        if row % 2 == 0:
            box(draw, (28, y, 995, y+31), WASH)
        stroke(draw, ((28,y),(996,y)), LINE, 1)
    for x in (351, 676):
        stroke(draw, ((x,439),(x,854)), LINE, 1)

    for index, (story_id, region, headline, summary) in enumerate(GRID):
        column, row = divmod(index, 13)
        x, y = 28 + column * 325, 439 + row * 32
        label(draw, f"{story_id:02}", x+4, y+2, 22, 16, 12, style="mono", fill=ACCENT)
        label(draw, headline, x+27, y+1, 289, 19, 22, minimum=20)
        label(draw, summary, x+27, y+20, 197, 12, 13, style="regular", minimum=11)
        date_tag = f"{REGION_TAGS[region]} · 4 DEC"
        label(draw, date_tag, x+227, y+20, 89, 11, 9, style="mono", fill=GRAY, align="right")

    # The final column has two spare cells. Use them to explain the edition labels.
    x, y = 678, 439 + 11 * 32
    box(draw, (x, y, 995, 854), PALE)
    label(draw, "ABOUT THIS EDITION", x+12, y+6, 305, 19, 17, fill=ACCENT)
    label(draw, "Every story carries the edition date.", x+12, y+27, 300, 16, 13, style="regular")
    label(draw, "Event and report dates are in CONTENT.md.", x+12, y+44, 300, 16, 13, style="regular")


def scene_strip(image, draw):
    stroke(draw, ((28, 859), (996, 859)), INK, 2)
    for index, (story_id, caption, key) in enumerate(SMALL_SCENES):
        x = 28 + index * 139
        art = Image.new("RGB", (131, 50), PALE)
        SCENE_ART[key](ImageDraw.Draw(art))
        image.paste(art, (x, 864))
        label(draw, f"{story_id:02}  {caption}", x, 916, 131, 13, 11,
              style="mono", align="center")


def timeline_strip(draw):
    box(draw, (28, 935, 995, 1001), INK)
    label(draw, "THE DAY IN UTC", 38, 939, 320, 14, 14, fill=WHITE)
    label(draw, "REPORTS & SCHEDULE", 710, 940, 274, 12, 10, style="mono",
          fill=SHADE, align="right")
    stroke(draw, ((38, 957),(985, 957)), LINE, 1)
    for index, (time, line1, line2) in enumerate(TIMELINE):
        x = 38 + index * 119
        disk(draw, x+2, 957, 2.5, "#d99082")
        label(draw, time, x, 962, 110, 12, 12, style="mono", fill="#ffc3b7")
        label(draw, line1, x, 975, 115, 12, 11, fill=WHITE)
        label(draw, line2, x, 987, 115, 13, 11, style="regular", fill=WHITE)


def render(output):
    image = Image.new("RGB", (SIZE, SIZE), PAPER)
    draw = ImageDraw.Draw(image)
    masthead(draw)
    lead_band(image, draw)
    map_strip(draw)
    story_grid(draw)
    scene_strip(image, draw)
    timeline_strip(draw)
    label(draw, "Sources: Reuters · AFP · AP · KCNA · Al Jazeera · Copernicus · WMO · BLS · ADP · Full source list in CONTENT.md — Edition date 4 DEC 2026",
          28, 1005, 968, 15, 11, style="regular", align="center")
    image.quantize(colors=128, dither=Image.Dither.NONE).save(output, optimize=True)


if __name__ == "__main__":
    render(Path(__file__).with_name("entry.png"))
