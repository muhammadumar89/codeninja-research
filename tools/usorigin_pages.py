"""US origin open weights page (10 Dec 2026; approved move, Umar said "post it").
    /us-origin-open-weights/   the US origin open weight models already chosen in published CodeNinja Atoms designs
Built only from published data: dataset/models.jsonl (each design's model register rows) and dataset/designs.jsonl (through
target_pages.designs) for titles and links. A model's origin is set ONLY by the explicit ORIGIN dict below, and only when it can
be established: the published design names the lab, or the model's own name or Hugging Face organisation names the lab without
ambiguity. Anything not in ORIGIN is "origin not stated" and never appears in the US list. Code libraries with no lab weights
(trackers, anomaly toolkits) are kept out of the table even when their maker is known.
    python tools/usorigin_pages.py
"""
import datetime
import json
import re
from collections import defaultdict
from target_pages import designs, write, ld_pair, md_head, md_table, table, E, BASE, ROOT

SLUG = "us-origin-open-weights"
US = "United States"

# name: (pattern on the register's "picked" text, lab, country, task, open weights?)  first match per row wins; order matters
ORIGIN = {
    # United States
    "gpt-oss-120b": (r"gpt-oss", "OpenAI", US, "reasoning", True),  # Hub openai/gpt-oss-120b; several designs also write "US origin"
    "Chronos-2": (r"chronos-2", "Amazon", US, "forecasting", True),  # Hub amazon/chronos-2; designs write "Amazon Chronos-2" and "Chronos-2, Amazon"
    "Chronos-Bolt": (r"chronos-bolt", "Amazon", US, "forecasting", True),  # Hub amazon/chronos-bolt-*; same Chronos family from Amazon
    "Granite Tiny Time Mixers (TTM-R2)": (r"tiny time mixers|ttm[- ]?r2", "IBM", US, "forecasting and anomaly screening", True),  # designs write "IBM Granite"; Hub ibm-granite/granite-timeseries-ttm-r2
    "Granite 4.2 8B": (r"granite 4", "IBM", US, "reasoning on site", True),  # design writes "IBM Granite 4.2 8B"; Hub ibm-granite
    "Nomic Embed Text v2 MoE": (r"nomic", "Nomic AI", US, "embedding", True),  # the name carries the lab; Hub nomic-ai/nomic-embed-text-v2-moe
    "RF-DETR": (r"rf-detr", "Roboflow", US, "detection", True),  # a published register row cites "Roboflow's Platform Model License" for RF-DETR; Hub/GitHub roboflow
    "OWLv2": (r"owlv2", "Google", US, "open vocabulary detection", True),  # Hub google/owlv2-base/large
    "SAM 2.1": (r"\bsam 2", "Meta", US, "segmentation", True),  # Hub facebook/sam2.1-*
    "MOMENT-1": (r"moment-1", "Carnegie Mellon University", US, "anomaly detection on time series", True),  # Hub AutonLab/MOMENT-1-* (CMU Auton Lab)
    # Outside the United States (mapped so they are counted, never listed as US)
    "GLM-5.3-Flash": (r"glm-?5\.3-flash", "Z.ai (Zhipu AI)", "China", "document reading", True),  # Hub zai-org
    "GLM 5.3": (r"glm[ -]?5\.3(?!-flash)", "Z.ai (Zhipu AI)", "China", "reasoning", True),  # Hub zai-org
    "GLM 5.2": (r"glm[ -]?5\.2", "Z.ai (Zhipu AI)", "China", "reasoning", True),  # Hub zai-org
    "Qwen3-Embedding-0.6B": (r"qwen3-embedding", "Alibaba (Qwen)", "China", "embedding", True),  # Hub Qwen/
    "Qwen3.8-27B": (r"qwen3\.8", "Alibaba (Qwen)", "China", "document reading", True),  # Hub Qwen/
    "BGE-M3": (r"bge-m3", "BAAI", "China", "embedding", True),  # Hub BAAI/bge-m3
    "PaddleOCR-VL 1.6": (r"paddleocr", "Baidu (PaddlePaddle)", "China", "document reading", True),  # Hub PaddlePaddle/
    "PP-OCRv6": (r"pp-ocr", "Baidu (PaddlePaddle)", "China", "OCR", True),  # PaddlePaddle OCR family
    "D-FINE": (r"d-fine", "USTC", "China", "detection", True),  # Hub ustc-community/dfine-*
    "Grounding DINO": (r"grounding dino", "IDEA Research", "China", "open vocabulary detection", True),  # Hub IDEA-Research/grounding-dino-*
    "Mistral Large 3": (r"mistral large", "Mistral AI", "France", "reasoning", True),  # Hub mistralai/
    "Ministral 3 8B": (r"ministral", "Mistral AI", "France", "evidence drafting", True),  # Hub mistralai/
    # Code libraries, no lab weights: kept out of the table whatever their maker
    "Roboflow trackers": (r"roboflow trackers", "Roboflow", US, "tracking", False),  # motion trackers (SORT, ByteTrack, OC-SORT), code only
    "OC-SORT": (r"^oc-sort", "", None, "tracking", False),  # motion only tracking algorithm, code only
    "Anomalib": (r"anomalib", "", None, "anomaly detection", False),  # toolkit; models are fitted on the operator's own images
}
MODEL_ROW = re.compile(r"model|detector|forecast|embedding|tracker|tracking|ocr|parsing|segmentation|anomaly|reading|retrieval"
                       r"|^frontier$|^frontier reasoning|detection", re.I)
NOT_MODEL = re.compile(r"sizing|node count|serving|runtime|pattern|sensing|exclusion|set aside|fallback|inference server"
                       r"|hardware|registry|tool:|license position|^frontier$", re.I)
EMPTY = re.compile(r"^(none|zero|no |by class|unnamed|one node|frontier class|the jv|unsupervised|cdegs)", re.I)  # no lab model named in the row


def register():
    """Every model register row matched to ORIGIN: (model name or None, design_id, picked)."""
    out = []
    for line in open(ROOT / "dataset" / "models.jsonl"):
        r = json.loads(line)
        if not MODEL_ROW.search(r["choice"]) or NOT_MODEL.search(r["choice"]) or EMPTY.match(r["picked"].strip()):
            continue
        name = next((n for n, v in ORIGIN.items() if re.search(v[0], r["picked"], re.I)), None)
        out.append((name, r["design_id"], r["picked"]))
    return out


def page(ds, today):
    by_id = {d["design_id"]: d for d in ds}
    rows = register()
    use = defaultdict(list)  # model name -> designs, newest first
    for name, did, _ in rows:
        if name and did in by_id and by_id[did] not in use[name]:
            use[name].append(by_id[did])
    us = [n for n, v in ORIGIN.items() if v[2] == US and v[4] and use[n]]
    us.sort(key=lambda n: (-len(use[n]), n))
    other = [n for n, v in ORIGIN.items() if v[2] not in (US, None) and v[4] and use[n]]
    unstated = sorted({p.split(",")[0].strip() for name, did, p in rows if name is None})
    us_designs = [d for d in ds if any(d in use[n] for n in us)]
    regs = defaultdict(set)
    for name, did, _ in rows:
        if name is None or ORIGIN[name][4]:  # code libraries do not decide whether a register is US origin
            regs[did].add(name)
    us_only = [d for d in ds if regs.get(d["design_id"]) and all(n and ORIGIN[n][2] == US for n in regs[d["design_id"]])]
    tasks = defaultdict(list)
    for n in us:
        tasks[ORIGIN[n][3]].append(n)

    cta = f'<a href="{BASE}/co-build/">Build this with us</a>'
    answer = ("Some US federal, defence and critical infrastructure buyers must run models from US labs. "
              "These are the US origin open weight models already chosen in published CodeNinja Atoms designs, each runnable inside your perimeter, air gapped where needed.")
    swap = [("The register names the model.", "Every published design keeps a model register: one row per task, naming the model, its licence, its size and where it runs."),
            ("A swap changes one row.", "To move a design to US origin weights, the row for that task points to a US origin model from the table above, sized for the same hardware class."),
            ("The object model and memory stay.", "The ontology, the links between objects, the stored history and every approval rule are untouched. "
                                                  "Agents read the same objects and write to the same places."),
            ("The new model earns its place.", "It runs in shadow beside the record first, scored the same way, and a named person approves it before it serves.")]
    trs = [[E(n), E(ORIGIN[n][1]), "Yes", E(ORIGIN[n][3][:1].upper() + ORIGIN[n][3][1:]),
            ", ".join(f'<a href="{d["canonical_url"]}">{E(d["title"].split(":")[0])}</a>' for d in use[n])] for n in us]
    task_rows = [[E(t[:1].upper() + t[1:]), E(", ".join(ns))] for t, ns in sorted(tasks.items())]
    body = (f'<p class="eyebrow">US origin open weights</p><h1>US-origin open weight models you can own</h1><p class="lead">{E(answer)}</p>'
            f'<p class="ans" style="font-size:20px">{cta}</p>'
            f'<div class="stats"><span><b>{len(us)}</b>US origin models</span><span><b>{len(us_designs)}</b>designs use them</span><span><b>{len(tasks)}</b>tasks covered</span></div>'
            + '<h2 id="models">US origin models in published designs</h2>'
            + '<p class="ans">Each model below is named in at least one published design register, and its lab is stated in the design or in the model\'s own name. Open a design to read where the model runs, its size and its licence.</p>'
            + table(["Model", "Lab", "US origin", "Task", "Designs that use it"], trs)
            + (f'<p class="ans">{len(us_only)} of these designs already run on US origin models alone.</p>' if us_only else "")
            + '<h2 id="swap">How a design swaps to a US origin model</h2>'
            + '<ul class="ans">' + "".join(f"<li><b>{a}</b> {b}</li>" for a, b in swap) + "</ul>"
            + '<p class="ans">US origin choices by task, from the published designs:</p>'
            + table(["Task", "US origin models"], task_rows)
            + '<p class="ans">Think of a building with its wiring in place. Changing the model is changing one appliance on a circuit; the wiring, the meters and the records of what ran stay exactly where they were.</p>'
            + '<h2 id="build">Build this with us</h2>'
            + '<p class="ans">Bring one operation that must run on US origin models. CodeNinja Atoms designs the system with your team, inside your perimeter, and you own what we build.</p>'
            + f'<p class="ans" style="font-size:20px">{cta} · <a href="{BASE}/">Sovereign AI</a> · <a href="{BASE}/air-gapped-ai/">Air gapped AI</a></p>'
            + f'<p class="src">Built from the published designs only: <a href="https://huggingface.co/datasets/CodeNinjatools/vertical-driven-architectures">the dataset</a>. Updated {today}.</p>')
    title = "US-Origin Open Weights for Federal and Critical Infrastructure | CodeNinja Atoms"
    desc = "US origin open weight models from US labs, chosen in published physical AI designs and run inside your perimeter, air gapped where needed."
    ld = ld_pair(SLUG, "US-origin open weight models you can own", desc, today,
                 ["US origin open weights", "sovereign AI", "air gapped AI", "critical infrastructure AI", "physical AI"],
                 "Which US origin open weight models does CodeNinja Atoms use?", answer, us_designs)
    md = md_head("US-origin open weight models you can own", SLUG, answer)
    md += [f"[Build this with us]({BASE}/co-build/)", "", "## US origin models in published designs", ""]
    md += md_table(["Model", "Lab", "US origin", "Task", "Designs that use it"],
                   [[n, ORIGIN[n][1], "Yes", ORIGIN[n][3][:1].upper() + ORIGIN[n][3][1:], ", ".join(f"[{d['title'].split(':')[0]}]({d['canonical_url']})" for d in use[n])] for n in us]) + [""]
    if us_only:
        md += [f"{len(us_only)} of these designs already run on US origin models alone.", ""]
    md += ["## How a design swaps to a US origin model", ""] + [f"- **{a}** {b}" for a, b in swap] + [""]
    md += md_table(["Task", "US origin models"], [[t[:1].upper() + t[1:], ", ".join(ns)] for t, ns in sorted(tasks.items())]) + [""]
    md += ["## Build this with us", "", "Bring one operation that must run on US origin models. CodeNinja Atoms designs the system with your team, inside your perimeter, and you own what we build.", "",
           f"[Build this with us]({BASE}/co-build/) · [Sovereign AI]({BASE}/) · [Air gapped AI]({BASE}/air-gapped-ai/)"]
    write(SLUG, title, desc, body, ld, md)
    return us, other, unstated, us_designs, us_only


def main():
    ds = designs()
    today = datetime.date.today().isoformat()
    us, other, unstated, us_designs, us_only = page(ds, today)
    print(f"{SLUG}/ US mapped {len(us)}: {', '.join(us)}")
    print(f"  mapped outside US {len(other)}: {', '.join(other)}")
    print(f"  origin not stated {len(unstated)}: {' | '.join(unstated)}")
    print(f"  designs referenced {len(us_designs)}; on US origin models alone {len(us_only)}: {', '.join(d['design_id'] for d in us_only)}")


if __name__ == "__main__":
    main()
