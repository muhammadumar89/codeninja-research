"""US consulting partner page (ep78, 16 Dec 2026; approved move partners-page).
    /partners/   what a boutique OT, data or automation consulting firm brings, what CodeNinja Atoms brings, how a co built engagement
                 runs with a named approver, three worked US designs as proof, and one ask to /co-build/
Built only from published data: dataset/designs.jsonl (through target_pages.designs) for the counts and the three proof designs, whose
object and model counts and human_loop lines are read from the dataset row, never typed here. Linked from /co-build/ (co_build.py) and
the Company column of the footer (brand.footer_links).
    python tools/partners_page.py
"""
import datetime
import re
from target_pages import designs, write, ld_pair, md_head, md_table, table, E, BASE

SLUG = "partners"
# one worked US design per kind of firm, in the order the lead names them: OT, data, automation
PROOF = [("OT security and controls firms", "ot-security-cip-evidence-us"),
         ("Data and integration firms", "water-utility-ontology-us"),
         ("Automation and manufacturing systems firms", "factory-ontology-rebuild-depot-us")]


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
    body = (f'<p class="eyebrow">Consulting partners</p><h1>Consulting partners for physical AI in the United States</h1><p class="lead">{E(answer)}</p>'
            f'<div class="stats"><span><b>{nus}</b>published US designs</span><span><b>{nsec}</b>US sectors</span><span><b>{n}</b>designs in all</span></div>'
            + '<h2 id="you">What your firm brings</h2>' + grid(firm)
            + '<h2 id="us">What CodeNinja Atoms brings</h2>' + grid(ours)
            + '<h2 id="how">How a co built engagement runs</h2>'
            + '<ol class="ans">' + "".join(f"<li><b>{E(a)}</b> {E(b)}</li>" for a, b in steps) + "</ol>"
            + '<h2 id="proof">Three worked US designs</h2>'
            + '<p class="ans">One published design for each kind of firm, with the person who approves written into it.</p>'
            + table(["For", "Design", "Sector", "Object model", "Who approves"], rows)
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
