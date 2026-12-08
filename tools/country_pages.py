"""Country operator pages (ep70, 8 Dec 2026). One page per country for its plant and operations leaders:
    /saudi-arabia/   what CodeNinja Atoms builds in the Kingdom, and every published design whose country is Saudi Arabia
Built only from published data (dataset/designs.jsonl through the same loader as target_pages.py and owned_pages.py), so a new
Saudi design joins the table the day site_index.py runs. No numbers, customers or operators beyond what the designs publish.
    python tools/country_pages.py
"""
import datetime
from collections import Counter
from target_pages import designs, write, ld_pair, md_head, md_table, sentence, table, E, BASE

KSA = "saudi-arabia"


def one_line(d):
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
    if len(line) > 160 and " in Saudi Arabia that " in line:
        line = line[:line.index(" in Saudi Arabia that ") + len(" in Saudi Arabia")]
    return line[:1].upper() + line[1:] + "."


def saudi_arabia(ds, today):
    sa = [d for d in ds if d["country"] == "Saudi Arabia"]
    n = len(sa)
    secs = Counter(d["sector"] for d in sa)
    hl = sum(1 for d in sa if d.get("human_loop"))
    cta = f'<a href="{BASE}/co-build/">Build this with us</a>'
    answer = ("CodeNinja Atoms builds sovereign AI for physical operations in Saudi Arabia, hosted inside the Kingdom. "
              "The operator owns the code, the models and the data, and a named person approves every action.")
    how = [("Hosted in the Kingdom.", "The system runs on the operator's own hardware or in a cloud region inside Saudi Arabia. "
                                      "Frames, readings and records stay in the country."),
           ("Owned, not rented.", "The operator owns the code, the open weight models and the data. "
                                  "It can run them, change them and move them without asking a vendor."),
           ("A person approves every action.", "Agents read the plant's own systems and draft the next step. "
                                               "A named person approves it before anything changes on site.")]
    rows = [[f'<a href="{d["canonical_url"]}">{E(d["title"])}</a>', E(d["sector"][:1].upper() + d["sector"][1:]), E(one_line(d))] for d in sa]
    body = (f'<p class="eyebrow">Saudi Arabia</p><h1>Sovereign AI for physical operations in Saudi Arabia</h1><p class="lead">{E(answer)}</p>'
            f'<p class="ans" style="font-size:20px">{cta}</p>'
            f'<div class="stats"><span><b>{n}</b>published designs</span><span><b>{len(secs)}</b>sectors</span></div>'
            + '<h2 id="how">How it works</h2>'
            + '<ul class="ans">' + "".join(f"<li><b>{a}</b> {b}</li>" for a, b in how) + "</ul>"
            + (f'<p class="ans">Each of the {n} designs below names the person who approves its actions.</p>' if hl == n and n else "")
            + '<h2 id="designs">What we have designed in the Kingdom</h2>'
            + '<p class="ans">Every published design for an operation in Saudi Arabia, newest first. Open one to read what it senses, the models it runs and what it costs.</p>'
            + table(["Design", "Sector", "What it does"], rows)
            + '<h2 id="build">Build this with us</h2>'
            + '<p class="ans">Bring one operation. CodeNinja Atoms designs the system with your team, hosted in the Kingdom, and you own what we build.</p>'
            + f'<p class="ans" style="font-size:20px">{cta} · <a href="{BASE}/">Sovereign AI</a></p>'
            + f'<p class="src">Built from the published designs only: <a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">the dataset</a>. Updated {today}.</p>')
    title = "Sovereign AI in Saudi Arabia | CodeNinja Atoms"
    desc = "Sovereign AI for physical operations in Saudi Arabia, hosted in the Kingdom. The operator owns the code, models and data. A named person approves."
    ld = ld_pair(KSA, "Sovereign AI in Saudi Arabia", desc, today, ["sovereign AI", "Saudi Arabia", "physical AI", "industrial AI"],
                 "What does CodeNinja Atoms build in Saudi Arabia?", answer, sa)
    md = md_head("Sovereign AI for physical operations in Saudi Arabia", KSA, answer)
    md += [f"[Build this with us]({BASE}/co-build/)", "", "## How it works", ""] + [f"- **{a}** {b}" for a, b in how] + [""]
    md += ["## What we have designed in the Kingdom", ""] + md_table(["Design", "Sector", "What it does"],
          [[f"[{d['title']}]({d['canonical_url']})", d["sector"], one_line(d)] for d in sa]) + [""]
    md += ["## Build this with us", "", "Bring one operation. CodeNinja Atoms designs the system with your team, hosted in the Kingdom, and you own what we build.", "",
           f"[Build this with us]({BASE}/co-build/) · [Sovereign AI]({BASE}/)"]
    write(KSA, title, desc, body, ld, md)
    return [d["title"] for d in sa]


def main():
    ds = designs()
    today = datetime.date.today().isoformat()
    print(f"{KSA}/ {len(saudi_arabia(ds, today))} designs")


if __name__ == "__main__":
    main()
