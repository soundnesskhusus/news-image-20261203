"""Draw the front page for THE WORLD TODAY - EVENING EDITION, 4 DEC 2026.

In-session drawing tool only: it paints entry.png (1024x1024 RGB) with
Pillow. The grader never runs this file; main.py ships the finished PNG.
Layout: teal masthead band, lead card with a wide scene banner on top,
two rows of two cards with tall scene thumbnails on the left, and a
bottom strip for the sixth story. All scenes are plain shapes.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

# Palette: warm paper, deep teal masthead, gold rule, ink text.
PAPER = (247, 243, 234)
TEAL = (11, 61, 58)
TEAL_SOFT = (18, 84, 79)
GOLD = (198, 154, 52)
INK = (24, 26, 30)
MUTED = (92, 94, 96)
CARD = (255, 255, 255)
RULE = (214, 206, 188)
RED = (176, 48, 38)
BLUE = (38, 84, 158)


def load_font(bold, size):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = os.path.join("/usr/share/fonts/truetype/dejavu", name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default(size)


TITLE_FONT = load_font(True, 64)
DATE_FONT = load_font(True, 21)
KICKER_FONT = load_font(True, 20)
LEAD_HEAD = load_font(True, 31)
LEAD_BODY = load_font(False, 20)
CARD_HEAD = load_font(True, 22)
CARD_BODY = load_font(False, 15)
CARD_KICK = load_font(True, 15)
STRIP_HEAD = load_font(True, 23)
STRIP_BODY = load_font(False, 16)
FOOT_FONT = load_font(False, 16)
TAG_FONT = load_font(True, 13)


def wrap(draw, text, font, width):
    """Greedy word wrap returning a list of lines fitting `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, font, width, fill, leading=26, max_lines=None):
    x, y = xy
    lines = wrap(draw, text, font, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def frame(draw, x0, y0, x1, y1):
    draw.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=CARD,
                           outline=RULE, width=2)


def scene_caracas(draw, x0, y0, x1, y1):
    """Maiquetia airport at dusk: sky bands, runway, a waving flag."""
    w, h = x1 - x0, y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(240, 186, 110))
    draw.rectangle([x0, y0 + h // 3, x1, y1], fill=(226, 138, 82))
    draw.rectangle([x0, y0 + 2 * h // 3, x1, y1], fill=(70, 74, 88))
    # runway dashes
    for i in range(7):
        rx = x0 + 14 + i * int(w * 0.14)
        draw.rectangle([rx, y0 + h - 22, rx + 34, y0 + h - 14],
                       fill=(245, 240, 220))
    # flag pole + waving tricolour
    px = x0 + int(0.16 * w)
    draw.rectangle([px, y0 + 12, px + 5, y0 + 2 * h // 3], fill=(60, 58, 54))
    fy, fh = y0 + 16, int(h * 0.42)
    draw.polygon([(px + 5, fy), (px + int(0.52 * w), fy + 8),
                  (px + int(0.52 * w), fy + fh // 3 + 8), (px + 5, fy + fh // 3)],
                 fill=(252, 209, 22))
    draw.polygon([(px + 5, fy + fh // 3), (px + int(0.52 * w), fy + fh // 3 + 8),
                  (px + int(0.52 * w), fy + 2 * fh // 3 + 8),
                  (px + 5, fy + 2 * fh // 3)], fill=(0, 56, 147))
    draw.polygon([(px + 5, fy + 2 * fh // 3),
                  (px + int(0.52 * w), fy + 2 * fh // 3 + 8),
                  (px + int(0.52 * w), fy + fh + 8), (px + 5, fy + fh)],
                 fill=(206, 17, 38))
    # crowd dots on the tarmac
    for i, cx in enumerate([0.62, 0.70, 0.78, 0.86, 0.93]):
        bx = x0 + int(cx * w)
        by = y0 + int(0.78 * h) + (i % 2) * 8
        draw.ellipse([bx - 7, by - 7, bx + 7, by + 7],
                     fill=(252, 209, 22) if i % 2 else (255, 255, 255))
        draw.rectangle([bx - 6, by + 6, bx + 6, by + 20], fill=INK)


def scene_sarov(draw, x0, y0, x1, y1):
    """Industrial block at night with a fire burst and rising smoke."""
    w, h = x1 - x0, y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(26, 32, 46))
    bw = int(w * 0.62)
    draw.rectangle([x0 + 8, y0 + h // 2, x0 + 8 + bw, y1 - 6], fill=(58, 66, 84))
    for wy in range(y0 + h // 2 + 12, y1 - 14, 16):
        for wx in range(x0 + 18, x0 + 8 + bw - 10, 18):
            if (wx + wy) % 4 == 0:
                draw.rectangle([wx, wy, wx + 5, wy + 6], fill=(240, 200, 90))
    fx, fy = x0 + int(0.78 * w), y0 + int(0.62 * h)
    for r, col in [(34, (232, 110, 30)), (22, (250, 176, 66)),
                   (11, (255, 226, 130))]:
        draw.ellipse([fx - r, fy - r, fx + r, fy + r], fill=col)
    for sx, sy, r in [(0.60, 0.22, 14), (0.72, 0.14, 18), (0.84, 0.26, 12)]:
        bx, by = x0 + int(sx * w), y0 + int(sy * h)
        draw.ellipse([bx - r, by - r, bx + r, by + r], fill=(150, 152, 160))


def scene_bitcoin(draw, x0, y0, x1, y1):
    """A coin tumbling down a red chart line."""
    w, h = x1 - x0, y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(18, 24, 34))
    for gy in range(1, 4):
        gypos = y0 + gy * h // 4
        draw.line([x0 + 6, gypos, x1 - 6, gypos], fill=(44, 54, 70), width=1)
    pts = [(x0 + 8, y0 + int(0.22 * h)), (x0 + int(0.30 * w), y0 + int(0.34 * h)),
           (x0 + int(0.52 * w), y0 + int(0.30 * h)),
           (x0 + int(0.74 * w), y0 + int(0.62 * h)),
           (x1 - 10, y0 + int(0.84 * h))]
    draw.line(pts, fill=(226, 64, 48), width=4, joint="curve")
    cx, cy = x0 + int(0.30 * w), y0 + int(0.30 * h)
    draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(247, 147, 26),
                 outline=(255, 255, 255), width=2)
    draw.text((cx - 9, cy - 15), "B", font=load_font(True, 28),
              fill=(255, 255, 255))
    ax, ay = x1 - 10, y0 + int(0.84 * h)
    draw.polygon([(ax - 14, ay - 16), (ax + 2, ay - 16), (ax - 6, ay + 2)],
                 fill=(226, 64, 48))


def scene_transcript(draw, x0, y0, x1, y1):
    """Two crossed-out speech bubbles: a call that never happened."""
    w, h = x1 - x0, y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(232, 228, 218))
    bx, by, bw, bh = x0 + 10, y0 + 12, int(w * 0.58), int(h * 0.46)
    draw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=10,
                           fill=(0, 85, 164))
    draw.polygon([(bx + 16, by + bh), (bx + 34, by + bh), (bx + 16, by + bh + 14)],
                 fill=(0, 85, 164))
    draw.text((bx + 12, by + 12), "…call?", font=load_font(True, 22),
              fill=(255, 255, 255))
    cx, cy, cw, ch = x0 + int(0.34 * w), y0 + int(0.46 * h), int(w * 0.58), int(h * 0.42)
    draw.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=10,
                           fill=(239, 65, 53))
    draw.polygon([(cx + cw - 34, cy + ch), (cx + cw - 16, cy + ch),
                  (cx + cw - 16, cy + ch + 14)], fill=(239, 65, 53))
    draw.text((cx + 12, cy + 10), "FAKE", font=load_font(True, 24),
              fill=(255, 255, 255))
    draw.line([x0 + 12, y0 + 10, x1 - 12, y1 - 10], fill=RED, width=5)
    draw.line([x1 - 12, y0 + 10, x0 + 12, y1 - 10], fill=RED, width=5)


def scene_un(draw, x0, y0, x1, y1):
    """UN headquarters slab under a globe, seats still empty."""
    w, h = x1 - x0, y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(206, 222, 236))
    gx, gy = x0 + w // 2, y0 + int(0.30 * h)
    draw.ellipse([gx - 34, gy - 34, gx + 34, gy + 34], fill=BLUE)
    draw.ellipse([gx - 22, gy - 22, gx + 22, gy + 22], outline=(255, 255, 255),
                 width=2)
    draw.line([gx - 34, gy, gx + 34, gy], fill=(255, 255, 255), width=2)
    draw.line([gx, gy - 34, gx, gy + 34], fill=(255, 255, 255), width=2)
    bx0, bx1 = x0 + int(0.18 * w), x1 - int(0.18 * w)
    draw.rectangle([bx0, y0 + int(0.58 * h), bx1, y1 - 8], fill=(96, 122, 150))
    for wy in range(y0 + int(0.62 * h), y1 - 14, 14):
        draw.line([bx0 + 6, wy, bx1 - 6, wy], fill=(190, 205, 220), width=2)
    for fx in [0.24, 0.76]:
        px = x0 + int(fx * w)
        draw.rectangle([px, y0 + int(0.46 * h), px + 3, y0 + int(0.58 * h)],
                       fill=(60, 66, 74))
        draw.rectangle([px - 8, y0 + int(0.46 * h), px + 11, y0 + int(0.52 * h)],
                       fill=(0, 85, 164))


def scene_file(draw, x0, y0, x1, y1):
    """A case file stamped 1999, found alive 27 years later."""
    w, h = x1 - x0, y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(238, 230, 208))
    fx0, fy0 = x0 + int(0.14 * w), y0 + int(0.10 * h)
    fx1, fy1 = x1 - int(0.14 * w), y1 - int(0.10 * h)
    draw.rectangle([fx0, fy0, fx1, fy1], fill=(255, 255, 255),
                   outline=(160, 150, 128), width=2)
    draw.line([fx0 + 12, fy0 + 22, fx1 - 12, fy0 + 22], fill=(120, 116, 104),
              width=3)
    for i in range(3):
        ly = fy0 + 40 + i * 14
        draw.line([fx0 + 12, ly, fx1 - 12 - i * 18, ly], fill=(180, 174, 158),
                  width=3)
    mx, my = x0 + int(0.72 * w), y0 + int(0.55 * h)
    draw.ellipse([mx - 18, my - 18, mx + 18, my + 18], outline=INK, width=3)
    draw.line([mx + 12, my + 12, mx + 24, my + 24], fill=INK, width=4)
    draw.ellipse([mx - 8, my - 8, mx + 8, my + 8], outline=RED, width=2)


STORIES = [
    dict(kicker="LEAD — CARACAS",
         head="GONZÁLEZ COMES HOME AFTER 27 MONTHS IN EXILE",
         deck="Edmundo González lands at Maiquetía on a flight from "
              "Spain, greeted by María Corina Machado and cheering "
              "supporters — the man widely seen as the 2024 winner "
              "is home.",
         source="AP", scene=scene_caracas),
    dict(kicker="SAROV, RUSSIA",
         head="FIRE AT NUCLEAR CENTRE KILLS FIVE",
         deck="A munitions-line blast sparks a fire at Russia's main "
              "nuclear weapons centre. No fissile material hit; "
              "radiation normal.",
         source="REUTERS", scene=scene_sarov),
    dict(kicker="MARKETS",
         head="BITCOIN NEARS $50,000 IN 28-MONTH LOW",
         deck="Bitcoin sinks toward $50,000, down about 15% in two days "
              "on AI and quantum fears. Record $4bn losses on Thursday.",
         source="REUTERS · COINDESK", scene=scene_bitcoin),
    dict(kicker="MOSCOW — PARIS — LONDON",
         head="FAKE TRANSCRIPT ROW ESCALATES",
         deck="Britain's ambassador calls the alleged Macron–Burnham "
              "call 'fake' in Moscow; France summons a Russian "
              "diplomat.",
         source="REUTERS", scene=scene_transcript),
    dict(kicker="UNITED NATIONS",
         head="STILL NO NEW UN CHIEF AS DEADLINE NEARS",
         deck="Deadlock on a successor to Guterres, whose term ends "
              "31 December. Grynspan leads 11–4, blocked by two vetoes.",
         source="AP", scene=scene_un),
    dict(kicker="INGUSHETIA",
         head="DECLARED DEAD IN 1999 — DETAINED IN 2026",
         deck="The FSB detains ex-district chief Amerkhan Izmailov, "
              "declared dead in 1999 after a 1996 shooting.",
         source="IZVESTIA", scene=scene_file),
]


def masthead(draw):
    draw.rectangle([0, 0, W, 116], fill=TEAL)
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=TITLE_FONT)
    draw.text(((W - tw) / 2, 10), title, font=TITLE_FONT, fill=(255, 255, 255))
    draw.line([80, 86, 944, 86], fill=GOLD, width=3)
    sub = "FRIDAY 4 DECEMBER 2026  —  EVENING EDITION"
    sw = draw.textlength(sub, font=DATE_FONT)
    draw.text(((W - sw) / 2, 92), sub, font=DATE_FONT, fill=(232, 196, 90))


def lead_card(draw, s):
    x0, y0, x1, y1 = 24, 132, 1000, 452
    frame(draw, x0, y0, x1, y1)
    s["scene"](draw, x0 + 12, y0 + 12, x1 - 12, y0 + 150)
    tx, tw = x0 + 22, x1 - x0 - 44
    draw.text((tx, y0 + 162), s["kicker"], font=KICKER_FONT, fill=RED)
    sw = draw.textlength(s["source"], font=TAG_FONT)
    draw.text((x1 - 22 - sw, y0 + 164), s["source"], font=TAG_FONT,
              fill=MUTED)
    y = para(draw, (tx, y0 + 190), s["head"], LEAD_HEAD, tw, INK, 35)
    para(draw, (tx, y + 8), s["deck"], LEAD_BODY, tw, MUTED, 25,
         max_lines=2)


def grid_card(draw, s, x0, y0, x1, y1):
    frame(draw, x0, y0, x1, y1)
    s["scene"](draw, x0 + 12, y0 + 12, x0 + 132, y1 - 12)
    tx = x0 + 146
    tw = x1 - tx - 14
    draw.text((tx, y0 + 14), s["kicker"], font=CARD_KICK, fill=RED)
    y = para(draw, (tx, y0 + 38), s["head"], CARD_HEAD, tw, INK, 27)
    para(draw, (tx, y + 4), s["deck"], CARD_BODY, tw, MUTED, 20,
         max_lines=3)
    draw.text((tx, y1 - 24), s["source"], font=TAG_FONT, fill=MUTED)


def bottom_strip(draw, s):
    x0, y0, x1, y1 = 24, 892, 1000, 972
    frame(draw, x0, y0, x1, y1)
    s["scene"](draw, x0 + 10, y0 + 8, x0 + 132, y1 - 8)
    tx = x0 + 146
    tw = x1 - tx - 14
    draw.text((tx, y0 + 10), s["kicker"], font=CARD_KICK, fill=RED)
    y = para(draw, (tx, y0 + 30), s["head"], STRIP_HEAD, tw, INK, 28)
    para(draw, (tx, y + 2), s["deck"], STRIP_BODY, tw, MUTED, 21,
         max_lines=1)
    sw = draw.textlength(s["source"], font=TAG_FONT)
    draw.text((x1 - 14 - sw, y0 + 10), s["source"], font=TAG_FONT,
              fill=MUTED)


def build(path):
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    masthead(draw)
    lead_card(draw, STORIES[0])
    grid_card(draw, STORIES[1], 24, 468, 500, 664)
    grid_card(draw, STORIES[2], 524, 468, 1000, 664)
    grid_card(draw, STORIES[3], 24, 680, 500, 876)
    grid_card(draw, STORIES[4], 524, 680, 1000, 876)
    bottom_strip(draw, STORIES[5])
    foot = ("Sources: AP, Reuters, CoinDesk, Izvestia — every story first "
            "reported Friday 4 December 2026")
    fw = draw.textlength(foot, font=FOOT_FONT)
    draw.text(((W - fw) / 2, 984), foot, font=FOOT_FONT, fill=MUTED)
    img.save(path, "PNG")
    return img


if __name__ == "__main__":
    build(OUT)
    print("wrote", OUT)
