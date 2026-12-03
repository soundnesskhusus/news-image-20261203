"""Paint the 3 December 2026 world-news front page with PIL.

One page, six stories, all first reported on Thursday 3 December 2026.
Layout: navy masthead, one wide lead card, a two-by-two grid, and a
bottom strip. Every scene is drawn from rectangles, ellipses and
polygons — no photographs, no copied art.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 230)
CARD = (255, 253, 246)
INK = (22, 22, 22)
MUTED = (90, 86, 76)
NAVY = (22, 35, 63)
GOLD = (201, 162, 39)
RED = (179, 57, 46)
TEAL = (42, 127, 111)
RULE = (196, 188, 168)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(d, text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, fnt, fill, leading):
    """Draw lines stacked; return the y just below the last line."""
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def card(d, x0, y0, x1, y1, fill=CARD):
    d.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=fill,
                        outline=RULE, width=2)


def source_tag(d, x, y, label):
    f = font(SANS_B, 13)
    d.text((x, y), label, font=f, fill=MUTED)

def scene_kyiv(d, x0, y0, x1, y1):
    """Dusk skyline over Kyiv: dark towers, lit windows, orange bursts."""
    d.rectangle([x0, y0, x1, y1], fill=(38, 48, 74))
    d.rectangle([x0, y0, x1, y0 + (y1 - y0) // 2], fill=(74, 74, 96))
    horizon = y0 + (y1 - y0) * 3 // 5
    d.rectangle([x0, horizon, x1, y1], fill=(196, 110, 52))
    towers = [(0.05, 0.42, 0.16), (0.20, 0.30, 0.14), (0.38, 0.48, 0.18),
              (0.60, 0.34, 0.13), (0.78, 0.44, 0.16)]
    w = x1 - x0
    for fx, fh, fw in towers:
        tx = x0 + int(fx * w)
        tw = int(fw * w)
        th = int(fh * (y1 - y0))
        d.rectangle([tx, y1 - th, tx + tw, y1], fill=(24, 26, 40))
        for wy in range(y1 - th + 10, y1 - 8, 18):
            for wx in range(tx + 6, tx + tw - 6, 14):
                if (wx + wy) % 3 == 0:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=(240, 200, 90))
    for cx, cy, r in [(0.30, 0.28, 26), (0.72, 0.20, 20)]:
        bx, by = x0 + int(cx * w), y0 + int(cy * (y1 - y0))
        for k in range(8):
            ang = k * 3.14159 / 4
            ex = bx + int(r * 1.7 * (1 if k % 2 == 0 else 0.6) * __import__("math").cos(ang))
            ey = by + int(r * 1.7 * (1 if k % 2 == 0 else 0.6) * __import__("math").sin(ang))
            d.line([bx, by, ex, ey], fill=(255, 176, 66), width=5)
        d.ellipse([bx - r // 2, by - r // 2, bx + r // 2, by + r // 2],
                  fill=(255, 220, 120))
    for cx, cy, r in [(0.45, 0.55, 22), (0.62, 0.62, 16)]:
        bx, by = x0 + int(cx * w), y0 + int(cy * (y1 - y0))
        d.ellipse([bx - r, by - r // 2, bx + r, by + r // 2], fill=(120, 118, 112))


def scene_riyadh(d, x0, y0, x1, y1):
    """A glass tower in Riyadh with orange debris streaks above it."""
    d.rectangle([x0, y0, x1, y1], fill=(214, 222, 228))
    d.rectangle([x0, y0, x1, y0 + 26], fill=(240, 196, 110))
    w, h = x1 - x0, y1 - y0
    tx = x0 + int(0.34 * w)
    tw = int(0.32 * w)
    d.rectangle([tx, y0 + 30, tx + tw, y1], fill=(70, 96, 122))
    for wy in range(y0 + 40, y1 - 6, 14):
        d.line([tx + 5, wy, tx + tw - 5, wy], fill=(160, 190, 205), width=2)
    d.rectangle([tx - 8, y0 + 22, tx + tw + 8, y0 + 30], fill=(48, 66, 88))
    for sx, sy, ex, ey in [(0.12, 0.10, 0.30, 0.34), (0.88, 0.08, 0.66, 0.30),
                           (0.20, 0.02, 0.42, 0.26), (0.80, 0.22, 0.60, 0.44)]:
        d.line([x0 + int(sx * w), y0 + int(sy * h),
                x0 + int(ex * w), y0 + int(ey * h)],
               fill=(232, 120, 40), width=4)
    for cx, cy, r in [(0.55, 0.30, 12), (0.68, 0.42, 9)]:
        bx, by = x0 + int(cx * w), y0 + int(cy * h)
        d.ellipse([bx - r, by - r // 2, bx + r, by + r // 2], fill=(150, 148, 142))


def scene_flags(d, x0, y0, x1, y1):
    """Danish and French flags side by side under a gold shield."""
    w, h = x1 - x0, y1 - y0
    mid = x0 + w // 2
    d.rectangle([x0, y0, mid - 3, y1], fill=(198, 12, 48))
    d.rectangle([x0, y0 + h // 2 - 7, mid - 3, y0 + h // 2 + 7], fill=(255, 255, 255))
    d.rectangle([x0 + int(w * 0.18), y0, x0 + int(w * 0.18) + 14, y1],
                fill=(255, 255, 255))
    d.rectangle([mid + 3, y0, mid + 3 + w // 6, y1], fill=(0, 85, 164))
    d.rectangle([mid + 3 + w // 6, y0, mid + 3 + w // 3, y1], fill=(255, 255, 255))
    d.rectangle([mid + 3 + w // 3, y0, x1, y1], fill=(239, 65, 53))
    cx, cy = x0 + w // 2, y0 + h // 2
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=GOLD,
              outline=(120, 90, 20), width=2)
    d.text((cx - 7, cy - 12), "★", font=font(SANS_B, 22), fill=(255, 255, 255))


def scene_seoul(d, x0, y0, x1, y1):
    """Courthouse columns and a gavel: a verdict in Seoul."""
    d.rectangle([x0, y0, x1, y1], fill=(30, 44, 72))
    w, h = x1 - x0, y1 - y0
    d.polygon([(x0 + 8, y0 + 34), (x0 + w - 8, y0 + 34),
               (x0 + w // 2, y0 + 8)], fill=(232, 226, 210))
    d.rectangle([x0 + 8, y0 + 34, x0 + w - 8, y0 + 42], fill=(232, 226, 210))
    for i in range(3):
        cx = x0 + int(w * (0.22 + 0.28 * i))
        d.rectangle([cx - 9, y0 + 42, cx + 9, y1 - 18], fill=(232, 226, 210))
        d.rectangle([cx - 13, y0 + 42, cx + 13, y0 + 48], fill=(200, 192, 172))
    d.rectangle([x0 + 8, y1 - 18, x0 + w - 8, y1 - 10], fill=(232, 226, 210))
    gx, gy = x0 + int(0.62 * w), y0 + int(0.62 * h)
    d.polygon([(gx - 26, gy - 6), (gx + 6, gy - 26), (gx + 16, gy - 16),
               (gx - 16, gy + 4)], fill=(146, 94, 52))
    d.line([gx - 22, gy + 2, gx + 26, gy + 34], fill=(120, 76, 40), width=6)
    d.ellipse([gx - 34, gy + 26, gx - 6, gy + 40], fill=(90, 56, 30))


def scene_nepal(d, x0, y0, x1, y1):
    """Himalayan peaks above a flood surge in the valley."""
    d.rectangle([x0, y0, x1, y1], fill=(168, 196, 214))
    w, h = x1 - x0, y1 - y0
    peaks = [(0.02, 0.45, 0.34, 0.72), (0.30, 0.26, 0.62, 0.72),
             (0.58, 0.40, 0.98, 0.72)]
    for fx0, fy, fx1, fh in peaks:
        px0, px1 = x0 + int(fx0 * w), x0 + int(fx1 * w)
        py = y0 + int(fy * h)
        base = y0 + int(fh * h)
        mid = (px0 + px1) // 2
        d.polygon([(px0, base), (mid, py), (px1, base)], fill=(96, 110, 134))
        d.polygon([(mid - 14, py + 16), (mid, py), (mid + 14, py + 16)],
                  fill=(255, 255, 255))
    wy = y0 + int(0.72 * h)
    d.rectangle([x0, wy, x1, y1], fill=(52, 110, 150))
    for i in range(4):
        ax = x0 + 12 + i * int(w * 0.24)
        d.arc([ax, wy - 8, ax + 34, wy + 14], 180, 360, fill=(255, 255, 255),
              width=3)


def scene_food(d, x0, y0, x1, y1):
    """A plate, a fork and a red warning triangle: food, defined."""
    d.rectangle([x0, y0, x1, y1], fill=(242, 226, 196))
    w, h = x1 - x0, y1 - y0
    cx, cy = x0 + int(0.38 * w), y0 + int(0.55 * h)
    d.ellipse([cx - 52, cy - 40, cx + 52, cy + 40], fill=(255, 255, 255),
              outline=(180, 160, 120), width=3)
    d.ellipse([cx - 34, cy - 26, cx + 34, cy + 26], fill=(232, 226, 210))
    for fx, fy, col in [(0.30, 0.42, (196, 60, 40)), (0.44, 0.66, (90, 140, 60)),
                        (0.52, 0.44, (230, 160, 40))]:
        d.ellipse([x0 + int(fx * w) - 9, y0 + int(fy * h) - 9,
                   x0 + int(fx * w) + 9, y0 + int(fy * h) + 9], fill=col)
    fx = x0 + int(0.82 * w)
    d.line([fx, y0 + 18, fx, y1 - 18], fill=(120, 110, 96), width=4)
    for k in range(3):
        d.line([fx - 8 + k * 8, y0 + 18, fx - 8 + k * 8, y0 + 40],
               fill=(120, 110, 96), width=3)
    tx, ty = x0 + int(0.72 * w), y0 + int(0.24 * h)
    d.polygon([(tx, ty - 20), (tx + 20, ty + 14), (tx - 20, ty + 14)],
              fill=(198, 40, 30))
    d.text((tx - 3, ty - 12), "!", font=font(SANS_B, 20), fill=(255, 255, 255))

STORIES = [
    dict(kicker="LEAD — UKRAINE",
         head="RUSSIAN STRIKES KILL 25 ACROSS UKRAINE",
         deck="A missile hits a Kyiv shopping mall and the German embassy "
              "is damaged, as NATO warns the war risks spreading beyond "
              "Ukraine.",
         source="REUTERS · BBC", scene=scene_kyiv),
    dict(kicker="RIYADH",
         head="HOUTHI MISSILE DEBRIS HITS RIYADH TOWER",
         deck="Four people are hurt as debris from an intercepted missile "
              "falls on an office tower in the capital's Olaya district.",
         source="REUTERS", scene=scene_riyadh),
    dict(kicker="EUROPE",
         head="DENMARK JOINS FRENCH NUCLEAR SHIELD",
         deck="Copenhagen turns to French deterrence as US ties fray and "
              "Russian sabotage spreads across Europe.",
         source="REUTERS", scene=scene_flags),
    dict(kicker="SEOUL",
         head="EX-FIRST LADY'S 5-YEAR TERM UPHELD",
         deck="South Korea's top court confirms the sentence for Kim Keon "
              "Hee over luxury gifts given for political favours.",
         source="REUTERS", scene=scene_seoul),
    dict(kicker="NEPAL",
         head="NEPAL DECLARES 3,915 FLOOD MISSING DEAD",
         deck="The toll from August's glacial flood reaches 5,366, three "
              "months after the Bhotekoshi valley disaster.",
         source="AFP", scene=scene_nepal),
    dict(kicker="WASHINGTON",
         head="US PROPOSES FIRST DEFINITION OF ULTRA-PROCESSED FOODS",
         deck="Washington moves to define the foods at the centre of a "
              "health debate.",
         source="US HEALTH OFFICIALS", scene=scene_food),
]


def masthead(d):
    d.rounded_rectangle([22, 22, 1002, 116], radius=10, fill=NAVY)
    title = "THE WORLD TODAY"
    f = font(SERIF_B, 48)
    tw = d.textlength(title, font=f)
    d.text(((W - tw) / 2, 26), title, font=f, fill=(255, 255, 255))
    d.line([60, 88, 964, 88], fill=GOLD, width=2)
    sub = "THURSDAY 3 DECEMBER 2026   —   SIX STORIES, ONE DAY"
    sf = font(SANS_B, 16)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 92), sub, font=sf, fill=(232, 196, 90))


def lead_card(d, s):
    x0, y0, x1, y1 = 22, 132, 1002, 436
    card(d, x0, y0, x1, y1)
    s["scene"](d, 640, 148, 978, 420)
    d.line([620, 148, 620, 420], fill=RULE, width=2)
    tx, tw = 46, 556
    kf = font(SANS_B, 15)
    d.text((tx, 150), s["kicker"], font=kf, fill=RED)
    hf = font(SERIF_B, 33)
    y = text_block(d, tx, 178, wrap(d, s["head"], hf, tw), hf, INK, 40)
    df = font(SANS, 17)
    y = text_block(d, tx, y + 10, wrap(d, s["deck"], df, tw), df, MUTED, 24)
    source_tag(d, tx, 404, s["source"])


def grid_card(d, s, x0, y0, x1, y1):
    card(d, x0, y0, x1, y1)
    s["scene"](d, x0 + 10, y0 + 10, x0 + 158, y1 - 10)
    tx = x0 + 172
    tw = x1 - tx - 14
    kf = font(SANS_B, 12)
    d.text((tx, y0 + 14), s["kicker"], font=kf, fill=RED)
    hf = font(SERIF_B, 19)
    lines = wrap(d, s["head"], hf, tw)[:2]
    y = text_block(d, tx, y0 + 36, lines, hf, INK, 24)
    df = font(SANS, 14)
    text_block(d, tx, y + 6, wrap(d, s["deck"], df, tw)[:3], df, MUTED, 19)
    source_tag(d, tx, y1 - 28, s["source"])


def bottom_strip(d, s):
    x0, y0, x1, y1 = 22, 888, 1002, 982
    card(d, x0, y0, x1, y1)
    s["scene"](d, x0 + 10, y0 + 8, x0 + 150, y1 - 8)
    tx = x0 + 164
    tw = x1 - tx - 14
    kf = font(SANS_B, 12)
    d.text((tx, y0 + 12), s["kicker"], font=kf, fill=RED)
    hf = font(SERIF_B, 21)
    y = text_block(d, tx, y0 + 32, wrap(d, s["head"], hf, tw)[:1], hf, INK, 26)
    df = font(SANS, 15)
    text_block(d, tx, y + 2, wrap(d, s["deck"], df, tw)[:1], df, MUTED, 20)
    source_tag(d, x1 - 190, y0 + 12, s["source"])


def build(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    lead_card(d, STORIES[0])
    grid_card(d, STORIES[1], 22, 452, 502, 654)
    grid_card(d, STORIES[2], 522, 452, 1002, 654)
    grid_card(d, STORIES[3], 22, 670, 502, 872)
    grid_card(d, STORIES[4], 522, 670, 1002, 872)
    bottom_strip(d, STORIES[5])
    foot = "Sources: Reuters · AFP — every story first reported " \
           "Thursday 3 December 2026"
    ff = font(SANS, 13)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 992), foot, font=ff, fill=MUTED)
    img.save(path, "PNG")
    return img


if __name__ == "__main__":
    build("entry.png")
    print("wrote entry.png")
