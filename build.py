"""Produce an offline, self-contained research guide and a GitHub-readable plot."""
import json
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def read(name):
    return (ROOT / name).read_text(encoding="utf-8").strip()


def row(study):
    s = {k: escape(v) if isinstance(v, str) else v for k, v in study.items()}
    links = study["sources"].copy()
    if "trial" in s:
        nct = s["trial"]
        if not re.fullmatch(r"NCT[0-9]{8}", nct):
            raise ValueError(nct)
        links.append([nct, "https://clinicaltrials.gov/study/" + nct])
    if any(not url.startswith("https://") for _, url in links):
        raise ValueError("Use HTTPS sources")
    refs = " ".join(f'<a href="{escape(url)}">{escape(label)} ↗</a>' for label, url in links)
    return f"""
    <details id="{s['id']}" data-track="{s['track']}">
      <summary><span class="year">{s['year']}</span>
        <span>{s['name']}<small>{s['track']} · {s['design']}</small></span>
        <span class="finding">{s['signal']}<small>{s['window']}</small></span>
      </summary>
      <div class="body">
        <p><b>Who</b> · {s['population']}</p>
        <p><b>Finding</b> · {s['result']}</p>
        <p><b>Limits and risks</b> · {s['limit']}</p>
        <div class="refs">{refs}</div>
      </div>
    </details>"""


def chart(series):
    ticks = "".join(f'<span>{i}%</span>' for i in range(0, 101, 25))
    out = [f'<div class="plot"><div><span></span><span class="axis tick">{ticks}</span></div>']
    for year, point, low, high in series:
        out.append(f'''<div><span>Yr {year}</span>
          <span class="scale" aria-hidden="true" style="--start:{low}%;--width:{high-low}%;--point:{point}%"><i></i><b></b></span>
          <span><b>{point}%</b> <em>({low}–{high}%)</em></span></div>''')
    return "\n".join(out) + "</div>"


def preview(series):
    out = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 326" width="740" height="326">
    <title>Estimated insulin independence after donor islet transplantation, Edmonton cohort</title>
    <rect width="740" height="326" fill="#142326" rx="10"/>
    <g font-family="system-ui,sans-serif" fill="#f3f6ee" font-size="16">
    <text x="26" y="38" font-size="22" font-weight="600">How long did insulin independence last?</text>
    <text x="26" y="64" fill="#c0cfca">255 adults in Edmonton · donor islets · estimates with 95% confidence intervals</text>''']
    for t in range(0,101,25):
        x = 118 + 4.2*t
        out.append(f'<path d="M{x} 103v169" stroke="#42595a"/><text x="{x}" y="95" fill="#bdcecb" font-size="13" text-anchor="middle">{t}%</text>')
    for i,(year, point, low, high) in enumerate(series):
        y = 119 + i*35
        out.append(f'''<text x="26" y="{y+5}">Year {year}</text>
        <path d="M{118+4.2*low} {y}H{118+4.2*high}" stroke="#79e1c8" stroke-width="3"/>
        <circle cx="{118+4.2*point}" cy="{y}" r="6" fill="#79e1c8"/>
        <text x="573" y="{y+5}">{point}%   ({low}–{high}%)</text>''')
    return "\n".join(out) + '<text x="26" y="302" font-size="14" fill="#bdcecb">Marfil-Garza et al. (2022) · PMID 35588757 · Separate from stem cell trials.</text></g></svg>\n'


def build():
    data = json.loads(read("data/evidence.json"))
    series = next(s["series"] for s in data if s["id"] == "alberta")
    guide = read("src/guide.html").replace("@@SCENE@@", read("src/scene.svg"))
    immune = read("src/immunity.html").replace("@@IMMUNE_ART@@", read("src/immunity.svg"))
    guide = guide.replace("@@IMMUNITY@@", immune)
    guide = guide.replace("@@CHART@@", chart(series)).replace("@@STUDIES@@", "".join(map(row, data)))
    page = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Type 1 diabetes cure research — mechanisms and human studies</title>
<meta name="description" content="Explore beta cells, autoimmunity and transplant outcomes. Compare human type 1 diabetes studies and help check the evidence.">
<style>body{{margin:0 auto;background:#10191c;max-width:1020px;color-scheme:dark}}</style>
<style id="research-style">
{read("src/guide.css")}
{read("src/immunity.css")}
</style>
</head><body><main>
{guide}
</main>
<script>
{read("src/guide.js")}
{read("src/immunity.js")}
</script>
</body></html>
'''
    return {"index.html": page, "durability.svg": preview(series)}


if __name__ == "__main__":
    for name, content in build().items():
        (ROOT / name).write_text(content, encoding="utf-8")
