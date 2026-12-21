"""Locked Google target pages (Umar, 17 Oct 2026; task step 16e). Two pages, each titled in the exact
search term and built ONLY from published data (dataset/*.jsonl, each design's objects.json and its
At a glance table), so every new design joins both the day site_index.py runs:
    /sovereign-ai-reference-architectures/   every design as a sovereign reference architecture
    /industrial-ontology-examples/           every published object model, browsable, with downloads
    (and since then: industrial AI reference architecture, physical AI system design, self-improving AI system,
     and /industrial-data-ontology/, what the published object models hold, kind by kind; 3 Nov 2026;
     and /sovereign-ai-architecture/, the layers, patterns and worked designs of the architecture itself; 4 Nov 2026)
    python tools/target_pages.py        # site_index.py runs it before main(); seo.py runs last
"""
import json, re, datetime
from collections import Counter
from pathlib import Path
import brand
from sector_pages import an, load, shell, table, link, md_inline, plain, stop, E, BASE, COMPUTE, COST, CSS as _CSS

ROOT = Path(__file__).resolve().parent.parent
SOV, ONT = "sovereign-ai-reference-architectures", "industrial-ontology-examples"
# Three stepping-stone terms locked by Umar on 25 Oct 2026, each a page titled in the exact term, built from the same published data
IND, PHY, RSI = "industrial-ai-reference-architecture", "physical-ai-system-design", "self-improving-ai-system"
# A stepping stone toward the owned keyword "ontologies" (episode 35, 3 Nov 2026), beside industrial ontology examples, never replacing it
DAT = "industrial-data-ontology"
# The locked term "sovereign AI architecture" (4 Nov 2026): its own page, linked to and from /sovereign-ai-reference-architectures/ only through the
# footer Collections row (keep rule on the frozen pages); deliberately not in COLLECTIONS, so the frozen pages' See also lines stay as they are
ARC = "sovereign-ai-architecture"
COLLECTIONS = [(SOV, "sovereign AI reference architectures"), (ONT, "industrial ontology examples"),
               (IND, "industrial AI reference architecture"), (PHY, "physical AI system design"), (RSI, "self-improving AI system"),
               (DAT, "industrial data ontology")]
# the collection itself as a citable Zenodo dataset record (published 21 Oct 2026 under the 20 Oct ruling; a snapshot, the page stays the living version)
SOV_DOI = "10.5281/zenodo.23527131"
CSS_EXTRA = """
.doc details{border-top:1px solid var(--rule-l);padding:14px 0}.doc details summary{cursor:pointer;color:var(--ink);font-size:18px}
.doc .stats{display:flex;flex-wrap:wrap;gap:12px 40px;margin:28px 0 8px;font-family:var(--mono);font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted-l)}
.doc .stats b{display:block;font-family:var(--sans,inherit);font-size:34px;font-weight:300;letter-spacing:-.02em;color:var(--ink);text-transform:none}
"""


def designs():
    by = load()
    ds = [d for sec in by.values() for d in sec]
    return sorted(ds, key=lambda d: (d.get("published", ""), d["design_id"]), reverse=True)


def first(rows, keys):
    for k in keys:
        if k in rows:
            return k, rows[k]
    return "", ""


def others(me):
    """Links to the other collection pages, for the src paragraph of each one (every page links every other)."""
    return ", ".join(f'<a href="{BASE}/{p}/">{E(t)}</a>' for p, t in COLLECTIONS if p != me)


def others_md(me):
    return ", ".join(f"[{t}]({BASE}/{p}/)" for p, t in COLLECTIONS if p != me)


def the(c):
    return f"the {c}" if c == "United States" else c


def sentence(s):
    """The first sentence of a published summary, plain text."""
    s = plain(s or "").strip()
    return re.split(r"(?<=[.!?])\s", s, maxsplit=1)[0] if s else ""


def day(iso):
    try:
        return datetime.date.fromisoformat(iso).strftime("%-d %b %Y")
    except (TypeError, ValueError):
        return iso or ""


def write(path, title, desc, body, ld, md):
    assert 25 <= len(desc) <= 160, (path, len(desc))  # Bing's limits on the meta description (21 Oct 2026)
    out = ROOT / path
    out.mkdir(parents=True, exist_ok=True)
    html = shell(f"{path}/", title, desc, body, ld).replace("</style>", CSS_EXTRA + "</style>", 1)
    if path == "sovereign-ai-reference-architectures":  # ep39 7 Nov 2026: the ep37 pre-committed revert after 2, 11, 9, absent; the term's page no longer links its near-namesake
        html = html.replace(f'<li><a href="{BASE}/sovereign-ai-architecture/">Sovereign AI architecture</a></li>', "", 1)
    (out / "index.html").write_text(html, encoding="utf-8")
    (out / "index.md").write_text("\n".join(md) + "\n", encoding="utf-8")


NUMW = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six"}

PATTERNS = [  # (pattern, what it is, test on the design's own At a glance compute text); first match wins
    ("Frontier reasoning node", "eight 141 GB HBM-class GPUs holding an open-weight frontier model at FP8, owned or hosted in the country",
     lambda c: "141 GB" in c),
    ("80 GB GPU server", "80 GB HBM-class GPUs, from one card on a site server to an eight-card node, holding an open-weight model at INT4; owned at the site or in the country",
     lambda c: "80 GB" in c),  # ep83 21 Dec 2026: 80 GB designs (ISR uranium, water and gas, roof and rib, ...) fell through to 'No new compute' though they buy GPUs
    ("One inference card", "48 GB PCIe inference cards, from one card to one eight-card server, at the site or in the country; no frontier model",
     lambda c: "48 GB" in c or "L40S" in c),
    ("No new compute", "the design runs on servers or software the operator already owns; nothing to buy",
     lambda c: True),
]


LAYERS = [  # bottom up, the layered stack every published design draws as its Figure 3 (pulled forward by Umar's ruling of 22 Oct 2026)
    ("Sources", "the systems of record the operation already runs, read only; they stay the system of record"),
    ("Sensing", "cameras, detectors and instruments, existing or added, sized from the streams they produce"),
    ("Adapters", "one family per kind of source, owning its contract, retries and ordering; the only way data enters"),
    ("Object model", "the operation as typed objects, properties and links (an ontology), held on infrastructure the operator controls"),
    ("Inference", "open-weight models only, placed at the edge, the site or one in-country node by latency and link loss"),
    ("Services", "what the design computes over the object model: forecasts, detections, joins, evidence"),
    ("Surfaces", "where people see the result and a named person decides; actions are written one way into the owning system"),
]


def layers(ds):
    """The layers section: what each layer is, with totals read from the published designs."""
    objs, links_, models = sum(d.get("n_objects") or 0 for d in ds), sum(d.get("n_links") or 0 for d in ds), sum(d.get("n_models") or 0 for d in ds)
    human = sum(1 for d in ds if d.get("human_loop"))
    rows = [[f"<strong>{i + 1}. {E(a)}</strong>", E(b)] for i, (a, b) in enumerate(LAYERS)]
    lead = (f"Every published design follows the same seven layers, bottom up. Across the {len(ds)} designs the object model layer holds "
            f"{objs} objects and {links_} typed links, the inference layer names {models} open-weight model choices, and {human} of {len(ds)} "
            f"designs name the person who approves each action. The sovereign boundary is what makes it sovereign: every layer runs on "
            f"hardware the operator owns or controls, in its own country, with no third-party AI service in the serving path.")
    return lead, rows


def patterns(ds):
    """Group the designs by deployment pattern, by rule from each design's own compute figure, so the table
    answers 'which sovereign AI reference architecture fits my operation' in the first screen."""
    out = []
    for name, what, test in PATTERNS:
        out.append((name, what, []))
    for d in ds:
        c = plain(first(d["rows"], COMPUTE)[1])
        for name, what, test in PATTERNS:
            if test(c):
                next(x for x in out if x[0] == name)[2].append(d)
                break
    return [x for x in out if x[2]]


def sovereign(ds, today):
    countries = Counter(d["country"] for d in ds)
    sectors = sorted({d["sector"] for d in ds})
    n = len(ds)
    answer = (f"A sovereign AI reference architecture is a complete design for running AI inside an operation on infrastructure the operator "
              f"owns or controls, in its own country, with open-weight models and no third-party AI service in the serving path. "
              f"CodeNinja Atoms has published {n} of them, for {len(sectors)} physical-world sectors in "
              + ", ".join(f"{'the ' if c == 'United States' else ''}{c} ({k})" for c, k in countries.most_common())
              + ". Each names its sources, object model, models, compute, three-year cost and the person who approves every action, "
              "and each is free to reuse under CC BY 4.0 with a DOI.")
    rows = []
    for d in ds:
        ck, cv = first(d["rows"], COMPUTE)
        kk, kv = first(d["rows"], COST)
        doi = f'<a href="https://doi.org/{E(d["doi"])}">{E(d["doi"])}</a>' if d.get("doi") else ""
        rows.append([link(d), E(d["sector"]), E(d["country"]), md_inline(cv), md_inline(kv), doi])
    contains = [("Sources joined", "the existing systems the design reads, named, with what each one holds"),
                ("Object model", "the typed objects, properties and links that make the operation an ontology, published as hyper-ontology/1 JSON"),
                ("Models", "open-weight models only, each with its licence and why it was picked"),
                ("Compute", "the hardware sized from the models' own weights, from no new hardware to a GPU node"),
                ("Three-year cost", "owning against renting, every price cited with its source and date"),
                ("Human control", "the named person who approves every action that changes the physical world")]
    body = (f'<p class="eyebrow">Sovereign AI · Reference architectures</p><h1>Sovereign AI reference architectures</h1>'
            f'<p class="lead">{E(answer)}</p>'
            f'<div class="stats"><span><b>{n}</b>published designs</span><span><b>{len(sectors)}</b>sectors</span><span><b>{len(countries)}</b>countries</span>'
            f'<span><b>{sum(d["n_objects"] for d in ds)}</b>ontology objects</span></div>'
            f'<p class="ans">Cite the collection: <a href="https://doi.org/{SOV_DOI}">{SOV_DOI}</a> (Zenodo, CC BY 4.0, the table below as CSV).</p>'
            + '<h2 id="patterns">Sovereign AI reference architecture patterns</h2>'
            + '<p class="ans">' + NUMW[len(patterns(ds))] + ' deployment patterns cover all ' + str(len(ds)) + ' published designs, grouped by rule from each design\'s own compute figure. Start from the one that matches the hardware your operation can own.</p>'
            + table(["Pattern", "What runs where", "Designs"], [[f"<strong>{E(a)}</strong> ({len(g)})", E(b), ", ".join(link(d) for d in g)] for a, b, g in patterns(ds)])
            + '<h2 id="layers">The layers of a sovereign AI reference architecture</h2>'
            + f'<p class="ans">{E(layers(ds)[0])}</p>'
            + table(["Layer", "What it holds"], layers(ds)[1])
            + f'<h2 id="all">Every published sovereign AI reference architecture</h2>'
            f'<p class="ans">Newest first. The compute and cost columns are each design\'s own At a glance figures.</p>'
            + table(["Design", "Sector", "Country", "Compute", "Three-year cost", "DOI"], rows)
            + '<h2 id="contains">What each sovereign AI reference architecture contains</h2>'
            + table(["Part", "What the design states"], [[E(a), E(b)] for a, b in contains])
            + '<h2 id="by-country">By country</h2>'
            + "".join(f'<p class="ans"><strong>{E(c)}.</strong> ' + ", ".join(link(d) for d in ds if d["country"] == c) + ".</p>" for c, _k in countries.most_common())
            + f'<p class="src">Built from the published designs only: each paper\'s At a glance table and the dataset at '
              f'<a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">Hugging Face</a>. Their object models are collected at '
              f'<a href="{BASE}/{ONT}/">industrial ontology examples</a>; questions by sector at <a href="{BASE}/sectors/">sectors</a>. '
              f'Designed on <a href="{BASE}/praxis/">Praxis</a>; object models load into <a href="{BASE}/hyper-ontology/">Hyper Ontology</a>. '
              f'The same designs read three other ways: <a href="{BASE}/{IND}/">industrial AI reference architecture</a>, '
              f'<a href="{BASE}/{PHY}/">physical AI system design</a>, <a href="{BASE}/{RSI}/">self-improving AI system</a>. '
              f'Updated {today}.</p>')  # ep35: no body link on a page held at 3 or better (keep rule); the footer carries it
    title = "Sovereign AI Reference Architectures: 18 Open Designs".replace("18", str(n))
    # Bing URL Inspection flags a meta description outside 25 to 160 characters as an error (21 Oct 2026); the term leads
    desc = f"{n} open sovereign AI reference architectures for physical operations: open-weight models, compute and three-year cost, each with a DOI."
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Sovereign AI reference architectures", "headline": "Sovereign AI reference architectures",
           "description": desc, "url": f"{BASE}/{SOV}/", "dateModified": today, "inLanguage": "en", "license": "https://creativecommons.org/licenses/by/4.0/",
           "publisher": {"@type": "Organization", "@id": f"{BASE}/#org", "name": "CodeNinja Atoms", "url": f"{BASE}/"},
           "identifier": f"https://doi.org/{SOV_DOI}", "sameAs": [f"https://doi.org/{SOV_DOI}", f"https://zenodo.org/records/{SOV_DOI.rsplit('.', 1)[1]}"],
           "about": [{"@type": "Thing", "name": "sovereign AI"}, {"@type": "Thing", "name": "reference architecture"}, {"@type": "Thing", "name": "physical AI"}],
           "mainEntity": {"@type": "ItemList", "numberOfItems": n, "itemListElement": [
               {"@type": "ListItem", "position": i + 1, "item": {"@type": "TechArticle", "name": d["title"], "url": d["url"],
                                                                 **({"identifier": f"https://doi.org/{d['doi']}"} if d.get("doi") else {})}} for i, d in enumerate(ds)]}},
          {"@context": "https://schema.org", "@type": "FAQPage", "url": f"{BASE}/{SOV}/", "mainEntity": [
              {"@type": "Question", "name": "What is a sovereign AI reference architecture?", "acceptedAnswer": {"@type": "Answer", "text": answer}}]}]
    md = ["# Sovereign AI reference architectures", "", f"Canonical: {BASE}/{SOV}/", "License: CC BY 4.0", "Publisher: CodeNinja Atoms (https://codeatoms.ai)", f"DOI: {SOV_DOI}", "", answer, "",
          "## Sovereign AI reference architecture patterns", "", "| Pattern | What runs where | Designs |", "|---|---|---|"]
    md += [f"| {a} ({len(g)}) | {b} | " + ", ".join(f"[{d['short']}]({d['url']})" for d in g) + " |" for a, b, g in patterns(ds)]
    md += ["", "## The layers of a sovereign AI reference architecture", "", layers(ds)[0], "", "| Layer | What it holds |", "|---|---|"]
    md += [f"| {i + 1}. {a} | {b} |" for i, (a, b) in enumerate(LAYERS)]
    md += ["", "## Every published sovereign AI reference architecture", "",
          "| Design | Sector | Country | Compute | Three-year cost | DOI |", "|---|---|---|---|---|---|"]
    for d in ds:
        md.append(f"| [{d['short']}]({d['url']}) | {d['sector']} | {d['country']} | {plain(first(d['rows'], COMPUTE)[1])} | {plain(first(d['rows'], COST)[1])} | {d.get('doi', '')} |")
    write(SOV, title, desc, body, ld, md)
    return n


def worked(ds, objs):
    """One worked example near the first screen: the published object with the most links (then most properties), chosen
    by rule from the data, never by hand, so it changes only when the corpus does."""
    o = max(objs, key=lambda x: (len(x.get("links", [])), len(x.get("properties", [])), x["object_id"]))
    d = next(x for x in ds if x["design_id"] == o["design_id"])
    labels = {x["object_id"]: x["label"] for x in objs if x["design_id"] == o["design_id"]}
    snippet = json.dumps({k: o[k] for k in ("object_id", "label", "kind", "anchored_in", "properties", "status_vocabulary", "links") if k in o}, indent=2, ensure_ascii=False)
    links = "".join(f"<li><strong>{E(l['label'])}</strong> {E(labels.get(l['to'], l['to']))}</li>" for l in o.get("links", []))
    return (f'<h2 id="example">An industrial ontology example, read object by object</h2>'
            f'<p class="ans">Take one object from {link(d)} ({E(d["sector"])}, {E(d["country"])}): <strong>{E(o["label"])}</strong>, '
            f'{an(o.get("kind", "object"))} {E(o.get("kind", "object"))}' + (f' held in {E(o["anchored_in"])}' if o.get("anchored_in") else "") + '. '
            f'Its properties are what the operation records about it: {E(", ".join(o.get("properties", [])) or "none listed")}. '
            'Its links are what make this an ontology rather than a table: each one is typed and points at another object in the same model.</p>'
            f'<ul class="ans">{links}</ul>'
            '<p class="ans">The same object as it appears in the package, hyper-ontology/1 JSON:</p>'
            f'<pre style="overflow-x:auto;font-size:13px;line-height:1.5;background:rgba(30,31,43,.04);padding:16px">{E(snippet)}</pre>')


def ontology(ds, today):
    objs = [json.loads(l) for l in (ROOT / "dataset" / "objects.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    no, nl = sum(d["n_objects"] for d in ds), sum(d["n_links"] for d in ds)
    answer = (f"An industrial ontology is a typed model of a physical operation: its assets, records, events and people as objects, each with "
              f"properties, status values and named links to the others, anchored in the systems that already hold the data. "
              f"Below are {len(ds)} published industrial ontology examples, {no} objects and {nl} links in all, one per real operation "
              f"across {len({d['sector'] for d in ds})} sectors. Each downloads as hyper-ontology/1 JSON under CC BY 4.0.")
    rows = [[link(d), E(d["sector"]), E(d["country"]), f'{d["n_objects"]} objects, {d["n_links"]} links',
             f'<a href="{d["url"]}ontology/objects.json">objects.json</a>'] for d in ds]
    browse = []
    for d in ds:
        mine = [o for o in objs if o["design_id"] == d["design_id"]]
        t = table(["Object", "Kind", "Anchored in", "Properties", "Links"],
                  [[E(o["label"]), E(o.get("kind", "")), E(o.get("anchored_in", "")), E(", ".join(o.get("properties", []))),
                    E("; ".join(f'{l["label"]} {l["to"]}' for l in o.get("links", [])))] for o in mine])
        browse.append(f'<details id="{E(d["design_id"])}"><summary>{E(d["short"])}: {E(d["sector"])}, {E(d["country"])} · {len(mine)} objects</summary>'
                      f'<p>{link(d)} · <a href="{d["url"]}ontology/objects.json">download objects.json</a></p>{t}</details>')
    ex = worked(ds, objs)
    body = (f'<p class="eyebrow">Ontology · Examples</p><h1>Industrial ontology examples</h1>'
            f'<p class="lead">{E(answer)}</p>'
            f'<div class="stats"><span><b>{len(ds)}</b>object models</span><span><b>{no}</b>objects</span><span><b>{nl}</b>links</span></div>'
            + ex
            + f'<h2 id="all">Every published industrial ontology example</h2>'
            + table(["Operation", "Sector", "Country", "Size", "Download"], rows)
            + '<h2 id="browse">Browse each object model</h2><p class="ans">Open any operation to read its objects, the system each is anchored in, its properties and its links.</p>'
            + "".join(browse)
            + '<h2 id="format">The format</h2>'
            f'<p class="ans">Every example uses the same package format, hyper-ontology/1: objects with kind, properties, status vocabulary and typed links. '
            f'The format is documented at <a href="{BASE}/developer/reference/hyper-ontology-1/">hyper-ontology/1</a>, loads with the '
            f'<a href="{BASE}/developer/reference/loader/">Python loader</a>, and all {no} objects are one table in the '
            f'<a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">dataset</a> (objects.jsonl).</p>'
            + f'<p class="src">Built from the published object models only. The designs they come from are listed at '
              f'<a href="{BASE}/{SOV}/">sovereign AI reference architectures</a>. Designed on <a href="{BASE}/praxis/">Praxis</a>; made living in '
              f'<a href="{BASE}/hyper-ontology/">Hyper Ontology</a>. The same designs read three other ways: <a href="{BASE}/{IND}/">industrial AI reference architecture</a>, '
              f'<a href="{BASE}/{PHY}/">physical AI system design</a>, <a href="{BASE}/{RSI}/">self-improving AI system</a>. '
              f'Updated {today}.</p>')  # ep35: no body link on a page held at 3 or better (keep rule); the footer carries it
    title = f"Industrial Ontology Examples: {len(ds)} Object Models to Download"
    # description only, under Bing's 160 limit (Umar, 21 Oct 2026: allowed despite the keep rule; title, H1 and body untouched)
    desc = f"{len(ds)} industrial ontology examples from real physical operations: {no} typed objects and {nl} links, as hyper-ontology/1 JSON under CC BY 4.0."
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Industrial ontology examples", "headline": "Industrial ontology examples",
           "description": desc, "url": f"{BASE}/{ONT}/", "dateModified": today, "inLanguage": "en", "license": "https://creativecommons.org/licenses/by/4.0/",
           "publisher": {"@type": "Organization", "@id": f"{BASE}/#org", "name": "CodeNinja Atoms", "url": f"{BASE}/"},
           "about": [{"@type": "Thing", "name": "industrial ontology"}, {"@type": "Thing", "name": "ontology"}, {"@type": "Thing", "name": "knowledge graph"}],
           "mainEntity": {"@type": "ItemList", "numberOfItems": len(ds), "itemListElement": [
               {"@type": "ListItem", "position": i + 1, "item": {"@type": "Dataset", "name": f"{d['short']} object model", "description": f"Industrial ontology for {d['sector']} in {d['country']}: {d['n_objects']} objects, {d['n_links']} links, hyper-ontology/1 JSON.",
                                                                 "url": f"{d['url']}ontology/objects.json", "license": "https://creativecommons.org/licenses/by/4.0/",
                                                                 "isBasedOn": d["url"]}} for i, d in enumerate(ds)]}},
          {"@context": "https://schema.org", "@type": "FAQPage", "url": f"{BASE}/{ONT}/", "mainEntity": [
              {"@type": "Question", "name": "What is an industrial ontology?", "acceptedAnswer": {"@type": "Answer", "text": answer}}]}]
    md = ["# Industrial ontology examples", "", f"Canonical: {BASE}/{ONT}/", "License: CC BY 4.0", "Publisher: CodeNinja Atoms (https://codeatoms.ai)", "", answer, ""]
    for d in ds:
        md += [f"## {d['short']} ({d['sector']}, {d['country']})", "", f"Design: {d['url']} · JSON: {d['url']}ontology/objects.json", ""]
        md += [f"- {o['label']} ({o.get('kind', '')}" + (f", in {o['anchored_in']}" if o.get("anchored_in") else "") + ")" for o in objs if o["design_id"] == d["design_id"]] + [""]
    write(ONT, title, desc, body, ld, md)
    return no


def ld_pair(path, name, desc, today, about, question, answer, items):
    """CollectionPage (publisher CodeNinja Atoms, about the term) + FAQPage carrying the one-paragraph answer."""
    return [{"@context": "https://schema.org", "@type": "CollectionPage", "name": name, "headline": name,
             "description": desc, "url": f"{BASE}/{path}/", "dateModified": today, "inLanguage": "en", "license": "https://creativecommons.org/licenses/by/4.0/",
             "publisher": {"@type": "Organization", "@id": f"{BASE}/#org", "name": "CodeNinja Atoms", "url": f"{BASE}/"},
             "about": [{"@type": "Thing", "name": a} for a in about],
             "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "item": {"@type": "TechArticle", "name": d["title"], "url": d["url"],
                                                                   **({"identifier": f"https://doi.org/{d['doi']}"} if d.get("doi") else {})}} for i, d in enumerate(items)]}},
            {"@context": "https://schema.org", "@type": "FAQPage", "url": f"{BASE}/{path}/", "mainEntity": [
                {"@type": "Question", "name": question, "acceptedAnswer": {"@type": "Answer", "text": answer}}]}]


def md_head(h1, path, answer):
    return [f"# {h1}", "", f"Canonical: {BASE}/{path}/", "License: CC BY 4.0", "Publisher: CodeNinja Atoms (https://codeatoms.ai)", "", answer, ""]


def md_table(head, rows):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]


def industrial(ds, today):
    """/industrial-ai-reference-architecture/: the term 'industrial AI reference architecture', a stepping stone toward 'industrial AI'."""
    n = len(ds)
    countries = Counter(d["country"] for d in ds)
    sectors = sorted({d["sector"] for d in ds})
    answer = (f"An industrial AI reference architecture is a complete design for putting AI into one industrial operation: the sources it reads, "
              f"the object model that joins them, the open-weight models it runs, the compute sized from those models, the three-year cost and the "
              f"named person who approves every action. CodeNinja Atoms has published {n} of them, one per real operation, across {len(sectors)} "
              f"sectors in " + ", ".join(f"{the(c)} ({k})" for c, k in countries.most_common())
              + ". Each is free to reuse under CC BY 4.0 with a DOI.")
    bysec = [[E(s), ", ".join(link(d) for d in ds if d["sector"] == s), E(", ".join(sorted({d["country"] for d in ds if d["sector"] == s})))] for s in sectors]
    rows = []
    for d in ds:
        doi = f'<a href="https://doi.org/{E(d["doi"])}">{E(d["doi"])}</a>' if d.get("doi") else ""
        rows.append([link(d), E(d["sector"]), E(d["country"]), md_inline(first(d["rows"], COMPUTE)[1]), md_inline(first(d["rows"], COST)[1]), doi])
    pats = patterns(ds)
    lead_l, rows_l = layers(ds)
    body = (f'<p class="eyebrow">Industrial AI · Reference architecture</p><h1>Industrial AI reference architecture</h1>'
            f'<p class="lead">{E(answer)}</p>'
            f'<div class="stats"><span><b>{n}</b>published designs</span><span><b>{len(sectors)}</b>sectors</span><span><b>{len(countries)}</b>countries</span>'
            f'<span><b>{sum(d["n_objects"] for d in ds)}</b>ontology objects</span><span><b>{sum(d.get("n_models") or 0 for d in ds)}</b>open-weight model choices</span></div>'
            + '<h2 id="by-sector">An industrial AI reference architecture for each sector</h2>'
            + f'<p class="ans">One design per real operation. Start from your own sector; the nearest design is the one to read first.</p>'
            + table(["Sector", "Designs", "Countries"], bysec)
            + '<h2 id="patterns">Industrial AI reference architecture patterns</h2>'
            + f'<p class="ans">{NUMW[len(pats)]} deployment patterns cover all {n} published designs, grouped by rule from each design\'s own compute figure. Pick the one that matches the hardware your operation can own.</p>'
            + table(["Pattern", "What runs where", "Designs"], [[f"<strong>{E(a)}</strong> ({len(g)})", E(b), ", ".join(link(d) for d in g)] for a, b, g in pats])
            + '<h2 id="layers">The layers of an industrial AI reference architecture</h2>'
            + f'<p class="ans">{E(lead_l)}</p>' + table(["Layer", "What it holds"], rows_l)
            + '<h2 id="all">Every published industrial AI reference architecture</h2>'
            + '<p class="ans">Newest first. The compute and cost columns are each design\'s own At a glance figures.</p>'
            + table(["Design", "Sector", "Country", "Compute", "Three-year cost", "DOI"], rows)
            + f'<p class="src">Built from the published designs only: each paper\'s At a glance table and the dataset at '
              f'<a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">Hugging Face</a>. The same designs as '
              f'<a href="{BASE}/{SOV}/">sovereign AI reference architectures</a>; their object models at <a href="{BASE}/{ONT}/">industrial ontology examples</a>; '
              f'also read as <a href="{BASE}/{PHY}/">physical AI system design</a> and as the output of a <a href="{BASE}/{RSI}/">self-improving AI system</a>. '
              f'Questions by sector at <a href="{BASE}/sectors/">sectors</a>. Designed on <a href="{BASE}/praxis/">Praxis</a>; object models load into '
              f'<a href="{BASE}/hyper-ontology/">Hyper Ontology</a>. The data model under each design: <a href="{BASE}/{DAT}/">industrial data ontology</a>. Updated {today}.</p>')
    title = f"Industrial AI reference architecture: {n} open designs by sector"
    desc = f"Industrial AI reference architecture: {n} open designs for real industrial operations, each with object model, open-weight models, compute and three-year cost."
    ld = ld_pair(IND, "Industrial AI reference architecture", desc, today, ["industrial AI reference architecture", "industrial AI", "reference architecture"],
                 "What is an industrial AI reference architecture?", answer, ds)
    md = md_head("Industrial AI reference architecture", IND, answer)
    md += ["## An industrial AI reference architecture for each sector", ""] + md_table(["Sector", "Designs", "Countries"],
          [[s, ", ".join(f"[{d['short']}]({d['url']})" for d in ds if d["sector"] == s), ", ".join(sorted({d["country"] for d in ds if d["sector"] == s}))] for s in sectors]) + [""]
    md += ["## Industrial AI reference architecture patterns", ""] + md_table(["Pattern", "What runs where", "Designs"],
          [[f"{a} ({len(g)})", b, ", ".join(f"[{d['short']}]({d['url']})" for d in g)] for a, b, g in pats]) + [""]
    md += ["## The layers of an industrial AI reference architecture", "", lead_l, ""] + md_table(["Layer", "What it holds"], [[f"{i + 1}. {a}", b] for i, (a, b) in enumerate(LAYERS)]) + [""]
    md += ["## Every published industrial AI reference architecture", ""] + md_table(["Design", "Sector", "Country", "Compute", "Three-year cost", "DOI"],
          [[f"[{d['short']}]({d['url']})", d["sector"], d["country"], plain(first(d["rows"], COMPUTE)[1]), plain(first(d["rows"], COST)[1]), d.get("doi", "")] for d in ds])
    md += ["", f"See also: {others_md(IND)}."]
    write(IND, title, desc, body, ld, md)
    return n


PHY_STEPS = [  # ep45 13 Nov 2026: the method every published design follows, in the term's own words
    "Name the operation and the one decision the system must improve, and the person who owns it.",
    "List what the operation already records and what it must sense: systems of record read only, plus cameras, detectors and instruments.",
    "Model the operation as typed objects and links (the ontology) before choosing any model.",
    "Choose open-weight models for each task, with the licence and the reason for each pick.",
    "Decide where inference runs (the edge, the site or one in-country node) and size the compute from the models' own weights.",
    "Write the paths back into the operator's systems and name who approves every action that changes the physical world.",
    "Price it over three years and measure it against the operation's own baseline before it scales.",
]


def physical(ds, today):
    """/physical-ai-system-design/: the term 'physical AI system design', a stepping stone toward 'physical AI'."""
    n = len(ds)
    countries = Counter(d["country"] for d in ds)
    sectors = sorted({d["sector"] for d in ds})
    objs, links_, models = sum(d.get("n_objects") or 0 for d in ds), sum(d.get("n_links") or 0 for d in ds), sum(d.get("n_models") or 0 for d in ds)
    edge = [d for d in ds if "Edge" in d["rows"] or "Boundary" in d["rows"]]
    src = sum(1 for d in ds if "Sources" in d["rows"] or "Sources joined" in d["rows"])
    sized = sum(1 for d in ds if first(d["rows"], COMPUTE)[0])
    costed = sum(1 for d in ds if first(d["rows"], COST)[0])
    wp = sum(1 for d in ds if d.get("write_paths"))
    hl = sum(1 for d in ds if d.get("human_loop"))
    pats = {a: len(g) for a, _b, g in patterns(ds)}
    hw = patterns(ds)  # ep39 7 Nov 2026: Google page 1 for the term is hardware vendors (nvidia, cadence, arm, synopsys, aws); the page had no hardware section
    # ep66 4 Dec 2026: term 3 -> 23 -> absent with no page change; page 1 (cadence, arteris, synopsys, nvidia) reads it as hardware, so the first screen names the SoC to GPU span
    answer = (f"Physical AI system design is the engineering of a system that senses a physical operation, reasons over it as typed objects and acts "
              f"through a named person. Its decisions are what to sense, where inference runs (the edge, the site or one in-country node), the object "
              f"model, the open-weight model choice, the compute sized from those models' weights, the write paths back into the operator's systems and "
              f"human control. In hardware terms it runs from the sensor and the edge system on chip (SoC) to one in-country GPU node, and the chip is "
              f"chosen after the models, sized from their weights. CodeNinja Atoms has published {n} worked examples of physical AI system design across {len(sectors)} sectors in "
              + ", ".join(f"{the(c)} ({k})" for c, k in countries.most_common()) + ", each free to reuse under CC BY 4.0.")
    decisions = [
        ("1. Sensing and sources", f"What the system reads: the operator's existing systems of record, read only, plus the cameras, detectors and instruments the operation needs. "
                                   f"{src} of {n} designs name their sources on the first page of the paper; every design names them in the body."),
        ("2. Where inference runs", f"{len(edge)} of {n} designs state an edge or boundary tier in their At a glance table. By compute pattern: "
                                    + ", ".join(f"{k[:1].lower() + k[1:]} ({v})" for k, v in pats.items()) + f"; in every design inference stays in the operator's country."),
        ("3. The object model", f"{objs} typed objects and {links_} typed links across the {n} designs, each published as hyper-ontology/1 JSON."),
        ("4. Open-weight model choice", f"{models} model choices in all, each with its licence and the reason it was picked; no closed model in any serving path."),
        ("5. Sizing from the weights", f"{sized} of {n} designs state their compute and {costed} of {n} their three-year cost on the first page, sized from the models' own weights, "
                                       f"from no new hardware to an eight-GPU node."),
        ("6. Write paths and human control", f"{wp} of {n} designs name their write paths (how a decision is written into the owning system) and {hl} of {n} name the person who "
                                             f"approves each action that changes the physical world."),
    ]
    rows = [[link(d), E(d["sector"]), E(d["country"]), E(sentence(d.get("what") or d.get("summary"))), md_inline(first(d["rows"], COMPUTE)[1])] for d in ds]
    body = (f'<p class="eyebrow">Physical AI · System design</p><h1>Physical AI system design</h1>'
            f'<p class="lead">{E(answer)}</p>'
            f'<div class="stats"><span><b>{n}</b>worked examples</span><span><b>{len(sectors)}</b>sectors</span><span><b>{len(countries)}</b>countries</span>'
            f'<span><b>{objs}</b>typed objects</span><span><b>{models}</b>open-weight model choices</span></div>'
            + '<h2 id="how">How to do physical AI system design, step by step</h2>'  # ep45 13 Nov 2026: page 1 (cadence, voxel51, ey, aws, nvidia, arm) answers 'how'; the page only listed what
            + '<ol class="ans">' + "".join(f"<li>{E(s)}</li>" for s in PHY_STEPS) + '</ol>'
            + '<h2 id="decisions">The six decisions in a physical AI system design</h2>'
            + f'<p class="ans">Every published design makes the same six decisions, in this order. The counts are read from the designs themselves.</p>'
            + table(["Decision", "What the published designs do"], [[f"<strong>{E(a)}</strong>", E(b)] for a, b in decisions])
            + '<h2 id="hardware">The hardware in a physical AI system design</h2>'
            + f'<p class="ans">Hardware is part of the design, chosen after the models and sized from their weights, never bought first. The {n} published designs fall into '
              f'{len(hw)} compute patterns, grouped by rule from each design\'s own At a glance compute figure.</p>'
            + table(["Compute pattern", "What it is", "Designs", "For example"], [[f"<strong>{E(a)}</strong>", E(b), str(len(g)), ", ".join(link(d) for d in g[:3])] for a, b, g in hw])
            + '<h2 id="examples">Worked examples of physical AI system design</h2>'
            + '<p class="ans">Newest first. What each system senses or reads is the paper\'s own one-line description; compute is its At a glance figure.</p>'
            + table(["Design", "Sector", "Country", "What it senses or reads", "Compute"], rows)
            + '<h2 id="learn">Where to learn physical AI system design</h2>'
            + f'<p class="ans">Design one on <a href="{BASE}/praxis/">Praxis</a>, the platform every example here was reasoned on. '
              f'<a href="{BASE}/padi/">PADI</a>, the Physical AI Design Index, is the benchmark for physical AI system design: Praxis against frontier AI on its own, on fresh tasks. '
              f'Engineers start at <a href="{BASE}/developer/">developers</a>; every design, object, model and cost line is one '
              f'<a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">dataset</a> on Hugging Face.</p>'
            + f'<p class="src">Built from the published designs only: each paper\'s At a glance table and the dataset. The same designs as '
              f'<a href="{BASE}/{SOV}/">sovereign AI reference architectures</a> and as an <a href="{BASE}/{IND}/">industrial AI reference architecture</a> by sector; '
              f'their object models at <a href="{BASE}/{ONT}/">industrial ontology examples</a>; the loop that produced them at '
              f'<a href="{BASE}/{RSI}/">self-improving AI system</a>; the object model decision in depth at <a href="{BASE}/{DAT}/">industrial data ontology</a>. '
              f'Questions by sector at <a href="{BASE}/sectors/">sectors</a>. Updated {today}.</p>')
    title = f"Physical AI system design: {n} worked examples"
    desc = f"Physical AI system design: {n} worked examples that sense an operation, reason over typed objects and act through a named person, with compute and cost."
    ld = ld_pair(PHY, "Physical AI system design", desc, today, ["physical AI system design", "physical AI", "system design"],
                 "What is physical AI system design?", answer, ds)
    md = md_head("Physical AI system design", PHY, answer)
    md += ["## How to do physical AI system design, step by step", ""] + [f"{i + 1}. {s}" for i, s in enumerate(PHY_STEPS)] + [""]
    md += ["## The six decisions in a physical AI system design", ""] + md_table(["Decision", "What the published designs do"], decisions) + [""]
    md += ["## The hardware in a physical AI system design", "", f"Hardware is chosen after the models and sized from their weights. The {n} designs by compute pattern:", ""] + md_table(["Compute pattern", "What it is", "Designs"], [[a, b, str(len(g))] for a, b, g in hw]) + [""]
    md += ["## Worked examples of physical AI system design", ""] + md_table(["Design", "Sector", "Country", "What it senses or reads", "Compute"],
          [[f"[{d['short']}]({d['url']})", d["sector"], d["country"], sentence(d.get("what") or d.get("summary")), plain(first(d["rows"], COMPUTE)[1])] for d in ds]) + [""]
    md += ["## Where to learn physical AI system design", "", f"Design on Praxis: {BASE}/praxis/ · PADI, the benchmark for physical AI system design: {BASE}/padi/ · "
           f"Developers: {BASE}/developer/ · Dataset: https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures", "", f"See also: {others_md(PHY)}."]
    write(PHY, title, desc, body, ld, md)
    return n


# 2 Nov 2026 (ep34, locked term "self-improving AI system", absent from the US top 30 on day seven): Google page 1 is explainers
# (Wikipedia, Anthropic, arXiv), so the page gains the plain explanation of the loop a searcher came for; results only, never how PADI scores.
WORKS = [("Measure on fresh tasks.", "Every loop starts with tasks the system has not seen, scored the same way for the system and for a baseline, so a gain is a gain and not memory."),
         ("Find the gaps.", "Each failed check becomes a written gap: what was missing, where, and what would have fixed it."),
         ("Improve the context, not the weights.", "The fixes land in what the system reasons with (documents, object models, registers, rules), so every change is readable and can be reverted."),
         ("Measure again, blind.", "The next loop is scored on new tasks, and a held out blind set checks that the improvement carries to work the system never saw.")]


def self_improving(ds, today):
    """/self-improving-ai-system/: the term 'self-improving AI system', a stepping stone toward 'self-improving system'. PADI results are
    loaded through padi.load() (the one loader) and shown as results only: never how PADI scores or any harness internal."""
    import padi
    j = padi.load()
    n = len(ds)
    loops = (j["cycles"] if j else [])
    X = j.get("blind") if j else None
    L = j["latest"] if j else None
    answer = (f"A self-improving AI system is a system whose output is measured on fresh tasks each loop and whose context, not its weights, is improved "
              f"between loops. CodeNinja's Praxis is run as one: each RSI loop (recursive self improvement loop) measures Praxis against frontier AI on its "
              f"own on the Physical AI Design Index (PADI), and the {n} designs published here are its output."
              + (f" Latest measured RSI loop, RSI Loop {L['cycle']}: Praxis platform {L['platform_pct']:.1f}% against frontier AI {L['bare_pct']:.1f}% of checks passed."
                 if L else ""))
    pr = [[f"RSI Loop {c['cycle']}", day(c["date"]), c["tasks"], f"{c['platform_pct']:.1f}%", f"{c['bare_pct']:.1f}%"] for c in loops]
    if X:
        pr.append([f"RSI Loop {X['cycle']}, blind", day(X["date"]), X["tasks"], f"{X['platform_pct']:.1f}%", f"{X['bare_pct']:.1f}%"])
    stats = ""
    if L:
        stats += f'<span><b>{L["platform_pct"]:.1f}%</b>Praxis, RSI Loop {L["cycle"]} (frontier AI {L["bare_pct"]:.1f}%)</span>'
    if X:
        stats += f'<span><b>{X["platform_pct"]:.1f}%</b>Praxis, RSI Loop {X["cycle"]} blind (frontier AI {X["bare_pct"]:.1f}%)</span>'
    stats += f'<span><b>{len(loops) + (1 if X else 0)}</b>RSI loops published</span><span><b>{n}</b>designs produced</span>'
    produced = [[link(d), E(d["sector"]), E(d["country"]), day(d.get("published"))] for d in ds]
    running = f" RSI Loop {padi.RUNNING} is running now." if getattr(padi, "RUNNING", None) else ""
    body = (f'<p class="eyebrow">Self-improving · AI system</p><h1>Self-improving AI system</h1>'
            f'<p class="lead">{E(answer)}</p>'
            f'<div class="stats">{stats}</div>'
            + '<h2 id="works">How a self-improving AI system works</h2>'
            + '<ol class="ans">' + ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in WORKS) + '</ol>'
            + '<h2 id="loops">The self-improving AI system, RSI loop by RSI loop</h2>'
            + f'<p class="ans">Each row is one RSI loop: fresh tasks, both arms scored the same way, the share of checks passed. '
              f'The blind row is the evaluation on tasks the platform had never seen. How PADI scores is on the <a href="{BASE}/padi/">PADI page</a>, with its limitations; '
              f'this page shows results only.{E(running)}</p>'
            + (table(["RSI Loop", "Date", "Tasks", "Praxis platform", "Frontier AI"], [[E(c) for c in r] for r in pr]) if pr else
               f'<p class="ans">No PADI results export is in place on this build; the results live at <a href="{BASE}/padi/">PADI</a>.</p>')
            + '<h2 id="how">What changes between RSI loops in a self-improving AI system</h2>'
            + f'<p class="ans">The weights do not. What improves is the context Praxis reasons with: the published designs, their object models, model registers and cost lines, '
              f'and the gaps each RSI loop finds, which is why self-improving AI systems built this way can be audited loop by loop: every input to the next loop is a published document. '
              f'Design on <a href="{BASE}/praxis/">Praxis</a>; the measure is <a href="{BASE}/padi/">PADI</a>.</p>'
            + '<h2 id="produced">What the self-improving AI system produced</h2>'
            + f'<p class="ans">The {n} published designs, newest first. Each is a complete reference architecture with a DOI under CC BY 4.0.</p>'
            + table(["Design", "Sector", "Country", "Published"], produced)
            + f'<p class="src">Results from the PADI export only; designs from the published dataset at '
              f'<a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">Hugging Face</a>. The designs are also collected as '
              f'<a href="{BASE}/{SOV}/">sovereign AI reference architectures</a>, as an <a href="{BASE}/{IND}/">industrial AI reference architecture</a> by sector and as '
              f'<a href="{BASE}/{PHY}/">physical AI system design</a>; their object models at <a href="{BASE}/{ONT}/">industrial ontology examples</a> '
              f'and <a href="{BASE}/{DAT}/">industrial data ontology</a>. Updated {today}.</p>')
    title = f"Self-improving AI system: Praxis measured RSI loop by RSI loop"
    desc = f"Self-improving AI system: Praxis measured RSI loop by RSI loop on PADI against frontier AI, and the {n} published designs it produced."
    ld = ld_pair(RSI, "Self-improving AI system", desc, today, ["self-improving AI system", "self-improving system", "physical AI", "AI benchmark"],
                 "What is a self-improving AI system?", answer, ds)
    md = md_head("Self-improving AI system", RSI, answer)
    md += ["## How a self-improving AI system works", ""] + [f"{i}. **{a}** {b}" for i, (a, b) in enumerate(WORKS, 1)] + [""]
    md += ["## The self-improving AI system, RSI loop by RSI loop", ""] + (md_table(["RSI Loop", "Date", "Tasks", "Praxis platform", "Frontier AI"], pr) if pr else [f"Results: {BASE}/padi/"]) + [""]
    md += [f"How PADI scores, and its limitations: {BASE}/padi/", ""]
    md += ["## What the self-improving AI system produced", ""] + md_table(["Design", "Sector", "Country", "Published"],
          [[f"[{d['short']}]({d['url']})", d["sector"], d["country"], d.get("published", "")] for d in ds]) + [""]
    md += [f"Design on Praxis: {BASE}/praxis/ · PADI: {BASE}/padi/", "", f"See also: {others_md(RSI)}."]
    write(RSI, title, desc, body, ld, md)
    return len(pr)


KINDS = {  # what each object kind is, in one plain line; the counts and examples beside it are read from the published models
    "asset": "equipment and other physical things the operation owns and maintains",
    "record": "what the operation writes down: work orders, tickets, findings, calibrations",
    "event": "something that happens at a time: an alarm, a fault, a mission",
    "site": "a place the operation runs: a station, a field, a centre",
    "actor": "a role that acts on the operation: a desk, a crew, an officer",
    "document": "a report, letter or dataset the operation keeps",
    "person": "a named job a person holds: the one who reads, decides or approves",
    "measure": "a reading, sample or score taken from the operation",
    "system": "a software or control system the model names as an object in its own right",
    "material": "stock that moves through the operation: parts, wafers, containers",
}


# ep80 (18 Dec 2026): Google US page one for "industrial data ontology" is the standard (posccaesar.org, iso.org); the first screen
# now names the standard and points to the IDO section, so a searcher who meant ISO 23726-3 sees it without scrolling.
STD = ("Looking for the standard? Industrial Data Ontology (IDO) is also the name of ISO 23726-3, the OWL 2 upper ontology from the POSC Caesar Association that began as ISO 15926 part 14; it classes objects in general, and the models here name the objects one operation actually runs on.")


def industrial_data(ds, today):
    """/industrial-data-ontology/: the term 'industrial data ontology', a stepping stone toward the owned keyword 'ontologies'.
    Built only from dataset/objects.jsonl and designs.jsonl (format hyper-ontology/1); answers what one is from the published models."""
    objs = [json.loads(l) for l in (ROOT / "dataset" / "objects.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    n, no = len(ds), len(objs)
    nl = sum(len(o.get("links", [])) for o in objs)
    named = sum(1 for o in objs for l in o.get("links", []) if l.get("label"))
    npr = sum(len(o.get("properties", [])) for o in objs)
    anch = sum(1 for o in objs if o.get("anchored_in"))
    voc = sum(1 for o in objs if o.get("status_vocabulary"))
    kinds = Counter(o.get("kind") or "object" for o in objs)
    sectors = sorted({d["sector"] for d in ds})
    countries = Counter(d["country"] for d in ds)
    answer = (f"An industrial data ontology is a typed model of the data an industrial operation already holds: each asset, record, event, site and "
              f"person becomes an object with properties and status values, anchored in the system of record that holds its data, and joined to the "
              f"others by typed links. CodeNinja Atoms has published {n} industrial data ontologies, one per real operation across {len(sectors)} sectors "
              f"in " + ", ".join(f"{the(c)} ({k})" for c, k in countries.most_common()) + f": {no} objects, {npr} properties and {nl} links, "
              f"{anch} of the {no} objects anchored in a named source system. Each is hyper-ontology/1 JSON under CC BY 4.0.")
    top = lambda k: sorted((o for o in objs if (o.get("kind") or "object") == k), key=lambda o: (-len(o.get("links", [])), -len(o.get("properties", [])), o["object_id"]))
    def ex(k):
        seen, out = set(), []
        for o in top(k):  # one example per design, so the column shows range
            if o["design_id"] not in seen:
                seen.add(o["design_id"]); out.append(o["label"])
            if len(out) == 3:
                break
        return out
    krows = [(k, c, KINDS.get(k, ""), ex(k)) for k, c in kinds.most_common()]
    per = []
    for d in ds:
        mine = [o for o in objs if o["design_id"] == d["design_id"]]
        per.append((d, len(mine), sum(len(o.get("links", [])) for o in mine), sum(1 for o in mine if o.get("anchored_in"))))
    body = (f'<p class="eyebrow">Ontologies · Industrial data</p><h1>Industrial data ontology</h1>'
            f'<p class="lead">{E(answer)}</p>'
            f'<p class="ans">{E(STD)} <a href="#ido">How IDO and these models fit together</a>.</p>'
            f'<div class="stats"><span><b>{n}</b>published ontologies</span><span><b>{no}</b>objects</span><span><b>{npr}</b>properties</span>'
            f'<span><b>{nl}</b>links</span><span><b>{anch}</b>objects anchored in a source system</span></div>'
            f'<p class="ans">All {no} objects are one table, objects.jsonl, in the <a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">dataset</a>; '
            f'each design\'s model downloads as objects.json from the table below; the format is <a href="{BASE}/developer/reference/hyper-ontology-1/">hyper-ontology/1</a>.</p>'
            + '<h2 id="kinds">What an industrial data ontology holds</h2>'
            + f'<p class="ans">Every object has a kind. Across the {n} published models these are the kinds, most common first, with real objects from different operations.</p>'
            + table(["Kind", "Objects", "What it is", "Examples from the published models"],
                    [[f"<strong>{E(k)}</strong>", str(c), E(w), E(", ".join(x))] for k, c, w, x in krows])
            + '<h2 id="parts">The parts of an industrial data ontology</h2>'
            + table(["Part", "What it is", "In the published models"], [
                ["<strong>Object</strong>", "one thing the operation tracks, with a kind", f"{no} objects across {n} models"],
                ["<strong>Properties</strong>", "what the operation records about the object", f"{npr} properties"],
                ["<strong>Anchor</strong>", "the system of record that already holds the object's data; the ontology reads it and never replaces it", f"{anch} of {no} objects name one"],
                ["<strong>Status vocabulary</strong>", "the fixed values the object's state can take", f"{voc} of {no} objects carry one"],
                ["<strong>Typed links</strong>", "typed relations to other objects in the same model; what makes it an ontology rather than a table", f"{nl} links, {named} of them named"]])
            + '<h2 id="ido">ISO 15926 and the Industrial Data Ontology (IDO)</h2>'
            + '<p class="ans">Searchers for this term often mean the Industrial Data Ontology (IDO), a W3C OWL 2 upper ontology for industrial data from the POSC Caesar Association. It began as ISO 15926 part 14, an OWL 2 adaptation of the ISO 15926-2 data model, and continues in the ISO 23726 Ontology Based Interoperability series as part 3. IDO is an upper ontology: it defines the general classes (objects, activities, qualities, lifecycle) that any plant or asset model can be classed under. The models on this page are operational ontologies: each names the specific objects one real operation tracks, anchored in its own source systems. The two layers fit together: an upper ontology such as IDO says what kind of thing an object is in general, and an operational model says which objects this operation actually runs on. The published models use their own kinds and do not import IDO classes. The IDO ontology is published at <a href="https://rds.posccaesar.org/ontology/lis14/">rds.posccaesar.org</a>.</p>'
            + '<h2 id="all">Every published industrial data ontology</h2>'
            + '<p class="ans">Newest first. One model per real operation; open the design for the paper, or download the model as JSON.</p>'
            + table(["Design", "Sector", "Country", "Objects", "Links", "Anchored", "Download", "DOI"],
                    [[link(d), E(d["sector"]), E(d["country"]), str(a), str(b), f"{c} of {a}", f'<a href="{d["url"]}ontology/objects.json">objects.json</a>',
                      (f'<a href="https://doi.org/{E(d["doi"])}">{E(d["doi"])}</a>' if d.get("doi") else "")] for d, a, b, c in per])
            + '<h2 id="format">The format</h2>'
            + f'<p class="ans">Every model is the same package, hyper-ontology/1: objects with kind, anchor, properties, status vocabulary and typed links. '
              f'It is documented at <a href="{BASE}/developer/reference/hyper-ontology-1/">hyper-ontology/1</a>, loads with the '
              f'<a href="{BASE}/developer/reference/loader/">Python loader</a>, and stands up as a living ontology over the operator\'s own systems in '
              f'<a href="{BASE}/hyper-ontology/">Hyper Ontology</a>.</p>'
            + f'<p class="src">Built from the published object models only (dataset objects.jsonl and designs.jsonl). Each object model, browsable object by object, at '
              f'<a href="{BASE}/{ONT}/">industrial ontology examples</a>; the designs they come from at <a href="{BASE}/{SOV}/">sovereign AI reference architectures</a>, '
              f'as an <a href="{BASE}/{IND}/">industrial AI reference architecture</a> by sector and as <a href="{BASE}/{PHY}/">physical AI system design</a>. '
              f'Designed on <a href="{BASE}/praxis/">Praxis</a>. Updated {today}.</p>')
    title = f"Industrial Data Ontology: {n} Published Models, {no} Objects"
    desc = f"Industrial data ontology: {n} published models of real operations, {no} typed objects and {nl} links, anchored in source systems, as hyper-ontology/1 JSON."
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Industrial data ontology", "headline": "Industrial data ontology",
           "description": desc, "url": f"{BASE}/{DAT}/", "dateModified": today, "inLanguage": "en", "license": "https://creativecommons.org/licenses/by/4.0/",
           "publisher": {"@type": "Organization", "@id": f"{BASE}/#org", "name": "CodeNinja Atoms", "url": f"{BASE}/"},
           "about": [{"@type": "Thing", "name": a} for a in ("industrial data ontology", "ontologies", "industrial ontology", "data model")],
           "mainEntity": {"@type": "ItemList", "numberOfItems": n, "itemListElement": [
               {"@type": "ListItem", "position": i + 1, "item": {"@type": "Dataset", "name": f"{d['short']} industrial data ontology",
                                                                 "description": f"Industrial data ontology for {d['sector']} in {d['country']}: {a} objects, {b} links, hyper-ontology/1 JSON.",
                                                                 "url": f"{d['url']}ontology/objects.json", "encodingFormat": "application/json",
                                                                 "license": "https://creativecommons.org/licenses/by/4.0/", "isBasedOn": d["url"],
                                                                 **({"identifier": f"https://doi.org/{d['doi']}"} if d.get("doi") else {})}} for i, (d, a, b, c) in enumerate(per)]}},
          {"@context": "https://schema.org", "@type": "FAQPage", "url": f"{BASE}/{DAT}/", "mainEntity": [
              {"@type": "Question", "name": "What is an industrial data ontology?", "acceptedAnswer": {"@type": "Answer", "text": answer}}]}]
    md = md_head("Industrial data ontology", DAT, answer)
    md += [STD + " See the section ISO 15926 and the Industrial Data Ontology (IDO) below.", ""]
    md += [f"All {no} objects as one table: objects.jsonl in https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures · format: {BASE}/developer/reference/hyper-ontology-1/", ""]
    md += ["## What an industrial data ontology holds", ""] + md_table(["Kind", "Objects", "What it is", "Examples from the published models"],
          [[k, c, w, ", ".join(x)] for k, c, w, x in krows]) + [""]
    md += ["## The parts of an industrial data ontology", ""] + md_table(["Part", "What it is", "In the published models"], [
          ["Object", "one thing the operation tracks, with a kind", f"{no} objects across {n} models"],
          ["Properties", "what the operation records about the object", f"{npr} properties"],
          ["Anchor", "the system of record that already holds the object's data; the ontology reads it and never replaces it", f"{anch} of {no} objects name one"],
          ["Status vocabulary", "the fixed values the object's state can take", f"{voc} of {no} objects carry one"],
          ["Typed links", "typed relations to other objects in the same model", f"{nl} links, {named} of them named"]]) + [""]
    md += ["## ISO 15926 and the Industrial Data Ontology (IDO)", "", "Searchers for this term often mean the Industrial Data Ontology (IDO), a W3C OWL 2 upper ontology for industrial data from the POSC Caesar Association. It began as ISO 15926 part 14, an OWL 2 adaptation of the ISO 15926-2 data model, and continues in the ISO 23726 Ontology Based Interoperability series as part 3. IDO is an upper ontology: it defines the general classes (objects, activities, qualities, lifecycle) that any plant or asset model can be classed under. The models on this page are operational ontologies: each names the specific objects one real operation tracks, anchored in its own source systems. The two layers fit together: an upper ontology such as IDO says what kind of thing an object is in general, and an operational model says which objects this operation actually runs on. The published models use their own kinds and do not import IDO classes. IDO: https://rds.posccaesar.org/ontology/lis14/", ""]
    md += ["## Every published industrial data ontology", ""] + md_table(["Design", "Sector", "Country", "Objects", "Links", "Anchored", "JSON", "DOI"],
          [[f"[{d['short']}]({d['url']})", d["sector"], d["country"], a, b, f"{c} of {a}", f"{d['url']}ontology/objects.json", d.get("doi", "")] for d, a, b, c in per])
    md += ["", f"See also: {others_md(DAT)}."]
    write(DAT, title, desc, body, ld, md)
    return no


ARC_LAYERS = [  # the same seven layers as LAYERS, bottom up, in this page's own words: (layer, what it does, who holds it)
    ("Sources", "The databases and control systems the operation already runs. The architecture reads them and never replaces them.", "the operator, unchanged"),
    ("Sensing", "Cameras, detectors and instruments, the ones in place plus any the design adds, sized from the data they send.", "the operator, at its sites"),
    ("Adapters", "One adapter per kind of source. Each owns its contract, its retries and its ordering, and is the only door data comes in by.", "the operator, in its country"),
    ("Object model", "The operation held as typed objects, properties and links: the ontology every model and person works from.", "the operator, on its own infrastructure"),
    ("Inference", "Open weights models only, placed at the edge, at the site or on one node in the country, by latency and by what happens when the link drops.", "the operator, self hosted"),
    ("Services", "What the architecture computes over the object model: forecasts, detections, joins and the evidence behind each.", "the operator, in its country"),
    ("Surfaces", "Where people read the result and a named person decides. Approved actions are written one way back into the system that owns them.", "a named person at the operator"),
]
ARC_PATTERNS = {  # one line per deployment pattern in patterns(), in this page's own words
    "Frontier reasoning node": "Eight 141 GB GPUs run a frontier open weights model at FP8, on a node the operator owns or one hosted in its country.",
    "80 GB GPU server": "80 GB GPUs, from one card on a site server up to a node of eight, run an open weights model at INT4, owned at the site or in the country.",
    "One inference card": "One 48 GB inference card, up to one server of eight, at the site or in the country. No frontier model is needed.",
    "No new compute": "The design runs on servers and software the operator already has. Nothing new is bought.",
}


def sovereign_architecture(ds, today):
    """/sovereign-ai-architecture/: the locked term 'sovereign AI architecture'. Built from published data only (designs.jsonl and each
    design's At a glance compute figure, through layers() and patterns()); new wording, never the reference architectures page's lead."""
    n = len(ds)
    countries = Counter(d["country"] for d in ds)
    sectors = sorted({d["sector"] for d in ds})
    objs, links_, models = sum(d.get("n_objects") or 0 for d in ds), sum(d.get("n_links") or 0 for d in ds), sum(d.get("n_models") or 0 for d in ds)
    human = sum(1 for d in ds if d.get("human_loop"))
    pats = patterns(ds)
    pat_of = {d["design_id"]: a for a, _b, g in pats for d in g}
    answer = (f"A sovereign AI architecture is a way of building AI so that the models, the data and the compute all stay under the control of the "
              f"operator that runs them: open weights models, self hosted in the operator's own country, on hardware it owns or controls, with no third "
              f"party AI service anywhere in the serving path. It is built in seven layers, from the systems of record at the bottom to the screens where "
              f"a named person decides at the top. CodeNinja Atoms has published {n} worked designs in this architecture, across {len(sectors)} sectors in "
              + ", ".join(f"{the(c)} ({k})" for c, k in countries.most_common()) + ".")
    reads = {"Object model": f"{objs} objects and {links_} typed links across {n} designs",
             "Inference": f"{models} open weights model choices",
             "Surfaces": f"{human} of {n} designs name the person who approves"}
    lrows = [[f"<strong>{i + 1}. {E(a)}</strong>", E(b), E(c), E(reads.get(a, f"all {n} designs"))] for i, (a, b, c) in enumerate(ARC_LAYERS)]
    prows = [[f"<strong>{E(a)}</strong>", E(ARC_PATTERNS.get(a, b)), str(len(g)), ", ".join(link(d) for d in g)] for a, b, g in pats]
    wrows = [[link(d), E(d["sector"]), E(d["country"]), E(pat_of.get(d["design_id"], "")),
              (f'<a href="https://doi.org/{E(d["doi"])}">{E(d["doi"])}</a>' if d.get("doi") else "")] for d in ds]
    rules = [("Open weights only", f"Every model in every one of the {n} designs is open weights, with its licence named. No closed model serves a request."),
             ("In country", "Inference, the object model and the data stay in the operator's country, on hardware it owns or controls."),
             ("Read, never replace", "The architecture reads the systems the operation already runs and writes back only what a named person approved.")]
    body = (f'<p class="eyebrow">Sovereign AI · Architecture</p><h1>Sovereign AI architecture</h1>'
            f'<p class="lead">{E(answer)}</p>'
            f'<div class="stats"><span><b>7</b>layers</span><span><b>{len(pats)}</b>deployment patterns</span><span><b>{n}</b>worked designs</span>'
            f'<span><b>{len(sectors)}</b>sectors</span><span><b>{len(countries)}</b>countries</span></div>'
            + '<h2 id="layers">The seven layers of a sovereign AI architecture</h2>'
            + f'<p class="ans">Read bottom up. Each layer runs on infrastructure the operator controls; the right column is read from the {n} published designs.</p>'
            + table(["Layer", "What it does", "Held by", "In the published designs"], lrows)
            + '<h2 id="patterns">Sovereign AI architecture patterns</h2>'
            + f'<p class="ans">The same seven layers deploy in {len(pats)} ways. Each design is placed by rule from its own compute figure, so the pattern is the hardware the operator has to own.</p>'
            + table(["Pattern", "Hardware", "Designs", "Which"], prows)
            + '<h2 id="rules">What makes an AI architecture sovereign</h2>'
            + '<ul class="ans">' + "".join(f"<li><b>{E(a)}.</b> {E(b)}</li>" for a, b in rules) + '</ul>'
            + '<h2 id="designs">Worked designs in a sovereign AI architecture</h2>'
            + '<p class="ans">Newest first. Each is a complete design for one real operation, free to reuse under CC BY 4.0 with a DOI.</p>'
            + table(["Design", "Sector", "Country", "Pattern", "DOI"], wrows)
            + f'<p class="src">Built from the published designs only: designs.jsonl in the <a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">dataset</a> '
              f'and each paper\'s At a glance compute figure. Each design with its compute and three year cost, side by side, at '
              f'<a href="{BASE}/{SOV}/">sovereign AI reference architectures</a>. Designed on <a href="{BASE}/praxis/">Praxis</a>; object models load into '
              f'<a href="{BASE}/hyper-ontology/">Hyper Ontology</a>. Updated {today}.</p>')
    title = "Sovereign AI Architecture: Layers, Patterns and Worked Designs | CodeNinja Atoms"
    desc = f"Sovereign AI architecture: open weights self hosted in country, seven layers, {len(pats)} deployment patterns and {n} worked designs by sector."
    ld = ld_pair(ARC, "Sovereign AI architecture", desc, today, ["sovereign AI architecture", "sovereign AI", "AI architecture", "open weights"],
                 "What is a sovereign AI architecture?", answer,
                 [{**d, "title": d["short"]} if "open source" in d["title"].lower() else d for d in ds])  # brand language: the short name where a title says open source
    md = md_head("Sovereign AI architecture", ARC, answer)
    md += ["## The seven layers of a sovereign AI architecture", ""] + md_table(["Layer", "What it does", "Held by", "In the published designs"],
          [[f"{i + 1}. {a}", b, c, reads.get(a, f"all {n} designs")] for i, (a, b, c) in enumerate(ARC_LAYERS)]) + [""]
    md += ["## Sovereign AI architecture patterns", ""] + md_table(["Pattern", "Hardware", "Designs", "Which"],
          [[a, ARC_PATTERNS.get(a, b), len(g), ", ".join(f"[{d['short']}]({d['url']})" for d in g)] for a, b, g in pats]) + [""]
    md += ["## What makes an AI architecture sovereign", ""] + [f"- **{a}.** {b}" for a, b in rules] + [""]
    md += ["## Worked designs in a sovereign AI architecture", ""] + md_table(["Design", "Sector", "Country", "Pattern", "DOI"],
          [[f"[{d['short']}]({d['url']})", d["sector"], d["country"], pat_of.get(d["design_id"], ""), d.get("doi", "")] for d in ds])
    md += ["", f"See also: {others_md(ARC)}."]
    write(ARC, title, desc, body, ld, md)
    return n


def main():
    ds = designs()
    today = datetime.date.today().isoformat()
    n = sovereign(ds, today)
    no = ontology(ds, today)
    ni = industrial(ds, today)
    npy = physical(ds, today)
    nl = self_improving(ds, today)
    nd = industrial_data(ds, today)
    na = sovereign_architecture(ds, today)
    print(f"{SOV}/ {n} designs")
    print(f"{ONT}/ {no} objects")
    print(f"{IND}/ {ni} designs")
    print(f"{PHY}/ {npy} worked examples")
    print(f"{RSI}/ {nl} RSI loops, {len(ds)} designs")
    print(f"{DAT}/ {nd} objects")
    print(f"{ARC}/ {na} worked designs")


if __name__ == "__main__":
    main()
