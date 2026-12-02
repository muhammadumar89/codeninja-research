"""Buyer intent pages (routine step 16j, ep64, 2 Dec 2026). One page per buyer query a Keyword Planner read shows real demand for,
answered in the query's own words and built only from published designs: their At a glance tables, model registers and cost appendices.
Each page is one entry in INTENT below, so a later week adds a query by adding one spec, never a new script.
    /predictive-maintenance-software/   "predictive maintenance software" (US, 100 to 1K a month, low competition; read 2 Dec 2026)
Every number a spec writes beside a design is checked against that design's own files before the page is written (check_numbers).
Rebuilt by site_index.py after owned_pages.py; seo.py runs last (GA4, canonical, breadcrumbs, markdown alternate, llms-full).
    python tools/intent_pages.py
"""
import re, datetime
from collections import Counter
from target_pages import designs, day, write, md_head, md_table, table, E, BASE, ROOT

RAIL, WAY, STM, SAU, FRT = ("rail-fleet-condition-monitoring-us", "wayside-detector-trending-rail-us", "steam-turbine-condition-monitoring-pakistan",
                            "plant-reliability-assessment-saudi-arabia", "fertilizer-plant-reliability-pakistan")
COBUILD = {"rail and transportation": ("rail-transport", "rail"), "energy and utilities": ("energy-and-utilities", "energy and utilities"),
           "heavy industry and construction": ("heavy-industry-and-construction", "heavy industry")}

PMS = {
    "slug": "predictive-maintenance-software",
    "query": "predictive maintenance software",
    "title": "Predictive Maintenance Software: Own It, With Designs and Costs",
    "h1": "Predictive maintenance software you own",
    "desc": ("Predictive maintenance software forecasts failures from the sensors and records you already run. "
             "Own it: five worked designs with models, compute and cost."),
    "lead": ("Predictive maintenance software reads the condition of your equipment from the sensors and systems you already run, forecasts which "
             "part is heading for failure, and drafts the work order before it fails. Owning it means the data stays inside your operation, the "
             "models are open weights on hardware you control, and a named person approves every work order."),
    "designs": [RAIL, WAY, STM, SAU, FRT],
    "cost_stat": ("$22.5K to $625K", "three year compute, priced designs"),
    "steps": [
        ("Read what you already run.", "Sensors, wayside detectors, the historian, the maintenance system and the control system are read only. "
         "The commuter fleet design reads 64 named signals on every car; the freight design trends the 29 wayside detectors the railroad already owns; "
         "both plant designs read the control system through a one way path, and nothing writes back.", [RAIL, WAY, STM, FRT]),
        ("Compute condition features at the edge.", "The module on each car executes the operator's own fault logic before anything reaches the "
         "central tier, and the yard entry portal box sends only detections, car number strings and short evidence frames over a cellular link "
         "that drops for hours.", [RAIL, WAY]),
        ("Forecast failure with time series models.", "Open weight time series models such as Chronos-2 and MOMENT-1 trend every axle, bearing and "
         "turbine channel with no training run, so the mechanical team sees days or weeks of warning before a single reading stop alarm.", [WAY, STM]),
        ("Draft the work order.", "A reasoning model on your own hardware ranks the findings into one queue and drafts the work order, diagnostic "
         "note or restart plan with its evidence attached.", [WAY, STM, FRT]),
        ("A named planner or engineer approves.", "The mechanical desk controller, the shift operator, the shift superintendent or the reliability "
         "engineer decides by name. The software advises and never acts on its own.", [RAIL, STM, FRT]),
        ("Every correction becomes a lesson.", "Every confirmation is kept with a name and a timestamp as memory the next decision reads, never as a "
         "weight update, so the system gets better for you and only for you.", [FRT]),
    ],
    "rent_own": [
        ("Where the data lives", "In the vendor's cloud, often outside your country",
         "Inside your perimeter or your country: both Pakistan plant designs run every tier on the operator's own hardware behind a one way read"),
        ("Who the model learns for", "The vendor's product, across every customer it serves",
         "You: every approval stays as memory your next decision reads"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the memory stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Hardware, support and power over three years, priced line by line in each design"),
    ],
    "money": [  # (design, owned, rented at the deepest three year commitment, on demand, what the arithmetic supports)
        (FRT, "about 572,000 (542,000 to 610,000)", "about 751,000, Mumbai region", "about 2.00 million",
         "Owning costs about three quarters of the deepest commitment (0.76) and a little over a quarter of on demand (0.29)"),
        (STM, "about 22,500 (21,600 to 23,400)", "about 22,600, UAE region", "about 60,000",
         "About the same as the deepest commitment, and a rented card outside the plant would break the one way read"),
        (WAY, "about 54,000 for the card, support and power (52,000 to 57,000); host server by quotation", "about 625,000, US East", "about 1.66 million",
         "No ratio is printed because the host server is quoted separately: it would have to cost more than about 571,000 before owning matched the deepest commitment"),
        (RAIL, "not priced: the node runs in a contractor hosted US cloud", "about 625,000, US East", "about 1.66 million",
         "The deepest commitment costs about three eighths of on demand"),
    ],
    "cards": {  # per design: what it predicts, models, compute, three year cost, who approves (each from the design's own At a glance and register)
        RAIL: ("A commuter rail fleet of 225 cars", "Faults from 64 named signals per car, ranked by severity, with analog anomaly detection and seasonal trending",
               "Mistral Large 3 675B for the work surface; Chronos-2 for analog anomalies; no training run",
               "A railway grade module on each car; one eight card node of the 141 GB GPU class in a contractor hosted US cloud",
               "About 625,000 to run the node for three years on the deepest commitment; the 225 modules by quotation",
               "A named mechanical desk controller owns every active fault in that car's territory"),
        WAY: ("A freight railroad", "Bearing, wheel and traction motor trends per axle from 29 existing wayside detectors, days or weeks before a stop alarm",
              "gpt-oss-120b for the ranked queue; Chronos-2 for per axle trend forecasting; D-FINE and PP-OCRv6 at the yard portal; no training run",
              "One 141 GB GPU card in the railroad's own data center; an NPU edge box at the four camera yard portal",
              "About 54,000 to own the central card (52,000 to 57,000), against about 625,000 to rent",
              "A named person decides every set out and every slow order; the stop alarm to the dispatcher is unchanged"),
        STM: ("A 280 MW steam turbine generator at a combined cycle plant", "Anomalies in vibration, hydrogen, winding and process telemetry, ranked into prescribed actions",
              "MOMENT-1 for zero shot anomaly detection; Granite 4.2 8B for diagnostic notes; no training run",
              "One 48 GB GPU card on ruggedised edge servers inside the plant, a PTP time card and a one way egress path; no cloud",
              "About 22,500 to own (21,600 to 23,400)",
              "A named shift operator acknowledges every alert; nothing writes to the DCS"),
        SAU: ("Desalination and treatment plants", "Availability, criticality and root causes from work orders, trip history and design documents",
              "None: the register is empty by design; availability by Monte Carlo simulation on reliability block diagrams",
              "No hardware bought; the study runs on the operator's own in country servers",
              "No hardware line: the cost is the assessment work itself",
              "A named reviewer accepts each prediction and a named engineer validates each root cause report"),
        FRT: ("An ammonia and urea complex cycled by gas supply suspensions", "Equipment at risk across restarts: historian tag forecasts, thermal cycle stress and inspections brought forward",
              "GLM 5.3 for the restart, cycle damage and turnaround agents; Chronos-2 for forecasting; BGE-M3 for cited retrieval",
              "One eight card node of the 141 GB GPU class on the operator's own in country hardware, behind a hardware data diode",
              "About 572,000 to own (542,000 to 610,000), against about 751,000 to rent",
              "The shift superintendent confirms every restart step; the reliability engineer approves the cycle damage draft"),
    },
    "costs": {  # the appendix lines, per design (Appendix A of each paper)
        RAIL: ["Eight card 141 GB GPU node, on demand in US East: 1,663,000",
               "Same node, three year compute plan, all upfront: 1,109,000",
               "Same node, three year instance plan, all upfront, the deepest in the region: 625,000",
               "The 225 onboard modules and their installation: by quotation"],
        WAY: ["One 141 GB GPU card: 39,774", "Support at 8 to 12 percent a year: 9,546 to 14,319",
              "Power for 26,280 hours at the US industrial average: 2,465", "Total: 51,785 to 56,558, typical 54,171",
              "Host server, portal edge box, four portal cameras and pilot locomotive sensing: by quotation"],
        STM: ["Inference host, one 48 GB card with its share of the server: 10,700", "PTP time reference: 1,500", "Two industrial switches: 800",
              "UPS for clean shutdown: 2,400", "Support at 8 to 12 percent a year: 3,700 to 5,500", "Power: 2,500", "Total: 21,600 to 23,400"],
        SAU: ["No hardware and no model: the cost is the assessment work, on servers the operator already runs",
              "If a later phase adds document retrieval: a server of eight 48 GB cards is about 85,000",
              "If a later phase adds a generative work surface: one node of eight 141 GB GPUs, 320,000 to 420,000"],
        FRT: ["Configured eight card node of the 141 GB class: 407,660", "Support at 8 to 12 percent a year: 97,838 to 146,758, typical 122,298",
              "Power at the B3 industrial tariff: 36,674 to 55,282, typical 41,834", "Total: 542,172 to 609,700, typical 571,792",
              "An export licence determination comes before any card is quoted"],
    },
    "faq": [
        ("What is predictive maintenance software?", None),  # None: the lead answers it
        ("Is it cheaper to own predictive maintenance software or rent it?",
         "In the published designs, owning the compute for three years costs about three quarters of the deepest rented commitment for a fertilizer "
         "complex in Pakistan (about 572,000 against 751,000 US dollars), about the same for a steam turbine plant (about 22,500 against 22,600), and "
         "for a US freight railroad the owned card costs about 54,000 against about 625,000 to rent, with the host server quoted separately."),
        ("Who approves the work orders predictive maintenance software drafts?",
         "A named person, in every published design: the mechanical desk controller for a commuter rail fleet, the person who decides every set out "
         "on a freight railroad, the shift operator at a steam turbine plant, and the shift superintendent and reliability engineer at a fertilizer complex."),
    ],
}

INTENT = [PMS]
SLUGS = [s["slug"] for s in INTENT]


def sources(f):
    """The text of a design's own files: At a glance, Appendix A, model register, README."""
    return " ".join((ROOT / f / p).read_text(encoding="utf-8") for p in ("paper/at_a_glance.md", "paper/appendix_a_cost.md", "register/models.csv", "README.md")
                    if (ROOT / f / p).exists())


def nums(s):
    return {n.replace(",", "") for n in re.findall(r"\d[\d,]*(?:\.\d+)?", s) if len(n.replace(",", "")) > 1 or n in "0123456789"}


def check_numbers(spec):
    """Every number written beside a design must appear in that design's own files (ratios and percentages included)."""
    bad = []
    for f in spec["designs"]:
        src = {n for n in nums(sources(f))}
        texts = list(spec["cards"][f]) + spec["costs"][f] + [" ".join(m[1:]) for m in spec["money"] if m[0] == f]
        for t in texts:
            for n in nums(t):
                if len(n) > 1 and n not in src and n.rstrip("0").rstrip(".") not in src:
                    bad.append((f, n, t[:60]))
    assert not bad, bad


def visible_dash_check(*texts):
    for t in texts:
        assert not re.search(r"—|–| - ", t), t[:120]


def build(spec, by, today):
    ds = [by[f] for f in spec["designs"]]
    check_numbers(spec)
    secs = Counter(d["sector"] for d in ds)
    countries = Counter(d["country"] for d in ds)
    short = lambda d: d["short"]
    a = lambda d: f'<a href="{d["url"]}">{E(short(d))}</a>'
    cite = lambda fs: " (" + ", ".join(a(by[f]) for f in fs) + ")"
    cite_md = lambda fs: " (" + ", ".join(f"[{short(by[f])}]({by[f]['url']})" for f in fs) + ")"
    cs, cl = spec["cost_stat"]
    lead = spec["lead"]
    stats = (f'<div class="stats"><span><b>{len(ds)}</b>worked designs</span><span><b>{len(secs)}</b>sectors</span>'
             f'<span><b>{len(countries)}</b>countries</span><span><b>{E(cs)}</b>{E(cl)}</span></div>')
    steps = '<ol class="ans">' + "".join(f"<li><b>{E(h)}</b> {E(t)}{cite(fs)}</li>" for h, t, fs in spec["steps"]) + "</ol>"
    ro = table(["", "Rented SaaS tool", "Owned system"], [[f"<strong>{E(x)}</strong>", E(y), E(z)] for x, y, z in spec["rent_own"]])
    money = table(["Design", "Own, three years (USD)", "Rent, deepest three year commitment", "Rent, on demand", "What the arithmetic supports"],
                  [[a(by[f]), E(o), E(r), E(od), E(w)] for f, o, r, od, w in spec["money"]])
    cards = table(["Design", "Operation", "Country", "What it predicts", "Models", "Compute", "Three year cost (USD)", "Who approves"],
                  [[a(by[f]), E(c[0]), E(by[f]["country"]), E(c[1]), E(c[2]), E(c[3]), E(c[4]), E(c[5])] for f in spec["designs"] for c in [spec["cards"][f]]])
    costs = "".join(f'<h3>{a(by[f])}</h3><ul class="ans">' + "".join(f"<li>{E(x)}</li>" for x in spec["costs"][f]) + "</ul>" for f in spec["designs"])
    cob = []
    for s in sorted(secs, key=lambda s: (s != "rail and transportation", s)):
        p, w = COBUILD[s]
        cob.append(f'<a href="{BASE}/co-build/{p}/">{E(w)}</a>')
    faq = [(q, ans or lead) for q, ans in spec["faq"]]
    body = (f'<p class="eyebrow">Predictive maintenance</p><h1>{E(spec["h1"])}</h1><p class="lead">{E(lead)}</p>{stats}'
            + '<h2 id="how">How predictive maintenance software works</h2>'
            + '<p class="ans">Every published design here follows the same six steps, from the sensor to the signed work order.</p>' + steps
            + '<h2 id="rent-or-own">Rent or own</h2>'
            + '<p class="ans">A rented tool and an owned system can watch the same bearing. They differ in where the readings go, who the model gets better for, and how the bill is built.</p>'
            + ro
            + '<p class="ans">The designs price both sides for three years, from public prices, dated and cited in each paper\'s Appendix A.</p>' + money
            + '<h2 id="designs">Worked designs</h2>'
            + f'<p class="ans">{len(ds)} published designs across {len(secs)} sectors in {len(countries)} countries. Each is one real operation, described by class, '
              'with its object model, model register and cost appendix free to reuse under CC BY 4.0.</p>' + cards
            + '<h2 id="cost">What it costs</h2>'
            + '<p class="ans">The cost lines from each design\'s Appendix A, in US dollars over three years. Lines sold only by written quotation are named and left out of the totals.</p>'
            + costs
            + '<h2 id="build">Build this with us</h2>'
            + f'<p class="ans">Bring your fleet or your plant and we design and build its predictive maintenance software with you, on your hardware: '
              f'<a href="{BASE}/co-build/rail-transport/">Build this with us</a> for rail, or build it with us for {" or ".join(cob[1:])} plants. '
              f'Predictive maintenance is one part of <a href="{BASE}/industrial-ai/">industrial AI</a>.</p>'
            + f'<p class="src">Built from the published designs only: each paper\'s At a glance table, model register and Appendix A. Designed on '
              f'<a href="{BASE}/praxis/">Praxis</a>; object models load into <a href="{BASE}/hyper-ontology/">Hyper Ontology</a>. Updated {day(today)}.</p>')
    url = f"{BASE}/{spec['slug']}/"
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": spec["title"], "headline": spec["h1"], "description": spec["desc"], "url": url,
           "dateModified": today, "inLanguage": "en", "license": "https://creativecommons.org/licenses/by/4.0/",
           "publisher": {"@type": "Organization", "@id": f"{BASE}/#org", "name": "CodeNinja Atoms", "url": f"{BASE}/"},
           "about": [{"@type": "Thing", "name": spec["query"]}, {"@type": "Thing", "name": "predictive maintenance"}, {"@type": "Thing", "name": "industrial AI"}],
           "citation": [{"@type": "TechArticle", "name": d["title"], "url": d["url"], **({"identifier": f"https://doi.org/{d['doi']}"} if d.get("doi") else {})} for d in ds]},
          {"@context": "https://schema.org", "@type": "FAQPage", "url": url,
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in faq]}]
    md = md_head(spec["h1"], spec["slug"], lead)
    md += [f"{len(ds)} worked designs · {len(secs)} sectors · {len(countries)} countries · {cs} {cl}", ""]
    md += ["## How predictive maintenance software works", ""] + [f"{i}. **{h}** {t}{cite_md(fs)}" for i, (h, t, fs) in enumerate(spec["steps"], 1)] + [""]
    md += ["## Rent or own", ""] + md_table(["", "Rented SaaS tool", "Owned system"], [list(r) for r in spec["rent_own"]]) + [""]
    md += md_table(["Design", "Own, three years (USD)", "Rent, deepest three year commitment", "Rent, on demand", "What the arithmetic supports"],
                   [[f"[{short(by[f])}]({by[f]['url']})", o, r, od, w] for f, o, r, od, w in spec["money"]]) + [""]
    md += ["## Worked designs", ""] + md_table(["Design", "Operation", "Country", "What it predicts", "Models", "Compute", "Three year cost (USD)", "Who approves"],
                                                [[f"[{short(by[f])}]({by[f]['url']})", c[0], by[f]["country"], *c[1:]] for f in spec["designs"] for c in [spec["cards"][f]]]) + [""]
    md += ["## What it costs", ""]
    for f in spec["designs"]:
        md += [f"### [{short(by[f])}]({by[f]['url']})", ""] + [f"- {x}" for x in spec["costs"][f]] + [""]
    md += ["## Build this with us", "", f"[Build this with us]({BASE}/co-build/rail-transport/) for rail, or build it with us for "
           + " or ".join(f"[{COBUILD[s][1]}]({BASE}/co-build/{COBUILD[s][0]}/)" for s in sorted(secs) if s != "rail and transportation")
           + f" plants. Predictive maintenance is one part of [industrial AI]({BASE}/industrial-ai/).", ""]
    md += ["## Questions", ""] + [x for q, t in faq for x in (f"**{q}** {t}", "")]
    visible = re.sub(r"<[^>]+>", " ", body)
    visible_dash_check(visible, "\n".join(md), spec["title"], spec["desc"])
    assert len(spec["title"]) <= 65 and len(spec["desc"]) <= 155, (len(spec["title"]), len(spec["desc"]))
    write(spec["slug"], spec["title"], spec["desc"], body, ld, md)
    return len(ds)


def main():
    by = {d["design_id"]: d for d in designs()}
    today = datetime.date.today().isoformat()
    for spec in INTENT:
        print(f"{spec['slug']}/ {build(spec, by, today)} designs")


if __name__ == "__main__":
    main()
