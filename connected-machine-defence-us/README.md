# Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States

*VERTICAL-DRIVEN ARCHITECTURES · DISCRETE MANUFACTURING AND AUTOMOTIVE · DESIGNED WITH CODENINJA PRAXIS · DECEMBER 2026*

Connected Machine Defense: One Living Model of the Machines, Builds, Orders and Accounts a Farm Equipment Maker Already Runs, Defended at the Two Doors Every Outside Command Uses. One of the [sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) in the series: a living model, run entirely on a farm equipment maker's own hardware in the United States, that names within a day every machine, account, build, order and command an intruder touched, and holds every outside command for a named person's yes.

**Canonical page:** https://codeatoms.ai/connected-machine-defence-us/
**Paper:** [PDF](paper/connected-machine-defence-us.pdf) · [HTML](paper/connected-machine-defence-us.html) · [Word](paper/connected-machine-defence-us.docx) · [Appendix A, what ownership costs over three years](paper/appendix_a_cost.md)
**DOI:** to be minted on release

**Licence:** CC BY 4.0. Cite the DOI on the release, or the canonical page.

## At a glance

| Part | The design |
|---|---|
| Sources | Ten sources read in place through three adapter families (ERP, integration, telemetry): the ERP, the manufacturing execution system at each of the two plants, the telematics platform and its command channel, the firmware build and signing server, the dealer portal, the identity directory, the remote access gateway and the ticketing system, plus the plant shift log and the precision unit support log; every source is read only, and the one added visibility is read-only SPAN capture at the two doors every outside command already uses |
| Object model | 15 typed objects with 12 typed links, from the plant, connected machine, telematics modem, display kit, line station and test bench through the production order, sales order, shipment, firmware build and ticket to the account, remote session, machine command and named approver; each anchored in exactly one system of record, published as JSON for reuse |
| Models | Three open weight models, self hosted on one node: GLM 5.3 (753B parameters filed, INT4, GLM-5.3 license permitting commercial use) as the frontier work surface; gpt-oss-120b (Apache-2.0, United States origin) for ontology maintenance and the touched list narrative; gpt-oss-20b (Apache-2.0, United States origin) for door event triage; the hold or pass decision is deterministic and no model call sits in the path of a command; nothing is trained, fine tuned or distilled |
| Compute | One inference tier in the operator's in-country data center, on its own hardware with no cloud service in the path: one node of eight 80 GB HBM class GPUs (640 GB), about 10 kW to plan, holding GLM 5.3's 376 GB of INT4 weights (452 GB with the 1.2 planning factor) and both smaller models; nothing is placed at the plants or on the machines |
| Rollout | Three phases carrying 19 scope items (10, 6 and 3), each earned at a gate, never a date: run the business on one living model, whose gate is plant managers reading the morning brief from their own records; watch-only at the two doors for ninety days, logging what the gate would have held beside what passed; then enforcing, decided in writing on that paired record, with an intrusion rehearsal and touched list drill; 6 of 6 requirements covered |
| Three-year cost | About 477,000 US dollars to own the node for three years (a range of 437,000 to 496,000: node, support and power at national average prices), against about 544,000 to rent the same eight GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs about seven eighths of it, and about 1.45 million on demand, against which it costs about a third. Renting is a price reference only, because every rented option would put the commands, sessions and orders outside the perimeter with a cloud service in the path (Appendix A) |
| Human control | Three deterministic checks (a thing we know, a move we allow, the named person's yes) hold or pass every outside command; five named approval roles disposition every hold in one queue tied to the identity directory; the gate runs watch-only for ninety days before enforcing; the doors fail to hold, never open; the touched list is written in the plant's own vocabulary so the general counsel can read it alone; and if the platform is switched off the plants keep building and the machines keep running exactly as today |

**Made with.** Reasoned on [CodeNinja Praxis](https://codeatoms.ai/praxis/), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](https://codeatoms.ai/hyper-ontology/), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show connected-machine-defence-us`. Both are in beta; access by request.

## Abstract

*The Answer Already Exists in the Systems the Operation Runs*

Sovereign AI reference architectures start from a question an operation cannot answer, and this one belongs to a farm equipment maker in the United States whose machines, orders, firmware builds and access logs sit in separate systems, where nobody can put a login, a command and an order side by side without a week of work.

The design reads 10 source systems through 3 adapter families into one object model of 15 objects, runs 7 services over it and opens 5 surfaces to the people who decide, with 3 models placed where the data is. One living model over the eight systems of record the operator already runs holds its machines, modems, kits, firmware builds, orders, stations, benches, accounts, sessions, commands and tickets, each with its normal state listed first, and the same model then defends the business at the two doors every outside command already uses, with three deterministic checks (a thing we know, a move we allow, the named person's yes) running watch-only for ninety days before enforcing. When something gets through, the touched list, every machine, account, build, order and command the intruder touched, in order, with what each touch changed, is assembled from the one record within a day, read by the general counsel without a security engineer in the room, and every attempt, held or not, is kept. All of it runs on the operator's own hardware in its own data center in the United States, on open weights its engineers can inspect.

The paper covers the operation and the problem its systems cannot answer, the constraints, the stack, the object model, ingestion, inference placement, the models and their licenses, the rollout and its proof, ownership, and finally how Praxis contextualized and reasoned the design.

## The object model

`ontology/objects.json` holds the 15 objects as Hyper Ontology input (format `hyper-ontology/1`, see [ONTOLOGY_PACKAGE.md](../ONTOLOGY_PACKAGE.md)). Designed with Praxis, implemented with Hyper Ontology.

| Kind | Objects |
|---|---|
| asset | Connected Machine, Telematics Modem, Display Kit, Test Bench |
| site | Plant, Line Station |
| record | Firmware Build, Production Order, Sales Order, Shipment, Ticket |
| event | Remote Session, Machine Command |
| person | Account, Named Approver |

## The model and equipment register

`register/models.csv`, read from the paper's model and equipment register (Table 4), the stack tables (Tables 3 and 7) and chapters 6 to 8: all three models, the node class and sizing rule, the time hardware and the read-only capture, the platform components and the patterns the design stands on.

## Figures

`figures/figure_01.png` to `figure_09.png`, each with its caption in the matching `.txt`. The operator is described by class, never by name.

## How it was built

Designed on Praxis, CodeNinja's platform for designing physical AI systems. The platform scrubs the operator from text and figures and refuses to publish a file that still carries the operator's words. The country is the FDE's statement of where the design is written to run. This is an illustrative scenario.
