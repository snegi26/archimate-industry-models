"""Writes the ADR pack (v6) as HTML from the model, for printing to PDF.

    python3 adr_pack.py            # writes out/skyarc-adr-pack-v6.html
"""
from html import escape as esc
from pathlib import Path

from model import ADRS, ADRS_V6, ELEMENTS, PROPERTIES, RELATIONSHIPS, V6_IMPACT
from adr_v6_text import ADR_TEXT
from views import VIEWS

LIVE = sum(1 for r in RELATIONSHIPS if not r[3].get("retired"))


def ref(k):
    return f'<code title="{esc(ELEMENTS[k][1])}">id-{esc(k)}</code>'


def refs(text):
    """Turn (key) mentions in narrative into id-key code chips."""
    import re
    return re.sub(r"\(([a-z][a-z0-9_]+)(, [a-z][a-z0-9_]+)*\)",
                  lambda m: "(" + ", ".join(ref(k) if k in ELEMENTS else esc(k) for k in m.group(0)[1:-1].split(", ")) + ")",
                  esc(text))


def wps():
    rows, ti, tb = [], 0.0, 0.0
    for k, (t, n, d) in ELEMENTS.items():
        p = PROPERTIES.get(k, {})
        if "Recommendation" in p:
            i, b = float(p["Investment (EUR m)"]), float(p["Expected annual benefit (EUR m)"])
            ti, tb = ti + i, tb + b
            new = ' <span class="tag">new in v6</span>' if k in ("wp9", "wp10") else ""
            rows.append(f"<tr><td>{k.upper()}</td><td>{esc(n)}{new}</td><td>{i:.1f}</td><td>{b:.1f}</td><td>{esc(p['Recommendation'])}</td></tr>")
    rows.append(f"<tr class='tot'><td></td><td>Total</td><td>{ti:.1f}</td><td>{tb:.1f}</td><td></td></tr>")
    return "".join(rows), ti, tb


def main():
    allr = ADRS + ADRS_V6
    wrows, ti, tb = wps()
    counts = {}
    for k, (imp, _) in V6_IMPACT.items():
        counts[imp] = counts.get(imp, 0) + 1
    reg = "".join(
        f"<tr><td><b>{no}</b></td><td>{esc(title)}</td><td>{esc(dom)}</td><td>{esc(PROPERTIES[k]['Status'])}</td>"
        f"<td>{esc(own)}</td><td>{esc(', '.join(w.upper() for w in w_))}</td>"
        f"<td>{'<b>New</b>' if k not in V6_IMPACT else esc(V6_IMPACT[k][0])}</td></tr>"
        for k, no, title, dom, st, own, rev, w_, opt, dec, rf in allr)
    imp = "".join(
        f"<tr><td><b>{no}</b> {esc(title)}</td><td class='i-{V6_IMPACT[k][0].replace(' ', '').lower()}'>{esc(V6_IMPACT[k][0])}</td><td>{esc(V6_IMPACT[k][1])}</td></tr>"
        for k, no, title, *_ in ADRS)
    new = []
    for k, no, title, dom, st, own, rev, w_, opt, dec, rf in ADRS_V6:
        t = ADR_TEXT[k]
        opts = "".join(f"<tr><td>{esc(o[0])}</td><td>{esc(o[1])}</td><td>{esc(o[2])}</td><td>{esc(o[3])}</td><td class='{'sel' if o[4] == 'Selected' else ''}'>{o[4]}</td></tr>" for o in t["options"])
        new.append(f"""
<section class="adr"><h3>{no}: {esc(title)}</h3>
<table class="meta"><tr><th>Status</th><td>{esc(st)}</td><th>Owner</th><td>{esc(own)}</td></tr>
<tr><th>Model refs</th><td>{' '.join(ref(r) for r in rf)}</td><th>Review</th><td>{esc(rev)}</td></tr>
<tr><th>Domain</th><td>{esc(dom)}</td><th>Work packages</th><td>{esc(', '.join(w.upper() for w in w_))}</td></tr></table>
<p><b>Context:</b> {refs(t['context'])}</p>
<table class="opt"><tr><th>Option evaluated</th>{''.join(f'<th>{c}</th>' for c in t['cols'])}<th>Verdict</th></tr>{opts}</table>
<p><b>Decision &amp; NFRs:</b> {refs(t['decision'])}</p>
<p><b>Failure modes &amp; degraded operations:</b> {refs(t['failure'])}</p>
<p><b>Fitness functions:</b> {refs(t['fitness'])}</p></section>""")
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>SkyArc Airways ADR pack v6</title>
<style>
@page{{size:A4;margin:16mm 15mm 18mm}}
body{{font:10pt/1.45 Inter,Helvetica,Arial,sans-serif;color:#17202b}}
h1{{font-size:20pt;margin:0 0 4px;color:#0f2f57}}h2{{font-size:14pt;color:#0f2f57;border-bottom:2px solid #0f2f57;padding-bottom:3px;margin-top:22px}}
h3{{font-size:12pt;color:#0f2f57;border-left:4px solid #b4611c;padding-left:8px;margin:18px 0 8px}}
.kicker{{font-size:8.5pt;letter-spacing:.08em;text-transform:uppercase;color:#5a6778}}
table{{border-collapse:collapse;width:100%;margin:8px 0;font-size:8.8pt}}th,td{{border:1px solid #d3dae3;padding:4px 6px;text-align:left;vertical-align:top}}
th{{background:#0f2f57;color:#fff;font-weight:600}}.meta th{{background:#eef2f7;color:#17202b;width:13%}}
code{{font:8pt Menlo,Consolas,monospace;background:#eef2f7;padding:0 3px;border-radius:3px;white-space:nowrap}}
td:first-child b{{white-space:nowrap}}.sel{{font-weight:700}}.tot td{{font-weight:700;background:#eef2f7}}.tag{{font-size:7.5pt;background:#0f2f57;color:#fff;padding:0 4px;border-radius:3px}}
.i-superseded{{font-weight:700;color:#8a2b1a}}.i-amended{{color:#8a5a00}}.i-nochange{{color:#2e7d4f}}
.adr{{break-inside:auto}}.adr h3{{break-after:avoid}}.box{{background:#f6f8fb;border:1px solid #d3dae3;padding:8px 10px;margin:8px 0}}
.figs{{display:flex;gap:10px;margin:10px 0}}.figs div{{border:1px solid #d3dae3;padding:6px 10px;flex:1}}.figs b{{display:block;font-size:15pt;color:#0f2f57}}
</style></head><body>
<div class="kicker">SkyArc Airways · Architecture Review Board (<code>id-ba_arb</code>) · TOGAF 10 Phase G and H</div>
<h1>Architecture Decision Record Package v6</h1>
<p><b>Scenario update: loyalty spin-off (ArcPoints) and acquisition of Tamarack Air.</b> December 19, 2026. Model source:
<code>skyarc-airways-archimate.xml</code> ({len(ELEMENTS)} elements, {LIVE} relationships, {len(VIEWS)} views). Repository: <code>id-ac_ea</code>.
SkyArc Airways, ArcPoints and Tamarack Air are fictional; figures are sample values.</p>
<div class="box">This pack replaces the v5.1 register. The full text of ADR-001 to ADR-015 stays in ADR pack v5.1; this pack records how each of them is affected and gives the full text of the five new decisions. ADR-002 is superseded by ADR-018.</div>
<div class="figs"><div><b>5</b>new ADRs</div><div><b>{counts.get('Amended', 0)}</b>amended</div><div><b>{counts.get('Superseded', 0)}</b>superseded</div><div><b>{counts.get('No change', 0)}</b>unchanged</div><div><b>EUR {ti:.1f}m</b>total investment</div><div><b>EUR {tb:.1f}m</b>annual benefit</div></div>

<h2>1. The two scenarios</h2>
<p><b>Loyalty spin-off.</b> The frequent-flyer programme becomes ArcPoints, a separate company with outside investors. SkyArc buys points under a ten-year commercial partnership agreement, runs the loyalty platform for ArcPoints under a transitional services agreement for at most 18 months, and shares member data only under a data sharing agreement between two controllers. Main model changes: {', '.join(ref(k) for k in ['ba_loyco', 'ct_cpa', 'ct_tsa', 'ct_dsa', 'ai_loyapi', 'n_loyten', 'wp9'])}.</p>
<p><b>Acquisition.</b> SkyArc acquires Tamarack Air, a regional and leisure carrier with its own PSS and operations systems. Merger review rules forbid integration before close, so a clean team works on aggregated data; on Day 1 the airlines interline and share events; Tamarack bookings then migrate to SkyArc orders by cohort, and its PSS is retired within 24 months. Main model changes: {', '.join(ref(k) for k in ['ba_acq', 'c_merger', 'ac_acqpss', 'ac_migr', 'do_xref', 'cn_acq', 'wp10'])}.</p>
<p><b>Impact by layer.</b> Motivation: new drivers, assessments, goals, outcomes, three constraints and five requirements. Strategy: two new courses of action and two capabilities (M&amp;A integration and separation, loyalty partnership management); loyalty management is now sourced from ArcPoints. Business: two new actors, three contracts, three processes and a points-settlement object. Application and data: a partner API, a data clean room, the acquired PSS and ops systems, a migration factory and four data objects. Technology: a second tenant, the acquired hosting and a segmented interconnect. Implementation: a corporate development programme with work packages 9 and 10, a Day 1 plateau and two gaps. Views: two new scenario views, and the decision register view now holds twenty ADRs.</p>

<h2>2. Investment</h2>
<table><tr><th>WP</th><th>Work package</th><th>Investment (EUR m)</th><th>Annual benefit (EUR m)</th><th>Recommendation</th></tr>{wrows}</table>
<p>Spin-off proceeds and the acquisition price are outside the architecture investment case and are not shown.</p>

<h2>3. Decision register</h2>
<table><tr><th>ID</th><th>Decision</th><th>Domain</th><th>Status</th><th>Owner</th><th>WP</th><th>v6</th></tr>{reg}</table>

<h2>4. Impact on ADR-001 to ADR-015</h2>
<table><tr><th style="width:36%">Decision</th><th style="width:11%">v6 impact</th><th>What changes</th></tr>{imp}</table>

<h2>5. New decisions</h2>
{''.join(new)}
<h2>6. Exception and waiver policy</h2>
<p>Unchanged from v5.1: any deviation from an approved ADR needs a time-boxed architecture exception in <code>id-bp_exc</code> (180 days at most), co-signed by the enterprise architect (<code>id-br_ea</code>) and the accountable domain owner, with a funded remediation item. During the TSA, ArcPoints' architecture lead co-signs exceptions that touch loyalty services.</p>
</body></html>"""
    out = Path("out")
    out.mkdir(exist_ok=True)
    (out / "skyarc-adr-pack-v6.html").write_text(html)
    print("wrote out/skyarc-adr-pack-v6.html")


if __name__ == "__main__":
    main()
