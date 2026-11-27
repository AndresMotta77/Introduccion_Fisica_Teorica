import json, pathlib, re, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(sys.argv[1]) / "project"
assets = json.loads(pathlib.Path("/home/claude/deck/build/assets.json").read_text())
local = {v: (f"/home/claude/deck/equations/png/{k}.png" if not k.startswith("fig_") else f"/home/claude/deck/figures/{k}.png") for k, v in assets.items()}
css = (R / "deck.css").read_text()
order = json.loads((R / "deck.json").read_text())["order"]
base = "html,body{margin:0}section{position:relative;width:1920px;height:1080px;box-sizing:border-box;overflow:hidden}p,h1,h2,h3,ol{margin:0}aside{display:none}"
out = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    for sid in order:
        h = (R / "slides" / f"{sid}.html").read_text()
        for u, f in local.items():
            h = h.replace(f'src="{u}"', 'src="data:image/png;base64,' + __import__("base64").b64encode(open(f,"rb").read()).decode() + '"')
        pg.set_content(f"<html><head><style>{base}{css}</style></head><body>{h}</body></html>")
        pg.wait_for_timeout(150)
        res = pg.evaluate("""() => { const s = document.querySelector('section'); let worst = 0, who='';
          s.querySelectorAll('*').forEach(e => { if (e.closest('aside') || e.classList.contains('foot')) return;
            const r = e.getBoundingClientRect(); if (r.bottom > worst) { worst = r.bottom; who = e.tagName + '.' + e.className; }
            if (r.right > 1792.5) console.log('wide', e.tagName); });
          let wide = 0; s.querySelectorAll('*').forEach(e => { if (e.closest('aside')) return; const r = e.getBoundingClientRect(); wide = Math.max(wide, r.right); });
          return {bottom: Math.round(worst), who, right: Math.round(wide)}; }""")
        pg.screenshot(path=f"{sid}.png")
        out[sid] = res
        lim = 952 if sid == "cover" else 920
        print(f"{sid:9s} content bottom {res['bottom']:5d} (limit {lim}) right {res['right']:5d} (limit 1792)  {'OVER' if res['bottom'] > lim or res['right'] > 1792 else 'ok'}  {res['who']}")
    b.close()
