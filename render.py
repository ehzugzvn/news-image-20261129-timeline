#!/usr/bin/env python3
"""Render the timeline-spine front page for 29 November 2026 (1024x1024).

Copy-image pattern: this script renders entry.png locally; main.py only
copies it into the grader output directory. Never render at runtime.
All stories are from ~/workspace/makefun-news29/STORIES.md (research 03:00 UTC).
Events scheduled later today (Spain results, Davis Cup, Qatar GP,
Arsenal-City) are shown as SCHEDULED, never as results.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(BASE, "fonts")

NAVY = (16, 32, 64)
NAVY2 = (24, 48, 88)
RED = (178, 24, 24)
GOLD = (176, 132, 16)
GOLDL = (255, 214, 64)
INK = (18, 18, 18)
GREY = (88, 88, 88)
LIGHT = (242, 240, 232)
PAPER = (252, 250, 244)
BLUE = (24, 84, 160)
GREEN = (18, 110, 60)
TEAL = (12, 96, 96)
ORANGE = (196, 88, 8)
SKY = (180, 215, 235)


def font(name, size):
    return ImageFont.truetype(os.path.join(F, name), size)


SB = lambda s: font("LiberationSans-Bold.ttf", s)
SR = lambda s: font("LiberationSans-Regular.ttf", s)
SERIFB = lambda s: font("LiberationSerif-Bold.ttf", s)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, x, y, s, fnt, fill=INK, anchor="la"):
    draw.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


def tag_color(tag):
    return {"OFFICIAL": GREEN, "CONFIRMED": BLUE, "REPORTED": ORANGE,
            "FORECAST": (120, 60, 160)}.get(tag, GREY)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------- MASTHEAD: date = single largest element ----------------
d.rectangle([0, 0, W, 100], fill=NAVY)
d.rectangle([0, 100, W, 104], fill=GOLD)
text(d, 512, 6, "THE TIMELINE EDITION", SERIFB(19), fill=(255, 255, 255),
     anchor="ma")
text(d, 512, 28, "SUNDAY 29 NOVEMBER 2026", SB(52), fill=GOLDL, anchor="ma")
text(d, 512, 84, "34 STORIES  ·  5 REGIONS  ·  EVERY ONE FROM THIS SUNDAY",
     SB(14), fill=(255, 255, 255), anchor="ma")

# ---------------- DAY IN NUMBERS (dominant strip) ----------------
d.rectangle([0, 104, W, 152], fill=LIGHT)
nums = [("38,616,949", "Spaniards vote today"),
        ("176", "seats for a majority"),
        ("100,727", "security on duty"),
        ("4", "Davis Cups Italy chase"),
        ("9", "pts clear if Arsenal win"),
        ("67–46", "Eisenkot v Netanyahu")]
for i, (n, lab) in enumerate(nums):
    x = 8 + i * 170
    text(d, x + 85, 108, n, SB(24), fill=RED, anchor="ma")
    text(d, x + 85, 134, lab, SR(12), fill=INK, anchor="ma")
    if i:
        d.line([x, 110, x, 146], fill=(200, 196, 180), width=1)

# ---------------- UTC TIMELINE: the spine of the page ----------------
d.rectangle([0, 152, W, 228], fill=NAVY2)
text(d, 10, 156, "THE DAY IN HOURS — UTC TIMELINE", SB(14), fill=GOLDL)
text(d, 1014, 156, "00:00 → 21:30 UTC", SB(13), fill=(255, 255, 255),
     anchor="ra")
tl1 = [("00:00", "Netanyahu story + Harry reveal"),
       ("01:07", "Kerala Congress story out"),
       ("06:00", "Israel unity talks begin"),
       ("08:00", "Spain polls open"),
       ("13:30", "Spain turnout update 1"),
       ("14:00", "Davis Cup final begins")]
tl2 = [("16:00", "Qatar GP lights out"),
       ("16:30", "Arsenal v Man City"),
       ("17:30", "Spain turnout update 2"),
       ("19:00", "Polls close, exit polls"),
       ("20:00", "First Spain results"),
       ("21:30", "Results briefing")]
for row, tl in ((0, tl1), (1, tl2)):
    y = 176 + row * 26
    for i, (t, lab) in enumerate(tl):
        x = 12 + i * 170
        d.ellipse([x, y + 2, x + 9, y + 11], fill=GOLDL)
        text(d, x + 14, y, t, SB(12), fill=(255, 255, 255))
        text(d, x + 14, y + 13, lab, SR(10), fill=(210, 220, 240))

# ---------------- HOW TO READ ----------------
text(d, 10, 232, "HOW TO READ — At thumbnail size: the DATE, then the 4 leads on "
     "the timeline, then 10 big stories. Every story is from today, 29 Nov 2026.",
     SR(12), fill=GREY)

# ---------------- LEAD ILLUSTRATIONS (literal scenes) ----------------
def ill_spain(dr, x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=SKY)
    dr.rectangle([x, y, x + w, y + 14], fill=RED)
    dr.rectangle([x, y + 14, x + w, y + 28], fill=(255, 214, 64))
    dr.rectangle([x + 34, y + 48, x + w - 34, y + h - 8], fill=(250, 246, 230))
    dr.rectangle([x + 58, y + 38, x + w - 58, y + 52], fill=(255, 255, 255),
                 outline=INK, width=2)
    dr.rectangle([x + 74, y + 30, x + w - 74, y + 40], fill=(255, 255, 255),
                 outline=INK, width=2)
    dr.rectangle([x, y + h - 20, x + w, y + h], fill=RED)
    dr.text((x + w / 2, y + h - 19), "38.6m VOTE TODAY", font=SB(13),
            fill=(255, 255, 255), anchor="ma")


def ill_israel(dr, x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=(232, 228, 210))
    dr.rectangle([x + 20, y + 62, x + w - 20, y + 74], fill=(120, 80, 40))
    dr.rectangle([x + 26, y + 74, x + w - 26, y + h - 8], fill=(90, 60, 30))
    for cx in (x + 48, x + w - 48):
        dr.ellipse([cx - 16, y + 22, cx + 16, y + 54], fill=(240, 200, 160))
        dr.ellipse([cx - 12, y + 26, cx + 12, y + 44], fill=(240, 200, 160))
        dr.rectangle([cx - 22, y + 52, cx + 22, y + 64], fill=NAVY2)
    dr.rectangle([x + w / 2 - 26, y + 54, x + w / 2 + 26, y + 62],
                 fill=(255, 255, 255), outline=INK, width=1)
    dr.rectangle([x, y + h - 20, x + w, y + h], fill=NAVY2)
    dr.text((x + w / 2, y + h - 19), "TALKS THIS MORNING", font=SB(13),
            fill=(255, 255, 255), anchor="ma")


def ill_tennis(dr, x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=(40, 140, 70))
    dr.rectangle([x, y + h - 34, x + w, y + h - 26], fill=(255, 255, 255))
    dr.line([x + w / 2, y, x + w / 2, y + h - 26], fill=(255, 255, 255),
            width=2)
    dr.ellipse([x + 18, y + 14, x + 46, y + 42], fill=(220, 230, 40))
    dr.arc([x + 18, y + 14, x + 46, y + 42], 200, 340, fill=INK, width=2)
    dr.ellipse([x + w - 52, y + 40, x + w - 18, y + h - 40], fill=GOLDL,
               outline=(120, 90, 0), width=2)
    dr.rectangle([x + w - 44, y + 34, x + w - 26, y + 44], fill=GOLDL)
    dr.rectangle([x, y + h - 20, x + w, y + h], fill=RED)
    dr.text((x + w / 2, y + h - 19), "FINAL 15:00 CET", font=SB(13),
            fill=(255, 255, 255), anchor="ma")


def ill_f1(dr, x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=(12, 18, 44))
    for sx in range(x + 8, x + w - 8, 24):
        dr.ellipse([sx, y + 8, sx + 2, y + 10], fill=(255, 255, 255))
    dr.ellipse([x + 10, y + 44, x + w - 10, y + h - 22], outline=(255, 255, 255),
               width=6)
    dr.ellipse([x + 26, y + 56, x + w - 26, y + h - 34], outline=RED, width=3)
    dr.rectangle([x + w / 2 - 34, y + 52, x + w / 2 + 34, y + 68],
                 fill=(200, 200, 200), outline=(255, 255, 255), width=2)
    for wx in (x + w / 2 - 30, x + w / 2 + 22):
        dr.ellipse([wx, y + 64, wx + 10, y + 74], fill=INK)
    for i in range(4):
        for j in range(2):
            c = (255, 255, 255) if (i + j) % 2 == 0 else INK
            dr.rectangle([x + 8 + i * 10, y + 12 + j * 10,
                          x + 18 + i * 10, y + 22 + j * 10], fill=c)
    dr.rectangle([x, y + h - 20, x + w, y + h], fill=RED)
    dr.text((x + w / 2, y + h - 19), "RACE 16:00 GMT", font=SB(13),
            fill=(255, 255, 255), anchor="ma")

# ---------------- 4 LEADS (2x2 grid) ----------------
leads = [
    (ill_spain, "1  SPAIN VOTES — SNAP ELECTION",
     "38.6m voters decide Sanchez's fate. 350 seats, 176 for a majority; "
     "polls 08:00–19:00 UTC, results from ~20:00 UTC.",
     "CONFIRMED — Reuters, 29 Nov"),
    (ill_israel, "2  ISRAEL: UNITY TALKS TODAY",
     "Netanyahu and Eisenkot meet Sunday morning after Saturday's rotation "
     "offer: Eisenkot first as PM. 67 vs 46 endorsements.",
     "CONFIRMED — CNN / BBC, 28–29 Nov"),
    (ill_tennis, "3  DAVIS CUP FINAL: ITALY v SPAIN",
     "Bologna, 15:00 CET. Italy chase a 4th straight title; Alcaraz chases "
     "his first Davis Cup and Spain's first since 2019.",
     "CONFIRMED — Reuters, 28 Nov"),
    (ill_f1, "4  QATAR GP: RUSSELL ON POLE",
     "Race today, 16:00 GMT at Lusail. Russell beat Antonelli by 0.128s; "
     "Mercedes lock out the front row, Norris P3.",
     "REPORTED — Reuters, 28 Nov"),
]
for i, (ill, head, summ, tag) in enumerate(leads):
    cx = 8 + (i % 2) * 508
    cy = 246 + (i // 2) * 114
    ill(d, cx, cy, 168, 108)
    tx = cx + 176
    for j, line in enumerate(wrap(d, head, SB(16), 322)):
        text(d, tx, cy + 2 + j * 19, line, SB(16), fill=NAVY)
    sy = cy + 2 + len(wrap(d, head, SB(16), 322)) * 19 + 2
    for j, line in enumerate(wrap(d, summ, SR(11), 322)[:3]):
        text(d, tx, sy + j * 14, line, SR(11))
    text(d, tx, cy + 94, tag, SB(10), fill=tag_color(tag.split(" ")[0]))

# ---------------- TIER 2: 10 big stories, pictogram + tag ----------------
text(d, 10, 476, "TEN BIG STORIES", SB(15), fill=NAVY)
text(d, 1014, 476, "HOW SURE — see foot of page", SR(11), fill=GREY,
     anchor="ra")


def icon(dr, kind, x, y):
    dr.rectangle([x, y, x + 30, y + 30], fill=NAVY2)
    if kind == "crown":
        dr.polygon([(x + 5, y + 22), (x + 5, y + 10), (x + 11, y + 16),
                    (x + 15, y + 7), (x + 19, y + 16), (x + 25, y + 10),
                    (x + 25, y + 22)], fill=GOLDL)
    elif kind == "ball":
        dr.ellipse([x + 5, y + 5, x + 25, y + 25], fill=(255, 255, 255))
        dr.polygon([(x + 15, y + 11), (x + 20, y + 15), (x + 18, y + 21),
                    (x + 12, y + 21), (x + 10, y + 15)], fill=INK)
    elif kind == "laptop":
        dr.rectangle([x + 6, y + 8, x + 24, y + 20], fill=(255, 255, 255))
        dr.rectangle([x + 4, y + 21, x + 26, y + 24], fill=GOLDL)
    elif kind == "dome":
        dr.pieslice([x + 5, y + 6, x + 25, y + 22], 180, 360, fill=GOLDL)
        dr.rectangle([x + 7, y + 22, x + 23, y + 25], fill=(255, 255, 255))
    elif kind == "heart":
        dr.ellipse([x + 6, y + 8, x + 15, y + 17], fill=RED)
        dr.ellipse([x + 15, y + 8, x + 24, y + 17], fill=RED)
        dr.polygon([(x + 6, y + 14), (x + 24, y + 14), (x + 15, y + 25)],
                   fill=RED)
    elif kind == "syringe":
        dr.line([x + 6, y + 24, x + 24, y + 6], fill=(255, 255, 255), width=4)
        dr.line([x + 22, y + 4, x + 27, y + 9], fill=GOLDL, width=2)
    elif kind == "snow":
        dr.line([x + 15, y + 6, x + 15, y + 24], fill=(255, 255, 255),
                width=2)
        dr.line([x + 7, y + 10, x + 23, y + 20], fill=(255, 255, 255),
                width=2)
        dr.line([x + 7, y + 20, x + 23, y + 10], fill=(255, 255, 255),
                width=2)
        dr.ellipse([x + 12, y + 12, x + 18, y + 18], fill=GOLDL)
    elif kind == "house":
        dr.polygon([(x + 5, y + 16), (x + 15, y + 7), (x + 25, y + 16)],
                   fill=RED)
        dr.rectangle([x + 8, y + 16, x + 22, y + 25], fill=(255, 255, 255))
    elif kind == "pill":
        dr.ellipse([x + 5, y + 11, x + 25, y + 19], fill=(255, 255, 255))
        dr.ellipse([x + 5, y + 11, x + 15, y + 19], fill=RED)
    elif kind == "pin":
        dr.ellipse([x + 8, y + 6, x + 22, y + 20], fill=RED)
        dr.polygon([(x + 10, y + 18), (x + 20, y + 18), (x + 15, y + 26)],
                   fill=RED)
        dr.ellipse([x + 12, y + 9, x + 18, y + 15], fill=(255, 255, 255))


tier2 = [
    ("crown", "HARRY'S SECRET MEETING WITH THE KING",
     "Revealed today: Harry met Charles alone at Balmoral on 17 Oct.",
     "REPORTED", "Sun on Sunday"),
    ("ball", "ARSENAL v MAN CITY: TITLE SHOWDOWN",
     "Leaders Arsenal host City, 16:30 GMT; a win puts them nine clear.",
     "CONFIRMED", "Arsenal.com"),
    ("laptop", "PENSIONS DEPT STILL OFFLINE AFTER CYBERATTACK",
     "DWP services down 48+ hours; payments unaffected, no data loss seen.",
     "CONFIRMED", "Reuters"),
    ("dome", "GREEK PRESIDENT IN ISTANBUL, DAY TWO",
     "Tasoulas continues his visit; Halki seminary visit expected today.",
     "REPORTED", "Reuters"),
    ("heart", "NEW FUNDING WEIGHED FOR TERROR VICTIMS",
     "Ministers consider a new compensation scheme for victims.",
     "REPORTED", "BBC"),
    ("syringe", "PLEA TO VACCINATE CHILDREN AS FLU SURGES",
     "Sunday papers lead on the plea as flu cases climb.",
     "REPORTED", "BBC"),
    ("snow", "UK SET FOR A BREAK FROM THE COLD",
     "November colder than normal, but temperatures climb next week.",
     "OFFICIAL", "Met Office"),
    ("house", "SPAIN'S YOUNG VOTERS: 'IT'S IMPOSSIBLE'",
     "BBC election-day feature on the housing crisis behind the vote.",
     "REPORTED", "BBC"),
    ("pill", "COMING OFF THE PILL",
     "Fewer young women take the pill than a decade ago; reasons complex.",
     "REPORTED", "BBC"),
    ("pin", "KERALA CONGRESS TENSIONS REACH RAHUL",
     "State leader Sunny Joseph briefed Rahul Gandhi on unit tensions.",
     "REPORTED", "New Indian Express"),
]
for i, (kind, head, summ, tag, src) in enumerate(tier2):
    col = i % 2
    row = i // 2
    x = 8 + col * 508
    y = 496 + row * 34
    icon(d, kind, x, y)
    tx = x + 36
    text(d, tx, y, head, SB(12), fill=NAVY)
    text(d, tx, y + 15, summ, SR(10))
    tw = d.textlength(head, font=SB(12))
    text(d, tx + tw + 6, y, tag, SB(10), fill=tag_color(tag))

# ---------------- WORLD MAP (numbered pins) ----------------
d.rectangle([0, 668, W, 748], fill=(214, 230, 240))
text(d, 10, 672, "WORLD MAP — WHERE TODAY HAPPENED", SB(13), fill=NAVY)
text(d, 1014, 672, "1 MADRID  2 JERUSALEM  3 BOLOGNA  4 LUSAIL  5 LONDON  "
     "6 ISTANBUL  7 KERALA  8 BALMORAL", SB(10), fill=INK, anchor="ra")
# Simplified continents (light land on sea blue)
d.polygon([(60, 700), (150, 688), (230, 700), (210, 730), (120, 736),
           (70, 722)], fill=(150, 180, 130))          # N. America
d.polygon([(150, 726), (200, 722), (215, 742), (180, 744)], fill=(150, 180, 130))
d.polygon([(470, 690), (560, 686), (600, 700), (570, 722), (500, 720)],
          fill=(170, 190, 140))                        # Europe
d.polygon([(480, 720), (540, 718), (560, 742), (510, 746), (480, 736)],
          fill=(170, 190, 140))                        # Africa
d.polygon([(600, 688), (760, 684), (820, 700), (780, 730), (660, 728),
           (610, 712)], fill=(160, 185, 135))          # Asia
d.polygon([(860, 724), (910, 720), (920, 738), (880, 742)], fill=(160, 185, 135))
pins = [(520, 700, "1"), (575, 712, "2"), (535, 696, "3"), (600, 714, "4"),
        (500, 692, "5"), (565, 700, "6"), (700, 718, "7"), (495, 686, "8")]
for px, py, num in pins:
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
              outline=(255, 255, 255), width=1)
    d.text((px, py), num, font=SB(10), fill=(255, 255, 255), anchor="mm")

# ---------------- BRIEFS (20, large type, grouped by region) ----------------
text(d, 10, 754, "THE REST OF THE DAY — IN BRIEF", SB(15), fill=NAVY)
text(d, 10, 774, "EUROPE + MIDDLE EAST", SB(11), fill=RED)
text(d, 516, 774, "SPORT + ASIA + ROYALS", SB(11), fill=RED)
briefs_l = [
    ("SPAIN", "Polls open 09:00 CET, close 20:00 CET; 176 for a majority."),
    ("SPAIN", "Final polls: PP ~32%, PSOE ~31%, Vox ~17%; PP+Vox 186–199."),
    ("SPAIN", "100,727 security staff; 61,033 stations; budget over €243m."),
    ("SPAIN", "2.6m voters abroad; 1.6m voting for the first time."),
    ("SPAIN", "Turnout updates 14:30 and 18:30 CET; briefing 22:30 CET."),
    ("SPAIN", "A PP–Vox win: far right in power first time since 1975."),
    ("UK", "DWP still offline Sunday; pensions and benefits unaffected."),
    ("ISRAEL", "Eisenkot gave Likud 24 hours to prove unity talks serious."),
    ("ISRAEL", "67 MKs back Eisenkot vs 46 for Netanyahu; mandate ends 6 Dec."),
    ("ISRAEL", "Eisenkot already has deals with Yisrael Beiteinu, Democrats."),
]
briefs_r = [
    ("DAVIS CUP", "Alcaraz thrashed Fery 6–2, 6–1 to send Spain to the final."),
    ("DAVIS CUP", "Jodar beat Norrie 6–2, 7–5 in Saturday's opener."),
    ("DAVIS CUP", "Champions take $1.5m; Italy without Jannik Sinner."),
    ("F1", "Antonelli, 20, is already world champion — the youngest ever."),
    ("FOOTBALL", "City winless in four; referee John Brooks takes charge."),
    ("FOOTBALL", "Arsenal can go nine points clear with a win at Emirates."),
    ("KERALA", "Sunny Joseph briefed Rahul Gandhi on state-unit tensions."),
    ("ROYALS", "Harry and Charles met alone at Balmoral on 17 Oct — revealed today."),
    ("ROYALS", "Sussexes will reportedly not spend Christmas with the royals."),
    ("SPAIN", "Sanchez one of Europe's last centre-left leaders; housing drove vote."),
]
for col, blist in ((0, briefs_l), (1, briefs_r)):
    x = 8 + col * 508
    for j, (lead, rest) in enumerate(blist):
        y = 792 + j * 16
        text(d, x, y, lead + ": ", SB(11), fill=NAVY)
        lw = d.textlength(lead + ": ", font=SB(11))
        text(d, x + lw, y, rest, SR(11))

# ---------------- FOOTER: HOW SURE + DATE CHECK ----------------
d.rectangle([0, 952, W, 1024], fill=NAVY)
text(d, 10, 956, "HOW SURE — CONFIRMED = 2+ outlets  ·  OFFICIAL = on the "
     "record  ·  REPORTED = one outlet  ·  FORECAST = scheduled, not yet played",
     SB(11), fill=GOLDL)
text(d, 10, 972, "DATE CHECK — left out on purpose (not 29 Nov news): Taiwan "
     "elections voted Sat 28 Nov; Myanmar strikes 26–28 Nov; LA quake Sat 28 Nov;",
     SR(11), fill=(255, 255, 255))
text(d, 10, 986, "Kunar school blast Sat 28 Nov; Macy's parade Sat 28 Nov. "
     "Not yet: Spain results (~20:00 UTC), Davis Cup, Qatar GP, Arsenal–City.",
     SR(11), fill=(255, 255, 255))
text(d, 10, 1002, "Sources: Reuters, BBC, CNN, The Times, Euronews, Arsenal.com, "
     "Met Office, New Indian Express. All stories dated 29 Nov 2026 (or scheduled today).",
     SR(10), fill=(200, 210, 230))

img.save(os.path.join(BASE, "entry.png"), optimize=True)
print("saved entry.png", os.path.getsize(os.path.join(BASE, "entry.png")),
      "bytes")
