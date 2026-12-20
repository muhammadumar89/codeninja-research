# Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States

*VERTICAL-DRIVEN ARCHITECTURES · ENERGY & UTILITIES · DESIGNED WITH CODENINJA PRAXIS · DECEMBER 2026*

One Living Picture of the Operation: one plant-side system over the existing systems of a municipal water, wastewater and gas utility in the United States. One of the [sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) in the series: it gives every shift a brief, watches levels, residuals, run times and pressures against their bands, holds every command at the three doors until it passes three checks, and produces the board's plain report on every crossing and command within one hour of an office outage, all on hardware the utility owns at the water plant.

**Canonical page:** https://codeatoms.ai/water-gas-control-defence-us/
**Paper:** [PDF](paper/water-gas-control-defence-us.pdf) · [HTML](paper/water-gas-control-defence-us.html) · [Word](paper/water-gas-control-defence-us.docx) · [Appendix A, what ownership costs over three years](paper/appendix_a_cost.md)
**Cite:** Muhammad Umar, CodeNinja. 2026. Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States. https://codeatoms.ai/water-gas-control-defence-us/

**Licence:** CC BY 4.0. Cite the canonical page.

## At a glance

| Part | The design |
|---|---|
| Sources | Twelve sources through two adapter families (an integration adapter taking scheduled reads of the work order system, the register, the logs and the doors; a telemetry adapter bringing minute data off the control systems, the gas pressure monitoring system and the historian): the water plant control system, the wastewater plant control system, the gas pressure monitoring system, the data historian, the work order system, the asset and account register spreadsheet, the firewall and remote access logs, the operator shift logs and the three doors (the integrator's remote access connection, the engineering workstation and the cellular modems), all read only, plus passive taps at the watched office-to-plant line; no camera and no new field hardware |
| Object model | 16 typed objects with 12 labelled typed links, from the water plant, wastewater plant, finished water storage tank, booster pump station, wastewater station, plant controller, city gate regulator station and district regulator station to the operator on duty, remote session, command at the door, approval, work order, shift log, asset and account register and board report; each anchored in one system of record, published as JSON for reuse |
| Models | Two open weight models, Apache-2.0, United States origin, self hosted: gpt-oss-120b (117B parameters, MXFP4) as the work surface for the morning briefs, approval chains, deviation rules and held-command review; Nomic Embed Text v2 MoE (475M parameters) for retrieval over the register, shift logs, manuals and work order history; nothing is trained, fine tuned or distilled |
| Compute | One tier, the plant-side server at the water plant, on the utility's own hardware with no internet and no cloud: one 80 GB HBM class GPU holds gpt-oss-120b's 58.4 GB of INT4 weights (70.1 GB with the 1.2 planning factor), and a second server with the same card is the warm spare; evidence leaves one way through a hardware data diode, time from a GNSS-disciplined grandmaster; no edge tier |
| Rollout | Four phases carrying 21 scope items (8, 9, 3 and 1), each earned at a gate, never a date: watching on the water service, whose gate is the plant-side platform at the water plant; the plant-side identity and approval store; enforcing and the drill, whose cutover opens only when the office-down drill produces the board report within the measured hour; steady operation with an annual review as scheduled work; 4 of 4 requirements covered |
| Three-year cost | About 73,800 US dollars to own the two 80 GB cards for three years (a range of 70,500 to 78,500: cards, support and power at national average prices, host servers excluded), against about 136,000 to rent the same two GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs a little over half of it, and about 361,600 on demand, against which it costs about a fifth; renting only the live GPU would cost about 68,000, about what the two owned cards cost. Renting is a price reference only, because every rented option would put the historian, the access logs and the record of every command outside the plant (Appendix A) |
| Human control | The platform never sits in the control loop and never writes to a controller or a system of record; it writes only shift log entries and work orders. Every command at the three doors is held until it is a known thing, an allowed move and a yes from a named person; operators on duty keep control of setpoints inside the band, the three superintendents and the general manager build and approve the approval chains, the two instrument technicians own the platform, and the board receives the plain report on every crossing and command within one hour of an office outage; switched off, every plant runs as it does today |

**Made with.** Reasoned on [CodeNinja Praxis](https://codeatoms.ai/praxis/), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](https://codeatoms.ai/hyper-ontology/), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show water-gas-control-defence-us`. Both are in beta; access by request.

## Abstract

*The Answer Already Exists in the Systems the Operation Runs*

These sovereign AI reference architectures answer one question for a municipal utility in the United States running water, wastewater and gas: if its office systems went down tonight, its operators could keep the plants running by hand, but could anyone prove that no command reached a controller? A combined water, wastewater and gas utility elsewhere in the United States faced exactly that proof problem after a cybersecurity incident took its office systems down while its plants kept running.

The design reads 12 source systems through 2 adapter families into one object model of 16 objects, runs 7 services over it and opens 8 surfaces to the people who decide, with 2 models placed where the data is. One plant-side system on hardware the utility owns at the water plant reads all three services' existing systems, gives every shift a brief, watches levels, residuals, run times and pressures against their bands, and interposes the three checks at the remote access connection, the engineering workstation and the cellular modems so no command reaches a controller without being a known thing, an allowed move, and a yes from the named person. When the office network goes down the plant side keeps watching, keeps its own immutable record, and produces the board's plain report on every crossing and every command within one hour; everything runs on US-origin open weights the integrator and state regulators can inspect, and switching the whole system off changes nothing at the plants.

The paper covers the operation and the problem its systems cannot answer, the constraints, the stack, the object model, ingestion, inference placement, the models and their licenses, the rollout and its proof, ownership, and finally how Praxis contextualized and reasoned the design.

## The object model

`ontology/objects.json` holds the 16 objects and 12 labelled typed links as Hyper Ontology input (format `hyper-ontology/1`, see [ONTOLOGY_PACKAGE.md](../ONTOLOGY_PACKAGE.md)). Designed with Praxis, implemented with Hyper Ontology.

| Kind | Objects |
|---|---|
| site | Water Plant, Wastewater Plant |
| asset | Finished Water Storage Tank, Booster Pump Station, Wastewater Station, Plant Controller, City Gate Regulator Station, District Regulator Station |
| actor | Operator on Duty |
| event | Remote Session, Command at the Door |
| record | Approval, Work Order, Shift Log, Asset and Account Register |
| document | Board Report |

## The model and equipment register

`register/models.csv`, read from the paper's model and equipment register (Table 4), the stack tables (Tables 3 and 7) and chapters 4 to 8: the two models, the GPU class and sizing rule, the serving runtime, the one-way transfer path, the time base, the platform components, network monitoring, sensing, the pattern and the ground the design stands on.

## Figures

`figures/figure_01.png` to `figure_09.png`, each with its caption in the matching `.txt`. The operator is described by class, never by name.

## How it was built

Designed on Praxis, CodeNinja's platform for designing physical AI systems. The platform scrubs the operator from text and figures and refuses to publish a file that still carries the operator's words. The country is the FDE's statement of where the design is written to run. This is an illustrative scenario.
