#!/usr/bin/env python3
"""Render 'THE WORLD TODAY' — a one-page newspaper front page for 29 Nov 2026.

Fresh renderer written for the news-image-20261129 entry. It reads nothing
from disk except system fonts and writes one deterministic 1024x1024 PNG to
the path given as argv[1] (default: entry.png next to this file). No network,
no randomness, no timestamps — every run produces identical bytes.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (17, 17, 17)
RED = (163, 18, 30)
NAVY = (31, 58, 95)
NAVY_DARK = (22, 48, 79)
GREEN = (46, 110, 62)
GREY = (96, 92, 82)
LIGHT_LINE = (120, 114, 100)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured with the real font; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centred(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y


def rule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def poll_bar(draw, x, y, label, value, colour, max_w=360):
    """One horizontal poll bar: label, coloured bar, value."""
    f_lab = load(SANS_B, 23)
    f_val = load(SANS_B, 23)
    draw.text((x, y), label, font=f_lab, fill=INK)
    bar_x = x + 96
    bar_w = int(value * (max_w / 35.0))
    draw.rectangle([bar_x, y + 2, bar_x + bar_w, y + 24], fill=colour)
    draw.text((bar_x + bar_w + 10, y), f"{value}%", font=f_val, fill=INK)
    return y + 30


def ballot_box(draw, x0, y0, x1, y1):
    """Simple geometric ballot box: navy body, dark lid with a slot, and a
    white ballot slip sliding in, marked with a red check."""
    # ballot slip (parallelogram) above the box
    slip = [(x0 + 70, y0), (x0 + 190, y0), (x0 + 170, y0 + 64), (x0 + 50, y0 + 64)]
    draw.polygon(slip, fill=(255, 255, 255), outline=INK)
    # red check on the slip
    draw.line([(x0 + 92, y0 + 34), (x0 + 108, y0 + 50), (x0 + 148, y0 + 12)],
              fill=RED, width=7)
    # lid
    draw.rectangle([x0, y0 + 64, x1, y0 + 88], fill=NAVY_DARK)
    # slot
    draw.rectangle([x0 + 74, y0 + 72, x1 - 74, y0 + 80], fill=(10, 10, 10))
    # body (slightly tapered)
    body = [(x0 + 8, y0 + 88), (x1 - 8, y0 + 88), (x1 - 26, y1), (x0 + 26, y1)]
    draw.polygon(body, fill=NAVY)
    # the word VOTE on the body
    f_vote = load(SANS_B, 34)
    centred(draw, (x0 + x1) / 2, y0 + 118, "VOTE", f_vote, (255, 255, 255))


def fit_font(draw, path, size, text, max_w):
    """Largest font size (stepping down by 2) whose text fits max_w."""
    while size > 10:
        fnt = load(path, size)
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt
        size -= 2
    return load(path, 10)


def render(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- outer double border -------------------------------------------
    d.rectangle([12, 12, W - 12, H - 12], outline=INK, width=3)
    d.rectangle([20, 20, W - 20, H - 20], outline=INK, width=1)

    # ---- masthead -------------------------------------------------------
    f_mast = fit_font(d, SERIF_B, 86, "THE WORLD TODAY", 940)
    centred(d, W / 2, 30, "THE WORLD TODAY", f_mast, INK)
    rule(d, 40, W - 40, 132, width=3)
    f_date = load(SANS_B, 25)
    centred(d, W / 2, 144, "SATURDAY, 29 NOVEMBER 2026", f_date, RED)
    rule(d, 40, W - 40, 186, width=2)

    # ---- lead story: Spain votes ---------------------------------------
    lx, rx = 40, 640
    f_kick = load(SANS_B, 23)
    d.text((lx, 198), "SPAIN DECIDES  —  SNAP ELECTION", font=f_kick, fill=RED)
    f_head = load(SERIF_B, 60)
    d.text((lx, 224), "SPAIN VOTES", font=f_head, fill=INK)
    d.text((lx, 290), "TODAY", font=f_head, fill=INK)
    f_deck = load(SANS, 24)
    deck = ("38.6 million voters choose a new parliament in a snap "
            "election. Final polls put the PP ahead — with Vox poised to "
            "enter national government for the first time since Franco.")
    draw_lines(d, lx, 364, wrap(d, deck, f_deck, rx - lx), f_deck, INK, 30)

    # poll bars
    f_poll_t = load(SANS_B, 22)
    d.text((lx, 494), "FINAL POLLS", font=f_poll_t, fill=GREY)
    y = 518
    y = poll_bar(d, lx, y, "PP", 31, NAVY)
    y = poll_bar(d, lx, y, "PSOE", 29, RED)
    y = poll_bar(d, lx, y, "VOX", 18, GREEN)

    # lead art: ballot box, right column
    ballot_box(d, 700, 200, 984, 420)
    f_cap = load(SANS, 20)
    cap = ("Ballot boxes open from 09:00 to 20:00 CET as Spain picks "
           "its next government.")
    draw_lines(d, 700, 436, wrap(d, cap, f_cap, 284), f_cap, GREY, 24)

    # ---- divider --------------------------------------------------------
    rule(d, 40, W - 40, 620, width=2)

    # ---- four more stories, 2 x 2 grid ---------------------------------
    stories = [
        ("BLAST BESIDE KUNAR SCHOOL KILLS 10",
         "A mining-explosives depot beside a school in Asadabad "
         "detonates; 10 killed, mostly children, and 110 wounded."),
        ("LA SHAKEN BY M5.0 QUAKE",
         "Strongest Los Angeles-area quake in 12 years, off Manhattan "
         "Beach; glass shatters at LAX and about 40 aftershocks follow. "
         "No major damage."),
        ("BLACK FRIDAY SALES HIT $13.1BN",
         "Record online spending, up 11% on last year, Adobe Analytics "
         "reports."),
        ("MYANMAR STRIKE KILLS 30 AT SCHOOL",
         "An airstrike hits a school and monastery in Sinbaungwe, "
         "Magway; at least 30 dead, including an infant and "
         "schoolchildren."),
    ]
    f_story_h = load(SERIF_B, 26)
    f_story_b = load(SANS, 19)
    cells = [(40, 636), (532, 636), (40, 776), (532, 776)]
    for (headline, body), (cx, cy) in zip(stories, cells):
        head_lines = wrap(d, headline, f_story_h, 452)
        y = draw_lines(d, cx, cy, head_lines, f_story_h, INK, 30)
        draw_lines(d, cx, y + 4,
                   wrap(d, body, f_story_b, 452), f_story_b, INK, 23)

    # ---- ticker ----------------------------------------------------------
    rule(d, 40, W - 40, 924, width=2)
    ticker = ("Brent $95.44 — first weekly gain of November   •   Davis Cup final: "
              "Spain v Italy   •   Macy's 100th parade a day late")
    f_tick = fit_font(d, SANS_B, 19, ticker, 940)
    centred(d, W / 2, 932, ticker, f_tick, INK)

    # ---- footer ----------------------------------------------------------
    rule(d, 40, W - 40, 958, width=1, fill=LIGHT_LINE)
    f_foot = load(SANS, 18)
    foot = ("In brief: Netanyahu offers a unity government led first by Eisenkot — "
            "Taiwan's KMT wins local elections and a nuclear referendum passes — "
            "Arsenal host Man City at 16:30.")
    draw_lines(d, 40, 962, wrap(d, foot, f_foot, W - 80), f_foot, GREY, 19)

    img.save(path, format="PNG")
    print(f"wrote {path} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else str(
        Path(__file__).with_name("entry.png"))
    render(out)
