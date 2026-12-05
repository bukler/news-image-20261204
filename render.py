#!/usr/bin/env python3
"""Build the 4 December 2026 world-news picture for the make.fun bounty.

Writes entry.png, a 1024x1024 square, from the story table in this
file. No network, no clock, no randomness: the same input always
gives the same bytes. Pillow is the only third-party import.

Every story below happened, or was first reported, on Friday
4 December 2026. Items the research notes flagged as single-sourced
were left out entirely: the EU's EUR1.79bn Ukraine payment, the
Georgia visa extension, Germany's IRIS-T order, Poland's air-defence
letter, the UAE-RSF Berbera report, and the NYT China-hacking claim.
Two minor items were cut for space: the Swara Baby IPO and Japan's
minister pitching India. Nothing from 3 December or earlier appears.
"""
import PIL.Image
import PIL.ImageDraw
import PIL.ImageFont

CANVAS = 1024
PAPER = (250, 248, 242)
TEXT = (24, 24, 24)
BANNER = (24, 38, 62)
ACCENT = (238, 188, 72)
FAINT = (96, 93, 86)
HAIRLINE = (205, 201, 190)
PANEL = (235, 232, 224)
RED = (172, 42, 42)
GREEN = (44, 134, 84)

LEFT = [
    {"head": "NORTH AMERICA", "colour": (28, 88, 164), "items": [
        "US loses 6,000 jobs; unemployment falls to 4.0%",
        "Huang to face classified House hearing on Dec 10",
        "Senators move to subpoena Nvidia's board",
    ]},
    {"head": "LATIN AMERICA", "colour": (42, 134, 82), "items": [
        "Lula warns of 'red line' at stormy Mercosur summit",
    ]},
    {"head": "WESTERN EUROPE", "colour": (108, 62, 156), "items": [
        "EU, NATO, Ukraine 'fully aligned' for peace talks",
        "France summons Russian envoy over forged call",
    ]},
    {"head": "EASTERN EUROPE", "colour": (208, 104, 24), "items": [
        "Blast at Russia's Sarov nuclear centre kills five",
    ]},
    {"head": "MIDDLE EAST", "colour": (172, 42, 42), "items": [
        "UN chief urges Israel to clear Gaza aid obstacles",
        "Baby dies of cold as rain floods Gaza tents",
        "Gaza Board of Peace: Hamas must not disrupt aid",
    ]},
    {"head": "AFRICA", "colour": (14, 124, 124), "items": [
        "Cholera cases surge in Somalia as floods deepen",
        "Fighting nears Uvira as rebels press in DR Congo",
        "122 bodies found in Cape Town funeral-parlour probe",
        "Kenya court orders mobile call fees cut by 85%",
    ]},
]

RIGHT = [
    {"head": "SOUTH ASIA", "colour": (154, 78, 18), "items": [
        "India's central bank lifts repo rate to 6%",
    ]},
    {"head": "EAST ASIA", "colour": (144, 28, 28), "items": [
        "TSMC to invest another $100bn in the US",
    ]},
    {"head": "SOUTHEAST ASIA", "colour": (0, 122, 154), "items": [
        "Papua riot death toll rises to 62, police say",
    ]},
    {"head": "OCEANIA", "colour": (38, 66, 124), "items": [
        "ASX 200 heads for best week in eight months",
        "Monash IVF shares fall 5% after data breach",
    ]},
    {"head": "UNITED NATIONS", "colour": (88, 88, 88), "items": [
        "Security Council still split on Guterres successor",
    ]},
    {"head": "MARKETS & TECH", "colour": (0, 104, 86), "items": [
        "Bitcoin slides to two-year low near $47,800",
        "OECD lifts 2026 global growth forecast to 3.2%",
        "Asian markets slide; Nikkei drops 2.6%",
    ]},
    {"head": "SPORT", "colour": (116, 56, 134), "items": [
        "Chess Game 9: Gukesh-Sindarov draw; Sindarov leads",
        "Italy win maiden men's ODI, beating Nepal",
        "FIBA U15 finals: Australia v New Zealand",
        "NBA: Heat top Wizards; Thompson 3rd all-time in 3s",
        "NFL: Chiefs beat Rams 17-10 on Thursday night",
    ]},
]

# (hour in UTC, label) marking the day's arc
DAYLINE = [
    (2.0, "NBA"),
    (4.5, "RBI hike"),
    (13.5, "US jobs"),
    (22.0, "EU peace talks"),
]

ROW_H = 34
HEAD_H = 30
SECTION_GAP = 6
BODY_TOP = 118
DAYLINE_Y = 876


def load_font(bold, size):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = "/usr/share/fonts/truetype/dejavu/" + name
    return PIL.ImageFont.truetype(path, size)


def shrink(draw, text, width):
    """Biggest regular size from 16 down to 13 that fits in width."""
    for size in range(16, 12, -1):
        face = load_font(False, size)
        if draw.textlength(text, font=face) <= width:
            return face
    return load_font(False, 13)


def section_height(sections):
    total = 0
    for sec in sections:
        total += HEAD_H + ROW_H * len(sec["items"]) + SECTION_GAP
    return total


def draw_banner(draw):
    draw.rectangle([0, 0, CANVAS, 100], fill=BANNER)
    draw.text((28, 14), "4 DECEMBER 2026 \u2014 THE WORLD IN ONE IMAGE",
              font=load_font(True, 32), fill=(255, 255, 255))
    draw.text((28, 58),
              "FRIDAY  \u2022  EVERY STORY ON THIS PAGE HAPPENED ON "
              "4 DECEMBER 2026 (UTC)  \u2022  28 STORIES  \u2022  13 SECTIONS",
              font=load_font(True, 14), fill=ACCENT)
    draw.rectangle([0, 100, CANVAS, 104], fill=ACCENT)


def draw_column(draw, sections, x0):
    width = 462
    y = BODY_TOP
    tight = []
    for sec in sections:
        colour = sec["colour"]
        draw.rectangle([x0, y + 4, x0 + 12, y + 16], fill=colour)
        face = load_font(True, 16)
        draw.text((x0 + 20, y), sec["head"], font=face, fill=colour)
        end = x0 + 20 + draw.textlength(sec["head"], font=face) + 10
        draw.line([end, y + 10, x0 + width, y + 10], fill=HAIRLINE, width=1)
        y += HEAD_H
        for item in sec["items"]:
            face = shrink(draw, item, width - 22)
            if face.size < 16:
                tight.append((item, face.size))
            draw.text((x0 + 20, y), "\u2022", font=face, fill=colour)
            draw.text((x0 + 38, y), item, font=face, fill=TEXT)
            y += ROW_H
        y += SECTION_GAP
    return tight


def draw_dayline(draw):
    draw.line([28, DAYLINE_Y, 996, DAYLINE_Y], fill=HAIRLINE, width=1)
    draw.text((28, DAYLINE_Y + 10), "THE DAY IN UTC",
              font=load_font(True, 14), fill=FAINT)
    x_start, x_end = 180, 996
    draw.line([x_start, DAYLINE_Y + 44, x_end, DAYLINE_Y + 44],
              fill=FAINT, width=2)
    for hour in (0, 6, 12, 18, 24):
        x = x_start + (x_end - x_start) * hour / 24.0
        draw.line([x, DAYLINE_Y + 38, x, DAYLINE_Y + 50], fill=FAINT, width=2)
        tick = load_font(False, 13)
        label = "%02d:00" % hour
        half = draw.textlength(label, font=tick) / 2
        draw.text((x - half, DAYLINE_Y + 54), label, font=tick, fill=FAINT)
    for hour, label in DAYLINE:
        x = x_start + (x_end - x_start) * hour / 24.0
        draw.ellipse([x - 5, DAYLINE_Y + 39, x + 5, DAYLINE_Y + 49], fill=RED)
        face = load_font(True, 13)
        wide = draw.textlength(label, font=face)
        if label == "NBA":
            lx = x - 10 - wide
        else:
            lx = min(max(x - wide / 2, x_start), x_end - wide)
        draw.text((lx, DAYLINE_Y + 16), label, font=face, fill=RED)


def draw_note(draw):
    top, bottom = 948, 1010
    draw.rounded_rectangle([24, top, 1000, bottom], radius=8, fill=PANEL)
    cx, cy = 44, top + 30
    draw.line([cx, cy, cx + 6, cy + 7], fill=GREEN, width=3)
    draw.line([cx + 6, cy + 7, cx + 16, cy - 6], fill=GREEN, width=3)
    draw.text((68, top + 8),
              "DATE-CHECKED: Every story above is dated 4 December 2026 "
              "\u2014 nothing earlier is on this page.",
              font=load_font(True, 14), fill=TEXT)
    draw.text((68, top + 32),
              "Sources: Reuters  \u2022  AP  \u2022  AFP  \u2022  Al Jazeera  "
              "\u2022  OECD  \u2022  RBI  \u2022  FIBA  \u2022  BLS  \u2022  "
              "European Council",
              font=load_font(False, 13), fill=FAINT)


def build():
    for sections in (LEFT, RIGHT):
        used = BODY_TOP + section_height(sections)
        assert used <= DAYLINE_Y - 4, "column overflows the day line"
    picture = PIL.Image.new("RGB", (CANVAS, CANVAS), PAPER)
    draw = PIL.ImageDraw.Draw(picture)
    draw_banner(draw)
    tight = []
    tight += draw_column(draw, LEFT, 28)
    tight += draw_column(draw, RIGHT, 534)
    draw_dayline(draw)
    draw_note(draw)
    picture.save("entry.png", format="PNG", optimize=True)
    count = sum(len(s["items"]) for s in LEFT + RIGHT)
    print("saved entry.png: %dx%d, %d stories, %d sections"
          % (CANVAS, CANVAS, count, len(LEFT) + len(RIGHT)))
    for item, size in tight:
        print("  tight line %r at %dpx" % (item, size))


if __name__ == "__main__":
    build()
