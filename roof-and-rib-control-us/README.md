# Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States

*VERTICAL-DRIVEN ARCHITECTURES · MINING · DESIGNED WITH CODENINJA PRAXIS · DECEMBER 2026*

Roof and Rib Control: One Living Model That Ties Every Hazard an Examiner Finds at the Face to the Place It Stands and the Machine About to Cut There. One of the [sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) in the series: a living model, run entirely on an underground coal mine's own hardware at the mine office in the United States, that raises an advisory hold on the foremen's screens the moment a continuous miner begins a cut under an open hazard, with every release recorded against a named person.

**Canonical page:** https://codeatoms.ai/roof-and-rib-control-us/
**Paper:** [PDF](paper/roof-and-rib-control-us.pdf) · [HTML](paper/roof-and-rib-control-us.html) · [Word](paper/roof-and-rib-control-us.docx) · [Appendix A, what ownership costs over three years](paper/appendix_a_cost.md)
**Cite:** Muhammad Umar, CodeNinja. 2026. Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States. https://codeatoms.ai/roof-and-rib-control-us/

**Licence:** CC BY 4.0. Cite the canonical page.

## At a glance

| Part | The design |
|---|---|
| Sources | Eight sources read in place through two adapter families (integration adapters for the live feeds, a file and document adapter for the daily scans): the mine monitoring system, the machine data feeds from the three continuous miners and three roof bolters with their proximity detection logs, the examination books, the roof control plan documents, the mine mapping system's weekly survey, the maintenance system and the shift reports, plus the safety office documents the plan change gate reads; every source is read only, and no camera or new sensor goes underground |
| Object model | 16 typed objects with 12 typed links, from the section and working place through the examination, roof hazard, shift report, work order and roof control plan provision to the certified examiner, section foreman, mine foreman, safety director and ground control engineer, and the continuous miner, roof bolter, cut cycle and bolting cycle; each anchored in exactly one system of record, published as JSON for reuse |
| Models | Two open weight models, self hosted on one card: gpt-oss-120b (117B parameters, MXFP4, Apache-2.0, United States origin) as the work surface and for ontology maintenance; Granite Docling V2 500M (IBM Granite open license with Apache-2.0 terms) parsing the scanned books and plan revisions, every parse held for a named person's verification; the hold rule is a lookup with no model call in its path; nothing is trained, fine tuned or distilled |
| Compute | One inference tier at the mine office, on the mine's own hardware with no dependence on an internet connection: one 80 GB HBM class GPU on one server holding gpt-oss-120b's 58.4 GB of INT4 weights (70.1 GB with the 1.2 planning factor) and the document parser; a second 80 GB class card is the concurrency path; nothing is placed underground |
| Rollout | Three phases carrying 19 scope items (7, 9 and 3), each earned at a gate, never a date: one section prototype, whose gate is the seven systems bound as read projections; three sections live, whose gate is the false hold budget met per section per shift and the retention period and record form settled with the district; full model and governance, whose gate is the mine's own roles running the server, its backups and its updates; 2 of 2 requirements covered |
| Three-year cost | About 36,900 US dollars to own the one 80 GB card for three years (a range of 35,300 to 39,300: card, support and power at national average prices, host server excluded), against about 68,000 to rent the same GPU on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs a little over half of it, and about 180,800 on demand, against which it costs about a fifth; the rented instance includes a host server the owned line leaves out. Renting is a price reference only, because every rented option would put the examination records and machine feeds outside the mine's network (Appendix A) |
| Human control | Holds are advisory on the section and mine foremen's screens, never in a machine's control path; a hold is released by the section foreman with a reason, a dangered off advance is approved by the mine foreman, a plan provision changes only through the safety director and the district; holds run in shadow against a false hold budget before anyone trusts them; the paper examination book stays the record; a stopped model is itself an alarm; and switched off, the mine runs exactly as it does today |

**Made with.** Reasoned on [CodeNinja Praxis](https://codeatoms.ai/praxis/), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](https://codeatoms.ai/hyper-ontology/), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show roof-and-rib-control-us`. Both are in beta; access by request.

## Abstract

*The Answer Already Exists in the Systems the Operation Runs*

Sovereign AI reference architectures start from a question an operation cannot answer, and this one belongs to an underground coal mine in the United States: before a machine advances in a working place, has every hazard a certified examiner found there been scaled, supported or dangered off, and by whom?

The design reads 8 source systems through 2 adapter families into one object model of 16 objects, runs 6 services over it and opens 6 surfaces to the people who decide, with 2 models placed where the data is. One living model over the mine's seven existing systems ties every hazard an examiner finds at the face to the place it stands and the machine about to cut there, raising an advisory hold on the section and mine foremen's screens the moment a continuous miner begins a cut under an open hazard or a mis-patterned bolting cycle, with every correction, release and dangered-off approval recorded against a named person. It runs entirely on the mine's own hardware at the mine office on United States-origin open weights, replaces nothing, adds no underground sensors, and never sits in a machine's control path: if it is switched off, the mine runs exactly as it does today.

The paper covers the operation and the problem its systems cannot answer, the constraints, the stack, the object model, ingestion, inference placement, the models and their licenses, the rollout and its proof, ownership, and finally how Praxis contextualized and reasoned the design.

## The object model

`ontology/objects.json` holds the 16 objects as Hyper Ontology input (format `hyper-ontology/1`, see [ONTOLOGY_PACKAGE.md](../ONTOLOGY_PACKAGE.md)). Designed with Praxis, implemented with Hyper Ontology.

| Kind | Objects |
|---|---|
| asset | Continuous Miner, Roof Bolter |
| site | Section, Working Place |
| record | Roof Hazard, Examination, Shift Report, Work Order, Roof Control Plan Provision |
| event | Cut Cycle, Bolting Cycle |
| person | Certified Examiner, Section Foreman, Mine Foreman, Safety Director, Ground Control Engineer |

## The model and equipment register

`register/models.csv`, read from the paper's model and equipment register (Table 4), the stack tables (Tables 3 and 7) and chapters 4 to 8: both models, the GPU class and sizing rule, the serving runtime, the time base, the platform components, sensing, the pattern and the ground the design stands on.

## Figures

`figures/figure_01.png` to `figure_09.png`, each with its caption in the matching `.txt`. The operator is described by class, never by name.

## How it was built

Designed on Praxis, CodeNinja's platform for designing physical AI systems. The platform scrubs the operator from text and figures and refuses to publish a file that still carries the operator's words. The country is the FDE's statement of where the design is written to run. This is an illustrative scenario.
