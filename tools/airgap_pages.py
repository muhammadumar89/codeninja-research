"""Air gapped AI page (ep71, 9 Dec 2026; rd_moves move|air-gapped-ai-page|2026-12, approved by Umar 8 Dec).
    /air-gapped-ai/   how CodeNinja Atoms runs AI inside an air gapped operation, with every published design that specifies it
Built only from published data: dataset/designs.jsonl (through target_pages.designs) for the table, dataset/fulltext.jsonl to
decide which designs specify an air gapped deployment (a design that says "no air gap" is left out). The how-it-works lines say
only what those designs publish: weights and artefacts enter through an air gapped registry, nodes keep the last promoted version,
nothing updates from the public internet, a named person approves.
    python tools/airgap_pages.py
"""
import datetime
import json
import re
from collections import Counter
from target_pages import designs, write, ld_pair, md_head, md_table, table, E, BASE, ROOT
from country_pages import one_line

SLUG = "air-gapped-ai"
AG = re.compile(r"air[ -]?gap", re.I)
NO = re.compile(r"no air[ -]?gap", re.I)


def airgapped_ids():
    ids = set()
    for line in open(ROOT / "dataset" / "fulltext.jsonl"):
        d = json.loads(line)
        t = d.get("text", "")
        if AG.search(t) and not NO.search(t):
            ids.add(d["design_id"])
    return ids


def page(ds, today):
    ids = airgapped_ids()
    ag = [d for d in ds if d["design_id"] in ids]
    n = len(ag)
    secs = Counter(d["sector"] for d in ag)
    ctry = Counter(d["country"] for d in ag)
    cta = f'<a href="{BASE}/co-build/">Build this with us</a>'
    answer = ("Air gapped AI runs entirely inside the operation's own boundary, with no link to the public internet. "
              "The models, the data and every update stay on site, and a named person approves each change before it reaches a machine.")
    how = [("What stays inside.", "Camera frames, sensor readings, records and the model weights all stay on the operator's own hardware. "
                                  "No third party model service is called."),
           ("How models are updated without a network.", "New weights and software enter only through an air gapped artefact and model registry, "
                                                         "signed and checked before anything is promoted. Nothing updates from the public internet."),
           ("What happens when an update fails.", "The registry keeps the last promoted version, so every node keeps running "
                                                   "the model it already trusts while the new one is checked."),
           ("Who approves.", "Agents read the plant's own systems and draft the next step. "
                             "A named person approves every update and every action before anything changes on site.")]
    rows = [[f'<a href="{d["canonical_url"]}">{E(d["title"])}</a>', E(d["sector"][:1].upper() + d["sector"][1:]), E(d["country"]), E(one_line(d))] for d in ag]
    body = (f'<p class="eyebrow">Air gapped AI</p><h1>Air gapped AI for physical operations</h1><p class="lead">{E(answer)}</p>'
            f'<p class="ans" style="font-size:20px">{cta}</p>'
            f'<div class="stats"><span><b>{n}</b>published designs</span><span><b>{len(secs)}</b>sectors</span><span><b>{len(ctry)}</b>countries</span></div>'
            + '<h2 id="how">How CodeNinja Atoms runs AI inside an air gap</h2>'
            + '<ul class="ans">' + "".join(f"<li><b>{a}</b> {b}</li>" for a, b in how) + "</ul>"
            + '<p class="ans">Imagine a sealed room with one guarded door. Everything the AI needs lives inside the room; a new model comes in only through the door, is checked there, and is let in only when a named person says yes.</p>'
            + '<h2 id="designs">Published designs that run air gapped</h2>'
            + '<p class="ans">Every published reference architecture that specifies an air gapped deployment, newest first. Open one to read what it senses, the models it runs, the hardware and the three year cost.</p>'
            + table(["Design", "Sector", "Country", "What it does"], rows)
            + '<h2 id="build">Build this with us</h2>'
            + '<p class="ans">Bring one operation that cannot touch the internet. CodeNinja Atoms designs the system with your team, inside your boundary, and you own what we build.</p>'
            + f'<p class="ans" style="font-size:20px">{cta} · <a href="{BASE}/">Sovereign AI</a> · <a href="{BASE}/physical-ai/">Physical AI</a></p>'
            + f'<p class="src">Built from the published designs only: <a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">the dataset</a>. Updated {today}.</p>')
    title = "Air Gapped AI for Physical Operations | CodeNinja Atoms"
    desc = "Air gapped AI for plants and fleets: models, data and updates stay inside your boundary, and a named person approves every change."
    ld = ld_pair(SLUG, "Air gapped AI for physical operations", desc, today, ["air gapped AI", "sovereign AI", "physical AI", "industrial AI"],
                 "What is air gapped AI and how does CodeNinja Atoms run it?", answer, ag)
    md = md_head("Air gapped AI for physical operations", SLUG, answer)
    md += [f"[Build this with us]({BASE}/co-build/)", "", "## How CodeNinja Atoms runs AI inside an air gap", ""] + [f"- **{a}** {b}" for a, b in how] + [""]
    md += ["## Published designs that run air gapped", ""] + md_table(["Design", "Sector", "Country", "What it does"],
          [[f"[{d['title']}]({d['canonical_url']})", d["sector"], d["country"], one_line(d)] for d in ag]) + [""]
    md += ["## Build this with us", "", "Bring one operation that cannot touch the internet. CodeNinja Atoms designs the system with your team, inside your boundary, and you own what we build.", "",
           f"[Build this with us]({BASE}/co-build/) · [Sovereign AI]({BASE}/) · [Physical AI]({BASE}/physical-ai/)"]
    write(SLUG, title, desc, body, ld, md)
    return [d["title"] for d in ag]


def main():
    ds = designs()
    today = datetime.date.today().isoformat()
    print(f"{SLUG}/ {len(page(ds, today))} designs")


if __name__ == "__main__":
    main()
