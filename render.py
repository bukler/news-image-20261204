#!/usr/bin/env python3
"""Render the make.fun bounty entry image: one 1024x1024 PNG summarising
the world news of Friday 4 December 2026.

Deterministic: stdlib + Pillow only, no network, no randomness, no clock.
Every story below is dated 4 December 2026 (UTC or local); single-sourced /
unconfirmed items from the research file were dropped entirely (EU EUR1.79bn
Ukraine disbursement, Georgia visa extension, Germany IRIS-T order, Poland
air-defence letter, UAE-RSF Berbera report, NYT China-hacking claim), as
were two minor items cut for space (Swara Baby IPO, Japan minister's India
pitch). Excluded: all 3 December or earlier events.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

BG = (247, 245, 239)      # warm off-white
INK = (26, 26, 26)         # near-black text
NAVY = (22, 35, 58)        # header bar
GOLD = (245, 196, 81)      # header accent
MUTED = (90, 88, 82)       # secondary text
RULE = (200, 196, 186)     # hairlines
FOOTER_BG = (233, 230, 221)

# (region heading, accent colour, [stories]) — one short line per story.
# Column A
COL_A = [
    ("NORTH AMERICA", (31, 93, 168), [
        "US loses 6,000 jobs; unemployment falls to 4.0%",
        "Huang to face classified House hearing on Dec 10",
        "Senators move to subpoena Nvidia's board",
    ]),
    ("LATIN AMERICA", (46, 139, 87), [
        "Lula warns of 'red line' at stormy Mercosur summit",
    ]),
    ("WESTERN EUROPE", (112, 66, 160), [
        "EU, NATO, Ukraine 'fully aligned' for peace talks",
        "France summons Russian envoy over forged call",
    ]),
    ("EASTERN EUROPE", (214, 110, 26), [
        "Blast at Russia's Sarov nuclear centre kills five",
    ]),
    ("MIDDLE EAST", (178, 44, 44), [
        "UN chief urges Israel to clear Gaza aid obstacles",
        "Baby dies of cold as rain floods Gaza tents",
        "Gaza Board of Peace: Hamas must not disrupt aid",
    ]),
    ("AFRICA", (15, 130, 130), [
        "Cholera cases surge in Somalia as floods deepen",
        "Fighting nears Uvira as rebels press in DR Congo",
        "122 bodies found in Cape Town funeral-parlour probe",
        "Kenya court orders mobile call fees cut by 85%",
    ]),
]

# Column B
COL_B = [
    ("SOUTH ASIA", (160, 82, 20), [
        "India's central bank lifts repo rate to 6%",
    ]),
    ("EAST ASIA", (150, 30, 30), [
        "TSMC to invest another $100bn in the US",
    ]),
    ("SOUTHEAST ASIA", (0, 128, 160), [
        "Papua riot death toll rises to 62, police say",
    ]),
    ("OCEANIA", (40, 70, 130), [
        "ASX 200 heads for best week in eight months",
        "Monash IVF shares fall 5% after data breach",
    ]),
    ("UNITED NATIONS", (90, 90, 90), [
        "Security Council still split on Guterres successor",
    ]),
    ("MARKETS & TECH", (0, 110, 90), [
        "Bitcoin slides to two-year low near $47,800",
        "OECD lifts 2026 global growth forecast to 3.2%",
        "Asian markets slide; Nikkei drops 2.6%",
    ]),
    ("SPORT", (120, 60, 140), [
        "Chess Game 9: Gukesh-Sindarov draw; Sindarov leads",
        "Italy win maiden men's ODI, beating Nepal",
        "FIBA U15 finals: Australia v New Zealand",
        "NBA: Heat top Wizards; Thompson 3rd all-time in 3s",
        "NFL: Chiefs beat Rams 17-10 on Thursday night",
    ]),
]

# UTC timeline anchors: (hour 0-24, short label)
TIMELINE = [
    (2.0, "NBA"),
    (4.5, "RBI hike"),
    (13.5, "US jobs"),
    (22.0, "EU peace talks"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_text(draw, text, max_w, start_size=16, min_size=13):
    """Return the largest font size in [min_size, start_size] that fits."""
    for size in range(start_size, min_size - 1, -1):
        f = font(FONT_REG, size)
        if draw.textlength(text, font=f) <= max_w:
            return f, size
    return font(FONT_REG, min_size), min_size


def col_height(col, line_h, head_h, gap):
    return sum(head_h + len(s) * line_h + gap for _, _, s in col)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- header bar ----
    d.rectangle([0, 0, W, 104], fill=NAVY)
    title = "4 DECEMBER 2026 \u2014 THE WORLD IN ONE IMAGE"
    f_title = font(FONT_BOLD, 33)
    d.text((28, 16), title, font=f_title, fill=(255, 255, 255))
    subtitle = ("FRIDAY  \u2022  EVERY STORY ON THIS PAGE HAPPENED ON "
                "4 DECEMBER 2026 (UTC)  \u2022  28 STORIES  \u2022  13 SECTIONS")
    f_sub = font(FONT_BOLD, 15)
    d.text((28, 62), subtitle, font=f_sub, fill=GOLD)
    # gold rule under header
    d.rectangle([0, 104, W, 108], fill=GOLD)

    # ---- body: two columns ----
    col_w = 462
    x0s = (28, 534)
    y_start = 126
    line_h = 35
    head_h = 31
    gap = 5
    tl_y = 880
    for col in (COL_A, COL_B):
        assert y_start + col_height(col, line_h, head_h, gap) <= tl_y - 4, (
            f"column overflows: {col_height(col, line_h, head_h, gap)}")
    warnings = []
    for col, x0 in zip((COL_A, COL_B), x0s):
        y = y_start
        for region, accent, stories in col:
            # region heading: accent square + name + rule
            d.rectangle([x0, y + 4, x0 + 12, y + 16], fill=accent)
            f_head = font(FONT_BOLD, 16)
            d.text((x0 + 20, y), region, font=f_head, fill=accent)
            d.line([x0 + 20 + d.textlength(region, font=f_head) + 10, y + 10,
                    x0 + col_w, y + 10], fill=RULE, width=1)
            y += head_h
            for s in stories:
                f_s, used = fit_text(d, s, col_w - 22, start_size=16)
                if used < 16:
                    warnings.append(f"{s!r} at {used}px")
                d.text((x0 + 20, y), "\u2022", font=f_s, fill=accent)
                d.text((x0 + 38, y), s, font=f_s, fill=INK)
                y += line_h
            y += gap  # gap between regions

    # ---- UTC timeline strip ----
    ty = tl_y
    d.line([28, ty, 996, ty], fill=RULE, width=1)
    f_tl = font(FONT_BOLD, 14)
    d.text((28, ty + 10), "THE DAY IN UTC", font=f_tl, fill=MUTED)
    tl_x0, tl_x1 = 180, 996
    d.line([tl_x0, ty + 44, tl_x1, ty + 44], fill=MUTED, width=2)
    for h in (0, 6, 12, 18, 24):
        x = tl_x0 + (tl_x1 - tl_x0) * h / 24.0
        d.line([x, ty + 38, x, ty + 50], fill=MUTED, width=2)
        f_tick = font(FONT_REG, 13)
        lab = f"{h:02d}:00"
        d.text((x - d.textlength(lab, font=f_tick) / 2, ty + 54),
               lab, font=f_tick, fill=MUTED)
    for h, lab in TIMELINE:
        x = tl_x0 + (tl_x1 - tl_x0) * h / 24.0
        d.ellipse([x - 5, ty + 39, x + 5, ty + 49], fill=(178, 44, 44))
        f_ev = font(FONT_BOLD, 13)
        lw = d.textlength(lab, font=f_ev)
        if lab == "NBA":
            # right-align so it cannot touch the neighbouring label
            lx = x - 10 - lw
        else:
            lx = min(max(x - lw / 2, tl_x0), tl_x1 - lw)
        d.text((lx, ty + 16), lab, font=f_ev, fill=(178, 44, 44))

    # ---- date-checked footer panel ----
    fy0, fy1 = 952, 1012
    d.rounded_rectangle([24, fy0, 1000, fy1], radius=8, fill=FOOTER_BG)
    # drawn check mark
    cx, cy = 44, fy0 + 30
    d.line([cx, cy, cx + 6, cy + 7], fill=(46, 139, 87), width=3)
    d.line([cx + 6, cy + 7, cx + 16, cy - 6], fill=(46, 139, 87), width=3)
    f_f1 = font(FONT_BOLD, 14)
    f_f2 = font(FONT_REG, 13)
    d.text((68, fy0 + 8),
           "DATE-CHECKED: Every story above is dated 4 December 2026. "
           "No 3 December or earlier news is included.",
           font=f_f1, fill=INK)
    d.text((68, fy0 + 32),
           "Sources: Reuters  \u2022  AP  \u2022  AFP  \u2022  Al Jazeera  "
           "\u2022  OECD  \u2022  RBI  \u2022  FIBA  \u2022  BLS  \u2022  "
           "European Council",
           font=f_f2, fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    n = sum(len(s) for _, _, s in COL_A + COL_B)
    print(f"saved {OUT}: {W}x{H}, {n} stories, "
          f"{len(COL_A) + len(COL_B)} sections")
    if warnings:
        print("shrink warnings:")
        for w in warnings:
            print("  ", w)


if __name__ == "__main__":
    main()
