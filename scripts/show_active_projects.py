#!/usr/bin/env python3
"""Render an active-project console summary and a static HTML dashboard."""
from __future__ import annotations
import json
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "projects.json"
OUT = ROOT / "dashboard.html"

def load_projects():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("projects.json must contain a JSON list")
    for item in data:
        for key in ("name", "repo", "status", "progress", "description", "stack"):
            if key not in item:
                raise ValueError(f"Project entry missing required field: {key}")
        if not isinstance(item["progress"], int) or not 0 <= item["progress"] <= 100:
            raise ValueError(f"Invalid progress for {item['name']}")
    return data

def render(projects):
    active = [p for p in projects if p["status"].lower() in {"active", "in progress"}]
    print(f"\nPORTFOLIO PROJECTS: {len(projects)} total | {len(active)} active/in progress\n")
    for p in projects:
        print(f"[{p['status'].upper():12}] {p['name']:<34} {p['progress']:>3}%  ({p['repo']})")
    cards = []
    for p in projects:
        status = escape(p["status"])
        stack = " · ".join(escape(x) for x in p["stack"])
        repo_url = "https://github.com/moeizahmed/" + escape(p["repo"], quote=True)
        demo_note = '<p class="note">Portfolio/demo starter — update with verified project activity.</p>' if p.get("demo") else ""
        cards.append(f"""
        <article class="card">
          <div class="top"><span class="category">{escape(p.get('category','Project'))}</span>
          <span class="status">{status}</span></div>
          <h2>{escape(p['name'])}</h2><p>{escape(p['description'])}</p>
          <div class="bar"><i style="width:{p['progress']}%"></i></div>
          <div class="meta"><b>{p['progress']}% planned progress</b><span>Updated {escape(p.get('last_updated','—'))}</span></div>
          <div class="stack">{stack}</div>{demo_note}
          <a href="{repo_url}" target="_blank" rel="noopener">Repository ↗</a>
        </article>""")
    html = """<!doctype html><html lang="en"><head><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Moeiz Ahmed Anser | Project Dashboard</title><style>
    *{box-sizing:border-box}body{margin:0;background:#0b1424;color:#edf4fb;font:15px/1.6 system-ui,Arial}
    header{padding:52px max(6%,calc((100% - 1120px)/2));background:linear-gradient(130deg,#12243a,#0b1424)}
    .eyebrow{color:#61d5d0;letter-spacing:.18em;font-size:11px;font-weight:700}h1{font-size:clamp(32px,5vw,54px);line-height:1.1;margin:15px 0}
    header p{color:#b6c3d4;max-width:700px}.wrap{width:min(1120px,88%);margin:38px auto}
    .summary{display:flex;gap:12px;flex-wrap:wrap;margin:20px 0}.summary span{background:#172b43;border:1px solid #2b4562;padding:9px 14px;border-radius:8px;color:#c6d6e7}
    .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}
    .card{background:#12243a;border:1px solid #29415b;border-radius:13px;padding:22px}
    .top,.meta{display:flex;justify-content:space-between;gap:12px;align-items:center}.category{font-size:11px;color:#8eabc7}
    .status{font-size:11px;color:#61d5d0;border:1px solid #61d5d055;padding:4px 8px;border-radius:20px}
    h2{font-size:20px;margin:17px 0 8px}.card p{color:#b6c3d4;font-size:13px;min-height:62px}
    .bar{height:6px;background:#253a51;border-radius:9px;overflow:hidden;margin:20px 0 8px}.bar i{display:block;height:100%;background:#61d5d0}
    .meta{font-size:11px;color:#91a9c2}.stack{font-size:11px;color:#9cb3c9;margin:16px 0}
    .note{min-height:0!important;color:#e2bd79!important;font-size:10px!important}
    a{color:#61d5d0;text-decoration:none;font-size:12px;font-weight:700}
    footer{padding:28px 6%;color:#849bb3;border-top:1px solid #253a51;font-size:11px}
    @media(max-width:520px){header{padding-top:38px;padding-bottom:38px}.meta{align-items:flex-start;flex-direction:column}}
    </style></head><body><header><div class="eyebrow">MOEIZ AHMED ANSER · PORTFOLIO</div>
    <h1>Active Work &<br>Technical Projects</h1><p>A transparent view of portfolio labs, learning work and operational toolkits across IT service delivery, infrastructure, cloud and networking.</p>
    <div class="summary"><span>PROJECTS: """ + str(len(projects)) + """</span><span>ACTIVE / IN PROGRESS: """ + str(len(active)) + """</span></div>
    </header><main class="wrap"><div class="grid">""" + "".join(cards) + """</div></main>
    <footer>Portfolio project tracker · Demo statuses are illustrative until replaced with verified work activity.</footer>
    </body></html>"""
    OUT.write_text(html, encoding="utf-8")
    print(f"\nDashboard generated: {OUT}")
    print("Open dashboard.html in your browser.")

if __name__ == "__main__":
    render(load_projects())

