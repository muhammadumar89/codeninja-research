"""Free self run OT exposure check (ep84, 22 Dec 2026; approved move, goal organic co build inquiries, shape tool).
    /ot-exposure-check/   the visitor picks the kind of operation, answers ten yes or no questions a plant or IT manager can answer in
                          two minutes, and gets on the page an exposure level, the top three exposures in plain words, the nearest published
                          US design or intent page for each, and the Build this with us ask to the operation's /co-build/ sector page
Client side only: the answers never leave the browser. GA4 (tag added by seo.py) gets two events, exposure_check_start and
exposure_check_done, each with the operation as its one parameter, in the try/catch pattern of brand.post_script.
Each operation names published US design ids and intent page slugs; every name, link and one line description beside them is read from
dataset/designs.jsonl (through target_pages.designs) and intent_registry.INTENT, never typed here, and each id is checked to exist and to
be a US design. The co-build form takes no query string, so the ask links the sector co-build page plainly.
Linked from the cyber intent pages (intent_pages.py, intent_registry.EXPOSURE_LINKED), /co-build/ (co_build.py) and the fractional
CIO, CTO and CISO track on /partners/ (partners_page.py).
    python tools/exposure_check.py      # site_index.py runs it before seo.py
"""
import datetime
import json
import re
from sector_pages import shell
from target_pages import designs, md_head, CSS_EXTRA, E, BASE, ROOT
import intent_registry

SLUG = intent_registry.EXPOSURE_CHECK[0]

# (key, label, published US design ids nearest first, intent page slugs nearest first, co-build sector page)
OPERATIONS = [
    ("water", "Water or wastewater utility", ["water-gas-control-defence-us", "water-utility-ontology-us"],
     ["water-cybersecurity", "it-ot-segmentation", "scada-security", "critical-infrastructure-cybersecurity"], "energy-and-utilities"),
    ("gas", "Gas utility or pipeline", ["pipeline-integrity-gas-transmission-us", "water-gas-control-defence-us"],
     ["pipeline-cybersecurity", "water-cybersecurity", "it-ot-segmentation", "critical-infrastructure-cybersecurity"], "oil-and-gas"),
    ("imaging", "Hospital or imaging center", ["hospital-imaging-defence-us"],
     ["medical-device-cybersecurity", "ot-incident-response", "critical-infrastructure-cybersecurity"], "healthcare"),
    ("rail", "Railroad", ["wayside-detector-trending-rail-us", "wayside-bearing-watch-us"],
     ["critical-infrastructure-cybersecurity", "hot-box-detector"], "rail-transport"),
    ("port", "Port or terminal", ["port-digital-twin-us", "passing-vessel-safety-us"],
     ["critical-infrastructure-cybersecurity", "port-digital-twin"], "maritime-and-ports"),
    ("mine", "Mine", ["in-situ-recovery-uranium-us", "tailings-monitoring-us"],
     ["mining-cybersecurity", "critical-infrastructure-cybersecurity"], "mining"),
    ("grid", "Power grid or electric utility", ["ot-security-cip-evidence-us", "ot-vulnerability-utility-us"],
     ["scada-security", "ot-incident-response", "it-ot-segmentation", "nerc-cip-compliance", "critical-infrastructure-cybersecurity"], "energy-and-utilities"),
    ("factory", "Factory or plant", ["connected-machine-defence-us", "factory-ontology-rebuild-depot-us"],
     ["ot-incident-response", "critical-infrastructure-cybersecurity"], "discrete-manufacturing-and-automotive"),
]

# (key, question where yes is the safe answer, the exposure in plain words when the answer is no or not sure, weight,
#  intent pages that answer it, nearest first; the operation's own list decides which one is shown)
QUESTIONS = [
    ("it_ot", "Is the control network cut off from the office network, so a computer on IT cannot reach a controller directly?",
     "Office IT can reach the control network directly. An intruder who lands on one laptop can walk to the controllers.", 3,
     ["it-ot-segmentation", "scada-security", "water-cybersecurity", "pipeline-cybersecurity", "medical-device-cybersecurity", "mining-cybersecurity",
      "critical-infrastructure-cybersecurity"]),
    ("vendors", "Do vendors connect only when someone on your side opens a session for them, with no standing remote access?",
     "Vendors keep standing remote access. Every always on vendor connection is a door someone else holds the key to.", 3,
     ["medical-device-cybersecurity", "ot-incident-response", "scada-security", "mining-cybersecurity", "critical-infrastructure-cybersecurity"]),
    ("inventory", "Is there a current list of every controller, PLC, RTU and networked device, with its firmware version?",
     "There is no current inventory of controllers and devices. You cannot defend or patch a device you do not know you have.", 2,
     ["scada-security", "pipeline-cybersecurity", "nerc-cip-compliance", "medical-device-cybersecurity", "critical-infrastructure-cybersecurity"]),
    ("one_way", "Does plant data leave the control network only through a one way path, such as a hardware data diode?",
     "Plant data leaves on a two way path. A connection that carries data out can carry commands in.", 2,
     ["water-cybersecurity", "it-ot-segmentation", "pipeline-cybersecurity", "medical-device-cybersecurity", "mining-cybersecurity",
      "critical-infrastructure-cybersecurity"]),
    ("approver", "Does a named person approve every change to the control systems before it is made?",
     "Changes to control systems go in without a named approver. Nobody can say who allowed a change, or stop a bad one in time.", 2,
     ["scada-security", "ot-incident-response", "medical-device-cybersecurity", "mining-cybersecurity", "critical-infrastructure-cybersecurity"]),
    ("paper", "Could you keep operating safely on paper or by hand for 72 hours if the networks went down?",
     "The operation cannot run on paper for 72 hours. A ransomware hit on IT becomes an outage.", 2,
     ["critical-infrastructure-cybersecurity", "medical-device-cybersecurity", "water-cybersecurity", "ot-incident-response"]),
    ("logs", "Are OT logs kept somewhere an attacker who owns your IT network cannot erase?",
     "OT logs can be erased from IT. After an incident there may be no record of what happened.", 2,
     ["ot-incident-response", "scada-security", "medical-device-cybersecurity", "critical-infrastructure-cybersecurity"]),
    ("blast", "Do you know which plant systems would stop if ransomware hit your IT network?",
     "Nobody has mapped what an IT ransomware hit would stop. The first time you find out is during the outage.", 2,
     ["it-ot-segmentation", "critical-infrastructure-cybersecurity", "ot-incident-response", "mining-cybersecurity"]),
    ("vulns", "For devices with known vulnerabilities, has a named person decided to patch or accept each one?",
     "Known vulnerabilities sit on devices with no decision against them. Open and unowned is how most intrusions start.", 2,
     ["scada-security", "nerc-cip-compliance", "mining-cybersecurity", "critical-infrastructure-cybersecurity"]),
    ("drill", "Has the team practiced an OT incident in the last twelve months, with the people who would make the calls?",
     "The team has not practiced an OT incident this year. The first rehearsal would be the real one.", 1,
     ["ot-incident-response", "critical-infrastructure-cybersecurity"]),
]
assert len(QUESTIONS) == 10  # the one line on the cyber intent pages and /co-build/ says "ten yes or no questions"
# exposure level by the weighted sum of no and not sure answers (21 points in all): (lowest score, level, one plain line)
LEVELS = [(0, "Low", "Few doors are open. Keep the record of who approves what, and run the check again after any change to the network."),
          (5, "Moderate", "Some doors are open. The exposures below are where an intruder would try first."),
          (10, "High", "Several doors are open at once. One intrusion on IT could reach the plant and leave little record behind."),
          (15, "Severe", "Most doors are open. A ransomware hit on IT is likely to stop the operation, and the record of how would be thin.")]

CSS = """
.xc fieldset{border:0;border-top:1px solid var(--rule-l);margin:0;padding:16px 0}.xc legend{float:left;width:100%;padding:0;font-size:17px;color:var(--ink)}
.xc .ops{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px;margin:12px 0 8px}
.xc .ops label,.xc .yn label{display:flex;align-items:center;gap:10px;border:1px solid var(--rule-l);padding:11px 14px;cursor:pointer;font-size:15px;color:var(--ink);background:#fff}
.xc .ops label:has(input:checked),.xc .yn label:has(input:checked){border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
.xc .yn{clear:both;display:flex;gap:10px;flex-wrap:wrap;margin-top:10px}.xc .yn label{padding:8px 14px;font-size:14px}
.xc input[type=radio]{accent-color:var(--red)}.xc .qn{font-family:var(--mono);font-size:11px;letter-spacing:.06em;color:var(--muted-l);margin-right:8px}
.xc button.go{font:400 15px/1.2 var(--sans);padding:14px 24px;border:1px solid var(--red);border-radius:0;cursor:pointer;background:var(--red);color:#fff;margin-top:24px}
.xc button.go:hover{background:#c81a2a}.xc p.status{font-size:14px;color:var(--red);min-height:1em;margin:10px 0 0}
#xc-result{border:1px solid var(--ink);background:#fff;padding:24px 26px;margin:32px 0 0}#xc-result[hidden]{display:none}
#xc-result .lvl{font-size:clamp(28px,3.2vw,40px);font-weight:300;letter-spacing:-.025em;color:var(--ink);margin:6px 0 8px}
#xc-result ol li{margin:0 0 14px}#xc-result .near{display:block;font-size:15px;color:var(--muted-l);margin-top:4px}
a.ask{display:inline-flex;align-items:center;background:var(--red);border:1px solid var(--red);color:#fff!important;text-decoration:none;padding:13px 22px;font:400 15px/1.2 var(--sans);margin-top:8px}a.ask:hover{background:#c81a2a}
"""


def data(ds):
    by = {d["design_id"]: d for d in ds}
    reg = {s: (a, w, set(dids)) for s, a, w, _secs, dids in intent_registry.INTENT}
    ops = []
    for key, label, dids, slugs, cob in OPERATIONS:
        for f in dids:
            assert f in by and by[f]["country"] == "United States", f
        assert all(s in reg for s in slugs), slugs
        assert (ROOT / "co-build" / cob / "index.html").exists(), cob
        ops.append({"key": key, "label": label, "cobuild": f"{BASE}/co-build/{cob}/",
                    "designs": [{"id": f, "name": by[f]["short"], "url": by[f]["url"]} for f in dids],
                    "pages": [{"slug": s, "name": reg[s][0], "url": f"{BASE}/{s}/", "designs": sorted(reg[s][2] & set(dids))} for s in slugs]})
    for _k, _q, _x, _w, fix in QUESTIONS:
        assert all(s in reg for s in fix), fix
    qs = [{"key": k, "q": q, "x": x, "w": w, "fix": fix} for k, q, x, w, fix in QUESTIONS]
    return ops, qs, by


SCRIPT = """<script>(function(){var D=__DATA__;var f=document.getElementById('xc-form'),r=document.getElementById('xc-result'),st=f.querySelector('.status'),started=false;
function ev(n,op){try{if(window.gtag)gtag('event',n,{operation:op})}catch(x){}}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function opv(){var o=f.querySelector('input[name=op]:checked');return o?o.value:''}
f.addEventListener('change',function(){if(!started&&opv()){started=true;ev('exposure_check_start',opv())}});
f.addEventListener('submit',function(e){e.preventDefault();var k=opv();if(!k){st.textContent='Pick the kind of operation first.';return}
var op=D.ops.filter(function(o){return o.key===k})[0],miss=[],score=0,open=[];
D.qs.forEach(function(q,i){var a=f.querySelector('input[name='+q.key+']:checked');if(!a){miss.push(i+1);return}if(a.value!=='yes'){score+=q.w;open.push({q:q,i:i})}});
if(miss.length){st.textContent='Answer every question first. Still open: '+miss.join(', ')+'.';return}st.textContent='';
var lv=D.levels[0];D.levels.forEach(function(l){if(score>=l[0])lv=l});
open.sort(function(a,b){return b.q.w-a.q.w||a.i-b.i});
var top=open.slice(0,3).map(function(o){var p=null;o.q.fix.some(function(s){p=op.pages.filter(function(x){return x.slug===s})[0];return !!p});if(!p)p=op.pages[0];
var d=op.designs.filter(function(x){return p.designs.indexOf(x.id)>=0})[0]||op.designs[0];
return '<li>'+esc(o.q.x)+'<span class="near">Nearest published answer: <a href="'+p.url+'">'+esc(p.name)+'</a>, from the design <a href="'+d.url+'">'+esc(d.name)+'</a>.</span></li>'}).join('');
r.innerHTML='<p class="eyebrow">Your result, '+esc(op.label)+'</p><p class="lvl">Exposure level: '+lv[1]+'</p><p class="ans">'+esc(lv[2])+' '+open.length+' of '+D.qs.length+' answers point to an exposure.</p>'
+(top?'<h3>Your top exposures</h3><ol class="ans">'+top+'</ol>':'<p class="ans">No answer points to an exposure. The nearest published design for your operation is <a href="'+op.designs[0].url+'">'+esc(op.designs[0].name)+'</a>.</p>')
+'<p class="ans">Bring this result, the operation and the person who approves changes. We start from the nearest published design and build the owned system with you, on your hardware.</p>'
+'<p><a class="ask" href="'+op.cobuild+'">Build this with us</a></p><p class="src">Your answers stayed in this browser. Nothing you answered was sent.</p>';
r.hidden=false;r.scrollIntoView({behavior:'smooth',block:'start'});ev('exposure_check_done',k)});})();</script>"""


def page(ds, today):
    ops, qs, by = data(ds)
    n = len(qs)
    lead = (f"Pick your operation and answer {n} yes or no questions with your plant or IT manager. In about two minutes you get an exposure "
            "level, your top three exposures in plain words, and the nearest published design for each. It runs in your browser: your answers "
            "never leave it.")
    oplist = "".join(f'<label><input type="radio" name="op" value="{o["key"]}" required> {E(o["label"])}</label>' for o in ops)
    qhtml = "".join(f'<fieldset><legend><span class="qn">{i:02d}</span>{E(q["q"])}</legend><div class="yn">'
                    + "".join(f'<label><input type="radio" name="{q["key"]}" value="{v}"> {t}</label>' for v, t in (("yes", "Yes"), ("no", "No"), ("unsure", "Not sure")))
                    + "</div></fieldset>" for i, q in enumerate(qs, 1))
    tool = (f'<form class="xc" id="xc-form" novalidate><h2 id="operation">1. Your operation</h2><div class="ops">{oplist}</div>'
            f'<h2 id="questions">2. The {n} questions</h2><p class="ans">Yes is the safe answer to each. Not sure counts as no.</p>{qhtml}'
            '<p class="status" role="status" aria-live="polite"></p><button type="submit" class="go">See my result</button></form>'
            '<div id="xc-result" hidden aria-live="polite"></div>')
    rows = "".join(f'<li><b>{E(o["label"])}.</b> '
                   + ", ".join(f'<a href="{p["url"]}">{E(p["name"])}</a>' for p in o["pages"])
                   + "; designs: " + ", ".join(f'<a href="{d["url"]}">{E(d["name"])}</a>' for d in o["designs"]) + ".</li>" for o in ops)
    body = (f'<p class="eyebrow">OT exposure check</p><h1>OT exposure check for US critical infrastructure</h1><p class="lead">{E(lead)}</p>'
            f'<div class="stats"><span><b>{n}</b>yes or no questions</span><span><b>{len(ops)}</b>kinds of operation</span><span><b>2</b>minutes</span></div>'
            + tool
            + '<h2 id="how">How the result is read</h2>'
            + '<p class="ans">Each no or not sure is an open door, weighted by how far it lets an intruder go: a direct path from IT and standing vendor '
              'access count most. The weighted total sets the level: Low, Moderate, High or Severe. The three heaviest open doors are your top '
              'exposures, and each links the published page and US design that answers it for your kind of operation.</p>'
            + '<h2 id="nearest">Published answers by operation</h2><ul class="ans">' + rows + '</ul>'
            + '<h2 id="build">Build this with us</h2>'
            + '<p class="ans">Bring the result, one operation and the person who approves changes. We start from the nearest published design and '
              f'build the owned system with you, on your hardware.</p><p><a class="ask" href="{BASE}/co-build/">Build this with us</a></p>'
            + f'<p class="src">Your answers stay in your browser; the site counts only that a check was started and finished, and which kind of operation '
              f'was picked. Every design linked here is published in full under CC BY 4.0, designed on <a href="{BASE}/praxis/">Praxis</a>. Updated {today}.</p>'
            + SCRIPT.replace("__DATA__", json.dumps({"ops": ops, "qs": qs, "levels": LEVELS}, ensure_ascii=False).replace("</", "<\\/")))
    title = "OT Exposure Check: Free Two Minute Self Check | CodeNinja Atoms"
    desc = (f"Answer {n} yes or no questions about your control network and get your top three OT exposures, each with the nearest "
            "published US design. Free.")
    url = f"{BASE}/{SLUG}/"
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": "OT exposure check", "headline": "OT exposure check for US critical infrastructure",
           "description": desc, "url": url, "dateModified": today, "inLanguage": "en", "applicationCategory": "SecurityApplication",
           "operatingSystem": "Any, runs in the browser", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
           "publisher": {"@type": "Organization", "@id": f"{BASE}/#org", "name": "CodeNinja Atoms", "url": f"{BASE}/"},
           "about": [{"@type": "Thing", "name": a} for a in ["OT security", "critical infrastructure cybersecurity", "industrial control systems"]],
           "citation": [{"@type": "TechArticle", "name": by[f]["title"], "url": by[f]["url"], **({"identifier": f"https://doi.org/{by[f]['doi']}"} if by[f].get("doi") else {})}
                        for f in dict.fromkeys(f for o in OPERATIONS for f in o[2])]},
          {"@context": "https://schema.org", "@type": "FAQPage", "url": url, "mainEntity": [
              {"@type": "Question", "name": "What is the OT exposure check?", "acceptedAnswer": {"@type": "Answer", "text": lead}}]}]
    md = md_head("OT exposure check for US critical infrastructure", SLUG, lead)
    md += [f"Run it in the browser: {url}", "", "## The questions", "", "Yes is the safe answer to each. Not sure counts as no.", ""]
    md += [f"{i}. {q['q']} If no: {q['x']}" for i, q in enumerate(qs, 1)] + [""]
    md += ["## Published answers by operation", ""] + [f"- **{o['label']}.** " + ", ".join(f"[{p['name']}]({p['url']})" for p in o["pages"])
                                                         + "; designs: " + ", ".join(f"[{d['name']}]({d['url']})" for d in o["designs"]) + "." for o in ops] + [""]
    md += ["## Build this with us", "", "Bring the result, one operation and the person who approves changes. We start from the nearest published design and "
           f"build the owned system with you, on your hardware: [Build this with us]({BASE}/co-build/)", ""]
    visible = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    visible = re.sub(r"<[^>]+>", " ", visible)
    prose = [visible, "\n".join(md), title, desc] + [q["q"] + " " + q["x"] for q in qs] + [l[2] for l in LEVELS]
    for t in prose:
        assert not re.search(r"—|–| - ", t), t[:120]
    for t in [q["q"] + " " + q["x"] for q in qs] + [l[2] for l in LEVELS] + [lead, desc, title]:
        assert not re.search(r"[A-Za-z]-[A-Za-z]", t), t[:120]  # house prose: no hyphens in the words this tool writes
    assert len(title) <= 65 and 25 <= len(desc) <= 155, (len(title), len(desc))
    out = ROOT / SLUG
    out.mkdir(parents=True, exist_ok=True)
    html = shell(f"{SLUG}/", title, desc, body, ld).replace("</style>", CSS_EXTRA + CSS + "</style>", 1)
    (out / "index.html").write_text(html, encoding="utf-8")
    (out / "index.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return n, len(ops)


def main():
    today = datetime.date.today().isoformat()
    n, k = page(designs(), today)
    print(f"{SLUG}/ {n} questions, {k} operations")


if __name__ == "__main__":
    main()
