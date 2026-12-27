"""Writes the ADR pack (v9.3) as HTML from the model, for printing to PDF.

    python adr_pack.py             # writes out/skyarc-adr-pack-v9.3.html
    chromium --headless --no-pdf-header-footer --print-to-pdf=../docs/skyarc-adr-pack-v9.3.pdf out/skyarc-adr-pack-v9.3.html
"""
from html import escape as esc
from pathlib import Path

from business_case import CASE
from archikit.business_case import millions
from model import ADRS, ADRS_V6, ADRS_V8, ADRS_V9, ELEMENTS, PROPERTIES, RELATIONSHIPS, V6_IMPACT, V8_IMPACT, V9_IMPACT
from adr_text import ADR_TEXT
from views import VIEWS

FIGURES = ["Investment (CAD m)", "Expected annual benefit (CAD m)", "Annual running cost (CAD m)", "Net present value (CAD m)",
           "Payback"]
NEW_WPS = {"wp9": "v6", "wp10": "v6", "wp11": "v8", "wp12": "v9", "wp13": "v10"}
NEW_IN = {k: v for v, adrs in (("v6", ADRS_V6), ("v8", ADRS_V8), ("v9", ADRS_V9)) for k, *_ in adrs}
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
    rows = []
    for k, (t, n, d) in ELEMENTS.items():
        p = PROPERTIES.get(k, {})
        if "Recommendation" in p:
            new = f' <span class="tag">new in {NEW_WPS[k]}</span>' if k in NEW_WPS else ""
            rows.append(f"<tr><td>{k.upper()}</td><td>{esc(n)}{new}</td>"
                        + "".join(f"<td>{esc(p[name])}</td>" for name in FIGURES) + f"<td>{esc(p['Recommendation'])}</td></tr>")
    total = (CASE.investment(), CASE.annual_benefit(), CASE.running_cost(), CASE.npv())
    rows.append("<tr class='tot'><td></td><td>Total</td>" + "".join(f"<td>{millions(v)}</td>" for v in total)
                + f"<td>{CASE.payback()}</td><td></td></tr>")
    return "".join(rows)


def change(k):
    """What changed for a decision since v5.1, for the last column of the register."""
    if k not in V6_IMPACT:
        return f"<b>New in {NEW_IN[k]}</b>"
    label = V6_IMPACT[k][0]
    versions = [v for v, hit in (("v6", label != "No change"), ("v8", k in V8_IMPACT), ("v9", k in V9_IMPACT)) if hit]
    return esc(f"{label} ({', '.join(versions)})" if versions else label)


def main():
    allr = ADRS + ADRS_V6 + ADRS_V8 + ADRS_V9
    for k, no, title, *_ in allr:
        if ELEMENTS[k][1] != f"{no} {title}":
            raise SystemExit(f"{no}: the title in the ADR pack differs from the model")
    wrows = wps()
    counts = {}
    for k, (imp, _) in V6_IMPACT.items():
        counts[imp] = counts.get(imp, 0) + 1
    reg = "".join(
        f"<tr><td><b>{no}</b></td><td>{esc(title)}</td><td>{esc(dom)}</td><td>{esc(PROPERTIES[k]['Status'])}</td>"
        f"<td>{esc(own)}</td><td>{esc(', '.join(w.upper() for w in w_))}</td>"
        f"<td>{change(k)}</td></tr>"
        for k, no, title, dom, st, own, rev, w_, opt, dec, rf in allr)
    imp = "".join(
        f"<tr><td><b>{no}</b> {esc(title)}</td><td class='i-{V6_IMPACT[k][0].replace(' ', '').lower()}'>{esc(V6_IMPACT[k][0])}</td><td>{esc(V6_IMPACT[k][1])}</td></tr>"
        for k, no, title, *_ in ADRS)
    imp8 = "".join(
        f"<tr><td><b>{no}</b> {esc(title)}</td><td class='i-{V8_IMPACT[k][0].lower()}'>{esc(V8_IMPACT[k][0])}</td><td>{esc(V8_IMPACT[k][1])}</td></tr>"
        for k, no, title, *_ in allr if k in V8_IMPACT)
    imp9 = "".join(
        f"<tr><td><b>{no}</b> {esc(title)}</td><td class='i-{V9_IMPACT[k][0].lower()}'>{esc(V9_IMPACT[k][0])}</td><td>{esc(V9_IMPACT[k][1])}</td></tr>"
        for k, no, title, *_ in allr if k in V9_IMPACT)
    new = []
    for k, no, title, dom, st, own, rev, w_, opt, dec, rf in ADRS_V6 + ADRS_V8 + ADRS_V9:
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
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>SkyArc Airways ADR pack v9.3</title>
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
h2,h3{{break-after:avoid}}tr,.opt{{break-inside:avoid}}.box{{background:#f6f8fb;border:1px solid #d3dae3;padding:8px 10px;margin:8px 0}}
.figs{{display:flex;gap:10px;margin:10px 0}}.figs div{{border:1px solid #d3dae3;padding:6px 10px;flex:1}}.figs b{{display:block;font-size:15pt;color:#0f2f57}}
</style></head><body>
<div class="kicker">SkyArc Airways · Architecture Review Board (<code>id-ba_arb</code>) · TOGAF 10 Phase G and H</div>
<h1>Architecture Decision Record Package v9.3</h1>
<p><b>ERP and HR on SAP added to the cyber and OT security, loyalty spin-off (ArcPoints) and Tamarack Air scenarios.</b> December 27, 2026. Model source:
<code>skyarc-airways-archimate.xml</code> ({len(ELEMENTS)} elements, {LIVE} relationships, {len(VIEWS)} views). Repository: <code>id-ac_ea</code>.
SkyArc Airways, ArcPoints and Tamarack Air are fictional; figures are sample values.</p>
<div class="box">This pack replaces v9.2. Version 9.3 follows model version 10 and changes no decision: change request CR-007 adds work package 13, which raises the architecture practice from level 2 to level 4 and starts automated checks of the decisions in this pack. Version 9.2 changed the schedule and no selected option: change request CR-006 spreads the build over 2027 to 2030, so WP7 starts in 2029, WP8 runs to the end of 2029, and WP12 runs from 2029 to the end of 2030 with core HR first. Version 9.1 rebuilt the investment figures in Canadian dollars from stated assumptions. Version 8 added ADR-021 on cyber and OT security, work package 11 and a change to ADR-011. Version 9 adds ADR-022 to ADR-024 on ERP and HR, work package 12 and changes to ADR-006 and ADR-012. The full text of ADR-001 to ADR-015 stays in ADR pack v5.1; this pack records how each of them is affected and gives the full text of ADR-016 to ADR-024. ADR-002 is superseded by ADR-018.</div>
<div class="figs"><div><b>{len(allr)}</b>ADRs</div><div><b>{len(ADRS_V6 + ADRS_V8 + ADRS_V9)}</b>new since v5.1</div><div><b>{counts.get('Amended', 0)}</b>amended</div><div><b>{counts.get('Superseded', 0)}</b>superseded</div><div><b>{counts.get('No change', 0)}</b>unchanged</div><div><b>CAD {millions(CASE.investment())}m</b>total investment</div><div><b>CAD {millions(CASE.npv())}m</b>net present value</div></div>

<h2>1. What changed</h2>
<p><b>Loyalty spin-off.</b> The frequent-flyer programme becomes ArcPoints, a separate company with outside investors. SkyArc buys points under a ten-year commercial partnership agreement, runs the loyalty platform for ArcPoints under a transitional services agreement for at most 18 months, and shares member data only under a data sharing agreement between two controllers. Main model changes: {', '.join(ref(k) for k in ['ba_loyco', 'ct_cpa', 'ct_tsa', 'ct_dsa', 'ai_loyapi', 'n_loyten', 'wp9'])}.</p>
<p><b>Acquisition.</b> SkyArc acquires Tamarack Air, a regional and leisure carrier with its own PSS and operations systems. Merger review rules forbid integration before close, so a clean team works on aggregated data; on Day 1 the airlines interline and share events; Tamarack bookings then migrate to SkyArc orders by cohort, and its PSS is retired within 24 months. Main model changes: {', '.join(ref(k) for k in ['ba_acq', 'c_merger', 'ac_acqpss', 'ac_migr', 'do_xref', 'cn_acq', 'wp10'])}.</p>
<p><b>Cyber and OT security (v8).</b> Attacks on aviation suppliers and OT led to change request CR-004. Hub baggage, gate and hangar systems move into separate zones behind one IT/OT gateway, vendor access is brokered, and tier-1 platforms can be rebuilt from immutable copies. Main model changes: {', '.join(ref(k) for k in ['n_otdmz', 'cn_ot', 'ac_pam', 'ac_otmon', 'ac_backup', 'bp_cyberrec', 'wp11'])}.</p>
<p><b>ERP and HR on SAP (v9).</b> Legacy finance and HR packages near end of support led to change request CR-005. The model now separates the need (record to report, procure to pay, hire to retire) from the generic building blocks (ERP, core HR) and the chosen SAP products, their contract, hosting and integrations, so a vendor change touches only the last of these. Main model changes: {', '.join(ref(k) for k in ['cap_corp', 'ac_erp', 'ac_hcm', 'ac_s4', 'ac_sf', 'ac_btp', 'ct_sap', 'n_sap_pce', 'n_sap_sf', 'do_worker', 'wp12'])}.</p>
<p><b>Impact of the two scenarios by layer (v6).</b> Motivation: new drivers, assessments, goals, outcomes, three constraints and five requirements. Strategy: two new courses of action and two capabilities (M&amp;A integration and separation, loyalty partnership management); loyalty management is now sourced from ArcPoints. Business: two new actors, three contracts, three processes and a points-settlement object. Application and data: a partner API, a data clean room, the acquired PSS and ops systems, a migration factory and four data objects. Technology: a second tenant, the acquired hosting and a segmented interconnect. Implementation: a corporate development programme with work packages 9 and 10, a Day 1 plateau and two gaps. Views: two new scenario views.</p>

<h2>2. Investment</h2>
<table><tr><th>WP</th><th>Work package</th><th>Investment (CAD m)</th><th>Benefit a year (CAD m)</th><th>Running cost a year (CAD m)</th><th>Net present value (CAD m)</th><th>Payback</th><th>Recommendation</th></tr>{wrows}</table>
<p>{CASE.headline()}. {CASE.page_data()["method"]} Every input is a sample assumption; <a href="{CASE.report}">the business case report</a> lists them all.</p>
<p>Spin-off proceeds and the acquisition price are outside the architecture investment case and are not shown.</p>

<h2>3. Decision register</h2>
<table><tr><th>ID</th><th>Decision</th><th>Domain</th><th>Status</th><th>Owner</th><th>WP</th><th>Change</th></tr>{reg}</table>

<h2>4. Impact on ADR-001 to ADR-015</h2>
<table><tr><th style="width:36%">Decision</th><th style="width:11%">v6 impact</th><th>What changes</th></tr>{imp}</table>
<p>Version 8 changes one of these decisions again:</p>
<table><tr><th style="width:36%">Decision</th><th style="width:11%">v8 impact</th><th>What changes</th></tr>{imp8}</table>
<p>Version 9 changes two more:</p>
<table><tr><th style="width:36%">Decision</th><th style="width:11%">v9 impact</th><th>What changes</th></tr>{imp9}</table>

<h2>5. New decisions</h2>
{''.join(new)}
<h2>6. Exception and waiver policy</h2>
<p>Unchanged from v5.1: any deviation from an approved ADR needs a time-boxed architecture exception in <code>id-bp_exc</code> (180 days at most), co-signed by the enterprise architect (<code>id-br_ea</code>) and the accountable domain owner, with a funded remediation item. During the TSA, ArcPoints' architecture lead co-signs exceptions that touch loyalty services.</p>
</body></html>"""
    out = Path("out")
    out.mkdir(exist_ok=True)
    (out / "skyarc-adr-pack-v9.3.html").write_text(html, encoding="utf-8")
    print("wrote out/skyarc-adr-pack-v9.3.html")


if __name__ == "__main__":
    main()
