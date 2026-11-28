# compose.py — draws the 27 November 2026 front page (round 13).
# Written fresh in this session. Code-drawn newspaper front page, 1024x1024.
# Run:  python3 compose.py [out.jpg]
# The graded entry point is main.py (a copy stub); this file runs only here,
# on the build machine, twice, and must produce byte-identical output.
import sys
from PIL import Image, ImageDraw, ImageFont

from stories import (PICTURED, MORE, STATS, REGION_BAR, TIMELINE,
                     KICKER, DATE_CHECK, HOW_SURE, SOURCES, REGIONS)

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
NAVY = (27, 42, 74)
NAVY2 = (36, 56, 96)
RED = (176, 58, 46)
DARKRED = (140, 40, 32)
GOLD = (201, 162, 39)
GREEN = (46, 125, 50)
GREY = (110, 108, 100)
LINE = (216, 210, 192)
PANEL = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(text, fnt, max_w, max_lines):
    """Wrap text; if it needs more than max_lines, return (lines, False)."""
    lines = wrap(text, fnt, max_w)
    return lines, len(lines) <= max_lines


def shrink_to_fit(text, path, size, max_w, max_lines, min_size=8):
    """Lower the font size until the text fits in max_lines; return (font, lines)."""
    s = size
    while s >= min_size:
        f = font(path, s)
        lines, ok = fit_lines(text, f, max_w, max_lines)
        if ok:
            return f, lines
        s -= 1
    return font(path, min_size), wrap(text, font(path, min_size), max_w)[:max_lines]


# ---------------------------------------------------------------- dotted map
# Rough equirectangular world map, hand-built as a 30 x 72 grid of land cells.
# Row 0 is ~80N, row 29 ~-55S; col 0 is 180W, col 71 ~175E. '#' = land.
MAP_ROWS = [
    "........................................................................",
    "........................................................................",
    ".....###########....###.........############..#######################.....",
    "....############...####.........###########...########################....",
    "....#############..###..........##########....#######################....",
    ".....############..............##########.....#####################.....",
    ".....###########...............##########......###################..##..",
    "......##########...............#########.......##################..##..",
    ".......#########...............##########.......###############........",
    "........########...............##########.......##############.........",
    "........#######................##########.......#############..........",
    ".........######....##...........###########.......############..........",
    ".........#####....####..........###########........###########....##.....",
    "..........####...#####..........##########.........##########...####....",
    "..........###....#####..........##########..........#########...####....",
    "..........###....#####...........#########..........########....###.....",
    "..........###.....####...........#########...........######.............",
    "...........##.....####............########..........######....####......",
    "...........##......###............#######...........#####....######.....",
    "............#......###.............#####............####....######......",
    "..................###.............####.............###......#####.......",
    "..................##..............###.............##........####........",
    "..................##..............##.............#.........###..........",
    "..................#......................................##...........",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
]

LAND = set()
for _r, _row in enumerate(MAP_ROWS):
    for _c, _ch in enumerate(_row):
        if _ch == "#":
            LAND.add((_r, _c))


def lonlat_to_map(lon, lat, box):
    x0, y0, x1, y1 = box
    x = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    y = y0 + (75.0 - lat) / 135.0 * (y1 - y0)
    return x, y


def draw_map(d, box):
    """Dotted world map in the box; returns nothing (pins drawn separately)."""
    x0, y0, x1, y1 = box
    cw = (x1 - x0) / 72.0
    ch = (y1 - y0) / 30.0
    dot = (192, 184, 160)
    for (r, c) in LAND:
        cx = x0 + (c + 0.5) * cw
        cy = y0 + (r + 0.5) * ch
        d.ellipse([cx - 2.1, cy - 2.1, cx + 2.1, cy + 2.1], fill=dot)


def draw_pins(d, box):
    """Numbered region-coloured pins for the 13 pictured stories, with a
    small de-collision nudge (and leader line) where two pins would overlap."""
    pts = []
    for (num, city, region, topic, head, body, tag, src, scene, lat, lon) in PICTURED:
        x, y = lonlat_to_map(lon, lat, box)
        pts.append([num, x, y, REGIONS[region][1]])
    # de-collide: push overlapping pins apart, keep the true spot as a dot
    for _ in range(6):
        moved = False
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[j][1] - pts[i][1]
                dy = pts[j][2] - pts[i][2]
                dist = (dx * dx + dy * dy) ** 0.5
                if dist < 21 and dist > 0.01:
                    push = (21 - dist) / 2.0
                    ux, uy = dx / dist, dy / dist
                    pts[i][1] -= ux * push
                    pts[i][2] -= uy * push
                    pts[j][1] += ux * push
                    pts[j][2] += uy * push
                    moved = True
        if not moved:
            break
    fnum = font(SANSB, 11)
    for (num, city, region, topic, head, body, tag, src, scene, lat, lon) in PICTURED:
        tx, ty = lonlat_to_map(lon, lat, box)
        px, py = None, None
        for p in pts:
            if p[0] == num:
                px, py = p[1], p[2]
        if abs(px - tx) > 2 or abs(py - ty) > 2:
            d.line([tx, ty, px, py], fill=(120, 116, 104), width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=(90, 86, 76))
        col = REGIONS[region][1]
        r = 9.5
        d.ellipse([px - r, py - r, px + r, py + r], fill=col, outline=(255, 255, 255), width=2)
        tw = d.textlength(str(num), font=fnum)
        d.text((px - tw / 2, py - 7.5), str(num), font=fnum, fill=(255, 255, 255))

# ---------------------------------------------------------------- hero scenes
# Flat editorial illustrations, one per pictured story. Each scene fills its
# box (x0, y0, x1, y1) with a sky band, a ground band and a few silhouettes.

def _sky(d, box, top, bottom):
    d.rectangle([box[0], box[1], box[2], box[1] + (box[3] - box[1]) * 0.62],
                fill=top)
    d.rectangle([box[0], box[1] + (box[3] - box[1]) * 0.62, box[2], box[3]],
                fill=bottom)


def _sun(d, box, cx, cy, r, col=(240, 200, 90)):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)


def scene_kuwait(d, box):
    _sky(d, box, (232, 190, 130), (196, 150, 96))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.55, x1, y1], fill=(176, 128, 78))
    # road across the foreground
    d.rectangle([x0, y0 + h * 0.82, x1, y0 + h * 0.88], fill=(120, 92, 66))
    # air-defence building + antenna, with lit windows
    d.rectangle([x0 + w * 0.12, y0 + h * 0.34, x0 + w * 0.48, y0 + h * 0.62],
                fill=(92, 74, 58))
    d.rectangle([x0 + w * 0.18, y0 + h * 0.26, x0 + w * 0.24, y0 + h * 0.34],
                fill=(92, 74, 58))
    d.line([x0 + w * 0.21, y0 + h * 0.26, x0 + w * 0.21, y0 + h * 0.10],
           fill=(60, 48, 38), width=2)
    d.ellipse([x0 + w * 0.19, y0 + h * 0.07, x0 + w * 0.23, y0 + h * 0.11],
              fill=(60, 48, 38))
    for wx in (0.16, 0.26, 0.36):
        for wy in (0.40, 0.50):
            d.rectangle([x0 + w * wx, y0 + h * wy, x0 + w * (wx + 0.05),
                         y0 + h * (wy + 0.07)], fill=(244, 214, 130))
    # second, smaller block
    d.rectangle([x0 + w * 0.54, y0 + h * 0.46, x0 + w * 0.68, y0 + h * 0.62],
                fill=(110, 88, 66))
    d.rectangle([x0 + w * 0.58, y0 + h * 0.50, x0 + w * 0.62, y0 + h * 0.56],
                fill=(244, 214, 130))
    # flag on a pole
    d.line([x0 + w * 0.74, y0 + h * 0.30, x0 + w * 0.74, y0 + h * 0.62],
           fill=(60, 48, 38), width=2)
    d.rectangle([x0 + w * 0.74, y0 + h * 0.30, x0 + w * 0.84, y0 + h * 0.38],
                fill=(0, 122, 94))
    d.rectangle([x0 + w * 0.74, y0 + h * 0.30, x0 + w * 0.84, y0 + h * 0.33],
                fill=(255, 255, 255))
    d.rectangle([x0 + w * 0.74, y0 + h * 0.35, x0 + w * 0.84, y0 + h * 0.38],
                fill=(206, 17, 38))
    # small drone silhouette
    cx, cy = x0 + w * 0.72, y0 + h * 0.16
    d.ellipse([cx - 7, cy - 3, cx + 7, cy + 3], fill=(52, 48, 44))
    d.line([cx - 12, cy - 2, cx + 12, cy - 2], fill=(52, 48, 44), width=2)
    d.line([cx - 4, cy + 3, cx - 2, cy + 12], fill=(52, 48, 44), width=1)
    _sun(d, box, x0 + w * 0.90, y0 + h * 0.14, 9, (244, 214, 130))


def scene_hormuz(d, box):
    _sky(d, box, (158, 205, 214), (38, 110, 128))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.58, x1, y1], fill=(28, 92, 110))
    # tanker hull
    d.polygon([(x0 + w * 0.06, y0 + h * 0.52), (x0 + w * 0.94, y0 + h * 0.52),
               (x0 + w * 0.88, y0 + h * 0.72), (x0 + w * 0.12, y0 + h * 0.72)],
              fill=(150, 44, 38))
    for i, col in enumerate([(240, 200, 90), (70, 130, 90), (220, 120, 60),
                             (240, 200, 90), (70, 130, 90)]):
        d.rectangle([x0 + w * (0.14 + i * 0.15), y0 + h * 0.36,
                     x0 + w * (0.26 + i * 0.15), y0 + h * 0.52], fill=col)
    # mines on the water
    for mx, my in [(0.10, 0.82), (0.90, 0.86)]:
        cx, cy = x0 + w * mx, y0 + h * my
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(30, 30, 30))
        for ang in range(0, 360, 45):
            import math
            dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            d.line([cx + dx * 5, cy + dy * 5, cx + dx * 8, cy + dy * 8],
                   fill=(30, 30, 30), width=1)
    _sun(d, box, x0 + w * 0.82, y0 + h * 0.22, 10)


def scene_brussels(d, box):
    _sky(d, box, (52, 76, 130), (30, 48, 88))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.66, x1, y1], fill=(24, 38, 70))
    # EU flag, left
    d.rectangle([x0 + w * 0.05, y0 + h * 0.10, x0 + w * 0.25, y0 + h * 0.40],
                fill=(36, 56, 120))
    import math
    for k in range(8):
        ang = 2 * math.pi * k / 8.0
        sx = x0 + w * 0.15 + math.cos(ang) * w * 0.055
        sy = y0 + h * 0.25 + math.sin(ang) * h * 0.09
        d.ellipse([sx - 1.6, sy - 1.6, sx + 1.6, sy + 1.6], fill=(240, 200, 90))
    # arc of gold stars over the hemicycle
    for k in range(9):
        ang = math.pi * (0.15 + 0.7 * k / 8.0)
        sx = x0 + w * 0.62 + math.cos(ang) * w * 0.30
        sy = y0 + h * 0.62 - math.sin(ang) * h * 0.42
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(240, 200, 90))
    # hemicycle desk rows
    for (dy, wd) in [(0.58, 0.44), (0.64, 0.56)]:
        d.rectangle([x0 + w * (0.62 - wd / 2), y0 + h * dy,
                     x0 + w * (0.62 + wd / 2), y0 + h * (dy + 0.05)],
                    fill=(196, 164, 96))
    d.rectangle([x0 + w * 0.52, y0 + h * 0.50, x0 + w * 0.72, y0 + h * 0.58],
                fill=(232, 220, 196))


def scene_storm(d, box):
    _sky(d, box, (96, 104, 112), (58, 64, 74))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # storm cloud mass
    d.ellipse([x0 + w * 0.05, y0 + h * 0.06, x0 + w * 0.55, y0 + h * 0.52],
              fill=(44, 48, 56))
    d.ellipse([x0 + w * 0.40, y0 + h * 0.02, x0 + w * 0.95, y0 + h * 0.46],
              fill=(56, 60, 70))
    # lightning bolt
    d.polygon([(x0 + w * 0.62, y0 + h * 0.40), (x0 + w * 0.52, y0 + h * 0.66),
               (x0 + w * 0.60, y0 + h * 0.66), (x0 + w * 0.50, y0 + h * 0.94),
               (x0 + w * 0.68, y0 + h * 0.60), (x0 + w * 0.60, y0 + h * 0.60)],
              fill=(244, 214, 90))
    # parade balloon + power pole
    d.ellipse([x0 + w * 0.10, y0 + h * 0.60, x0 + w * 0.30, y0 + h * 0.78],
              fill=(176, 58, 46))
    d.line([x0 + w * 0.20, y0 + h * 0.78, x0 + w * 0.20, y0 + h * 0.94],
           fill=(200, 196, 188), width=1)
    d.line([x0 + w * 0.82, y0 + h * 0.55, x0 + w * 0.82, y0 + h * 0.95],
           fill=(30, 30, 30), width=3)
    d.line([x0 + w * 0.74, y0 + h * 0.60, x0 + w * 0.90, y0 + h * 0.60],
           fill=(30, 30, 30), width=2)


def scene_maralago(d, box):
    _sky(d, box, (150, 200, 220), (120, 180, 110))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(104, 164, 96))
    # white villa, red roof
    d.rectangle([x0 + w * 0.24, y0 + h * 0.40, x0 + w * 0.76, y0 + h * 0.66],
                fill=(244, 240, 228))
    d.polygon([(x0 + w * 0.20, y0 + h * 0.40), (x0 + w * 0.80, y0 + h * 0.40),
               (x0 + w * 0.50, y0 + h * 0.22)], fill=(176, 58, 46))
    d.rectangle([x0 + w * 0.46, y0 + h * 0.52, x0 + w * 0.54, y0 + h * 0.66],
                fill=(96, 70, 50))
    for fx in (0.30, 0.64):
        d.rectangle([x0 + w * fx, y0 + h * 0.46, x0 + w * (fx + 0.08),
                     y0 + h * 0.58], fill=(90, 130, 170))
    # palm trees
    for px in (0.10, 0.90):
        cx = x0 + w * px
        d.line([cx, y0 + h * 0.66, cx, y0 + h * 0.34], fill=(90, 70, 44), width=3)
        for dx, dy in [(-14, -8), (14, -8), (-10, 2), (12, 0)]:
            d.line([cx, y0 + h * 0.34, cx + dx, y0 + h * 0.34 + dy],
                   fill=(70, 130, 70), width=2)
    # small US flag
    d.rectangle([x0 + w * 0.82, y0 + h * 0.16, x0 + w * 0.82 + 2, y0 + h * 0.42],
                fill=(60, 60, 60))
    d.rectangle([x0 + w * 0.82, y0 + h * 0.16, x0 + w * 0.98, y0 + h * 0.30],
                fill=(176, 58, 46))
    d.rectangle([x0 + w * 0.82, y0 + h * 0.16, x0 + w * 0.89, y0 + h * 0.23],
                fill=(40, 60, 130))


def scene_gaza(d, box):
    _sky(d, box, (214, 196, 160), (168, 148, 122))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(150, 132, 108))
    # apartment blocks
    for bx, bw, bh in [(0.06, 0.26, 0.52), (0.36, 0.26, 0.62), (0.66, 0.28, 0.46)]:
        d.rectangle([x0 + w * bx, y0 + h * (0.66 - bh), x0 + w * (bx + bw),
                     y0 + h * 0.66], fill=(196, 178, 148))
        for wy in (0.18, 0.34):
            for wx in (0.04, 0.14):
                d.rectangle([x0 + w * (bx + wx), y0 + h * (0.66 - bh + wy),
                             x0 + w * (bx + wx + 0.05),
                             y0 + h * (0.66 - bh + wy + 0.09)],
                            fill=(90, 82, 70))
    # smoke plume
    d.ellipse([x0 + w * 0.62, y0 + h * 0.06, x0 + w * 0.86, y0 + h * 0.30],
              fill=(120, 116, 110))
    d.ellipse([x0 + w * 0.72, y0 + h * 0.00, x0 + w * 0.94, y0 + h * 0.20],
              fill=(140, 136, 130))


def scene_ebola(d, box):
    _sky(d, box, (30, 110, 110), (20, 80, 84))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # virus particles: red discs with spikes
    import math
    for cx, cy, r in [(0.22, 0.38, 0.20), (0.62, 0.30, 0.16), (0.82, 0.62, 0.13)]:
        px, py = x0 + w * cx, y0 + h * cy
        pr = r * min(w, h)
        for k in range(10):
            ang = 2 * math.pi * k / 10.0
            d.line([px + math.cos(ang) * pr, py + math.sin(ang) * pr,
                    px + math.cos(ang) * (pr + 5), py + math.sin(ang) * (pr + 5)],
                   fill=(200, 70, 60), width=2)
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(196, 64, 54))
        d.ellipse([px - pr * 0.45, py - pr * 0.45, px + pr * 0.45,
                   py + pr * 0.45], fill=(228, 120, 108))
    # white cross badge
    bx, by = x0 + w * 0.78, y0 + h * 0.74
    d.ellipse([bx - 13, by - 13, bx + 13, by + 13], fill=(255, 255, 255),
              outline=(30, 110, 110), width=2)
    d.rectangle([bx - 2.5, by - 8, bx + 2.5, by + 8], fill=(30, 110, 110))
    d.rectangle([bx - 8, by - 2.5, bx + 8, by + 2.5], fill=(30, 110, 110))


def scene_kyiv(d, box):
    _sky(d, box, (18, 28, 58), (30, 44, 78))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # city skyline
    for bx, bw, bh in [(0.04, 0.12, 0.30), (0.20, 0.14, 0.42), (0.38, 0.10, 0.26),
                       (0.52, 0.16, 0.38), (0.72, 0.12, 0.30), (0.88, 0.10, 0.36)]:
        d.rectangle([x0 + w * bx, y0 + h * (0.98 - bh), x0 + w * (bx + bw), y1],
                    fill=(14, 20, 44))
        for wy in (0.10, 0.22):
            d.rectangle([x0 + w * (bx + 0.03), y0 + h * (0.98 - bh + wy),
                         x0 + w * (bx + 0.07), y0 + h * (0.98 - bh + wy + 0.06)],
                        fill=(240, 200, 90))
    # drones with dotted trails + explosion star
    for dx, dy in [(0.25, 0.22), (0.68, 0.16)]:
        cx, cy = x0 + w * dx, y0 + h * dy
        d.ellipse([cx - 4, cy - 2, cx + 4, cy + 2], fill=(220, 220, 220))
        for k in range(1, 5):
            d.ellipse([cx - k * 9 - 1, cy + k * 3 - 1, cx - k * 9 + 1,
                       cy + k * 3 + 1], fill=(200, 200, 200))
    ex, ey = x0 + w * 0.50, y0 + h * 0.34
    for ang in range(0, 360, 45):
        import math
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([ex, ey, ex + dx * 12, ey + dy * 12], fill=(244, 200, 60), width=2)
    d.ellipse([ex - 5, ey - 5, ex + 5, ey + 5], fill=(250, 220, 90))


def scene_wellington(d, box):
    _sky(d, box, (140, 190, 205), (110, 160, 120))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.66, x1, y1], fill=(96, 140, 104))
    # beehive: stepped round tower
    cx = x0 + w * 0.42
    for k, (rw, top) in enumerate([(0.34, 0.62), (0.28, 0.50), (0.22, 0.38),
                                   (0.16, 0.28)]):
        d.rectangle([cx - w * rw / 2, y0 + h * top, cx + w * rw / 2,
                     y0 + h * 0.68], fill=(196, 178, 150))
    d.rectangle([cx - w * 0.05, y0 + h * 0.20, cx + w * 0.05, y0 + h * 0.28],
                fill=(150, 130, 104))
    # NZ flag on a pole
    d.line([x0 + w * 0.82, y0 + h * 0.24, x0 + w * 0.82, y0 + h * 0.66],
           fill=(60, 60, 60), width=2)
    d.rectangle([x0 + w * 0.82, y0 + h * 0.24, x0 + w * 0.97, y0 + h * 0.38],
                fill=(30, 50, 120))
    d.ellipse([x0 + w * 0.86, y0 + h * 0.28, x0 + w * 0.89, y0 + h * 0.31],
              fill=(200, 60, 60))
    _sun(d, box, x0 + w * 0.14, y0 + h * 0.22, 9)


def scene_london(d, box):
    _sky(d, box, (168, 190, 205), (140, 160, 170))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.70, x1, y1], fill=(120, 138, 146))
    # Big Ben
    d.rectangle([x0 + w * 0.12, y0 + h * 0.22, x0 + w * 0.26, y0 + h * 0.72],
                fill=(150, 128, 92))
    d.polygon([(x0 + w * 0.10, y0 + h * 0.22), (x0 + w * 0.28, y0 + h * 0.22),
               (x0 + w * 0.19, y0 + h * 0.06)], fill=(110, 92, 66))
    d.ellipse([x0 + w * 0.135, y0 + h * 0.28, x0 + w * 0.245, y0 + h * 0.42],
              fill=(244, 240, 228))
    d.line([x0 + w * 0.19, y0 + h * 0.35, x0 + w * 0.19, y0 + h * 0.30],
           fill=(30, 30, 30), width=1)
    d.line([x0 + w * 0.19, y0 + h * 0.35, x0 + w * 0.225, y0 + h * 0.35],
           fill=(30, 30, 30), width=1)
    # falling line chart
    pts = [(0.34, 0.30), (0.48, 0.44), (0.62, 0.40), (0.76, 0.58), (0.92, 0.66)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        d.line([x0 + w * ax, y0 + h * ay, x0 + w * bx, y0 + h * by],
               fill=(176, 58, 46), width=3)
    for (ax, ay) in pts:
        d.ellipse([x0 + w * ax - 3, y0 + h * ay - 3, x0 + w * ax + 3,
                   y0 + h * ay + 3], fill=(176, 58, 46))


def scene_seoul(d, box):
    _sky(d, box, (150, 185, 210), (120, 150, 180))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.68, x1, y1], fill=(100, 120, 140))
    # bank building with columns
    d.rectangle([x0 + w * 0.10, y0 + h * 0.30, x0 + w * 0.52, y0 + h * 0.70],
                fill=(228, 222, 206))
    d.polygon([(x0 + w * 0.08, y0 + h * 0.30), (x0 + w * 0.54, y0 + h * 0.30),
               (x0 + w * 0.31, y0 + h * 0.16)], fill=(176, 58, 46))
    for cx in (0.17, 0.27, 0.37, 0.45):
        d.rectangle([x0 + w * cx, y0 + h * 0.38, x0 + w * (cx + 0.04),
                     y0 + h * 0.66], fill=(150, 142, 124))
    # rising arrow chart
    pts = [(0.60, 0.62), (0.72, 0.50), (0.82, 0.54), (0.94, 0.30)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        d.line([x0 + w * ax, y0 + h * ay, x0 + w * bx, y0 + h * by],
               fill=(46, 125, 50), width=3)
    ex, ey = x0 + w * 0.94, y0 + h * 0.30
    d.polygon([(ex - 6, ey + 2), (ex + 6, ey + 2), (ex, ey - 8)], fill=(46, 125, 50))


def scene_geneva(d, box):
    _sky(d, box, (210, 200, 180), (170, 158, 136))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # chessboard
    bx0, by0 = x0 + w * 0.08, y0 + h * 0.10
    cell = min(w * 0.10, h * 0.10)
    for r in range(4):
        for c in range(4):
            col = (250, 246, 236) if (r + c) % 2 == 0 else (40, 40, 40)
            d.rectangle([bx0 + c * cell, by0 + r * cell,
                         bx0 + (c + 1) * cell, by0 + (r + 1) * cell], fill=col)
    # score plate 1.5-1.5
    d.rectangle([x0 + w * 0.56, y0 + h * 0.16, x0 + w * 0.94, y0 + h * 0.52],
                fill=(30, 30, 30))
    fs = font(SANSB, 17)
    d.text((x0 + w * 0.60, y0 + h * 0.24), "1.5-1.5", font=fs, fill=(244, 214, 90))
    fs2 = font(SANSB, 9)
    d.text((x0 + w * 0.60, y0 + h * 0.40), "GAME 3", font=fs2, fill=(255, 255, 255))
    d.text((x0 + w * 0.60, y0 + h * 0.40 + 11), "60 MOVES", font=fs2,
           fill=(255, 255, 255))


def scene_jazan(d, box):
    _sky(d, box, (228, 170, 110), (190, 120, 70))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.64, x1, y1], fill=(140, 96, 58))
    # refinery towers + tanks
    for tx, tw, th in [(0.08, 0.10, 0.44), (0.24, 0.12, 0.54), (0.42, 0.10, 0.40)]:
        d.rectangle([x0 + w * tx, y0 + h * (0.66 - th), x0 + w * (tx + tw),
                     y0 + h * 0.66], fill=(96, 88, 80))
        d.rectangle([x0 + w * (tx + tw / 2 - 0.01), y0 + h * (0.66 - th - 0.08),
                     x0 + w * (tx + tw / 2 + 0.01), y0 + h * (0.66 - th)],
                    fill=(96, 88, 80))
    for tx in (0.60, 0.78):
        d.ellipse([x0 + w * tx, y0 + h * 0.44, x0 + w * (tx + 0.16),
                   y0 + h * 0.66], fill=(180, 170, 158))
    # flame
    fx, fy = x0 + w * 0.30, y0 + h * 0.10
    d.polygon([(fx - 8, fy + 12), (fx - 3, fy - 2), (fx + 2, fy + 6),
               (fx + 8, fy - 10), (fx + 10, fy + 12)], fill=(240, 120, 30))
    d.polygon([(fx - 4, fy + 12), (fx, fy + 2), (fx + 5, fy + 12)],
              fill=(250, 210, 60))
    # smoke
    d.ellipse([x0 + w * 0.70, y0 + h * 0.04, x0 + w * 0.90, y0 + h * 0.22],
              fill=(110, 104, 96))


SCENES = {
    "kuwait": scene_kuwait, "hormuz": scene_hormuz, "brussels": scene_brussels,
    "storm": scene_storm, "maralago": scene_maralago, "gaza": scene_gaza,
    "ebola": scene_ebola, "kyiv": scene_kyiv, "wellington": scene_wellington,
    "london": scene_london, "seoul": scene_seoul, "geneva": scene_geneva,
    "jazan": scene_jazan,
}

# ---------------------------------------------------------------- page layout

def draw_top(d):
    d.rectangle([0, 0, W, 26], fill=NAVY)
    f1 = font(SANSB, 13)
    d.text((12, 6), "THE WORLD IN ONE DAY", font=f1, fill=GOLD)
    f2 = font(SANSB, 11)
    right = "52 STORIES  \u00b7  10 REGIONS  \u00b7  FRIDAY 27 NOVEMBER 2026"
    d.text((W - 12 - d.textlength(right, font=f2), 7), right, font=f2,
           fill=(232, 228, 214))


def draw_masthead(d):
    # masthead, sized to fit the width
    size = 62
    while size > 40:
        f = font(SERIFB, size)
        if d.textlength("Friday 27 November 2026", font=f) <= W - 24:
            break
        size -= 2
    d.text((12, 28), "Friday 27 November 2026", font=f, fill=NAVY)
    # kicker, shrunk until the whole line fits on the page
    ksize = 16
    while ksize > 11:
        fk = font(SERIFB, ksize)
        if d.textlength(KICKER, font=fk) <= W - 20:
            break
        ksize -= 1
    tw = d.textlength(KICKER, font=fk)
    d.text(((W - tw) / 2, 96), KICKER, font=fk, fill=DARKRED)
    d.line([10, 118, W - 10, 118], fill=NAVY, width=2)


def draw_stats(d):
    x = 10
    bw = (W - 20 - 5 * 4) / 6.0
    for num, cap in STATS:
        d.rectangle([x, 122, x + bw, 164], fill=PANEL, outline=LINE, width=1)
        fn = font(SERIFB, 23)
        nw = d.textlength(num, font=fn)
        d.text((x + (bw - nw) / 2, 126), num, font=fn, fill=NAVY)
        fc = font(SANS, 9)
        cw = d.textlength(cap, font=fc)
        if cw <= bw - 6:
            d.text((x + (bw - cw) / 2, 151), cap, font=fc, fill=GREY)
        else:
            lines = wrap(cap, fc, bw - 6)
            d.text((x + 3, 150), lines[0], font=fc, fill=GREY)
        x += bw + 4


def draw_region_bar(d):
    # proportional segments, minimum width so every label fits
    total = sum(c for _, c, _ in REGION_BAR)
    raw = [max(74, c / total * (W - 20)) for _, c, _ in REGION_BAR]
    scale = (W - 20) / sum(raw)
    widths = [r * scale for r in raw]
    x = 10
    fl = font(SANSB, 9)
    for (label, _c, col), wd in zip(REGION_BAR, widths):
        d.rectangle([x, 168, x + wd, 188], fill=col)
        tw = d.textlength(label, font=fl)
        d.text((x + (wd - tw) / 2, 174), label, font=fl, fill=(255, 255, 255))
        x += wd


def draw_timeline(d):
    d.rectangle([10, 192, 106, 248], fill=NAVY)
    f1 = font(SANSB, 13)
    d.text((16, 200), "THE DAY", font=f1, fill=(255, 255, 255))
    f2 = font(SANSB, 13)
    d.text((16, 218), "IN UTC", font=f2, fill=GOLD)
    d.line([118, 220, W - 12, 220], fill=NAVY, width=2)
    ft = font(SANSB, 11)
    fl = font(SANS, 9)
    n = len(TIMELINE)
    # dots sit clear of the navy box on the left and the page edge on the right
    x_first, x_last = 180, 975
    for i, (t, label) in enumerate(TIMELINE):
        cx = x_first + (x_last - x_first) * i / (n - 1)
        d.ellipse([cx - 4, 216, cx + 4, 224], fill=RED, outline=(255, 255, 255),
                  width=1)
        tw = d.textlength(t, font=ft)
        d.text((cx - tw / 2, 198), t, font=ft, fill=DARKRED)
        lines = wrap(label, fl, 108)
        ly = 228
        for ln in lines[:2]:
            lw = d.textlength(ln, font=fl)
            lx = min(max(cx - lw / 2, 112), W - 12 - lw)
            d.text((lx, ly), ln, font=fl, fill=INK)
            ly += 11


def draw_panel(d, story, box, large):
    (num, city, region, topic, head, body, tag, src, scene, lat, lon) = story
    x0, y0, x1, y1 = box
    panel_h = y1 - y0
    # --- measure the text first, then size the hero so nothing ever
    # collides with the verification tag pinned to the panel bottom.
    hw = x1 - x0 - 12
    hf, hlines = shrink_to_fit(head, SERIFB, 19 if large else 15, hw, 2, 13)
    bf, blines = shrink_to_fit(body, SANS, 11 if large else 10, hw, 2, 9)
    lh_head = 19 if large else 16
    lh_body = 12.5 if large else 11.5
    kick_h = 13 if large else 11
    tag_top = y1 - 15
    # text block: kicker + headline + body, stacked from below the hero
    text_h = 5 + kick_h + 2 + len(hlines) * lh_head + 2 + len(blines) * lh_body
    hero_h = panel_h - text_h - 17
    hero_floor = 48 if large else 34
    hero_h = max(hero_floor, min(hero_h, 76 if large else 52))
    d.rectangle([x0, y0, x1, y1], fill=PANEL, outline=LINE, width=1)
    SCENES[scene](d, (x0 + 1, y0 + 1, x1 - 1, y0 + 1 + hero_h))
    d.line([x0, y0, x1, y0], fill=RED, width=3)
    # number badge
    bx, by = x0 + 15, y0 + 14
    d.ellipse([bx - 11, by - 11, bx + 11, by + 11], fill=RED,
              outline=(255, 255, 255), width=2)
    fb = font(SANSB, 12)
    tw = d.textlength(str(num), font=fb)
    d.text((bx - tw / 2, by - 8.5), str(num), font=fb, fill=(255, 255, 255))
    # kicker
    ky = y0 + 1 + hero_h + 5
    fk = font(SANSB, 11 if large else 9)
    col = REGIONS[region][1]
    d.text((x0 + 6, ky), f"{city} \u00b7 {region} \u00b7 {topic}", font=fk, fill=col)
    # headline
    hy = ky + kick_h + 2
    for ln in hlines:
        d.text((x0 + 6, hy), ln, font=hf, fill=INK)
        hy += lh_head
    # body
    byy = hy + 2
    for ln in blines:
        d.text((x0 + 6, byy), ln, font=bf, fill=(70, 68, 62))
        byy += lh_body
    # verification tag pinned to the panel bottom (body is guaranteed clear)
    ty = tag_top
    ft = font(SANSB, 9)
    tagw = d.textlength(tag, font=ft) + 10
    d.rectangle([x0 + 6, ty, x0 + 6 + tagw, ty + 13], fill=GREEN)
    d.text((x0 + 11, ty + 1.5), tag, font=ft, fill=(255, 255, 255))
    fs = font(SANS, 9)
    d.text((x0 + 6 + tagw + 5, ty + 1.5), src, font=fs, fill=GREY)


def draw_bottom(d):
    # --- left: map
    fh = font(SERIFB, 14)
    d.text((10, 706), "WHERE IT HAPPENED", font=fh, fill=NAVY)
    fs = font(SANS, 9)
    note = "pins = picture numbers, coloured by region"
    d.text((502 - d.textlength(note, font=fs), 710), note, font=fs, fill=GREY)
    draw_map(d, (10, 730, 502, 936))
    draw_pins(d, (10, 730, 502, 936))
    fc = font(SANS, 9)
    d.text((10, 940), "Pins are pictured stories 1\u201313, coloured by region.",
           font=fc, fill=GREY)
    # --- right: 39 more stories, two columns
    d.text((512, 706), "ALSO ON 27 NOVEMBER: 39 MORE STORIES", font=fh, fill=NAVY)
    fi = font(SANS, 9)
    fb = font(SANSB, 9)
    cols = [(512, MORE[:20]), (764, MORE[20:])]
    for cx, items in cols:
        y = 730
        for num, city, summ in items:
            lead = f"{num} "
            lw = d.textlength(lead, font=fb)
            d.text((cx, y), lead, font=fb, fill=INK)
            d.text((cx + lw, y), f"{city}: {summ}", font=fi, fill=INK)
            y += 11


def draw_footer(d):
    d.line([10, 962, W - 10, 962], fill=NAVY, width=1)
    fl = font(SANSB, 9)
    fb = font(SANS, 9)
    y = 966
    d.text((10, y), "DATE CHECK", font=fl, fill=DARKRED)
    lines = wrap(DATE_CHECK, fb, W - 20 - 78)
    ly = y
    for ln in lines[:2]:
        d.text((92, ly), ln, font=fb, fill=INK)
        ly += 11
    y = 988
    d.text((10, y), "HOW SURE", font=fl, fill=DARKRED)
    d.text((92, y), HOW_SURE, font=fb, fill=INK)
    y = 1000
    d.text((10, y), SOURCES, font=fb, fill=GREY)
    # bottom navy strip
    d.rectangle([0, 1014, W, H], fill=NAVY)
    f1 = font(SANSB, 10)
    left = "PAGE 1  \u00b7  WORLD NEWS  \u00b7  PRINTED 27 NOVEMBER 2026  \u00b7  EDITION NO. 11,429"
    d.text((12, 1017), left, font=f1, fill=(232, 228, 214))
    right = "52 STORIES  \u00b7  ALL VERIFIED 27 NOV 2026"
    d.text((W - 12 - d.textlength(right, font=f1), 1017), right, font=f1,
           fill=GOLD)


def build(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_top(d)
    draw_masthead(d)
    draw_stats(d)
    draw_region_bar(d)
    draw_timeline(d)
    # row 1: stories 1-3, large panels
    y0, y1 = 252, 418
    w3 = (W - 20 - 2 * 8) / 3.0
    for i in range(3):
        x0 = 10 + i * (w3 + 8)
        draw_panel(d, PICTURED[i], (x0, y0, x0 + w3, y1), large=True)
    # rows 2-3: stories 4-8 and 9-13, five across
    w5 = (W - 20 - 4 * 6) / 5.0
    for row, (ry0, ry1) in enumerate([(422, 560), (564, 702)]):
        for i in range(5):
            x0 = 10 + i * (w5 + 6)
            draw_panel(d, PICTURED[3 + row * 5 + i], (x0, ry0, x0 + w5, ry1),
                       large=False)
    draw_bottom(d)
    draw_footer(d)
    img.save(out_path, "JPEG", quality=92)
    return out_path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.jpg"
    build(out)
    print("wrote", out)
