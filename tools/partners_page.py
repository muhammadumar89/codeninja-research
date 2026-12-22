"""US consulting partner page (ep78, 16 Dec 2026; approved move partners-page).
    /partners/   what a boutique OT, data or automation consulting firm brings, what CodeNinja Atoms brings, how a co built engagement
                 runs with a named approver, three worked US designs as proof, and one ask to /co-build/
Built only from published data: dataset/designs.jsonl (through target_pages.designs) for the counts and the three proof designs, whose
object and model counts and human_loop lines are read from the dataset row, never typed here. Linked from /co-build/ (co_build.py) and
the Company column of the footer (brand.footer_links).
ep79 (17 Dec 2026; approved move 02c08691): a security systems integrator track, inserted between the proof table and the ask, for US
integrators of CCTV, access control and OT security; its three proof pages and their one line descriptions are read from
intent_registry.py, never typed here. Everything else on the page is byte identical to ep78.
ep81 (19 Dec 2026; approved move): a private equity operating partner track after the integrator track: owned AI as portfolio value
creation across a US industrial portfolio; its four proof designs' three year owned cost and approver are read from the dataset row
(costs, human_loop), never typed here. Everything above it is byte identical to ep80.
ep84 (22 Dec 2026; approved move, goal inquiries, shape channel): a fractional CIO, CTO and CISO track after the private equity track, for
US fractional and interim technology and security leaders who advise PE owned and mid market industrial companies; its first step is the
free OT exposure check (/ot-exposure-check/, exposure_check.py), whose question count is read from exposure_check.QUESTIONS. Everything
above it is byte identical to ep81.
    python tools/partners_page.py
"""
import datetime
import re
from target_pages import designs, write, ld_pair, md_head, md_table, table, E, BASE
import intent_registry
import exposure_check

SLUG = "partners"
# one worked US design per kind of firm, in the order the lead names them: OT, data, automation
PROOF = [("OT security and controls firms", "ot-security-cip-evidence-us"),
         ("Data and integration firms", "water-utility-ontology-us"),
         ("Automation and manufacturing systems firms", "factory-ontology-rebuild-depot-us")]
# security systems integrator track (ep79): the three cyber intent pages it points to, in this order
SECURITY = ["scada-security", "water-cybersecurity", "ot-incident-response"]
# private equity operating partner track (ep81): one published US design per kind of portfolio company, in this order
PE_PROOF = ["water-utility-ontology-us", "factory-ontology-rebuild-depot-us", "carrier-exceptions-us", "tailings-monitoring-us"]


def owned_cost(d):
    """The design's own three year owned line from Appendix A, as 'About typical (low to high)'."""
    v = next(c["three_year_usd"] for c in d["costs"] if c["line"].startswith("Owned"))
    m = re.match(r"(.+), typical (.+)", v)
    return f"About {m.group(2)} ({m.group(1)})" if m else v


def page(ds, today):
    by = {d["design_id"]: d for d in ds}
    us = [d for d in ds if d["country"] == "United States"]
    proof = [(k, by[s]) for k, s in PROOF]
    assert all(d["country"] == "United States" for _k, d in proof)
    n, nus = len(ds), len(us)
    nsec = len({d["sector"] for d in us})
    cta = f'<a href="{BASE}/co-build/">Build this with us</a>'
    answer = ("A boutique OT, data or automation consulting firm brings the client and its plant data. CodeNinja Atoms brings the published "
              "designs, their object models and Praxis, and the two build one owned system together, with a named person at the client approving every action.")
    firm = [("The client", "One plant, utility, depot or network you already serve, and the outcome the client wants from it."),
            ("The plant data", "Access to the systems that already hold the records: control systems, historians, maintenance, inventory and test records."),
            ("Engineers who know the site", "People who can say what an alarm means on that site and where each number comes from."),
            ("The named approver", "The person at the client who will approve every action the system drafts, named by role before anything is built.")]
    ours = [("Published designs", f"{n} reference architectures, {nus} of them in the United States across {nsec} sectors, each with its sources, "
                                  "models, compute and three year cost, free to reuse under CC BY 4.0."),
            ("Object models", "Every design ships its operation as typed objects and links in the hyper-ontology/1 package format, ready to load "
                              "into Hyper Ontology over the client's own systems."),
            ("Praxis", "The platform every design is reasoned on: sources, object model, open weight models, compute and cost, argued number by number.")]
    steps = [("The partner names one operation and one approver.", "One operation, one outcome, and the person who will sign for every action."),
             ("Start from the nearest published design.", "Its object model, model register and three year cost are the first draft, and the "
                                                          "partner's engineers argue with it line by line."),
             ("Design on Praxis against the client's own systems.", "Sources, object model, models and compute are reasoned on Praxis and "
                                                                    "checked against the plant data the partner brings."),
             ("Build inside the client's boundary.", "The system runs on hardware the client owns, reading the systems already running; the "
                                                     "partner leads the work on site."),
             ("The named approver decides.", "Agents draft; the named person approves or declines every action, and every decision is kept as "
                                            "the record the client owns."),
             ("Published or private.", "The finished design is published with the operator removed, under CC BY 4.0, or stays private, as the client decides.")]
    hl = lambda d: d["human_loop"][:1].upper() + d["human_loop"][1:] + "."
    rows = [[E(k), f'<a href="{d["url"]}">{E(d["short"])}</a>', E(d["sector"][:1].upper() + d["sector"][1:]),
             E(f'{d["n_objects"]} objects, {d["n_models"]} models'), E(hl(d))] for k, d in proof]
    grid = lambda xs: '<ul class="ans">' + "".join(f"<li><b>{E(a)}.</b> {E(b)}</li>" for a, b in xs) + "</ul>"
    reg = {s: (a, w) for s, a, w, _x, _y in intent_registry.INTENT}
    sec_pages = [(s, *reg[s]) for s in SECURITY]
    integ = [("The client site", "The plants, stations, utilities and campuses you already secure, and the client's trust to work inside them."),
             ("The cameras and controllers", "The CCTV, access control and OT security equipment you installed and maintain, and the records it already keeps."),
             ("Technicians on site", "People who know where each camera, panel and controller sits and who can work inside the client's boundary."),
             ("The named approver", "The person at the client who will approve every action the system drafts, named by role before anything is built.")]
    integ_ours = [("The cyber designs", "Published US designs for SCADA security, water cybersecurity and OT incident response, each with its "
                                       "sources, models, compute, three year cost and who approves."),
                  ("Object models", "Every device, alarm, case and approval as typed objects in the hyper-ontology/1 package format, ready to load "
                                    "into Hyper Ontology over the client's own systems."),
                  ("Praxis", "The platform every design is reasoned on, so the client's own site is designed the same way, number by number.")]
    integ_ask = ("Bring one client site, its cameras and controllers, and the person who approves. We start from the nearest published cyber "
                 "design and build it with your team.")
    integrators = ('<h2 id="integrators">Security systems integrators</h2>'
                   + '<p class="ans">A US integrator of CCTV, access control and OT security brings the client site and the equipment on it. '
                     'CodeNinja Atoms brings the cyber designs, their object models and Praxis.</p>'
                   + '<h3>What your firm brings</h3>' + grid(integ)
                   + '<h3>What CodeNinja Atoms brings</h3>' + grid(integ_ours)
                   + '<h3>Proof</h3><ul class="ans">' + "".join(f'<li><a href="{BASE}/{sl}/">{E(a)}</a>: {E(w)}.</li>' for sl, a, w in sec_pages) + "</ul>"
                   + f'<p class="ans">{E(integ_ask)} {cta}</p>')
    pe_lead = ("Owned AI as portfolio value creation: an operating partner at a private equity firm with US industrial companies brings the "
               "portfolio and the first operation, and CodeNinja Atoms brings the published designs, their object models and Praxis. Each "
               "company ends up owning its system, its object model and its memory, priced as hardware, support and power over three years.")
    pe_firm = [("The portfolio", "The US industrial companies in the fund, from plants and utilities to depots, carriers and mines, and the order they go in."),
               ("The first operation", "One operation in one portfolio company, the outcome it is held to, and access to the systems that keep its records."),
               ("A named approver per company", "The person at each company who will approve every action the system drafts, named by role before anything is built.")]
    pe_ours = [("Published US designs", f"{nus} reference architectures in the United States across {nsec} sectors, each with its sources, models, "
                                        "compute, three year cost and who approves."),
               ("One pattern across the portfolio", "The same object model format, hyper-ontology/1, and the same platform, Praxis, for every "
                                                    "company, so each build starts from the published designs and the builds before it."),
               ("Owned, not rented", "Every design runs on hardware the company controls, on open weight models, so the system and what it "
                                     "learned stay with the company.")]
    pe_rows = [(by[s]["sector"][:1].upper() + by[s]["sector"][1:], by[s], owned_cost(by[s]), hl(by[s])) for s in PE_PROOF]
    assert all(d["country"] == "United States" for _s, d, _c, _h in pe_rows)
    pe_ask = ("Tell us how many US industrial companies are in your portfolio and which operation goes first, with its approver. We start "
              "from the nearest published design, build the first company's system with its team, and carry the pattern to the next.")
    private_equity = ('<h2 id="private-equity">Private equity operating partners</h2>'
                      + f'<p class="ans">{E(pe_lead)}</p>'
                      + '<h3>What the operating partner brings</h3>' + grid(pe_firm)
                      + '<h3>What CodeNinja Atoms brings</h3>' + grid(pe_ours)
                      + '<h3>Proof across a US industrial portfolio</h3>'
                      + '<p class="ans">One published US design per kind of portfolio company, with its three year cost to own from its own Appendix A.</p>'
                      + table(["Sector", "Design", "Three year cost to own (USD)", "Who approves"],
                              [[E(sec), f'<a href="{d["url"]}">{E(d["short"])}</a>', E(c), E(h)] for sec, d, c, h in pe_rows])
                      + f'<p class="ans">{E(pe_ask)} {cta}</p>')
    xk, xa = intent_registry.EXPOSURE_CHECK
    nq = len(exposure_check.QUESTIONS)
    fr_lead = ("A US fractional or interim CIO, CTO or CISO who advises private equity owned and mid market industrial companies brings the "
               "client's trust, the risk read and a seat with the board. CodeNinja Atoms brings the published designs, their object models and "
               "Praxis, and a first step you can take with the client in two minutes.")
    fr_firm = [("The client's trust", "You already sit inside the company's decisions, often for several companies at once, and its team acts when you name a risk."),
               ("The risk read", "You know which plant, network or vendor worries the owners, and which systems the business cannot run without."),
               ("Board access", "You report to the owner or the board, so the decision to own a system reaches the people who sign for it."),
               ("The named approver", "The person at the client who will approve every action the system drafts, named by role before anything is built.")]
    fr_ours = [("A free first read", f"The OT exposure check: {nq} yes or no questions you answer with the plant or IT manager, in the browser, "
                                     "with the top three exposures and the nearest published design for each."),
               ("Published US designs", f"{nus} reference architectures in the United States across {nsec} sectors, each with its sources, models, "
                                        "compute, three year cost and who approves."),
               ("Owned by the client", "Every design runs on hardware the company controls, on open weight models, so the system and its record "
                                       "stay with the company after your engagement ends.")]
    fr_steps = [("Run the OT exposure check with the client.", "Pick the operation, answer the questions with the plant or IT manager, and read "
                                                               "the top three exposures together."),
                ("Open the nearest published design.", "Each exposure links the published design or page that answers it, with its object "
                                                       "model, models and three year cost."),
                ("Co build from that design.", "Bring the operation and its approver; we build the system with the client's team, on the client's hardware.")]
    fr_ask = ("Run the check with one client, then bring the result, the operation and its approver. We start from the nearest published "
              "design and build it with you.")
    fractional = ('<h2 id="fractional">Fractional CIOs, CTOs and CISOs</h2>'
                  + f'<p class="ans">{E(fr_lead)}</p>'
                  + '<h3>What you bring</h3>' + grid(fr_firm)
                  + '<h3>What CodeNinja Atoms brings</h3>' + grid(fr_ours)
                  + '<h3>The first step</h3>'
                  + '<ol class="ans">' + "".join(f"<li><b>{E(a)}</b> {E(b)}</li>" for a, b in fr_steps) + "</ol>"
                  + f'<p class="ans"><a href="{BASE}/{xk}/">{E(xa)}</a>. {E(fr_ask)} {cta}</p>')
    body = (f'<p class="eyebrow">Consulting partners</p><h1>Consulting partners for physical AI in the United States</h1><p class="lead">{E(answer)}</p>'
            f'<div class="stats"><span><b>{nus}</b>published US designs</span><span><b>{nsec}</b>US sectors</span><span><b>{n}</b>designs in all</span></div>'
            + '<h2 id="you">What your firm brings</h2>' + grid(firm)
            + '<h2 id="us">What CodeNinja Atoms brings</h2>' + grid(ours)
            + '<h2 id="how">How a co built engagement runs</h2>'
            + '<ol class="ans">' + "".join(f"<li><b>{E(a)}</b> {E(b)}</li>" for a, b in steps) + "</ol>"
            + '<h2 id="proof">Three worked US designs</h2>'
            + '<p class="ans">One published design for each kind of firm, with the person who approves written into it.</p>'
            + table(["For", "Design", "Sector", "Object model", "Who approves"], rows)
            + integrators
            + private_equity
            + fractional
            + '<h2 id="build">Build this with us</h2>'
            + '<p class="ans">Bring one client operation and its approver. We start from the nearest published design and build it with your team.</p>'
            + f'<p class="ans" style="font-size:20px">{cta}</p>'
            + f'<p class="src">Built from the published designs only: <a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">the dataset</a>. '
              f'Designed on <a href="{BASE}/praxis/">Praxis</a>; object models load into <a href="{BASE}/hyper-ontology/">Hyper Ontology</a>. Updated {today}.</p>')
    title = "Consulting Partners for Physical AI | CodeNinja Atoms"
    desc = ("Consulting partners bring the client and its plant data; CodeNinja Atoms brings published designs, object models and Praxis. "
            "Build it together.")
    ld = ld_pair(SLUG, "Consulting partners for physical AI in the United States", desc, today,
                 ["consulting partners", "physical AI", "industrial AI"],
                 "What does a consulting partner bring, and what does CodeNinja Atoms bring?", answer, [d for _k, d in proof])
    md = md_head("Consulting partners for physical AI in the United States", SLUG, answer)
    md += ["## What your firm brings", ""] + [f"- **{a}.** {b}" for a, b in firm] + [""]
    md += ["## What CodeNinja Atoms brings", ""] + [f"- **{a}.** {b}" for a, b in ours] + [""]
    md += ["## How a co built engagement runs", ""] + [f"{i}. **{a}** {b}" for i, (a, b) in enumerate(steps, 1)] + [""]
    md += ["## Three worked US designs", ""] + md_table(["For", "Design", "Sector", "Object model", "Who approves"],
          [[k, f"[{d['short']}]({d['url']})", d["sector"], f'{d["n_objects"]} objects, {d["n_models"]} models', hl(d)] for k, d in proof]) + [""]
    md += ["## Security systems integrators", "", "A US integrator of CCTV, access control and OT security brings the client site and the equipment on it. "
           "CodeNinja Atoms brings the cyber designs, their object models and Praxis.", "",
           "### What your firm brings", ""] + [f"- **{a}.** {b}" for a, b in integ] + [""]
    md += ["### What CodeNinja Atoms brings", ""] + [f"- **{a}.** {b}" for a, b in integ_ours] + [""]
    md += ["### Proof", ""] + [f"- [{a}]({BASE}/{sl}/): {w}." for sl, a, w in sec_pages] + [""]
    md += [f"{integ_ask} [Build this with us]({BASE}/co-build/)", ""]
    md += ["## Private equity operating partners", "", pe_lead, "", "### What the operating partner brings", ""] + [f"- **{a}.** {b}" for a, b in pe_firm] + [""]
    md += ["### What CodeNinja Atoms brings", ""] + [f"- **{a}.** {b}" for a, b in pe_ours] + [""]
    md += ["### Proof across a US industrial portfolio", "", "One published US design per kind of portfolio company, with its three year cost to own from its own Appendix A.", ""]
    md += md_table(["Sector", "Design", "Three year cost to own (USD)", "Who approves"], [[sec, f"[{d['short']}]({d['url']})", c, h] for sec, d, c, h in pe_rows]) + [""]
    md += [f"{pe_ask} [Build this with us]({BASE}/co-build/)", ""]
    md += ["## Fractional CIOs, CTOs and CISOs", "", fr_lead, "", "### What you bring", ""] + [f"- **{a}.** {b}" for a, b in fr_firm] + [""]
    md += ["### What CodeNinja Atoms brings", ""] + [f"- **{a}.** {b}" for a, b in fr_ours] + [""]
    md += ["### The first step", ""] + [f"{i}. **{a}** {b}" for i, (a, b) in enumerate(fr_steps, 1)] + [""]
    md += [f"[{xa}]({BASE}/{xk}/). {fr_ask} [Build this with us]({BASE}/co-build/)", ""]
    md += ["## Build this with us", "", "Bring one client operation and its approver. We start from the nearest published design and build it with your team.", "",
           f"[Build this with us]({BASE}/co-build/)"]
    visible = re.sub(r"<[^>]+>", " ", body)
    for t in (visible, "\n".join(md), title, desc):
        assert not re.search(r"—|–| - ", t), t[:120]
    assert len(title) <= 65 and len(desc) <= 155, (len(title), len(desc))
    write(SLUG, title, desc, body, ld, md)
    return nus


def main():
    ds = designs()
    today = datetime.date.today().isoformat()
    print(f"{SLUG}/ {page(ds, today)} US designs")


if __name__ == "__main__":
    main()
