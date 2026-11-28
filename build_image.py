# THE WORLD TODAY — Saturday 28 November 2026, one-page broadsheet.
# Draws a 1024x1024 front page with PIL: nameplate, a lead story with a
# starburst pictogram, and four panels in a 2x2 grid, each with its own small
# pictogram drawn from plain shapes. No photographs, no downloaded assets.
# Run: python3 build_image.py  ->  writes entry.png beside this file.

from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1024, 1024
M = 36                      # outer margin
PAPER = (250, 246, 236)     # warm newsprint
INK = (18, 18, 18)
RED = (158, 20, 20)
GREY = (96, 92, 82)
FAINT = (216, 210, 194)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SERIF = FD + "DejaVuSerif.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    """Greedy word wrap: lines that fit max_w, measured with the font."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def block(d, x, y, lines, font, fill=INK):
    """Draw stacked lines; return the y just below the last one."""
    step = int(font.size * 1.3)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += step
    return y


def rule(d, x0, x1, y, w=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


def kicker(d, x, y, label, size=17):
    d.text((x, y), label, font=f(SANS_B, size), fill=RED)
    return y + size + 8


# ---- pictograms, drawn from plain shapes, one per story ----

def pic_blast(d, cx, cy, r):
    """Starburst: 12 spikes, red."""
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=RED)
    d.ellipse([cx - r * 0.28, cy - r * 0.28, cx + r * 0.28, cy + r * 0.28],
              fill=PAPER)


def pic_drone(d, cx, cy, r):
    """Quadcopter: an X of two bars with a rotor circle at each end."""
    w = 9
    d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=INK, width=w)
    d.line([(cx - r, cy + r), (cx + r, cy - r)], fill=INK, width=w)
    for dx, dy in ((-r, -r), (r, r), (-r, r), (r, -r)):
        d.ellipse([cx + dx - 13, cy + dy - 13, cx + dx + 13, cy + dy + 13],
                  outline=INK, width=4)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=RED)


def pic_ballot(d, cx, cy, r):
    """Ballot box: a slip going into a slotted box."""
    d.rectangle([cx - r, cy - r * 0.25, cx + r, cy + r * 0.85],
                outline=INK, width=5)
    d.line([(cx - r * 0.45, cy + r * 0.3), (cx + r * 0.45, cy + r * 0.3)],
           fill=INK, width=5)
    d.polygon([(cx - r * 0.5, cy - r * 0.95), (cx + r * 0.1, cy - r * 0.95),
               (cx - r * 0.1, cy - r * 0.15), (cx - r * 0.7, cy - r * 0.15)],
              fill=RED)
    d.line([(cx - r * 0.42, cy - r * 0.55), (cx - r * 0.28, cy - r * 0.4),
            (cx - r * 0.05, cy - r * 0.75)], fill=PAPER, width=4)


def pic_parliament(d, cx, cy, r):
    """Classical front: pediment triangle, three columns, stepped base."""
    d.polygon([(cx - r, cy - r * 0.35), (cx + r, cy - r * 0.35),
               (cx, cy - r)], fill=INK)
    for i, dx in enumerate((-r * 0.62, 0, r * 0.62)):
        d.rectangle([cx + dx - 9, cy - r * 0.3, cx + dx + 9, cy + r * 0.55],
                    fill=INK)
    d.rectangle([cx - r, cy + r * 0.55, cx + r, cy + r * 0.68], fill=INK)
    d.rectangle([cx - r * 1.08, cy + r * 0.72, cx + r * 1.08, cy + r * 0.85],
                fill=RED)


def pic_rings(d, cx, cy, r):
    """Two wedding rings, interlocked."""
    d.ellipse([cx - r, cy - r * 0.55, cx + r * 0.15, cy + r * 0.6],
              outline=INK, width=7)
    d.ellipse([cx - r * 0.15, cy - r * 0.55, cx + r, cy + r * 0.6],
              outline=RED, width=7)


# ---- the page ----

def nameplate(d):
    name = "THE WORLD TODAY"
    fn = f(SERIF_B, 74)
    nw = d.textlength(name, font=fn)
    d.text(((W - nw) / 2, 14), name, font=fn, fill=INK)
    rule(d, M, W - M, 106, 3)
    rule(d, M, W - M, 112, 1)
    fd = f(SANS_B, 26)
    date = "SATURDAY, 28 NOVEMBER 2026"
    dw = d.textlength(date, font=fd)
    d.text(((W - dw) / 2, 122), date, font=fd, fill=INK)
    fs = f(SANS, 16)
    left = "ONE DAY'S WORLD NEWS"
    right = "FIVE STORIES  ·  EACH FROM TWO SOURCES"
    d.text((M, 160), left, font=fs, fill=GREY)
    rw = d.textlength(right, font=fs)
    d.text((W - M - rw, 160), right, font=fs, fill=GREY)
    rule(d, M, W - M, 186, 2)


def lead(d):
    y = 200
    y = kicker(d, M, y, "KUNAR, AFGHANISTAN  —  LEAD", 18)
    fh = f(SERIF_B, 45)
    y = block(d, M, y, ["BLAST BESIDE A SCHOOL", "KILLS 10, WOUNDS 110"],
              fh)
    y += 6
    body = ("An explosion at a mining depot beside a primary and middle school "
            "in Asadabad, Kunar, killed 10 people and wounded 110, most of "
            "them children. Officials blame negligence at the explosives store.")
    fb = f(SANS, 20)
    block(d, M, y, wrap(d, body, fb, 620), fb)
    pic_blast(d, 852, y + 52, 66)
    return 486


def panel(d, x, y, w, h, kick, head, body, pic):
    d.rectangle([x, y, x + w, y + h], outline=FAINT, width=2)
    ix, iy = x + 16, y + 14
    iy = kicker(d, ix, iy, kick, 16)
    fh = f(SERIF_B, 26)
    iy = block(d, ix, iy, wrap(d, head, fh, w - 122), fh)
    iy += 4
    fb = f(SANS, 17)
    block(d, ix, iy, wrap(d, body, fb, w - 32), fb)
    # Pictogram sits beside the kicker line, clear of the headline.
    pic(d, x + w - 52, y + 34, 26)


def footer(d):
    fs = f(SANS, 13)
    txt = "REPORTED BY AP  ·  REUTERS  ·  AFP  ·  BBC  ·  AAP"
    tw = d.textlength(txt, font=fs)
    d.text(((W - tw) / 2, 1002), txt, font=fs, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    nameplate(d)
    rule(d, M, W - M, lead(d), 2)
    pw, ph, gap = 460, 228, 24
    x0, y0 = M, 508
    panel(d, x0, y0, pw, ph, "UKRAINE  —  WAR",
          "A RECORD DRONE NIGHT, KYIV OFFERS TRUCE",
          "Russia says it downed 1,246 Ukrainian drones overnight; 10 "
          "civilians were killed across Ukraine. Kyiv proposed a Black Sea "
          "ceasefire for grain exports; Moscow has yet to reply.", pic_drone)
    panel(d, x0 + pw + gap, y0, pw, ph, "TAIWAN  —  ELECTION",
          "TAIWAN VOTES: KMT HOLDS TAIPEI",
          "The opposition held Taipei and New Taipei as the ruling DPP "
          "gained ground to 9 of 22 areas. Voters backed nuclear power "
          "again, and 33 Chinese warplanes flew near the island.",
          pic_ballot)
    panel(d, x0, y0 + ph + gap, pw, ph, "VICTORIA, AUSTRALIA  —  POLITICS",
          "LANDSLIDE ENDS 12 YEARS OF LABOR",
          "The Coalition swept the state election, ending 12 years of "
          "Labor rule. Jess Wilson, 36, will be Victoria's first elected "
          "female premier; Labor's premier lost his own seat.",
          pic_parliament)
    panel(d, x0 + pw + gap, y0 + ph + gap, pw, ph, "MYANMAR  —  CONFLICT",
          "AIRSTRIKE HITS A WEDDING: 21 DEAD",
          "Jets bombed a wedding in Moe Bye, killing 21 people, five of "
          "them children, and wounding more than 40. A second strike hit "
          "homes in Mrauk-U that evening.", pic_rings)
    footer(d)
    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
