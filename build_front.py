#!/usr/bin/env python3
"""Build the front page for the 6 December 2026 news-image entry.

Reads poster.png (AI illustration grid, made in-session) from this
directory, lays out a newspaper front page with a masthead, four featured
stories, 32 one-line briefs and a UTC timeline strip, and writes
entry.png (1024x1024, under 1 MiB) next to this script.

Run:  python3 build_front.py
Requires Pillow locally for the build only; the shipped main.py is
stdlib-only and simply copies the finished entry.png.
"""

from __future__ import annotations

import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
POSTER = os.path.join(HERE, "poster.png")
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (22, 22, 22)
NAVY = (22, 54, 92)
RULE = (120, 110, 90)
RED = (139, 26, 26)
GREEN = (30, 107, 52)
GREY = (90, 86, 76)
LIGHT_STRIP = (232, 226, 210)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def fit_lines(draw, text, fnt, max_w, max_lines):
    """Wrap text to at most max_lines, ellipsising the last line."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) <= max_lines:
        return lines
    out = lines[:max_lines]
    last = out[-1]
    while last and draw.textlength(last + " …", font=fnt) > max_w:
        last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
    out[-1] = last + " …"
    return out


def centred(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- data
FEATURED = [
    {
        "kicker": "MIDDLE EAST — GAZA",
        "headline": "Israel says it killed Hamas military chief in Gaza",
        "body": "An overnight strike in Gaza City killed Nafez Sabih, head of "
                "Hamas's military wing, Israel said. Hamas has not confirmed it.",
        "tag": "Sources: BBC · Reuters · Al Jazeera",
        "verdict": "REPORTED",
    },
    {
        "kicker": "ASIA-PACIFIC — PAKISTAN",
        "headline": "Eight hostages killed in attack on Pakistan mine",
        "body": "Gunmen stormed the Reko Diq mine camp in Balochistan. Eight "
                "hostages died: one Australian, two South Africans, five Pakistanis.",
        "tag": "Sources: NYT · Reuters",
        "verdict": "CONFIRMED",
    },
    {
        "kicker": "AMERICAS — UNITED STATES",
        "headline": "U.S. military executes Fort Hood shooter by firing squad",
        "body": "Nidal Hasan was executed at Fort Hood, Texas — the first U.S. "
                "military execution since 1961. He died at 1:17 p.m. Central.",
        "tag": "Sources: NYT · AP",
        "verdict": "CONFIRMED",
    },
    {
        "kicker": "AMERICAS — UNITED STATES",
        "headline": "Schumer to retire in 2028 after nearly 50 years",
        "body": "Senate Democratic leader Chuck Schumer will not seek re-election, "
                "he told the New York Times. Formal announcement on Sunday.",
        "tag": "Sources: NYT · Reuters · CNN",
        "verdict": "CONFIRMED",
    },
]

# (region, text, verdict) — verdict "" means confirmed, "R" means reported
BRIEFS = [
    ("EUROPE", "Russian strikes kill 12; Kaniv dam hit", ""),
    ("EUROPE", "Kremlin: European role in talks 'pointless'", ""),
    ("EUROPE", "MI6: 600,000+ Russian troops killed", ""),
    ("EUROPE", "Rubio warns war could spread beyond Ukraine", ""),
    ("EUROPE", "France halves tourist visas for Russians", ""),
    ("EUROPE", "Three migrants die in Channel in two days", ""),
    ("EUROPE", "Greece cyberattack on government ongoing", ""),
    ("MIDEAST", "Iran claims five tankers ablaze in Hormuz", "R"),
    ("MIDEAST", "F-16 down near Hormuz; friendly fire probed", "R"),
    ("MIDEAST", "Guterres: Israel prolonging instability", ""),
    ("MIDEAST", "Houthi drones aimed at Riyadh intercepted", ""),
    ("MIDEAST", "Eisenkot faces midnight deadline for coalition", ""),
    ("MIDEAST", "Rain floods 12 Gaza tent camps; 4,000 displaced", ""),
    ("MIDEAST", "Iran seizes unmanned U.S. vessel in Gulf", ""),
    ("AFRICA", "Gambia votes; polls close, results due today", ""),
    ("AFRICA", "Ebola deaths pass 6,000 in DR Congo", ""),
    ("AFRICA", "Senegal leader visits Bargny victims' families", ""),
    ("AFRICA", "Madagascar seeks arrest of ex-president", ""),
    ("AFRICA", "23 migrants drown off Tunisia", ""),
    ("AFRICA", "Ethiopia approves executive presidency", ""),
    ("ASIA", "Tunnel fire in Fujian kills 26", ""),
    ("ASIA", "Papua violence death toll rises to 62", ""),
    ("ASIA", "Australia cuts 1.5m accounts in under-16 ban", ""),
    ("ASIA", "Surfer killed by shark in New South Wales", ""),
    ("ASIA", "China tested satellite missile interception", "R"),
    ("ASIA", "Gaia releases map of 2 billion stars", ""),
    ("ASIA", "Bank of Japan plans rate rise to ~1.5%", "R"),
    ("AMERICAS", "Trump signs energy permitting overhaul", ""),
    ("AMERICAS", "U.S. lost 6,000 jobs in November", ""),
    ("AMERICAS", "Bitcoin falls below $42,000, 3-year low", ""),
    ("AMERICAS", "Brazil's Lula has two medical procedures", ""),
    ("AMERICAS", "Hadjar takes maiden F1 pole in Abu Dhabi", ""),
]

PANEL_CAPTIONS = ["GAZA", "PAKISTAN", "UKRAINE", "CHINA", "WASHINGTON", "THE WORLD"]

TIMELINE = [
    ("05:24", "Gambia polls close; count begins"),
    ("07:30", "Kremlin calls Europe's role 'pointless'"),
    ("09:20", "Fujian tunnel fire: 26 dead"),
    ("10:09", "Schumer retirement reported"),
    ("11:25", "Iran claims five tankers ablaze"),
    ("13:10", "Guterres speaks at Doha Forum"),
]


# ---------------------------------------------------------------- drawing
def draw_masthead(draw):
    title = font(SERIF_B, 52)
    date = font(SANS_B, 27)
    sub = font(SANS, 13)
    centred(draw, W / 2, 16, "THE WORLD IN ONE DAY", title, INK)
    centred(draw, W / 2, 76, "SUNDAY, 6 DECEMBER 2026", date, RED)
    centred(draw, W / 2, 108, "36 STORIES  ·  FIVE REGIONS  ·  ALL TIMES UTC",
            sub, GREY)
    draw.line([(24, 128), (1000, 128)], fill=INK, width=3)
    draw.line([(24, 133), (1000, 133)], fill=INK, width=1)


def draw_poster_row(img, draw):
    poster = Image.open(POSTER).convert("RGB")
    pw, ph = poster.size
    # Panel geometry in the generated poster: outer margin ~48, gutter ~35.
    panel_w = (pw - 2 * 48 - 2 * 35) // 3
    panel_h = (ph - 2 * 48 - 35) // 2
    cell_w, cell_h = 156, 140
    x0, y0 = 24, 142
    cap = font(SANS_B, 11)
    for i in range(6):
        col, row = i % 3, i // 3
        box = (48 + col * (panel_w + 35), 48 + row * (panel_h + 35),
               48 + col * (panel_w + 35) + panel_w,
               48 + row * (panel_h + 35) + panel_h)
        panel = poster.crop(box).resize((cell_w, cell_h), Image.LANCZOS)
        x = x0 + i * (cell_w + 8)
        img.paste(panel, (x, y0))
        draw.rectangle([x, y0, x + cell_w - 1, y0 + cell_h - 1],
                       outline=INK, width=1)
        centred(draw, x + cell_w / 2, y0 + cell_h + 5,
                PANEL_CAPTIONS[i], cap, NAVY)


def draw_featured(draw):
    kick = font(SANS_B, 11)
    head = font(SANS_B, 19)
    body = font(SANS, 13)
    tag = font(SANS, 10)
    tag_b = font(SANS_B, 10)
    xs = [24, 524]
    ys = [302, 422]
    cw = 476
    for idx, story in enumerate(FEATURED):
        x = xs[idx % 2]
        y = ys[idx // 2]
        draw.text((x, y), story["kicker"], font=kick, fill=NAVY)
        hl = fit_lines(draw, story["headline"], head, cw, 2)
        hy = y + 17
        for line in hl:
            draw.text((x, hy), line, font=head, fill=INK)
            hy += 23
        bl = fit_lines(draw, story["body"], body, cw, 2)
        by = hy + 2
        for line in bl:
            draw.text((x, by), line, font=body, fill=INK)
            by += 16
        ty = by + 3
        draw.text((x, ty), story["tag"], font=tag, fill=GREY)
        verdict = story["verdict"]
        vw = draw.textlength("  ● " + verdict, font=tag_b)
        colour = GREEN if verdict == "CONFIRMED" else RED
        draw.text((x + cw - vw, ty), "● " + verdict, font=tag_b, fill=colour)
    draw.line([(24, 536), (1000, 536)], fill=RULE, width=1)


def draw_briefs(draw):
    bar = font(SANS_B, 13)
    draw.rectangle([24, 544, 1000, 568], fill=NAVY)
    draw.text((36, 550), "THE DAY IN BRIEF — 32 MORE STORIES",
              font=bar, fill=(255, 255, 255))
    draw.text((1000 - 36 - draw.textlength("● CONFIRMED    ● REPORTED",
              font=font(SANS_B, 10)), 551),
              "● CONFIRMED    ● REPORTED", font=font(SANS_B, 10),
              fill=(255, 255, 255))
    region = font(SANS_B, 12)
    text = font(SANS, 12)
    xs = [24, 524]
    y = 578
    step = 24
    for i, (reg, item, verdict) in enumerate(BRIEFS):
        col = 0 if i < 16 else 1
        row = i % 16
        x = xs[col]
        yy = y + row * step
        draw.text((x, yy), reg, font=region, fill=NAVY)
        rx = x + draw.textlength(reg + " ", font=region)
        draw.text((rx, yy), "— " + item, font=text, fill=INK)
        if verdict == "R":
            vw = draw.textlength(" [R]", font=region)
            draw.text((x + 476 - vw, yy), "[R]", font=region, fill=RED)


def draw_timeline(draw):
    draw.rectangle([24, 958, 1000, 1000], fill=LIGHT_STRIP)
    draw.rectangle([24, 958, 1000, 1000], outline=INK, width=1)
    lab = font(SANS_B, 11)
    tf = font(SANS_B, 11)
    tt = font(SANS, 11)
    draw.text((34, 965), "UTC", font=lab, fill=NAVY)
    draw.text((34, 981), "DAY", font=lab, fill=NAVY)
    for i, (t, what) in enumerate(TIMELINE):
        col = i % 3
        row = i // 3
        x = 96 + col * 305
        yy = 965 + row * 16
        draw.text((x, yy), t, font=tf, fill=RED)
        draw.text((x + 42, yy), what, font=tt, fill=INK)
    foot = font(SANS, 9)
    centred(draw, W / 2, 1008,
            "All 36 stories verified against at least two mainstream outlets. "
            "Full sources: sources.txt",
            foot, GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_poster_row(img, draw)
    draw_featured(draw)
    draw_briefs(draw)
    draw_timeline(draw)
    img.save(OUT, format="PNG", optimize=True)
    size = os.path.getsize(OUT)
    print(f"wrote {OUT} {W}x{H} {size} bytes")
    if size > 1048576:
        print("WARNING: over 1 MiB", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
