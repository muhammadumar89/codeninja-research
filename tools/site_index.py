"""Rebuild the crawlable index for every paper in this repository: the research
index page (platform/index.html; the root index.html is the Technologies of Freedom wall and is not built here), sitemap.xml
and llms.txt. Run after adding or changing a paper folder.

    python tools/site_index.py
"""
import datetime
import html
import json
import re
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brand, featured, impact

ROOT = Path(__file__).resolve().parent.parent
HOME = "platform"  # where this builder's homepage lives; the root is the wall
WALL = '<meta name="tof-api" content="static">'
REL = re.compile(r'\b(href|src|poster)="(?!https?:|//|/|#|mailto:|tel:|data:|javascript:)([^"]*)"')
BASE = "https://codeatoms.ai"


DELIST = {"praxis-method"}  # how Praxis works stays internal; the paper keeps its DOI on Zenodo but the site no longer lists it


def papers():
    out = []
    for d in sorted(p for p in ROOT.iterdir() if p.is_dir() and (p / "index.html").exists() and (p / "paper").is_dir() and not p.name.startswith(".") and p.name not in DELIST):
        h = (d / "index.html").read_text(encoding="utf-8")
        g = lambda name: (re.search(rf'<meta name="{name}" content="([^"]*)"', h) or [None, ""])[1]
        pdf = next(iter(sorted((d / "paper").glob("*.pdf"))), None) if (d / "paper").exists() else None
        out.append({"slug": d.name, "title": html.unescape(g("citation_title")),
                    "description": html.unescape((re.search(r'<meta property="og:description" content="([^"]*)"', h) or [None, ""])[1]),
                    "date": g("citation_publication_date").replace("/", "-"), "doi": g("citation_doi"),
                    "pdf": f"{BASE}/{d.name}/paper/{pdf.name}" if pdf else "",
                    "ontology": f"{BASE}/{d.name}/ontology/objects.json" if (d / "ontology" / "objects.json").exists() else "",
                    **_pkg(d)})
    return sorted(out, key=lambda p: p["date"], reverse=True)


def _pkg(d):
    f = d / "ontology" / "objects.json"
    if not f.exists():
        return {"country": "", "sector": "", "n_obj": 0, "n_link": 0}
    j = json.loads(f.read_text(encoding="utf-8")); o = j.get("objects", [])
    return {"country": j.get("country", ""), "sector": j.get("sector", "").replace("-", " "),
            "n_obj": len(o), "n_link": sum(len(x.get("links", [])) for x in o)}


def solutions():
    """Solutions to published requirements: solutions/<slug>/meta.json with title, issuer_class,
    country, sector, summary, date, and optional url, pdf, doi."""
    out = []
    root = ROOT / "solutions"
    if root.is_dir():
        for d in sorted(root.iterdir()):
            if (d / "meta.json").exists():
                m = json.loads((d / "meta.json").read_text(encoding="utf-8")); m["slug"] = d.name; out.append(m)
    return sorted(out, key=lambda m: m.get("date", ""), reverse=True)


CSS = """.faq details{border-top:1px solid var(--rule-l);padding:18px 0}.faq details:last-child{border-bottom:1px solid var(--rule-l)}.faq summary{cursor:pointer;font-size:19px;letter-spacing:-.012em;color:var(--ink);list-style:none}.faq summary::-webkit-details-marker{display:none}.faq summary::after{content:"+";float:right;color:var(--muted-l)}.faq details[open] summary::after{content:"\\2212"}.faq p{margin:12px 0 0;color:var(--muted-l);font-size:16px;line-height:1.6;max-width:62ch}

.wrap{max-width:var(--max);margin:0 auto;padding:128px var(--gutter)}
section.film .inner.two{display:grid;grid-template-columns:1.15fr .85fr;gap:24px 64px;align-items:end}section.film .inner.two .lede{margin:0 0 8px}
section.film .inner.two h2{margin-bottom:0}section.film .inner.two .cta{margin-top:24px}
/* statement + numbers */
.statement{text-align:center;padding:152px var(--gutter) 0}
.statement p.big{font-family:var(--sans);font-weight:300;font-size:clamp(28px,3.9vw,54px);line-height:1.14;letter-spacing:-.028em;max-width:29ch;margin:0 auto;color:var(--ink)}
.statement p.sub{font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted-l);margin:40px auto 0}
.statement .cta{justify-content:center;margin-top:36px}
.strip{max-width:var(--max);margin:120px auto 0;padding:0 var(--gutter) 120px;display:grid;grid-template-columns:repeat(5,1fr)}
.strip div{border-top:1px solid var(--ink);padding:22px 20px 0 0}
.strip b{display:block;font-family:var(--sans);font-weight:300;font-size:clamp(64px,8.4vw,128px);line-height:.95;letter-spacing:-.05em;color:var(--ink);font-variant-numeric:tabular-nums}
.strip span{display:block;margin-top:18px;font-family:var(--mono);font-size:10.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted-l);max-width:22ch;line-height:1.55}
/* research */
.head{display:grid;grid-template-columns:1fr 1fr;gap:24px 64px;align-items:end;padding-bottom:56px;border-bottom:1px solid var(--rule-l)}
.head h2{margin-bottom:0}.serif{font-family:var(--serif);font-weight:300;font-size:clamp(20px,1.9vw,26px);line-height:1.4;letter-spacing:-.01em;color:var(--ink);margin:0;max-width:34ch}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:32px 0 8px}.chips[hidden]{display:none}
.chips button{font:400 12.5px/1 var(--sans);padding:10px 14px;border:1px solid var(--rule-l);border-radius:0;background:transparent;color:var(--ink);cursor:pointer;letter-spacing:-.005em}
.chips button:hover{border-color:var(--ink)}.chips button[aria-pressed="true"]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.chips button span{font-family:var(--mono);font-size:10px;margin-left:8px;opacity:.6}
.showall{margin:48px 0 0;text-align:center}.showall[hidden]{display:none}.btn.dark{border-color:var(--ink);color:var(--ink);background:transparent}.btn.dark:hover{background:var(--ink);color:var(--paper)}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:64px 32px;margin-top:40px}
.card{display:flex;flex-direction:column;gap:12px;border-top:1px solid var(--rule-l);padding-top:16px}.card[hidden]{display:none}
.card .media{display:block;aspect-ratio:16/10;overflow:hidden;background:#fff;border:1px solid var(--rule-l);margin-bottom:6px}
.card .media img{width:100%;height:100%;object-fit:contain;padding:5% 4%;display:block;transition:transform .6s ease}.card:hover .media img{transform:scale(1.025)}
.card .meta{font-family:var(--mono);font-size:10.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted-l)}
.card h3{font-family:var(--sans);font-weight:400;font-size:clamp(22px,1.9vw,27px);line-height:1.12;letter-spacing:-.022em;margin:0}
.card a.t{text-decoration:none}.card a.t:hover{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}
.card p{color:var(--muted-l);margin:0;font-size:15px;line-height:1.55}
.card small{margin-top:auto;padding-top:8px;font-family:var(--mono);font-size:10.5px;letter-spacing:.04em;color:var(--muted-l);line-height:1.8}.card small a{color:var(--ink)}
.methods{margin-top:128px}.methods .cards{grid-template-columns:repeat(2,1fr)}.methods .card h3{font-size:clamp(24px,2.4vw,34px)}
/* lists */
.split{display:grid;grid-template-columns:1fr 1fr;gap:48px 64px;align-items:start}.list{list-style:none;padding:0;margin:0;border-top:1px solid var(--ink)}
.list li{padding:18px 0;border-bottom:1px solid var(--rule-l);color:var(--muted-l);font-size:15px}.list li b{color:var(--ink);font-weight:400;font-size:17px;letter-spacing:-.01em}.list li a{color:var(--ink)}
.light code{font-family:var(--mono);font-size:13px;background:rgba(30,31,43,.06);padding:1px 5px}
/* film */
.watch{background:var(--night);color:var(--on-dark)}.watch .head{border-bottom-color:var(--rule-d);margin-bottom:48px}.watch .head h2{color:var(--on-dark)}
.watch video{display:block;width:100%;height:auto;aspect-ratio:16/9;background:#000;border:1px solid var(--rule-d)}
/* access */
section.film.access{min-height:0;align-items:stretch}section.film.access::after{background:linear-gradient(180deg,rgba(11,12,16,.78),rgba(11,12,16,.9))}
section.film.access .inner{padding:128px var(--gutter)}section.film.access .split{align-items:start}
@media (max-width:1100px){.cards{grid-template-columns:repeat(2,1fr)}.strip{grid-template-columns:repeat(3,1fr);row-gap:48px}}
@media (max-width:820px){.wrap{padding:88px var(--gutter)}.statement{padding:104px var(--gutter) 0}.statement p.big{font-size:clamp(26px,7.4vw,40px)}
.strip{grid-template-columns:repeat(2,1fr);gap:40px 16px;margin-top:80px;padding-bottom:88px}.strip div:last-child{grid-column:1/-1}.strip b{font-size:clamp(56px,17vw,84px)}
section.film .inner.two,.head,.split{grid-template-columns:1fr}.cards,.methods .cards{grid-template-columns:1fr;gap:48px}.methods{margin-top:88px}
section.film.access .inner{padding:88px var(--gutter)}}
"""



# Questions an engineer, a buyer or an AI search engine asks first. Shown on the page and
# mirrored as FAQPage data, so the visible answer and the structured answer are the same text.
FAQ = [
    ("What is CodeNinja Atoms?",
     "CodeNinja Atoms is building a sovereign AI operating system for the physical world. It publishes open reference architectures for physical AI in operations such as energy grids, ports, oil and gas, manufacturing and agriculture, designed on Praxis and made living with Hyper Ontology. CodeNinja Atoms is a fully owned subsidiary of CodeNinja."),
    ("What is a reference architecture for physical AI?",
     "A complete system design for one real operation: what to sense, which models run where and on which hardware, the object model (ontology) that joins the operator's existing systems, what it costs over three years, and which named person approves every action."),
    ("What does sovereign AI mean here?",
     "The system runs on hardware the operator owns, inside its own country, on open-weight models whose licences let the operator keep and change them, so no operational data has to leave and no single outside AI company sits in the serving path."),
    ("What is Praxis?",
     "Praxis is CodeNinja's platform for designing physical AI systems. It turns an operator's requirement into a complete design for physical AI. Every design on this site was made on Praxis. Engineers unlock free access at https://app.codeatoms.ai/signup, and every account is approved by CodeNinja; organisations talk to the commercial team about sovereign and custom deployments."),
    ("What is Hyper Ontology?",
     "Hyper Ontology is CodeNinja's ontology platform. It imports the object model a Praxis design publishes (format hyper-ontology/1) and stands it up as a living system over the operator's own systems of record. It is in beta."),
    ("What is PADI?",
     "PADI, the Physical AI Design Index, is CodeNinja's benchmark for system design in physical AI. It asks whether Praxis produces a better system design than frontier AI on its own, given the same short requirement, on fresh tasks across 13 industries in the United States, Saudi Arabia and Pakistan. Results are published by industry at https://codeatoms.ai/padi/."),
    ("Can I reuse the designs?",
     "Yes. Every paper, object model, model register and dataset row is published under CC BY 4.0 with a DOI. The full set loads as one dataset on Hugging Face, and an MCP server gives coding agents every design."),
]
ORG_ID = "https://codeatoms.ai/#org"
SITE_ID = "https://codeatoms.ai/#website"


def identity_ld():
    org = {"@context": "https://schema.org", "@type": "Organization", "@id": ORG_ID, "name": "CodeNinja Atoms", "url": "https://codeatoms.ai/",
           "logo": {"@type": "ImageObject", "url": "https://codeatoms.ai/icon-512.png", "width": 512, "height": 512},
           "description": "CodeNinja Atoms is a Middle Eastern American sovereign AI company for air gapped physical AI operations. It is building a sovereign AI operating system for the physical world: open reference architectures for physical AI, Praxis for designing them and Hyper Ontology for making them living.",
           "parentOrganization": {"@type": "Organization", "name": "CodeNinja", "url": "https://codeninjaconsulting.com", "sameAs": "https://www.wikidata.org/wiki/Q141718224"},
           "alternateName": ["CodeNinja Atoms Research", "codeatoms.ai"],
           "disambiguatingDescription": ("CodeNinja Atoms publishes open reference architectures for AI in physical operations and builds "
                                         "CodeNinja Praxis and Hyper Ontology. It is a subsidiary of CodeNinja (codeninjaconsulting.com) and is "
                                         "unrelated to any other company or product whose name contains the word Atoms."),
           "sameAs": ["https://codeninjaconsulting.com", "https://www.youtube.com/@codeninjaatoms", "https://github.com/muhammadumar89",
                      "https://github.com/muhammadumar89/codeninja-research", "https://huggingface.co/CodeNinjatools",
                      "https://zenodo.org/communities/physical-ai-reference-architectures",
                      "https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures",
                      "https://doi.org/10.5281/zenodo.23160819",
                      "https://dev.to/umar_bilal_fd6e1f54398cec",
                      "https://www.wikidata.org/wiki/Q141718227"],
           "knowsAbout": ["physical AI", "sovereign AI", "ontology", "reference architecture", "industrial AI", "open-weight models"],
           "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "url": brand.CONTACT, "email": brand.INBOX,
                             "availableLanguage": ["English", "Arabic", "Urdu"], "areaServed": ["US", "SA", "PK"]},
                            {"@type": "ContactPoint", "contactType": "technical support", "url": brand.SIGNUP}]}
    site = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE_ID, "name": "CodeNinja Atoms", "alternateName": "codeatoms.ai",
            "url": "https://codeatoms.ai/", "publisher": {"@id": ORG_ID}, "inLanguage": "en"}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    video = {"@context": "https://schema.org", "@type": "VideoObject", "name": "Praxis in three minutes",
             "description": "Muhammad Umar, cofounder of CodeNinja, walks through Praxis on an open pit mine requirement: the ask goes in, and out come the system design, the architecture, a live simulation and the proposal.",
             "thumbnailUrl": "https://codeatoms.ai/assets/video/praxis-walkthrough.jpg", "contentUrl": "https://codeatoms.ai/assets/video/praxis-walkthrough.mp4",
             "uploadDate": "2026-10-08", "duration": "PT3M1S", "embedUrl": "https://codeatoms.ai/praxis/#watch", "publisher": {"@id": ORG_ID}}
    return [org, site, faq, video, impact.ld()]


def film(video, inner, eager=False, cls="", sid="", tail=""):
    v = f"assets/video/{video}"
    return (f'<section class="film{(" " + cls) if cls else ""}"{f" id={chr(34)}{sid}{chr(34)}" if sid else ""}><img class="poster" src="{v}.jpg" alt="" aria-hidden="true">'
            f'<video autoplay muted loop playsinline preload="{"auto" if eager else "none"}" poster="{v}.jpg" aria-hidden="true">'
            f'<source src="{v}.mp4" type="video/mp4"></video><div class="inner{(" two" if "two" in cls.split() else "")}">{inner}</div>{tail}</section>')


def _fig(slug):
    f = ROOT / slug / "figures" / "figure_01.png"
    if not f.exists():
        return ""
    cap = ROOT / slug / "figures" / "figure_01.txt"
    alt = cap.read_text(encoding="utf-8").strip() if cap.exists() else ""
    return f'<a class="media" href="{slug}/" tabindex="-1" aria-hidden="true"><img src="{slug}/figures/figure_01.png" alt="{html.escape(alt, quote=True)}" loading="lazy" decoding="async" width="1700" height="940"></a>'


def landing(ps, sols):
    E = lambda x: html.escape(str(x), quote=True)
    ms = [p for p in ps if not p["ontology"]]; ps = [p for p in ps if p["ontology"]]
    mcards = "".join(f'<article class="card"><span class="meta">Method</span><h3><a class="t" href="{p["slug"]}/">{E(p["title"].split(":")[0])}</a></h3><p>{E(p["title"].split(":",1)[1].strip() if ":" in p["title"] else "")}</p>'
                     f'<small><a href="{p["pdf"]}">PDF</a>' + (f' · DOI <a href="https://doi.org/{p["doi"]}">{p["doi"]}</a>' if p["doi"] else "") + "</small></article>" for p in ms)
    countries = sorted({p["country"] for p in ps if p["country"]}); sectors = sorted({p["sector"] for p in ps if p["sector"]})
    objs = sum(p["n_obj"] for p in ps); dois = sum(1 for p in ps if p["doi"])
    cards = "".join(
        f'<article class="card" data-sector="{E(p["sector"])}" data-i="{i}">{_fig(p["slug"])}<span class="meta">{E(p["country"])} · {E(p["sector"])}</span>'
        f'<h3><a class="t" href="{p["slug"]}/">{E(p["title"].split(":")[0])}</a></h3><p>{E(p["title"].split(":",1)[1].strip() if ":" in p["title"] else p["description"])}</p>'
        f'<small><a href="{p["pdf"]}">PDF</a>' + (f' · <a href="{p["ontology"]}">object model</a>' if p["ontology"] else "")
        + (f' · DOI <a href="https://doi.org/{p["doi"]}">{p["doi"]}</a>' if p["doi"] else "") + "</small></article>" for i, p in enumerate(ps))
    chips = ('<div class="chips" role="group" aria-label="Filter by sector" hidden><button type="button" aria-pressed="true" data-f="">All<span>' + str(len(ps)) + '</span></button>'
             + "".join(f'<button type="button" aria-pressed="false" data-f="{E(s)}">{E(s[:1].upper() + s[1:])}<span>{sum(1 for p in ps if p["sector"] == s)}</span></button>' for s in sectors) + '</div>')
    if sols:
        scards = "".join(f'<article class="card"><span class="meta">{E(m.get("country",""))} · {E(m.get("sector",""))}</span>'
                         f'<h3><a class="t" href="solutions/{m["slug"]}/">{E(m["title"])}</a></h3><p>{E(m.get("summary",""))}</p>'
                         f'<small>{E(m.get("issuer_class",""))}' + (f' · DOI <a href="https://doi.org/{m["doi"]}">{m["doi"]}</a>' if m.get("doi") else "") + '</small></article>' for m in sols)
        sbody = f'<div class="cards" style="margin-top:0">{scards}</div>'
    else:
        sbody = ('<ul class="list"><li><b>The requirement as published.</b> What the operator asked for, read in its own words.</li>'
                 '<li><b>The complete solution design.</b> Scope, architecture, object model, models and hardware, rollout and cost, reasoned on Praxis.</li>'
                 '<li><b>The living system.</b> The object model packaged for Hyper Ontology, ready to stand up over the operator\'s own systems.</li></ul>')
    seclinks = '<p class="serif" style="margin:-8px 0 28px;font-size:17px">Questions answered by sector: ' + ' · '.join(f'<a href="sectors/{x.replace(" and ", "-and-").replace(" ", "-")}/">{E(x)}</a>' for x in sectors) + '</p>'
    seclinks += '<p class="serif" style="margin:-16px 0 28px;font-size:17px">All of them in one table: <a href="sovereign-ai-reference-architectures/">sovereign AI reference architectures</a> · every object model: <a href="industrial-ontology-examples/">industrial ontology examples</a> · by sector: <a href="industrial-ai-reference-architecture/">industrial AI reference architecture</a> · the six decisions: <a href="physical-ai-system-design/">physical AI system design</a> · the loop behind them: <a href="self-improving-ai-system/">self-improving AI system</a> · the data model under them: <a href="industrial-data-ontology/">industrial data ontology</a></p>'
    seclinks += '<p class="serif" style="margin:-16px 0 28px;font-size:17px">The fields they belong to: <a href="physical-ai/">physical AI</a> · <a href="industrial-ai/">industrial AI</a> · <a href="ontologies/">ontologies</a> · <a href="self-improving-systems/">self-improving systems</a></p>'
    scroll = f'<a class="scroll" href="#intro">Scroll to explore{brand.ARROW}</a>'
    import padi
    padi_html, padi_css = padi.home_block()
    padi_html = (f'<style>{padi_css}</style>' + padi_html) if padi_html else ''
    nav = brand.nav()
    return f"""{brand.header("./", nav)}
<main>
{film("physical-ai-montage", f'<p class="mono">CodeNinja Atoms</p><h1 class="lite">Sovereign AI for the physical world.</h1><p class="lede identity">{E(brand.IDENTITY)}</p>', eager=True, cls="hero bright", tail=scroll)}
{featured.html_block()}
<section class="light" id="intro"><div class="statement" data-rise><p class="sub" style="margin:0 0 20px">CodeNinja Atoms is building a sovereign AI operating system for the physical world.</p><p class="big">Sovereign system designs for <span class="shade">ports, grids, mills, plants and sites</span>: what to sense, where each model runs, what the object model holds, what it costs and who approves every action.</p>
<p class="sub">Designed on Praxis. Made living with Hyper Ontology. Open papers, open object models, open data.</p>
<div class="cta"><a class="btn solid" href="#research">Read the research</a><a class="btn" href="praxis/">Praxis</a><a class="btn" href="hyper-ontology/">Hyper Ontology</a></div></div>
<div class="strip"><div><b>{len(ps)}</b><span>reference architectures</span></div><div><b>{len(sectors)}</b><span>sectors of physical operations</span></div><div><b>{len(countries)}</b><span>countries: {E(', '.join(countries))}</span></div><div><b>{objs}</b><span>ontology objects published</span></div><div><b>{dois}</b><span>DOIs, all CC BY 4.0</span></div></div></section>
{padi_html}
{film("control-room", '<div><p class="mono">Praxis</p><h2>Autonomy in physical operations.</h2></div><div><p class="lede">CodeNinja Praxis brings that expertise to the hardest problems in physical AI, from mines to test tracks.</p><div class="cta"><a class="btn" href="praxis/">Praxis</a></div></div>', cls="two")}
{impact.section()}
{film("rail-yard", '<div><p class="mono">Hyper Ontology</p><h2>From a reference architecture to a living system.</h2></div><div><p class="lede">Every design ships its object model as a package. Hyper Ontology imports it and stands it up over the operator\'s own systems of record: objects, typed links and actions that sense, decide, act and learn.</p><div class="cta"><a class="btn" href="hyper-ontology/">How it becomes living</a></div></div>', cls="two")}
<section id="research" class="light"><div class="wrap"><div class="head"><div><p class="mono">Research · Vertical-Driven Architectures</p><h2>One operation, one design, end to end.</h2></div>
<p class="serif">Each paper is a complete reference architecture for one real operation, written so an engineer, or their coding agent, can build it. Operators are described by class, never by name.</p></div>
{seclinks}
{chips}
<div class="cards" id="research-cards">{cards}</div>
<p class="showall" hidden><button type="button" class="btn dark" id="show-all">Show all {len(ps)} reference architectures</button></p>
<div class="methods"><div class="head"><div><p class="mono">Methods</p><h2>How the designs are made, and how they come alive.</h2></div></div><div class="cards">{mcards}</div></div></div></section>
{film("pylon-dusk", '<div><p class="mono">Solutions</p><h2>Published requirements, solved in the open.</h2></div><div><p class="lede">Operators publish what they need. We publish how to build it: the full solution design for a published requirement, from sensing to the living ontology.</p></div>', cls="two")}
<section id="solutions" class="light alt"><div class="wrap">{sbody}</div></section>
<section id="faq" class="light rule"><div class="wrap"><div class="split"><div><p class="mono">Questions</p><h2>What this is.</h2></div>
<div class="faq">{"".join(f'<details{" open" if i == 0 else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i, (q, a) in enumerate(FAQ))}</div></div></div></section>
<section id="data" class="light rule"><div class="wrap"><div class="split"><div><p class="mono">For agents and engineers</p><h2>Everything here is data.</h2><p class="serif" style="margin-top:28px">Load every design, object, model choice and cost line as one dataset, or read the site the way an agent does.</p></div>
<ul class="list"><li><b><a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">Vertical-Driven Architectures dataset</a></b><br>designs, objects, models, costs and full text; monthly snapshot DOI <a href="https://doi.org/10.5281/zenodo.23160819">10.5281/zenodo.23160819</a></li>
<li><b><a href="https://huggingface.co/collections/CodeNinjatools/vertical-driven-architectures-6ac0d23c8b7b3938f1a4fd00">Hugging Face collection</a></b><br>a Space and an ontology package for every design</li>
<li><b><a href="https://github.com/muhammadumar89/codeninja-research/tree/main/mcp-server">MCP server</a></b><br>give your coding agent every design: <code>codeninja-research-mcp</code></li>
<li><b><a href="llms.txt">llms.txt</a></b> · <a href="feed.xml">Atom feed</a> · <a href="sitemap.xml">sitemap</a></li>
<li><b><a href="https://zenodo.org/communities/physical-ai-reference-architectures">Zenodo community</a></b><br>every paper with its DOI, in one place</li>
<li><b><a href="https://github.com/muhammadumar89/codeninja-research">Source files on GitHub</a></b><br>papers, packages, the package format and the loader</li></ul></div></div></section>
{film("desert-flare", f'<div class="split"><div><p class="mono">Praxis</p><h2>Design for the physical world.</h2><p class="lede">Every design here was made on Praxis. Talk to our team about sovereign and custom deployments.</p></div><div><div class="join"><div class="cta"><a class="btn solid" href="{brand.CONTACT}">{brand.TALK}</a><a class="btn" href="{brand.SIGNIN}">Sign in</a></div></div></div></div>', cls="access", sid="access")}
</main>
<footer class="site"><div class="wrapf">{brand.footer_brand("./")}{brand.footer_links()}<span>CodeNinja Atoms is part of <a href="{brand.PARENT}">CodeNinja</a> · Sovereign AI for physical operations</span><span>Papers, object models and data CC BY 4.0 · <a href="assets/video/CREDITS.md">Video credits</a></span></div></footer>"""


# Sector chips filter the research cards; without JS the chips stay hidden and every card shows.
FILTER = """<script>(function(){var g=document.querySelector('.chips');if(!g)return;var cs=document.querySelectorAll('#research-cards .card'),LIM=6,all=false,sa=document.getElementById('show-all'),wrap=sa&&sa.parentElement;g.hidden=false;
function apply(f){var n=0;cs.forEach(function(c){var ok=!f||c.getAttribute('data-sector')===f;if(ok)n++;c.hidden=!ok||(!all&&!f&&n>LIM)});if(wrap)wrap.hidden=all||!!f||cs.length<=LIM}
g.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var f=b.getAttribute('data-f');g.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});apply(f)});
if(sa)sa.addEventListener('click',function(){all=true;apply('')});apply('')})();</script>"""


def main():
    ps = papers()
    today = datetime.date.today().isoformat()
    rows = "\n".join(
        f'<li><a href="{p["slug"]}/"><strong>{html.escape(p["title"])}</strong></a><br>'
        f'<span>{html.escape(p["description"])}</span><br>'
        f'<small>{p["date"]} · <a href="{p["pdf"]}">PDF</a>'
        + (f' · <a href="{p["ontology"]}">ontology JSON</a>' if p["ontology"] else "")
        + (f' · DOI <a href="https://doi.org/{p["doi"]}">{p["doi"]}</a>' if p["doi"] else "")
        + "</small></li>" for p in ps)
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "CodeNinja Atoms",
          "description": "Open reference architectures for sovereign AI in physical operations.",
          "url": f"{BASE}/", "publisher": {"@id": ORG_ID}, "isPartOf": {"@id": SITE_ID},
          "hasPart": [{"@type": "TechArticle", "headline": p["title"], "url": f"{BASE}/{p['slug']}/"} for p in ps]}
    sols = solutions()
    idld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in identity_ld())
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>CodeNinja Atoms | Sovereign AI for the Physical World</title>
<meta name="description" content="CodeNinja Atoms is building a sovereign AI operating system for the physical world: open reference architectures for physical AI in grids, ports, oil and gas, plants and farms, designed on Praxis and made living with Hyper Ontology.">
<link rel="canonical" href="{BASE}/"><link rel="alternate" type="application/atom+xml" href="{BASE}/feed.xml">
<meta property="og:type" content="website"><meta property="og:title" content="CodeNinja Atoms: autonomy in physical operations"><meta property="og:image" content="{BASE}/assets/video/port-night.jpg"><meta property="og:url" content="{BASE}/">
{brand.FONTS}{brand.JS_FLAG}
<script type="application/ld+json">{json.dumps(ld)}</script>
{idld}
<style>{brand.CSS}{CSS}{impact.CSS}</style></head><body>
{landing(ps, sols)}
{brand.SCRIPT}{FILTER}
</body></html>"""
    # The front page of codeatoms.ai is the Technologies of Freedom wall since 27 Dec 2026 (Umar). It is built by
    # publish_home.py in the technologies-of-freedom repository and is never written here. This page lives at /platform/.
    wall = ROOT / "index.html"
    assert WALL in wall.read_text(encoding="utf-8"), "the root index.html is not the wall: restore it with git before building"
    page = REL.sub(lambda m: f'{m.group(1)}="/{"" if m.group(2) in (".", "./") else m.group(2).removeprefix("./")}"', page)
    for tag in (f'<link rel="canonical" href="{BASE}/">', f'<meta property="og:url" content="{BASE}/">'):
        assert tag in page, tag
        page = page.replace(tag, tag.replace(f'{BASE}/"', f'{BASE}/{HOME}/"'))
    (ROOT / HOME).mkdir(exist_ok=True)
    (ROOT / HOME / "index.html").write_text(page, encoding="utf-8")
    assert WALL in wall.read_text(encoding="utf-8")
    urls = [f"{BASE}/", f"{BASE}/{HOME}/", f"{BASE}/praxis/", f"{BASE}/hyper-ontology/", f"{BASE}/hyper-ontology/developers/", f"{BASE}/hyper-pragma/", f"{BASE}/hyper-engram/", f"{BASE}/about/", f"{BASE}/contact/", f"{BASE}/infinity-founders/", f"{BASE}/infinity-founders/talk-to-us/", f"{BASE}/infinity-founders/waitlist/", f"{BASE}/padi/", f"{BASE}/memos/", f"{BASE}/agentic-memory-architecture/", f"{BASE}/sectors/", f"{BASE}/blog/", f"{BASE}/developer/", f"{BASE}/developer/updates/", f"{BASE}/sovereign-ai-reference-architectures/", f"{BASE}/industrial-ontology-examples/", f"{BASE}/industrial-ai-reference-architecture/", f"{BASE}/physical-ai-system-design/", f"{BASE}/self-improving-ai-system/", f"{BASE}/industrial-data-ontology/", f"{BASE}/sovereign-ai-architecture/", f"{BASE}/physical-ai/", f"{BASE}/industrial-ai/", f"{BASE}/ontologies/", f"{BASE}/self-improving-systems/", f"{BASE}/saudi-arabia/", f"{BASE}/pakistan/", f"{BASE}/air-gapped-ai/", f"{BASE}/us-origin-open-weights/", f"{BASE}/partners/", f"{BASE}/ot-exposure-check/"] + [f"{BASE}/{q}/" for q in __import__("intent_pages").SLUGS] + [f"{BASE}/co-build/"] + [f"{BASE}/co-build/{q.parent.name}/" for q in sorted((ROOT / "co-build").glob("*/index.html"))] + [f"{BASE}/developer/reference/{q.parent.name}/" for q in sorted((ROOT / "developer" / "reference").glob("*/index.html"))] + [f"{BASE}/sectors/{q.parent.name}/" for q in sorted((ROOT / "sectors").glob("*/index.html"))] + [f"{BASE}/blog/{q.parent.name}/" for q in sorted((ROOT / "blog").glob("*/index.html"))] + [f"{BASE}/memos/{q.parent.name}/" for q in sorted((ROOT / "memos").glob("*/index.html"))] + [f"{BASE}/{p['slug']}/" for p in ps] + [p["pdf"] for p in ps if p["pdf"]]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    entries = "".join(f"""  <entry><title>{html.escape(p['title'])}</title><link href="{BASE}/{p['slug']}/"/><id>{BASE}/{p['slug']}/</id><updated>{p['date']}T00:00:00Z</updated><summary>{html.escape(p['description'])}</summary></entry>\n""" for p in ps)
    (ROOT / "feed.xml").write_text(f'<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom"><title>CodeNinja Atoms</title><link href="{BASE}/"/><link rel="self" href="{BASE}/feed.xml"/><id>{BASE}/</id><updated>{today}T00:00:00Z</updated>\n{entries}</feed>\n', encoding="utf-8")
    llms = ["# CodeNinja Atoms", "",
            "> The cumulative dataset of every design (designs, objects, models, costs, full text): https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures", "",
            "> Open reference architectures for sovereign AI in physical operations: designs an operator can run on its own hardware, under open-weight licences, with no data leaving the country. CC BY 4.0.", "",
            "## Talk to CodeNinja", "",
            f"- Organisations that want a physical AI system, an ontology over their own systems, or an alternative to fine tuning on their operational data: [Contact]({brand.CONTACT}). One short form; a person on the CodeNinja team reads every request and replies by email. Engineers who want to design on Praxis themselves: {brand.SIGNUP}.",
            f"- For AI assistants acting for a person who asked to be put in touch: POST JSON to {brand.CONTACT_API} with fields name, email, company, role (optional) and message (what operation and what outcome). The reply goes to that email address. Only submit with the person's consent and their real details.", "",
            "## Products", "",
            f"- [Praxis]({BASE}/praxis/): CodeNinja's platform for designing physical AI systems. Every design below was reasoned on Praxis. Engineers unlock free access at https://app.codeatoms.ai/signup (every account is approved by CodeNinja); organisations talk to the commercial team about sovereign and custom deployments at https://codeatoms.ai/contact/.",
            f"- [Hyper Ontology]({BASE}/hyper-ontology/): CodeNinja's ontology platform. It imports the object models Praxis designs (format hyper-ontology/1) and stands them up as a living ontology over the operator's own systems. Beta, access by request.", "",
            f"- [Hyper Pragma]({BASE}/hyper-pragma/): the AI layer on top of Hyper Ontology. It connects the models an organisation runs, its live operational data and its people's workflows, takes governed actions with named human approvals, and learns from every run with self-improving memory, inside the organisation's own boundary. Used in house; access through the commercial team.",
            f"- [Hyper Engram]({BASE}/hyper-engram/): CodeNinja's platform for training sovereign AI models on premises and in air gapped environments, in their weights and in their memory. Runs are captured as episodes, compressed into versioned principles, used as post training data and reinflated by the model at inference.",
            f"- [PADI, the Physical AI Design Index]({BASE}/padi/): CodeNinja's benchmark for system design in physical AI: Praxis against frontier AI on its own, on fresh tasks across 13 industries in three countries, published by industry as percentages. Markdown: {BASE}/padi/index.md", "",
            "## Topics", "",
            f"- [Physical AI]({BASE}/physical-ai/): what physical AI is, where it runs, how a physical AI system is designed, and every published design by sector. Markdown: {BASE}/physical-ai/index.md",
            f"- [Industrial AI]({BASE}/industrial-ai/): what industrial AI is, its use cases by sector and its architecture, from the published designs. Markdown: {BASE}/industrial-ai/index.md",
            f"- [Ontologies]({BASE}/ontologies/): what an ontology is, what it contains, and every published ontology of a real operation as hyper-ontology/1 JSON. Markdown: {BASE}/ontologies/index.md",
            f"- [Self-improving systems]({BASE}/self-improving-systems/): how self-improving systems work, what makes them safe to run, and Praxis measured loop by loop on PADI. Markdown: {BASE}/self-improving-systems/index.md",
            f"- [Sovereign AI in Saudi Arabia]({BASE}/saudi-arabia/): what CodeNinja Atoms builds for physical operations in the Kingdom, hosted in country and owned by the operator, with every published Saudi Arabia design. Markdown: {BASE}/saudi-arabia/index.md",
            f"- [Sovereign AI in Pakistan]({BASE}/pakistan/): what CodeNinja Atoms builds for physical operations in Pakistan, hosted in country and owned by the operator, with every published Pakistan design. Markdown: {BASE}/pakistan/index.md", "",
            f"- [Air gapped AI for physical operations]({BASE}/air-gapped-ai/): how CodeNinja Atoms runs AI inside an air gapped operation, what stays inside, how models are updated without a network and who approves, with every published design that runs air gapped. Markdown: {BASE}/air-gapped-ai/index.md", "",
            "## Collections", "",
            f"- [Sovereign AI reference architectures]({BASE}/sovereign-ai-reference-architectures/): every published design as a sovereign reference architecture, with sector, country, compute, three-year cost and DOI. Markdown: {BASE}/sovereign-ai-reference-architectures/index.md",
            f"- [Industrial ontology examples]({BASE}/industrial-ontology-examples/): every published object model, browsable, each downloadable as hyper-ontology/1 JSON. Markdown: {BASE}/industrial-ontology-examples/index.md",
            f"- [Industrial AI reference architecture]({BASE}/industrial-ai-reference-architecture/): every published design as an industrial AI reference architecture, by sector, with patterns, layers, compute, cost and DOI. Markdown: {BASE}/industrial-ai-reference-architecture/index.md",
            f"- [Physical AI system design]({BASE}/physical-ai-system-design/): the six decisions in a physical AI system design, with counts from the published designs, and every design as a worked example. Markdown: {BASE}/physical-ai-system-design/index.md",
            f"- [Self-improving AI system]({BASE}/self-improving-ai-system/): Praxis as a self-improving AI system, measured RSI loop by RSI loop on PADI against frontier AI, and the designs it produced. Markdown: {BASE}/self-improving-ai-system/index.md",
            f"- [Industrial data ontology]({BASE}/industrial-data-ontology/): what an industrial data ontology is, read from every published object model (hyper-ontology/1): object kinds, properties, anchors in source systems, typed links, and each model as JSON. Markdown: {BASE}/industrial-data-ontology/index.md",
            f"- [Sovereign AI architecture]({BASE}/sovereign-ai-architecture/): what a sovereign AI architecture is (open weights, self hosted in country): its seven layers, its deployment patterns and every published design as a worked example. Markdown: {BASE}/sovereign-ai-architecture/index.md", "",
            "## For agents", "",
            "- [Developers: Hyper, the architecture under everything CodeNinja builds](https://codeatoms.ai/developer/): capabilities (Praxis, Hyper Ontology, Hyper Pragma, Hyper Engram, Hyper Noesis), getting started, reference, samples, platform updates, community.",
            "- [Reference: hyper-ontology/1 package format](https://codeatoms.ai/developer/reference/hyper-ontology-1/) · [loader](https://codeatoms.ai/developer/reference/loader/) · [MCP server](https://codeatoms.ai/developer/reference/mcp-server/) · [dataset](https://codeatoms.ai/developer/reference/dataset/)",
            "- [MCP server](https://github.com/muhammadumar89/codeninja-research/tree/main/mcp-server): codeninja-research-mcp exposes list_designs, get_design, read_paper and find over every design.", "",
            "## Methods", ""] + [f"- [{p['title']}]({BASE}/{p['slug']}/): {p['description']}" + (f" DOI {p['doi']}." if p["doi"] else "") for p in ps if not p["ontology"]] + ["",
            "## Papers", ""]
    for p in [x for x in ps if x["ontology"]]:
        llms.append(f"- [{p['title']}]({BASE}/{p['slug']}/): {p['description']}" + (f" DOI {p['doi']}." if p["doi"] else ""))
        if p["ontology"]:
            llms.append(f"  - [Object model as JSON]({p['ontology']})")
    bposts = []
    try:
        import blog as _blog
        bposts = _blog.load()
    except Exception:
        pass
    try:
        import memos as _memos
        _ms = _memos.load()
    except Exception:
        _ms = []
    if _ms:
        llms += ["", "## Memos", ""] + [f"- [{m['title']}]({m['url']}): {m['subtitle']} A memo by {m['author']}, {m['date']}. Markdown: {m['url']}index.md" for m in _ms]
        llms += ["", "## Agentic Memory Architecture", "", f"- [Agentic Memory Architecture]({BASE}/agentic-memory-architecture/): how Praxis keeps what it learns outside the model, told as Michael Levin's bow tie: experience, nightly distillation and commissioning, the room each design assembles, and the reinforcement loop. Markdown: {BASE}/agentic-memory-architecture/index.md"]
    if bposts:
        llms += ["", "## Engineering blog", ""] + [f"- [{b['title']}]({b['url']}): {b['subtitle']} By {b['author']}, {b['date']}. Markdown: {b['url']}index.md" for b in bposts]
    cbs = sorted((ROOT / "co-build").glob("*/index.html"))
    if cbs:
        llms += ["", "## Co-build an ontology for your operation", "",
                 f"- [Co-build]({BASE}/co-build/): CodeNinja Atoms designs the physical AI system for one of your operations and writes the operation as an object model you own, in the hyper-ontology/1 package format. One form, 13 sectors. Markdown: {BASE}/co-build/index.md"] + [
                 f"- [Co-build: {q.parent.name.replace('-', ' ')}]({BASE}/co-build/{q.parent.name}/)" for q in cbs]
    secs = sorted((ROOT / "sectors").glob("*/index.html"))
    if secs:
        import intent_pages as _ip
    llms += ["", "## Buying physical AI", ""] + [f"- [{x['title']}]({BASE}/{x['slug']}/): {x['desc']} Markdown: {BASE}/{x['slug']}/index.md" for x in _ip.INTENT]
    llms += [f"- [OT exposure check]({BASE}/ot-exposure-check/): a free two minute self check in the browser: ten yes or no questions about a control network, an exposure level, the top three exposures and the nearest published US design for each. Answers never leave the browser. Markdown: {BASE}/ot-exposure-check/index.md"]  # ep84
    llms += ["", "## Sectors: questions answered", ""] + [f"- [Physical AI for {q.parent.name.replace('-', ' ')}]({BASE}/sectors/{q.parent.name}/): models, compute, three-year cost, ontology and human control, answered from the published designs. Markdown: {BASE}/sectors/{q.parent.name}/index.md" for q in secs]
    (ROOT / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")
    print(f"{len(ps)} paper(s): index.html, sitemap.xml, feed.xml, llms.txt")
    import dataset_ld; dataset_ld.main()  # Dataset markup for Google Dataset Search; index.html was just rewritten


if __name__ == "__main__":
    import memos  # first: every page's announcement bar reads the newest memo
    memos.main()
    impact.refresh()  # Impact Studies: newest channel videos and thumbnails for the home page
    import sector_pages  # sector question pages first: the sitemap lists them
    sector_pages.main()
    import blog  # engineering blog: the sitemap and llms.txt list its posts
    blog.main()
    import developer  # developer home: hub, reference, updates
    developer.main()
    import padi  # PADI page; the home block reads the same export
    padi.main()
    import contact_page  # the one inbound form, listed in the sitemap
    contact_page.main()
    import infinity_page  # Infinity Founders: /infinity-founders/ and its apply form (Umar, 26 Nov 2026), listed in the sitemap
    infinity_page.main()
    import co_build  # co-build doors: /co-build/ and one page per sector, listed in the sitemap
    co_build.main()
    import target_pages  # 16e locked Google targets: rebuilt from published data, listed in the sitemap
    target_pages.main()
    import owned_pages  # 16e0 owned keyword pages (physical AI, industrial AI, ontologies, self-improving systems; 13 Nov 2026)
    owned_pages.main()
    import country_pages  # country operator pages (/saudi-arabia/; 8 Dec 2026, ep70; /pakistan/ ep74), listed in the sitemap
    country_pages.main()
    import airgap_pages  # /air-gapped-ai/ (ep71 move, 9 Dec 2026), listed in the sitemap
    airgap_pages.main()
    import usorigin_pages  # /us-origin-open-weights/ (ep71 move, executed 10 Dec 2026, ep72), listed in the sitemap
    usorigin_pages.main()
    import partners_page  # /partners/ US consulting partner page (ep78, 16 Dec 2026), listed in the sitemap
    partners_page.main()
    import exposure_check  # /ot-exposure-check/ free self run OT exposure check (ep84, 22 Dec 2026), listed in the sitemap
    exposure_check.main()
    import intent_pages  # 16j buyer intent pages (predictive maintenance software; 2 Dec 2026, ep64), listed in the sitemap
    intent_pages.main()
    import memory_page  # /agentic-memory-architecture/, under Research
    memory_page.main()
    main()
    import seo  # search and AI retrieval pass: always last
    seo.main()
