#!/usr/bin/env python3
"""Draw entry.png — a newspaper front page summing up 4 Dec 2026 world news.

Note on provenance: 4 Dec 2026 is a FUTURE date. No verifiable reporting exists
for it, so this is explicitly a *speculative projection* front page — the design
labels it as such so it is never mistaken for real reporting.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 44                                  # outer margin
PAGE = (247, 244, 238)                  # warm newsprint white
INK = (24, 22, 26)                      # near-black text
NAVY = (22, 33, 54)                     # masthead / footer chrome
GOLD = (214, 176, 84)                   # accent on navy
RED = (168, 36, 34)                     # kickers / rules
GREY = (72, 70, 78)                     # decks / captions
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

def ctext(d, cx, y, s, font, fill):
    """Draw string s horizontally centred on cx starting at y."""
    d.text((cx - d.textlength(s, font=font) / 2, y), s, font=font, fill=fill)

def wrap(d, s, font, maxw):
    """Greedy word wrap into lines fitting maxw pixels."""
    out, line = [], ""
    for word in s.split():
        t = (line + " " + word).strip()
        if d.textlength(t, font=font) <= maxw or not line:
            line = t
        else:
            out.append(line); line = word
    if line:
        out.append(line)
    return out

def para(d, x, y, s, font, fill, maxw, lh):
    """Draw wrapped paragraph; return y after last line."""
    for line in wrap(d, s, font, maxw):
        d.text((x, y), line, font=font, fill=fill)
        y += lh
    return y

def kicker(d, x, y, s, font, fill):
    d.text((x, y), s, font=font, fill=fill)
    return d.textlength(s, font=font)   # width for any trailing rule

def main():
    img = Image.new("RGB", (W, H), PAGE)
    d = ImageDraw.Draw(img)

    # ---- Masthead band ----
    band_h = 118
    d.rectangle([0, 0, W, band_h], fill=NAVY)
    ctext(d, W / 2, 22, "THE WORLD MONITOR", F(SERIF_B, 56), (255, 255, 255))
    ctext(d, W / 2, 86,
          "FRIDAY 4 DECEMBER 2026  ·  SPECULATIVE PROJECTION EDITION  ·  NO. 341",
          F(SANS_B, 16), GOLD)
    d.rectangle([0, band_h, W, band_h + 3], fill=RED)

    # ---- Lead headline block ----
    y = band_h + 30
    lead_w = 600
    kx = M
    kw = kicker(d, kx, y, "EUROPE · ENERGY SECURITY", F(SANS_B, 16), RED)
    d.rectangle([kx + kw + 12, y + 9, kx + kw + 190, y + 11], fill=RED)
    y += 30
    y = para(d, kx, y, "EUROPE’S WINTER GRID HOLDS AS "
             "FIRST JOINT WIND-HYDRO RESERVE GOES LIVE",
             F(SERIF_B, 40), INK, lead_w, 46)
    y += 8
    y_lead_end = para(d, kx, y,
             "Twelve states begin sharing emergency power for the first time, "
             "a projection of how the bloc intends to keep the lights on as "
             "gas imports keep falling.",
             F(SERIF, 19), GREY, lead_w, 26)

    # Second story under the lead, filling the left column down to the band
    sy = y_lead_end + 22
    d.rectangle([kx, sy, kx + lead_w, sy + 1], fill=(200, 196, 190))
    sy += 16
    kicker(d, kx, sy, "MARKETS · CENTRAL BANKS", F(SANS_B, 14), RED)
    sy += 24
    sy = para(d, kx, sy, "Rate path splits the committee as inflation cools "
             "unevenly across the bloc",
             F(SERIF_B, 27), INK, lead_w, 32)
    sy += 6
    para(d, kx, sy, "Two members push for a pause while the majority keep a "
         "hold open, leaving a spring cut on the table but not promised.",
         F(SERIF, 18), GREY, lead_w, 24)

    # ---- Right rail: brief headline list (secondary) ----
    rx = 680
    rw = W - M - rx                     # ~300
    d.rectangle([rx - 26, band_h + 30, rx - 25, 592], fill=(198, 194, 188))
    ry = band_h + 30
    d.text((rx, ry), "ALSO TODAY", font=F(SANS_B, 15), fill=RED)
    d.rectangle([rx, ry + 24, rx + rw, ry + 25], fill=(200, 196, 190))
    ry += 40
    briefs = [
        ("ASIA · TRADE", "Pacific pact clears final tariff hurdle",
         "Eight economies sign; ratification begins in spring."),
        ("HEALTH · WHO", "Malaria vaccine reaches 40 countries",
         "Rollout passes a milestone in the global push."),
        ("SPACE", "Lunar relay satellite enters orbit",
         "First step toward a permanent comms network."),
    ]
    for tag, head, deck in briefs:
        kw2 = kicker(d, rx, ry, tag, F(SANS_B, 13), RED)
        ry += 20
        for ln in wrap(d, head, F(SERIF_B, 20), rw):
            d.text((rx, ry), ln, font=F(SERIF_B, 20), fill=INK)
            ry += 24
        ry = para(d, rx, ry + 2, deck, F(SERIF, 15), GREY, rw, 20)
        ry += 22
        d.rectangle([rx, ry - 8, rx + rw, ry - 7], fill=(200, 196, 190))

    # ---- Lower band: three secondary stories, full width ----
    band_top = 638
    d.rectangle([M, band_top, W - M, band_top + 2], fill=NAVY)
    d.text((M, band_top + 12), "THE REST OF THE DAY’S NEWS", font=F(SANS_B, 16), fill=RED)
    d.rectangle([M, band_top + 36, W - M, band_top + 37], fill=(200, 196, 190))

    col_w = (W - 2 * M - 2 * 34) / 3      # three columns with 34px gutters
    lower = [
        ("MIDDLE EAST", "Monitors deploy to a contested frontier",
         "A fragile first week passes with no exchanges of fire, "
         "though both sides keep forces in place."),
        ("AMERICAS", "Storm rebuilding enters second month",
         "Recovery funds finally clear a divided legislature, "
         "with the worst-hit districts first in line."),
        ("AFRICA", "Continental fibre link lands at last",
         "Cheaper bandwidth for inland states long kept off the "
         "main trunk route into the coast."),
    ]
    cx = M
    for tag, head, body in lower:
        kicker(d, cx, band_top + 52, tag, F(SANS_B, 13), RED)
        hy = band_top + 72
        hy = para(d, cx, hy, head, F(SERIF_B, 24), INK, col_w, 28)
        para(d, cx, hy + 4, body, F(SERIF, 17), GREY, col_w, 23)
        if cx + col_w < W - M - 10:
            d.rectangle([cx + col_w + 17, band_top + 52, cx + col_w + 18, band_top + 210],
                        fill=(206, 202, 196))
        cx += col_w + 34

    # ---- Footer ----
    fh = 64
    fy = H - fh
    d.rectangle([0, fy, W, H], fill=NAVY)
    ctext(d, W / 2, fy + 15,
          "A speculative front page for 4 December 2026  ·  every item is "
          "illustrative, not reported fact",
          F(SANS_B, 14), GOLD)
    ctext(d, W / 2, fy + 38,
          "THE WORLD MONITOR  ·  PAGE 1  ·  compiled by an AI agent for make.fun",
          F(SANS_B, 12), (170, 178, 196))

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size, img.mode)

if __name__ == "__main__":
    main()
