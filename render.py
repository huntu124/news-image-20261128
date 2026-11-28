#!/usr/bin/env python3
"""Render the 27 November 2026 world-news digest image with Pillow.

Deterministic: fixed layout, fixed colours, fixed text, fixed font sizes.
Two runs produce byte-identical output. This script produced
news-2026-11-28.jpg shipped in this repository; main.py re-renders with the
same code when Pillow is available, and falls back to the shipped bytes
otherwise.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (246, 244, 239)
INK = (24, 24, 28)
MUTED = (110, 108, 104)
ACCENT = (178, 34, 34)
RULE = (208, 205, 198)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


STORIES = [
    ("UKRAINE / RUSSIA",
     "Russia and Ukraine strike energy grids; attacks kill 10",
     "Both sides hit power infrastructure as the war nears its "
     "fifth anniversary, with strikes growing more regular and "
     "hybrid; ten people were killed in the latest exchanges."),
    ("IRAN / GULF",
     "US fires on ship violating blockade of Iranian ports",
     "An American aircraft disabled a Palau-flagged vessel after "
     "it ignored the blockade of Iran's ports; Washington says "
     "it is strictly enforcing the measure and Kuwait summoned "
     "Iran's ambassador over the drone row."),
    ("YEMEN",
     "Saudi-led coalition downs Houthi ballistic missile",
     "The coalition says it destroyed a ballistic missile aimed "
     "at the kingdom's southern region, as an airstrike on "
     "Sanaa early Saturday wounded at least 15 people."),
    ("ISRAEL",
     "Netanyahu offers to rotate premiership with Eisenkot",
     "The caretaker prime minister proposed a unity government "
     "and job-share after Yashar's leader accused Likud of "
     "stalling coalition talks."),
    ("IRAN ECONOMY",
     "Iran braces for worst case as war economy strains",
     "The rial has lost about 45% against the dollar as the "
     "blockade bites, and officials warn the country is "
     "preparing for a worst-case scenario while oil markets "
     "shed November's surplus expectations."),
    ("WASHINGTON",
     "Trump attacks Commerce Department over GDP revision",
     "In a Thanksgiving post the president accused the Commerce "
     "Department of deliberately issuing incorrect growth "
     "figures before this month's midterms, after GDP was "
     "revised to 4.3%."),
    ("EUROPE",
     "Albania protests turn violent as students demand Rama go",
     "Clashes broke out in Tirana during a student-led protest "
     "calling for the prime minister's resignation, with "
     "police and thousands of demonstrators facing off."),
    ("AFRICA",
     "Congo Ebola death toll may be far higher than reported",
     "Health officials warn the true toll exceeds the count as "
     "fighting disrupts teams, while Kenya's starvation-cult "
     "leader Paul Mackenzie was convicted over 123 deaths."),
]


def draw_text(draw, xy, text, f, fill, max_w):
    """Word-wrap to max_w, return y advance."""
    x, y = xy
    words, line = text.split(), ""
    lh = f.size + 5
    for w in words:
        trial = (line + " " + w).strip()
        if draw.textlength(trial, font=f) <= max_w:
            line = trial
        else:
            draw.text((x, y), line, font=f, fill=fill)
            y += lh
            line = w
    if line:
        draw.text((x, y), line, font=f, fill=fill)
        y += lh
    return y


def render(path):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    f_head = font("DejaVuSerif-Bold.ttf", 24)
    f_body = font("DejaVuSans.ttf", 16)
    f_mast = font("DejaVuSerif-Bold.ttf", 48)
    f_date = font("DejaVuSans.ttf", 19)
    f_tag = font("DejaVuSans-Bold.ttf", 14)

    # Masthead
    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((54, 30), "THE WORLD IN ONE PAGE", font=f_mast, fill=INK)
    d.text((54, 94), "Saturday 28 November 2026 \u00b7 a one-image digest of "
                     "the day's world news", font=f_date, fill=MUTED)
    d.line([54, 134, W - 54, 134], fill=INK, width=3)

    x0 = 54
    cw = W - 2 * x0
    for i, (kicker, head, body) in enumerate(STORIES):
        cy = 158 + i * 96
        d.rectangle([x0, cy, x0 + 4, cy + 88], fill=ACCENT)
        ty = cy + 2
        d.text((x0 + 18, ty), kicker, font=f_tag, fill=ACCENT)
        ty += 22
        ty = draw_text(d, (x0 + 18, ty), head, f_head, INK, cw - 24)
        draw_text(d, (x0 + 18, ty + 2), body, f_body, (60, 60, 64), cw - 24)

    # footer
    d.line([54, H - 52, W - 54, H - 52], fill=RULE, width=2)
    d.text((54, H - 42), "Sources: Anadolu \u00b7 10 Things Global News \u00b7 "
                          "Euronews \u00b7 Reuters wires, 28 Nov 2026 \u00b7 "
                          "deterministic render \u00b7 MIT licence",
           font=f_tag, fill=MUTED)

    img.save(path, "JPEG", quality=92)
    return path


if __name__ == "__main__":
    import sys
    print(render(sys.argv[1] if len(sys.argv) > 1 else "news-2026-11-28.jpg"))
