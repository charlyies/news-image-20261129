#!/usr/bin/env python3
"""Draw "THE WORLD TODAY" — Sunday, 29 November 2026 — as a 1024x1024 PNG.

Fresh composition for the news-image-20261129 bounty. Five stories, all
verified 29 Nov 2026 against Reuters / AP / DW / UPI reporting:
  1. LEAD: Spain votes today in a snap general election (29 Nov).
  2. Kunar school blast, Afghanistan (Sat 28 Nov): 10 killed, 110 hurt.
  3. Los Angeles M5.0 quake off Manhattan Beach (Sat 28 Nov).
  4. Black Friday online sales hit a record $13.1bn (Adobe, reported 28 Nov).
  5. Myanmar airstrike on a school in Magway (reported Sat 28 Nov): 30+ dead.
Pillow + Noto fonts only, no network at render time.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (18, 18, 18)
RED = (158, 28, 28)
BLUE = (28, 68, 110)
TEAL = (32, 92, 96)
GOLD = (176, 124, 24)
GREY = (110, 108, 100)
RULE = (60, 58, 52)
SPAN_YELLOW = (247, 193, 55)
SPAN_RED = (198, 40, 40)

FDIR = "/usr/share/fonts/truetype/noto/"
SERIF_B = FDIR + "NotoSerif-Bold.ttf"
SERIF = FDIR + "NotoSerif-Regular.ttf"
SERIF_I = FDIR + "NotoSerif-Italic.ttf"
SANS_B = FDIR + "NotoSans-Bold.ttf"
SANS = FDIR + "NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to the given pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, width, text, fnt, leading, color=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x, y, width, weight=2):
    draw.line([(x, y), (x + width, y)], fill=RULE, width=weight)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36
    CW = W - 2 * M

    # ---------- masthead ----------
    y = 22
    rule(d, M, y, CW, 4)
    y += 10
    mast = font(SERIF_B, 68)
    d.text((W // 2, y), "THE WORLD TODAY", font=mast, fill=INK, anchor="ma")
    y += 78
    rule(d, M, y, CW, 2)
    y += 6
    small = font(SANS_B, 17)
    d.text((M, y), "SUNDAY, 29 NOVEMBER 2026", font=small, fill=INK)
    d.text((W - M, y), "EDITION No. 333", font=small, fill=INK, anchor="ra")
    y += 24
    rule(d, M, y, CW, 4)
    y += 12

    # ---------- lead headline ----------
    lead_h = font(SERIF_B, 42)
    y = para(d, M, y, CW, "SPAIN VOTES IN SNAP ELECTION", lead_h, 44)
    y += 4
    sub = font(SERIF_I, 19)
    y = para(d, M, y, CW,
             "38.6 million Spaniards choose a new Congress today, with the "
             "right ahead in the polls and the far-right Vox poised to enter "
             "government for the first time since Franco.",
             sub, 23, color=(58, 56, 50))
    y += 8

    # ---------- lead art: ballot box + Spanish colours ----------
    ax, ay, aw, ah = M, y, CW, 158
    # pale sky
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=(233, 236, 238))
    # Spanish flag stripes across the top of the panel
    d.rectangle([ax, ay, ax + aw, ay + 10], fill=SPAN_RED)
    d.rectangle([ax, ay + 10, ax + aw, ay + 22], fill=SPAN_YELLOW)
    d.rectangle([ax, ay + 22, ax + aw, ay + 32], fill=SPAN_RED)
    # ballot box (left)
    bx, by = ax + 70, ay + 96
    # ballot slip rising out of the slot, slightly tilted
    d.polygon([(bx + 62, by - 44), (bx + 96, by - 50), (bx + 88, by - 6),
               (bx + 54, by - 2)], fill=(255, 255, 255), outline=INK)
    d.line([(bx + 66, by - 34), (bx + 86, by - 37)], fill=RED, width=3)
    d.line([(bx + 64, by - 26), (bx + 84, by - 29)], fill=GREY, width=2)
    d.rectangle([bx, by, bx + 160, by + 56], fill=(244, 242, 234),
                outline=INK, width=3)
    d.rectangle([bx + 60, by - 4, bx + 100, by + 4], fill=INK)
    d.text((bx + 80, by + 18), "VOTA", font=font(SANS_B, 20), fill=INK,
           anchor="ma")
    # poll bars (right of the box)
    px = ax + 330
    lab = font(SANS_B, 16)
    d.text((px, ay + 44), "FINAL POLLS", font=lab, fill=INK)
    polls = [("PP", 31, BLUE), ("PSOE", 29, RED), ("VOX", 18, (46, 110, 60))]
    py = ay + 68
    for name, val, col in polls:
        d.text((px, py), name, font=lab, fill=INK)
        bx0 = px + 62
        bw = int(val / 31 * 300)
        d.rectangle([bx0, py + 2, bx0 + bw, py + 16], fill=col)
        d.text((bx0 + bw + 8, py), f"{val}%", font=lab, fill=col)
        py += 22
    # "176 for a majority" note
    note = font(SANS, 14)
    d.text((ax + aw, ay + ah - 18), "176 of 350 seats for a majority",
           font=note, fill=GREY, anchor="ra")
    # caption
    y = ay + ah + 6
    cap = font(SANS, 15)
    d.text((M, y), "Polling stations open 09:00–20:00 CET; results expected "
                   "within hours of the close.",
           font=cap, fill=GREY)
    y += 24
    y = para(d, M, y, CW,
             "Prime Minister Pedro Sanchez called the vote in October after "
             "Congress rejected his emergency housing laws. The conservative "
             "People's Party leads, but short of a majority — a deal with "
             "Vox, on about 18%, would put the far right in Spain's national "
             "government for the first time since the Franco dictatorship. "
             "Sanchez, in office eight years, says voters still prefer him "
             "as prime minister; his rival Feijoo says Spain needs change.",
             font(SERIF, 18), 22)
    y += 8
    rule(d, M, y, CW, 2)
    y += 14

    # ---------- middle row: Kunar | Los Angeles ----------
    col_w = (CW - 24) // 2
    x2 = M + col_w + 24
    top = y
    kick = font(SANS_B, 15)
    d.text((M, top), "AFGHANISTAN", font=kick, fill=RED)
    d.text((x2, top), "UNITED STATES", font=kick, fill=RED)
    y = top + 20
    h1 = font(SERIF_B, 25)
    y1 = para(d, M, y, col_w, "SCHOOL BLAST KILLS 10 CHILDREN IN KUNAR",
              h1, 26)
    y2 = para(d, x2, y, col_w, "M5.0 QUAKE RATTLES LOS ANGELES",
              h1, 26)
    y = max(y1, y2) + 5
    y = para(d, M, y, col_w,
             "An explosion at a mining-explosives depot beside a school in "
             "Asadabad killed 10 people, most of them children, and wounded "
             "110 on Saturday morning.",
             font(SERIF, 17), 22)
    yb = max(y1, y2) + 5
    yb = para(d, x2, yb, col_w,
              "The strongest quake in the Los Angeles area in 12 years struck "
              "off Manhattan Beach at 09:30 on Saturday, shattering glass at "
              "LAX. About 40 aftershocks; no major damage.",
              font(SERIF, 17), 22)
    y = max(y, yb) + 6
    rule(d, M, y, CW, 2)
    y += 14

    # ---------- bottom row: Black Friday | Myanmar ----------
    top = y
    d.text((M, top), "ECONOMY", font=kick, fill=RED)
    d.text((x2, top), "MYANMAR", font=kick, fill=RED)
    y = top + 20
    y1 = para(d, M, y, col_w, "BLACK FRIDAY SALES HIT $13.1BN RECORD",
              h1, 26)
    y2 = para(d, x2, y, col_w, "AIRSTRIKE ON SCHOOL KILLS 30 OR MORE",
              h1, 26)
    y = max(y1, y2) + 5
    y = para(d, M, y, col_w,
             "U.S. online spending rose 11% on Black Friday to a new high of "
             "$13.1 billion, Adobe Analytics said, as shoppers bought toys "
             "and AI gadgets.",
             font(SERIF, 17), 22)
    yb = max(y1, y2) + 5
    yb = para(d, x2, yb, col_w,
              "A military airstrike hit a school and monastery compound in "
              "Sinbaungwe, Magway, killing at least 30, including an infant "
              "and schoolchildren.",
              font(SERIF, 17), 22)
    y = max(y, yb) + 10
    rule(d, M, y, CW, 2)
    y += 10

    # ---------- in brief ----------
    top = y
    d.text((M, top), "IN BRIEF", font=kick, fill=RED)
    y = top + 20
    brief = font(SERIF, 17)
    y = para(d, M, y, CW,
             "Israel: Netanyahu offers a unity government led first by rival "
             "Gadi Eisenkot.  Taiwan: the opposition KMT wins local elections "
             "and the nuclear referendum passes.  Sport: Arsenal host "
             "Manchester City at the Emirates at 16:30.",
             brief, 21)
    y += 6

    # ---------- ticker ----------
    tick_txt = ("Brent $95.44 — first weekly gain of November   •   Davis Cup "
                "final today: Spain v Italy in Bologna   •   Macy's 100th "
                "parade steps off a day late after the storm")
    size = 15
    while d.textlength(tick_txt, font=font(SANS_B, size)) > CW - 24 and size > 10:
        size -= 1
    tick = font(SANS_B, size)
    ty = y
    d.rectangle([M, ty, M + CW, ty + 26], fill=INK)
    d.text((M + CW // 2, ty + 13), tick_txt, font=tick,
           fill=(248, 244, 232), anchor="mm")
    y = ty + 26 + 6

    # ---------- footer ----------
    foot = font(SANS, 13)
    d.text((W // 2, y), "THE WORLD TODAY — 29 November 2026 — Sources: "
                        "Reuters, AP, DW, UPI",
           font=foot, fill=GREY, anchor="ma")
    print("final y:", y)

    img.save("entry.png")
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
