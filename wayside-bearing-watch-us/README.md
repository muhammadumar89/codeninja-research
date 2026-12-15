# Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States

*VERTICAL-DRIVEN ARCHITECTURES · RAIL & TRANSPORTATION · DESIGNED WITH CODENINJA PRAXIS · DECEMBER 2026*

Bearing Watch: Sovereign AI Reference Architectures That Catch a Bearing Two Detectors Early. One of the [sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) in the series: a living model, run entirely on a regional freight railroad's own hardware in the United States, that follows every wheel bearing across every wayside detector and gives dispatchers one ranked list of cars to pull before a bearing fails. A sibling of the [wayside detector trending design](https://codeatoms.ai/wayside-detector-trending-rail-us/), which works the same problem for a railroad in the United States.

**Canonical page:** https://codeatoms.ai/wayside-bearing-watch-us/
**Paper:** [PDF](paper/wayside-bearing-watch-us.pdf) · [HTML](paper/wayside-bearing-watch-us.html) · [Word](paper/wayside-bearing-watch-us.docx) · [Appendix A, what ownership costs over three years](paper/appendix_a_cost.md)
**Cite:** https://codeatoms.ai/wayside-bearing-watch-us/

**Licence:** CC BY 4.0. Cite the DOI on the release, or the canonical page.

## At a glance

| Part | The design |
|---|---|
| Sources | Seven sources read in place through one integration adapter family: the wayside detector system (the one live feed, 47 detectors, readings held 90 days), the car management system, the dispatch system, the maintenance system, the interchange consist feed, the dispatcher's log and the mechanical defect cards; the detector path is carried one way over a hardware data diode, and the platform writes back only through the maintenance system and the dispatcher's log after a named person approves |
| Object model | 14 typed objects with 14 typed links, from the wayside detector, train, car, axle and the individual bearing through the reading, alarm, set out, work order, set out siding, hazardous materials load and interchange consist feed to the warning and the decision record the design itself keeps; a projection over the railroad's systems of record, never a copy, published as JSON for reuse |
| Models | Two Apache-2.0 models on United States origin open weights, self hosted: gpt-oss-120b (117B parameters, MXFP4) drafts the morning brief and the ranked list's wording and never decides; Chronos-2 forecasts each bearing's temperature trend zero shot; a deterministic layer raises, ranks and gates every warning; nothing is trained, fine tuned or distilled; no third party model service |
| Compute | Two tiers in one room, the dispatch center, on the railroad's own hardware with no internet path: one GPU of the 80 GB HBM class for the work surface model (58.4 GB of weights, 70.1 GB with the 1.2 planning factor) and one 48 GB PCIe card for the forecaster; nothing is installed beside the track |
| Rollout | Three phases carrying 18 scope items (6, 9 and 3), each earned at a gate, never a date: shadow watch on one corridor, whose exit gate is the consist join proven on live readings and the trend rule passing a held out evaluation on the railroad's own ninety days of records; then the ranked list, approval gates and set out loop; then the morning brief, measures and training; 4 of 4 requirements covered |
| Three-year cost | About 53,500 US dollars to own the two cards for three years (a range of 46,100 to 59,100: cards, support and power at national average prices, host servers excluded), against about 86,400 to rent the same two GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership of the cards costs about three fifths of it, and about 229,700 on demand, against which it costs a little under a quarter. The rented instances include their host servers, so the ratios favour ownership by two hosts the paper does not size; renting is a price reference only, because every rented option would put the readings and consists on an internet path (Appendix A) |
| Human control | The model may only propose: every set out and slow order passes a dispatcher's approval gate with car identity re confirmed inside it, the chief mechanical officer owns the thresholds, rule versions and change control, no list reaches a dispatcher until shadow mode has proven the consist join and the no fault budget, and if the platform is switched off the detectors keep alarming and the dispatchers keep working exactly as they do today |

**Made with.** Reasoned on [CodeNinja Praxis](https://codeatoms.ai/praxis/), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](https://codeatoms.ai/hyper-ontology/), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show wayside-bearing-watch-us`. Both are in beta; access by request.

## Abstract

*Sovereign AI Reference Architectures Catch the Bearing Before the Town*

Sovereign AI reference architectures exist to answer the question this regional freight railroad in the United States cannot answer today: which bearing is warming, on which car, and how many detectors remain before it crosses the alarm line. Each of the 47 wayside detectors judges every reading alone against a fixed alarm line, while the readings, the car records, the consist order and the open defects sit in separate systems of record that no one system joins, so a bearing warming from one detector to the next raises nothing until a single reading crosses the line, and the crew learns of it with no margin left. The railroad wants two to three detectors of warning and the right car set out at a siding with a mechanic waiting, not in a town at night.

The design is one living model over the records the railroad already holds: seven named source systems read through one adapter family into an object model of fourteen objects with typed links, serving eight services onto four surfaces, with two models doing the reasoning, all of it on the railroad's own hardware at one dispatch center with no internet path and no data leaving the boundary. A time series forecaster on a 48 GB PCIe inference card projects each bearing's temperature trajectory against its detector's alarm line, a deterministic layer raises, ranks and gates every warning, and a 117 billion parameter work surface model on one 80 GB HBM class GPU drafts the briefs and maintains the model, never deciding who gets pulled. No model is trained for this railroad, every set out passes a dispatcher's approval gate, and if the system is switched off the detectors keep alarming and the dispatchers keep working exactly as they do today.

The paper covers the industry problem and the join failure, the four constraints and the scoping decisions, the layered stack and the fourteen object model, ingestion through the adapter tier, inference placement with its memory arithmetic, the two models and their licenses, the three phases with their item counts, gates, failure modes and open questions, ownership of the intelligence, and last how Praxis contextualized and reasoned this design.

## The object model

`ontology/objects.json` holds the 14 objects as Hyper Ontology input (format `hyper-ontology/1`, see [ONTOLOGY_PACKAGE.md](../ONTOLOGY_PACKAGE.md)). Designed with Praxis, implemented with Hyper Ontology.

| Kind | Objects |
|---|---|
| asset | Wayside detector, Train, Car, Axle, Bearing |
| measure | Reading |
| event | Alarm, Set out |
| record | Warning, Work order, Decision record |
| site | Set out siding |
| material | Hazardous materials load |
| system | Interchange consist feed |

## The model and equipment register

`register/models.csv`, read from the paper's model and equipment register (Table 4), the stack tables (Tables 3 and 7) and chapters 6 to 8: both models, every hardware class and sizing rule, the one way transfer and time synchronisation, the sensing, the platform components and the patterns the design stands on.

## Figures

`figures/figure_01.png` to `figure_09.png`, each with its caption in the matching `.txt`. The operator is described by class, never by name.

## How it was built

Designed on Praxis, CodeNinja's platform for designing physical AI systems. The platform scrubs the operator from text and figures and refuses to publish a file that still carries the operator's words. The country is the FDE's statement of where the design is written to run.
