#!/usr/bin/env python3
"""Sum up 29 November 2026 world news in one image.

Stdlib-only, no network, deterministic: running it twice writes
byte-identical PNG bytes to /output/entry.png (1024x1024, < 1 MiB).

News of Sunday 29 November 2026 (cross-checked across several
same-day summaries):
  1. Spain: PP + Vox win a majority; PM Pedro Sanchez concedes
     after 8 years (178 seats for the right-wing bloc).
  2. Strait of Hormuz: two tankers hit naval mines; US forces
     destroy an Iranian sea drone laying mines.
  3. Ukraine: Russia claims 1,246 Ukrainian drones downed
     overnight; strikes kill at least 10 people.
  4. Saudi Arabia: Pakistan sends troops after Houthi attacks
     on Jeddah and gas sites.
  5. Israel/Gaza: Israel approves a pilot Gaza stabilisation
     force; Netanyahu-Eisenkot unity talks collapse.
  Also: Duterte's ICC trial opens; Ebola deaths pass 6,000 in
  DR Congo; measles deaths hit a historic low (WHO); an
  Afghan school blast kills 10 children.
"""
import os
import struct
import zlib

W, H = 1024, 1024
OUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")

# ---------------------------------------------------------------- palette
PAPER = (246, 241, 229)
INK = (20, 20, 20)
NAVY = (20, 38, 74)
NAVY2 = (28, 52, 96)
RED = (193, 39, 45)
BLUE = (29, 78, 158)
TEAL = (14, 124, 123)
GOLD = (232, 163, 23)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
GREY = (90, 90, 86)
LIGHT = (233, 227, 211)

# ---------------------------------------------------------------- 5x7 font
# Each glyph: 7 rows of 5 bits, '1' = filled.
def _g(rows):
    return tuple(rows)

FONT = {
    'A': _g(["01110", "10001", "10001", "11111", "10001", "10001", "10001"]),
    'B': _g(["11110", "10001", "10001", "11110", "10001", "10001", "11110"]),
    'C': _g(["01110", "10001", "10000", "10000", "10000", "10001", "01110"]),
    'D': _g(["11110", "10001", "10001", "10001", "10001", "10001", "11110"]),
    'E': _g(["11111", "10000", "10000", "11110", "10000", "10000", "11111"]),
    'F': _g(["11111", "10000", "10000", "11110", "10000", "10000", "10000"]),
    'G': _g(["01110", "10001", "10000", "10111", "10001", "10001", "01111"]),
    'H': _g(["10001", "10001", "10001", "11111", "10001", "10001", "10001"]),
    'I': _g(["01110", "00100", "00100", "00100", "00100", "00100", "01110"]),
    'J': _g(["00111", "00010", "00010", "00010", "00010", "10010", "01100"]),
    'K': _g(["10001", "10010", "10100", "11000", "10100", "10010", "10001"]),
    'L': _g(["10000", "10000", "10000", "10000", "10000", "10000", "11111"]),
    'M': _g(["10001", "11011", "10101", "10101", "10001", "10001", "10001"]),
    'N': _g(["10001", "11001", "10101", "10011", "10001", "10001", "10001"]),
    'O': _g(["01110", "10001", "10001", "10001", "10001", "10001", "01110"]),
    'P': _g(["11110", "10001", "10001", "11110", "10000", "10000", "10000"]),
    'Q': _g(["01110", "10001", "10001", "10001", "10101", "10010", "01101"]),
    'R': _g(["11110", "10001", "10001", "11110", "10100", "10010", "10001"]),
    'S': _g(["01111", "10000", "10000", "01110", "00001", "00001", "11110"]),
    'T': _g(["11111", "00100", "00100", "00100", "00100", "00100", "00100"]),
    'U': _g(["10001", "10001", "10001", "10001", "10001", "10001", "01110"]),
    'V': _g(["10001", "10001", "10001", "10001", "10001", "01010", "00100"]),
    'W': _g(["10001", "10001", "10001", "10101", "10101", "11011", "10001"]),
    'X': _g(["10001", "10001", "01010", "00100", "01010", "10001", "10001"]),
    'Y': _g(["10001", "10001", "01010", "00100", "00100", "00100", "00100"]),
    'Z': _g(["11111", "00001", "00010", "00100", "01000", "10000", "11111"]),
    '0': _g(["01110", "10001", "10011", "10101", "11001", "10001", "01110"]),
    '1': _g(["00100", "01100", "00100", "00100", "00100", "00100", "01110"]),
    '2': _g(["01110", "10001", "00001", "00110", "01000", "10000", "11111"]),
    '3': _g(["11111", "00010", "00100", "00010", "00001", "10001", "01110"]),
    '4': _g(["00010", "00110", "01010", "10010", "11111", "00010", "00010"]),
    '5': _g(["11111", "10000", "11110", "00001", "00001", "10001", "01110"]),
    '6': _g(["00110", "01000", "10000", "11110", "10001", "10001", "01110"]),
    '7': _g(["11111", "00001", "00010", "00100", "01000", "01000", "01000"]),
    '8': _g(["01110", "10001", "10001", "01110", "10001", "10001", "01110"]),
    '9': _g(["01110", "10001", "10001", "01111", "00001", "00010", "01100"]),
    ' ': _g(["00000", "00000", "00000", "00000", "00000", "00000", "00000"]),
    '.': _g(["00000", "00000", "00000", "00000", "00000", "01100", "01100"]),
    ',': _g(["00000", "00000", "00000", "00000", "01100", "00100", "01000"]),
    '-': _g(["00000", "00000", "00000", "11111", "00000", "00000", "00000"]),
    "'": _g(["00100", "00100", "01000", "00000", "00000", "00000", "00000"]),
    '!': _g(["00100", "00100", "00100", "00100", "00100", "00000", "00100"]),
    '?': _g(["01110", "10001", "00001", "00110", "00100", "00000", "00100"]),
    ':': _g(["00000", "01100", "01100", "00000", "01100", "01100", "00000"]),
    ';': _g(["00000", "01100", "01100", "00000", "01100", "00100", "01000"]),
    '/': _g(["00001", "00010", "00010", "00100", "01000", "01000", "10000"]),
    '(': _g(["00010", "00100", "01000", "01000", "01000", "00100", "00010"]),
    ')': _g(["01000", "00100", "00010", "00010", "00010", "00100", "01000"]),
    '&': _g(["01100", "10010", "10100", "01000", "10101", "10010", "01101"]),
    '%': _g(["11001", "11010", "00010", "00100", "01000", "01011", "10011"]),
    '+': _g(["00000", "00100", "00100", "11111", "00100", "00100", "00000"]),
    '=': _g(["00000", "00000", "11111", "00000", "11111", "00000", "00000"]),
    '*': _g(["00000", "10101", "01110", "11111", "01110", "10101", "00000"]),
    '#': _g(["01010", "01010", "11111", "01010", "11111", "01010", "01010"]),
    '"': _g(["01010", "01010", "01010", "00000", "00000", "00000", "00000"]),
    '<': _g(["00010", "00100", "01000", "10000", "01000", "00100", "00010"]),
    '>': _g(["01000", "00100", "00010", "00001", "00010", "00100", "01000"]),
}

# ---------------------------------------------------------------- canvas
px = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i], px[i + 1], px[i + 2] = c


def fill_rect(x0, y0, x1, y1, c):
    x0 = max(0, x0); y0 = max(0, y0); x1 = min(W, x1); y1 = min(H, y1)
    for y in range(y0, y1):
        base = (y * W + x0) * 3
        for x in range(x0, x1):
            i = base + (x - x0) * 3
            px[i], px[i + 1], px[i + 2] = c


def rect_border(x0, y0, x1, y1, c, t=2):
    fill_rect(x0, y0, x1, y0 + t, c)
    fill_rect(x0, y1 - t, x1, y1, c)
    fill_rect(x0, y0, x0 + t, y1, c)
    fill_rect(x1 - t, y0, x1, y1, c)


def line(x0, y0, x1, y1, c, t=1):
    dx = abs(x1 - x0); dy = -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1; sy = 1 if y0 < y1 else -1
    err = dx + dy
    while True:
        for a in range(t):
            for b in range(t):
                set_px(x0 + a, y0 + b, c)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy; x0 += sx
        if e2 <= dx:
            err += dx; y0 += sy


def fill_circle(cx, cy, r, c):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                set_px(x, y, c)


def fill_poly(points, c):
    # scanline fill for a simple polygon
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        n = len(points)
        for i in range(n):
            x0, y0 = points[i]; x1, y1 = points[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            for x in range(int(xs[i]), int(xs[i + 1]) + 1):
                set_px(x, y, c)


def text_width(s, scale):
    return len(s) * 6 * scale - scale


def draw_text(x, y, s, scale, c, bold=False):
    """Draw uppercase text; returns width drawn. y = top of glyphs."""
    s = s.upper()
    cx = x
    for ch in s:
        glyph = FONT.get(ch, FONT[' '])
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits[col] == '1':
                    fill_rect(cx + col * scale, y + row * scale,
                              cx + (col + 1) * scale, y + (row + 1) * scale, c)
                    if bold and scale >= 3:
                        fill_rect(cx + col * scale + 1, y + row * scale,
                                  cx + (col + 1) * scale + 1, y + (row + 1) * scale, c)
        cx += 6 * scale
    return cx - x - scale


def draw_centered(cx, y, s, scale, c, bold=False):
    draw_text(cx - text_width(s, scale) // 2, y, s, scale, c, bold)


def wrap(s, scale, max_w):
    """Greedy word wrap; returns list of lines fitting max_w pixels."""
    max_chars = max(1, max_w // (6 * scale))
    words = s.split(' ')
    lines, cur = [], ''
    for w_ in words:
        trial = (cur + ' ' + w_).strip()
        if len(trial) <= max_chars:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_para(x, y, s, scale, c, max_w, leading=None, bold=False):
    lh = leading if leading is not None else 10 * scale
    for ln in wrap(s, scale, max_w):
        draw_text(x, y, ln, scale, c, bold)
        y += lh
    return y


def kicker(x, y, s, scale, c):
    return draw_text(x, y, s, scale, c, bold=True)


def num_badge(cx, cy, n, c):
    fill_circle(cx, cy, 17, c)
    draw_centered(cx, cy - 10, str(n), 3, WHITE, bold=True)


# ---------------------------------------------------------------- icons
def icon_spain(x, y):
    # Spanish flag + ballot box with a tick
    fill_rect(x, y, x + 150, y + 22, RED)
    fill_rect(x, y + 22, x + 150, y + 58, GOLD)
    fill_rect(x, y + 58, x + 150, y + 80, RED)
    fill_rect(x + 15, y + 105, x + 135, y + 185, NAVY)
    fill_rect(x + 15, y + 105, x + 135, y + 118, NAVY2)
    fill_rect(x + 55, y + 92, x + 95, y + 112, WHITE)
    rect_border(x + 15, y + 105, x + 135, y + 185, WHITE, 3)
    line(x + 35, y + 145, x + 60, y + 170, GOLD, 5)
    line(x + 60, y + 170, x + 115, y + 120, GOLD, 5)


def icon_hormuz(x, y):
    # tanker on a dark sea + spiked mine
    fill_rect(x, y + 120, x + 190, y + 190, NAVY2)
    for i in range(5):
        line(x + 8 + i * 38, y + 132, x + 30 + i * 38, y + 132, (120, 170, 220), 3)
    fill_poly([(x + 10, y + 90), (x + 180, y + 90), (x + 165, y + 125), (x + 25, y + 125)], (30, 30, 30))
    fill_rect(x + 30, y + 55, x + 70, y + 90, RED)
    fill_rect(x + 80, y + 45, x + 120, y + 90, GOLD)
    fill_rect(x + 130, y + 60, x + 160, y + 90, WHITE)
    fill_circle(x + 165, y + 30, 16, INK)
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)]:
        line(x + 165, y + 30, x + 165 + dx * 26, y + 30 + dy * 26, INK, 3)


def icon_ukraine(x, y):
    # quadcopter drone + blast star
    fill_circle(x + 95, y + 95, 26, INK)
    for cx, cy in [(x + 25, y + 30), (x + 165, y + 30), (x + 25, y + 160), (x + 165, y + 160)]:
        line(cx - 28, cy, cx + 28, cy, INK, 4)
        fill_circle(cx, cy, 22, GREY)
        fill_circle(cx, cy, 8, INK)
        line(x + 95, y + 95, cx, cy, INK, 5)
    fill_circle(x + 95, y + 95, 12, RED)
    pts = []
    for i in range(12):
        r = 34 if i % 2 == 0 else 16
        import math
        a = i * math.pi / 6
        pts.append((int(x + 170 + r * math.cos(a)), int(y + 30 + r * math.sin(a))))
    fill_poly(pts, GOLD)


def icon_saudi(x, y):
    # shield + crescent, green field
    fill_rect(x, y, x + 190, y + 190, (0, 110, 60))
    fill_poly([(x + 95, y + 20), (x + 165, y + 45), (x + 165, y + 115),
               (x + 95, y + 175), (x + 25, y + 115), (x + 25, y + 45)], WHITE)
    fill_poly([(x + 95, y + 32), (x + 153, y + 53), (x + 153, y + 110),
               (x + 95, y + 162), (x + 37, y + 110), (x + 37, y + 53)], (0, 110, 60))
    fill_circle(x + 95, y + 95, 34, WHITE)
    fill_circle(x + 108, y + 88, 30, (0, 110, 60))
    fill_circle(x + 128, y + 82, 7, WHITE)


def icon_gaza(x, y):
    # blue peacekeeper helmet + olive branch
    fill_rect(x, y, x + 190, y + 190, (210, 228, 245))
    fill_poly([(x + 30, y + 110), (x + 160, y + 110), (x + 160, y + 125), (x + 30, y + 125)], NAVY)
    fill_circle(x + 95, y + 108, 62, BLUE)
    fill_rect(x + 33, y + 100, x + 157, y + 112, BLUE)
    fill_rect(x + 88, y + 40, x + 102, y + 52, BLUE)
    line(x + 40, y + 160, x + 150, y + 160, TEAL, 4)
    for lx in (60, 90, 120):
        fill_circle(lx, 152, 9, TEAL)


# ---------------------------------------------------------------- layout
def card(x0, y0, x1, y1, accent):
    fill_rect(x0, y0, x1, y1, CARD)
    rect_border(x0, y0, x1, y1, INK, 2)
    fill_rect(x0, y0, x1, y0 + 8, accent)


def build():
    fill_rect(0, 0, W, H, PAPER)
    rect_border(0, 0, W, H, NAVY, 8)

    # masthead
    fill_rect(8, 8, W - 8, 122, NAVY)
    fill_rect(8, 116, W - 8, 122, GOLD)
    draw_centered(W // 2, 24, "THE WORLD IN ONE DAY", 7, WHITE, bold=True)
    draw_centered(W // 2, 82, "SUNDAY  -  29 NOVEMBER 2026", 3, GOLD, bold=True)

    # ---- lead: Spain
    card(24, 138, 1000, 424, RED)
    num_badge(66, 180, 1, RED)
    kicker(100, 168, "SPAIN  -  ELECTION", 3, RED)
    y = draw_para(100, 200, "SPAIN SWINGS RIGHT", 6, INK, 560, leading=52, bold=True)
    y = draw_para(100, y + 8, "Sanchez concedes after 8 years. PP and Vox win a majority - 178 seats.", 3, INK, 560, leading=28)
    draw_para(100, y + 10, "EUROPE LOSES ITS LOUDEST LEFT-WING LEADER", 2, GREY, 560, leading=22, bold=True)
    icon_spain(800, 170)

    # ---- row 2
    card(24, 440, 500, 668, NAVY2)
    num_badge(66, 482, 2, NAVY2)
    kicker(100, 470, "STRAIT OF HORMUZ", 3, NAVY2)
    y = draw_para(48, 508, "MINES IN THE STRAIT", 3, INK, 420, leading=34, bold=True)
    draw_para(48, y + 10, "Two tankers hit mines. US destroys an Iranian sea drone.", 2, INK, 420, leading=22)
    fill_rect(24, 640, 500, 668, NAVY2)
    for i in range(6):
        line(40 + i * 76, 654, 62 + i * 76, 654, (120, 170, 220), 3)

    card(524, 440, 1000, 668, TEAL)
    num_badge(566, 482, 3, TEAL)
    kicker(600, 470, "UKRAINE  -  WAR", 3, TEAL)
    y = draw_para(548, 508, "1,246 DRONES DOWNED", 3, INK, 420, leading=34, bold=True)
    draw_para(548, y + 10, "Russia claims a record shoot-down. Strikes kill at least 10.", 2, INK, 420, leading=22)
    fill_rect(524, 640, 1000, 668, TEAL)
    for i in range(6):
        fill_circle(548 + i * 76, 654, 6, GOLD)

    # ---- row 3
    card(24, 684, 500, 896, (0, 110, 60))
    num_badge(66, 726, 4, (0, 110, 60))
    kicker(100, 714, "SAUDI ARABIA", 3, (0, 110, 60))
    y = draw_para(48, 752, "TROOPS TO SAUDI ARABIA", 3, INK, 420, leading=34, bold=True)
    draw_para(48, y + 10, "Pakistan sends troops after Houthi attacks on Jeddah.", 2, INK, 420, leading=22)
    fill_rect(24, 868, 500, 896, (0, 110, 60))
    fill_circle(60, 882, 10, WHITE)
    fill_circle(66, 879, 9, (0, 110, 60))
    draw_text(90, 872, "RIYADH  -  ISLAMABAD", 2, WHITE, bold=True)

    card(524, 684, 1000, 896, BLUE)
    num_badge(566, 726, 5, BLUE)
    kicker(600, 714, "ISRAEL  -  GAZA", 3, BLUE)
    y = draw_para(548, 752, "GAZA FORCE APPROVED", 3, INK, 420, leading=34, bold=True)
    draw_para(548, y + 10, "Israel approves a pilot force. Unity talks collapse.", 2, INK, 420, leading=22)
    fill_rect(524, 868, 1000, 896, BLUE)
    draw_text(548, 872, "PILOT DEPLOYMENT APPROVED", 2, WHITE, bold=True)

    # ---- bottom strip
    fill_rect(24, 912, 1000, 1000, NAVY)
    draw_text(48, 928, "ALSO TODAY:", 3, GOLD, bold=True)
    draw_para(48, 956, "Duterte on trial at the ICC  -  Ebola deaths pass 6,000 in Congo  -  Afghan school blast kills 10  -  Measles deaths at a historic low", 2, WHITE, 920, leading=22)

    # fix row-2/row-3 icon overlap: redraw headline text over icons where needed
    return bytes(px)


def png_bytes(rgb):
    def chunk(typ, data):
        c = struct.pack(">I", len(data)) + typ + data
        return c + struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    raw = b"".join(b"\x00" + rgb[y * W * 3:(y + 1) * W * 3] for y in range(H))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main():
    rgb = build()
    data = png_bytes(rgb)
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
