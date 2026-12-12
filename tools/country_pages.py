"""Country operator pages (ep70, 8 Dec 2026). One page per country for its plant and operations leaders:
    /saudi-arabia/   what CodeNinja Atoms builds in the Kingdom, and every published design whose country is Saudi Arabia
    /pakistan/       the same page for Pakistan (ep74, 12 Dec 2026), with one link to Pakistan Stack
Built only from published data (dataset/designs.jsonl through the same loader as target_pages.py and owned_pages.py), so a new
Saudi design joins the table the day site_index.py runs. No numbers, customers or operators beyond what the designs publish.
    python tools/country_pages.py
"""
import datetime
from collections import Counter
from target_pages import designs, write, ld_pair, md_head, md_table, sentence, table, E, BASE

KSA = "saudi-arabia"


def one_line(d, country="Saudi Arabia"):
    """One plain line from the published summary: skip a leading tagline sentence, then keep the clause before the first colon."""
    full = d["summary"].strip()
    s = sentence(full)
    rest = full[len(s):].strip()
    if ":" in s and len(s) < 140 and rest:  # "Name: tagline." then the description
        s = sentence(rest)
    line = s.split(":")[0].strip().rstrip(".")
    if len(line) < 30:  # a tagline only summary: keep its subtitle
        line = (s.split(":", 1)[1] if ":" in s else s).strip().rstrip(".")
    if len(line) > 160 and ", and " in line[:200]:  # one line: drop a trailing ", and ..." clause
        line = line[:line.index(", and ")]
    cut = f" in {country} that "
    if len(line) > 160 and cut in line:
        line = line[:line.index(cut) + len(cut) - len(" that ")]
    return line[:1].upper() + line[1:] + "."


COUNTRIES = [  # one spec per country page; the Saudi wording is byte for byte the ep70 page
    dict(slug=KSA, country="Saudi Arabia", where="the Kingdom", region="a cloud region inside Saudi Arabia",
         meta_desc="Sovereign AI for physical operations in Saudi Arabia, hosted in the Kingdom. The operator owns the code, models and data. A named person approves.",
         keywords=["sovereign AI", "Saudi Arabia", "physical AI", "industrial AI"], more=None),
    dict(slug="pakistan", country="Pakistan", where="Pakistan", region="a cloud region inside Pakistan",  # ep74 move, 12 Dec 2026
         meta_desc="Sovereign AI for physical operations in Pakistan, hosted inside Pakistan. The operator owns the code, models and data. A named person approves.",
         keywords=["sovereign AI", "Pakistan", "physical AI", "industrial AI"],
         more=("https://pakistanstack.com", "Pakistan Stack", "the national programme for owned AI in Pakistan")),
]


def country_page(ds, today, spec):
    c, w, slug = spec["country"], spec["where"], spec["slug"]
    sa = [d for d in ds if d["country"] == c]
    n = len(sa)
    secs = Counter(d["sector"] for d in sa)
    hl = sum(1 for d in sa if d.get("human_loop"))
    cta = f'<a href="{BASE}/co-build/">Build this with us</a>'
    answer = (f"CodeNinja Atoms builds sovereign AI for physical operations in {c}, hosted inside {w}. "
              "The operator owns the code, the models and the data, and a named person approves every action.")
    how = [(f"Hosted in {w}.", f"The system runs on the operator's own hardware or in {spec['region']}. "
                               "Frames, readings and records stay in the country."),
           ("Owned, not rented.", "The operator owns the code, the open weight models and the data. "
                                  "It can run them, change them and move them without asking a vendor."),
           ("A person approves every action.", "Agents read the plant's own systems and draft the next step. "
                                               "A named person approves it before anything changes on site.")]
    rows = [[f'<a href="{d["canonical_url"]}">{E(d["title"])}</a>', E(d["sector"][:1].upper() + d["sector"][1:]), E(one_line(d, c))] for d in sa]
    more = spec.get("more")
    more_html = (f'<p class="ans">Read more at <a href="{more[0]}">{more[1]}</a>, {more[2]}.</p>' if more else "")
    build = f"Bring one operation. CodeNinja Atoms designs the system with your team, hosted in {w}, and you own what we build."
    body = (f'<p class="eyebrow">{c}</p><h1>Sovereign AI for physical operations in {c}</h1><p class="lead">{E(answer)}</p>'
            f'<p class="ans" style="font-size:20px">{cta}</p>'
            f'<div class="stats"><span><b>{n}</b>published designs</span><span><b>{len(secs)}</b>sectors</span></div>'
            + '<h2 id="how">How it works</h2>'
            + '<ul class="ans">' + "".join(f"<li><b>{a}</b> {b}</li>" for a, b in how) + "</ul>"
            + (f'<p class="ans">Each of the {n} designs below names the person who approves its actions.</p>' if hl == n and n else "")
            + f'<h2 id="designs">What we have designed in {w}</h2>'
            + f'<p class="ans">Every published design for an operation in {c}, newest first. Open one to read what it senses, the models it runs and what it costs.</p>'
            + table(["Design", "Sector", "What it does"], rows)
            + '<h2 id="build">Build this with us</h2>'
            + f'<p class="ans">{build}</p>'
            + f'<p class="ans" style="font-size:20px">{cta} · <a href="{BASE}/">Sovereign AI</a></p>'
            + more_html
            + f'<p class="src">Built from the published designs only: <a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">the dataset</a>. Updated {today}.</p>')
    title = f"Sovereign AI in {c} | CodeNinja Atoms"
    desc = spec["meta_desc"]
    ld = ld_pair(slug, f"Sovereign AI in {c}", desc, today, spec["keywords"],
                 f"What does CodeNinja Atoms build in {c}?", answer, sa)
    md = md_head(f"Sovereign AI for physical operations in {c}", slug, answer)
    md += [f"[Build this with us]({BASE}/co-build/)", "", "## How it works", ""] + [f"- **{a}** {b}" for a, b in how] + [""]
    md += [f"## What we have designed in {w}", ""] + md_table(["Design", "Sector", "What it does"],
          [[f"[{d['title']}]({d['canonical_url']})", d["sector"], one_line(d, c)] for d in sa]) + [""]
    md += ["## Build this with us", "", build, "",
           f"[Build this with us]({BASE}/co-build/) · [Sovereign AI]({BASE}/)"]
    if more:
        md += ["", f"Read more at [{more[1]}]({more[0]}), {more[2]}."]
    write(slug, title, desc, body, ld, md)
    return [d["title"] for d in sa]


def saudi_arabia(ds, today):
    return country_page(ds, today, COUNTRIES[0])


def main():
    ds = designs()
    today = datetime.date.today().isoformat()
    for spec in COUNTRIES:
        print(f"{spec['slug']}/ {len(country_page(ds, today, spec))} designs")


if __name__ == "__main__":
    main()
