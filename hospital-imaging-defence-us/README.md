# Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States

*VERTICAL-DRIVEN ARCHITECTURES · HEALTHCARE · DESIGNED WITH CODENINJA PRAXIS · DECEMBER 2026*

Imaging Continuity Guard: one system over the existing systems of a physician owned outpatient imaging group in the United States. One of the [sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) in the series: it keeps about a dozen imaging centers reading scans while an intrusion is contained, tells the named people within five minutes whether a silent scanner is a fault or an attack, and reports within the hour what crossed the doors, all on hardware the operator owns in its main center machine room.

**Canonical page:** https://codeatoms.ai/hospital-imaging-defence-us/
**Paper:** [PDF](paper/hospital-imaging-defence-us.pdf) · [HTML](paper/hospital-imaging-defence-us.html) · [Word](paper/hospital-imaging-defence-us.docx) · [Appendix A, what ownership costs over three years](paper/appendix_a_cost.md)
**Cite:** Muhammad Umar, CodeNinja. 2026. Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States. https://codeatoms.ai/hospital-imaging-defence-us/

**Licence:** CC BY 4.0. Cite the canonical page.

## At a glance

| Part | The design |
|---|---|
| Sources | Nine systems the group already runs, read only through one integration adapter family (HL7 orders and reports, the DICOM study flow, streamed service logs, directory events and register text): the radiology information system, the picture archiving and communication system, the modality worklist server, the interface server, each scanner's own service logs, the remote service gateway, the firewall and directory, the reading tool vendor's cloud service and the spreadsheet register; no cameras and no site sensors |
| Object model | 15 typed objects with 11 labelled typed links, from the imaging center, scanner and reading workstation through the order, study, report and worklist entry to the staff or vendor account, login event, remote service session, software version register entry, interface exchange record, door request, morning brief and one-hour intrusion report; each anchored in one system of record, published as JSON for reuse |
| Models | Two open weight models, Apache-2.0, United States origin, self hosted: gpt-oss-120b (120B parameters, 4-bit) as the work surface for the morning brief, the triage narrative, the held requests and ontology maintenance; nomic-embed-text-v2-moe (about 475M parameters) for retrieval over service logs, held requests, register text and past triage verdicts; nothing is trained, fine tuned or distilled |
| Compute | One tier, the main center machine room, on the operator's own hardware: one dual socket server with four 48 GB class GPUs (192 GB) holds the work surface model at about 72 GB with KV cache and activations, leaving about 120 GB of KV cache ceiling, and the embedder under 1 GB; no compute at the centers |
| Rollout | Three phases carrying 16 scope items (12, 2 and 2), each earned at a gate, never a date: the estate model, briefs, triage and watch-only door verdicts, whose gate is the five-minute fault-versus-attack call on live data; direct enforcement at the firewall, directory and remote service gateway, opened only on measured agreement and false-hold rates from the watch period; the cut-off drill with urgent read routing and the handover to named staff; 6 of 6 requirements covered |
| Three-year cost | About 53,700 US dollars to own the four 48 GB cards for three years (a range of 48,800 to 59,400: cards, support and power at national average prices, host server excluded), against about 103,700 to rent the same four GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs about half of it, and about 275,700 on demand, against which it costs about a fifth. Renting is a price reference only, because every rented option would put records that carry patient identifiers outside the operator's network (Appendix A) |
| Human control | The platform never sits in the image path and reads every system one way. Every request that would change a scanner, a worklist, the interface server or an account becomes a door request held until it is a known thing, an allowed move and a yes from a named person; center managers and lead technologists approve at the doors under an alert budget they set, the compliance and privacy officer owns the scoping of replicated fields, and the medical director and compliance officer receive the plain one-hour report after any disconnect; switched off, every scanner keeps scanning as it does today |

**Made with.** Reasoned on [CodeNinja Praxis](https://codeatoms.ai/praxis/), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](https://codeatoms.ai/hyper-ontology/), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show hospital-imaging-defence-us`. Both are in beta; access by request.

## Abstract

*Sovereign AI Reference Architectures for Hospital Imaging Begin at the Doors*

Sovereign AI reference architectures for hospital imaging answer one operational question that an outpatient imaging group in the United States cannot answer today: if the interface server that exchanges orders and reports with hospitals and referring practices were reached tonight, which scanners, worklists and studies did it touch, which centers can keep scanning safely while the rest is cut off, and is a scanner that stops sending images a fault or an attack? The group runs more than a thousand exams a day across about a dozen centers with MRI, CT, X-ray, ultrasound and mammography, and a run of intrusions at a large imaging provider in the United States interrupted clinical and workflow operations at some of that provider's own centers, using the same kinds of interface servers, reading software and scanner service connections this group runs. The group has a six person IT team, no security operations staff and a stated refusal to hire any, and none of its nine existing systems can be joined quickly enough to answer the question, because each holds one slice of the estate and none holds the doors.

The design runs the imaging operation and its defense in one system: a living ontology of 15 objects covering every center, scanner, reading workstation, server, worklist, order, study, report, session, account and software version, bound to the nine systems of record the operator already owns and replacing none of them, with scanner service logs and archive arrival feeds streamed through a hardware enforced one way gateway so the scanning path is physically untouched, all of it entering through 1 integration adapter family into a stack of 6 services that produce 6 surfaces for the named people. Deterministic checks hold every request that would change a scanner, a worklist, the interface server or an account until the named person says yes, a five minute correlation answers fault versus attack, and a one hour plain report tells the medical director and the compliance officer exactly what crossed the doors. Two models, a 120 billion parameter Apache-2.0 work surface model and an about 475 million parameter Apache-2.0 embedding model, both of United States origin, serve from the operator's own dual socket server with four 48 GB class accelerators in the main center machine room, so patient information never leaves the operator's network and the weights stay open to inspection by the IT team and auditors.

The paper covers the problem and the join failure in the operator's nine systems, the constraints and scoping decisions, the layered stack from the systems of record to the surfaces, the object model and its typed links, ingestion through the adapter tier and the event backbone, inference placement and the memory arithmetic, the models and the licenses that let the operator hold its weights, the three phase rollout with its item counts, gates and failure modes, what the rollout measures, who owns what the design builds, and finally how Praxis contextualized and reasoned the design.

## The object model

`ontology/objects.json` holds the 15 objects and 11 labelled typed links as Hyper Ontology input (format `hyper-ontology/1`, see [ONTOLOGY_PACKAGE.md](../ONTOLOGY_PACKAGE.md)). Designed with Praxis, implemented with Hyper Ontology.

| Kind | Objects |
|---|---|
| site | Imaging Center |
| asset | Scanner, Reading Workstation |
| record | Order, Study, Report, Worklist Entry, Software Version Register Entry, Interface Exchange Record |
| actor | Staff or Vendor Account |
| event | Login Event, Remote Service Session, Door Request |
| document | Morning Brief, One-Hour Intrusion Report |

## The model and equipment register

`register/models.csv`, read from the paper's model and equipment register (Table 4), the stack tables (Tables 3 and 7) and chapters 4 to 8: the two models, the GPU class and sizing rule, the serving runtime, the one-way transfer path, the time base, the platform components, sensing, the pattern and the ground the design stands on.

## Figures

`figures/figure_01.png` to `figure_09.png`, each with its caption in the matching `.txt`. The operator is described by class, never by name.

## How it was built

Designed on Praxis, CodeNinja's platform for designing physical AI systems. The platform scrubs the operator from text and figures and refuses to publish a file that still carries the operator's words. The country is the FDE's statement of where the design is written to run. This is an illustrative scenario.
