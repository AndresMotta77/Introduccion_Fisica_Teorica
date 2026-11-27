"""
build.py -- writes the five-minute Slides deck as ../source/deck.json and ../source/slides/<id>.html.
Same style and helpers as ../../deck/build/build.py; the equations come from the shared list in
../../deck/equations (the entries named short-*, plus a few from the full deck).

Usage:
  python3 build.py publish   # writes ../source/deck.json and ../source/slides/<id>.html; src = /_blob/<id> from assets.json
  python3 build.py preview   # same files with local PNG paths, plus preview.html for a look in a browser
                             # (run ../equations/render_equations.py and ../../code/figures_slides_v3.py first)
assets.json maps each PNG to the asset id it received when uploaded to the Slides artifact.

Style: the deck's earlier look (cream paper, navy ink, Source Serif 4 titles, IBM Plex Sans text,
cards, pinned footer, speaker notes in <aside>). Every display equation is a PNG typeset by LaTeX
(../equations), shown at the size recorded in sizes.json.
"""
import html, json, os, sys

MODE = sys.argv[1] if len(sys.argv) > 1 else "preview"
HERE = os.path.dirname(os.path.abspath(__file__))
EQDIR = os.path.join(HERE, "..", "..", "deck", "equations")
FIGDIR = os.path.join(HERE, "..", "..", "figures", "slides-v3")
SIZES = json.load(open(os.path.join(EQDIR, "png", "sizes.json")))
sys.path.insert(0, EQDIR)
from equations import EQ  # noqa: E402

CREATED = "2026-10-05T13:49:03Z"
ASSETS = {}
if MODE == "publish":
    ASSETS = json.load(open(os.path.join(HERE, "assets.json")))

BG, INK, TEXT, MUTED = "#F7F5EF", "#14213D", "#3D4A5C", "#5B6678"
BLUE, ORANGE, ORANGE_D = "#1C5CAB", "#EB6834", "#B4471C"
CARD, RULE, BAND = "#FFFDF8", "#E2DED3", "#E9E5DA"
SERIF = "'Source Serif 4', Georgia, serif"
SANS = "'IBM Plex Sans', Arial, sans-serif"
FOOT = "Hydrogen from path integrals · five-minute overview"

USED = set()


def src_for(filename):
    if MODE == "publish":
        return ASSETS[filename]
    if filename.startswith("eq-"):
        return "../../deck/equations/png/" + filename
    return "../../figures/slides-v3/" + filename


def eq(key, scale=1.0):
    info = SIZES[key]
    USED.add(info["png"])
    w, h = (round(v * scale) for v in info["display"])
    alt = html.escape(" ".join(EQ[key].split()), quote=True)
    return f'<img src="{src_for(info["png"])}" alt="{alt}" style="width:{w}px;height:{h}px;object-fit:contain">'


def fig(name, w, h, alt, extra=""):
    USED.add(name)
    return (f'<img src="{src_for(name)}" alt="{html.escape(alt, quote=True)}" '
            f'style="width:{w}px;height:{h}px;object-fit:contain{extra}">')


def p(text, size=26, color=TEXT, extra=""):
    return f'<p style="font-size:{size}px;line-height:1.45;color:{color}{extra}">{text}</p>'


def h3(text, size=28, color=INK):
    return f'<h3 style="font-size:{size}px;font-weight:600;line-height:1.25;color:{color}">{text}</h3>'


def label(text, color=BLUE):
    return f'<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:{color}">{text}</p>'


def div(*children, style=""):
    return f'<div style="{style}">' + "\n".join(children) + "</div>"


def col(*children, gap=16, extra=""):
    return div(*children, style=f"display:flex;flex-direction:column;gap:{gap}px{extra}")


def row(*children, gap=40, align="start", extra=""):
    return div(*children, style=f"display:flex;gap:{gap}px;align-items:{align}{extra}")


def card(*children, gap=14, pad=32, extra="", top=None):
    border = f"border:1px solid {RULE};" + (f"border-top:6px solid {top};" if top else "")
    return div(*children, style=f"display:flex;flex-direction:column;gap:{gap}px;background:{CARD};{border}border-radius:14px;padding:{pad}px{extra}")


def indent(*children, gap=12, pad=40):
    return div(*children, style=f"display:flex;flex-direction:column;gap:{gap}px;padding:0px 0px 0px {pad}px")


def step(num, title, *children, gap=12):
    badge = (f'<p style="font-size:24px;font-weight:600;color:{CARD};background:{BLUE};border-radius:22px;'
             f'padding:4px 15px">{num}</p>')
    return row(badge, col(h3(title), *children, gap=gap, extra=";flex:1"), gap=20)


def statement(text, color=ORANGE):
    return div(f'<p style="font-family:{SERIF};font-size:32px;line-height:1.35;color:{INK}">{text}</p>',
               style=f"border-left:6px solid {color};padding:4px 0px 4px 32px")


def table(header, rows, widths, size=24, align=None):
    align = align or ["left"] * len(widths)
    out = [f'<table style="font-size:{size}px;color:{INK};font-family:{SANS}">']
    out.append(f'<tr style="background:{BAND}">' + "".join(
        f'<th style="width:{w}%;text-align:{a}">{h}</th>' for h, w, a in zip(header, widths, align)) + "</tr>")
    for i, r in enumerate(rows):
        bg = f' style="background:{CARD}"' if i % 2 else ""
        out.append(f"<tr{bg}>" + "".join(
            f'<td style="text-align:{a}">{c}</td>' if a != "left" else f"<td>{c}</td>" for c, a in zip(r, align)) + "</tr>")
    out.append("</table>")
    return "\n".join(out)


SLIDES = []   # (id, html)
SECTIONS = {}


def slide(sid, kicker, title, body, notes, gap=32, section=None, dark=False, sub=None):
    n = len(SLIDES) + 1
    if section:
        SECTIONS[f"s{len(SECTIONS) + 1}"] = {"description": section, "start": sid}
    bg, ink, kc = (INK, BG, ORANGE) if dark else (BG, INK, BLUE)
    head = [f'<p style="font-size:24px;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:{kc}">{kicker}</p>',
            f'<h2 style="font-family:{SERIF};font-size:60px;font-weight:600;line-height:1.12;color:{ink}">{title}</h2>']
    if sub:
        head.append(f'<p style="font-size:24px;color:{MUTED if not dark else "#8F9BB3"}">{sub}</p>')
    foot_c = "#8F9BB3" if dark else MUTED
    s = (f'<section id="{sid}" data-transition="fade" style="background:{bg};color:{ink};font-family:{SANS};'
         f'padding:128px 128px 160px;display:flex;flex-direction:column;gap:{gap}px">\n'
         + col(*head, gap=12) + "\n" + body + "\n"
         + f'<p style="position:absolute;left:128px;bottom:64px;width:1664px;font-size:24px;color:{foot_c}">{FOOT} · {n}</p>\n'
         + f"<aside>{html.escape(' '.join(notes.split()), quote=False)}</aside>\n</section>\n")
    SLIDES.append((sid, s))


from content import build_all  # noqa: E402

build_all(globals())

# the deck's own files, as published to the artifact, live in ../source (project/deck.json, project/slides/)
out = os.path.join(HERE, "..", "source")
os.makedirs(os.path.join(out, "slides"), exist_ok=True)
for sid, s in SLIDES:
    with open(os.path.join(out, "slides", f"{sid}.html"), "w") as f:
        f.write(s)
deck = {
    "v": 4,
    "createdOnFiles": {"v": 1, "at": CREATED},
    "lists": "css",
    "title": "Hydrogen from Path Integrals in Five Minutes",
    "cover": "cover",
    "order": [sid for sid, _ in SLIDES],
    "sections": SECTIONS,
    "faces": {
        "source-serif-4": {"family": "Source Serif 4", "href": "https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,wght@0,400;0,600;1,400&display=swap"},
        "ibm-plex-sans": {"family": "IBM Plex Sans", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&display=swap"},
    },
    "designSystems": [],
}
with open(os.path.join(out, "deck.json"), "w") as f:
    json.dump(deck, f, indent=2, ensure_ascii=False)
with open(os.path.join(HERE, "used-images.json"), "w") as f:
    json.dump(sorted(USED), f, indent=1)

if MODE == "preview":
    pages = []
    for sid, s in SLIDES:
        s2 = s.replace("<aside>", '<aside style="display:none">')
        s2 = s2.replace(f'<section id="{sid}"', f'<section id="{sid}" class="slide"', 1)
        pages.append(s2)
    doc = ('<!doctype html><html><head><meta charset="utf-8">'
           '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:wght@400;600&family=IBM+Plex+Sans:wght@400;600&display=swap">'
           '<style>body{margin:0;background:#888} section.slide{position:relative;width:1920px;height:1080px;'
           'box-sizing:border-box;overflow:hidden;margin:0 0 20px 0} section.slide *{margin:0;box-sizing:border-box}'
           ' section.slide ul, section.slide ol{padding-left:1.3em} table{border-collapse:collapse;width:100%}'
           ' td,th{padding:0.35em 0.6em;border-bottom:1px solid #E2DED3;text-align:left}'
           ' h1,h2,h3,p{font-weight:inherit}</style></head><body>' + "\n".join(pages) + "</body></html>")
    with open(os.path.join(HERE, "preview.html"), "w") as f:
        f.write(doc)
print(f"{len(SLIDES)} slides written ({MODE}); {len(USED)} images used")
