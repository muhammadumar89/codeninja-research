# Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States

*VERTICAL-DRIVEN ARCHITECTURES · MARITIME AND PORTS · DESIGNED WITH CODENINJA PRAXIS · DECEMBER 2026*

One Living Picture of the Operation: one system over the existing systems of a public river port in the United States. One of the [sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) in the series: it fuses the port's own vessel traffic receivers, the marine radio and the wharf cameras into a passing ship alarm on the deputy harbor master's and wharf supervisors' screens within ten seconds of the first sign, all on hardware the port owns inside its own network.

**Canonical page:** https://codeatoms.ai/passing-vessel-safety-us/
**Paper:** [PDF](paper/passing-vessel-safety-us.pdf) · [HTML](paper/passing-vessel-safety-us.html) · [Word](paper/passing-vessel-safety-us.docx) · [Appendix A, what ownership costs over three years](paper/appendix_a_cost.md)
**Cite:** Muhammad Umar, CodeNinja. 2026. Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States. https://codeatoms.ai/passing-vessel-safety-us/

**Licence:** CC BY 4.0. Cite the canonical page.

## At a glance

| Part | The design |
|---|---|
| Sources | Ten sources the port already holds or reaches, read through one integration adapter family: the port's own vessel traffic receivers, the berth management system, the marine radio channels and the hand logged radio log, the security video system, the emergency notification system, the maintenance system, the facility security and emergency response plans, and the two outside calls, the federal vessel traffic service and the fire department; no new sensors on any vessel |
| Object model | 15 typed objects with 12 labelled typed links, from the passing ship, moored vessel, wharf and fender, mooring point or gangway through the radio call log entry, close pass record and work order to the passing ship alarm, protective move, morning brief and alarm threshold, and four actors who carry authority: the harbor master, the deputy harbor master, the wharf supervisor and the safety and emergency manager; published as JSON for reuse |
| Models | Five open weight models, self hosted, nothing trained: gpt-oss-120b (117B parameter mixture of experts, MXFP4, Apache-2.0) as the work surface for the alarm narrative and the morning brief; Parakeet TDT 0.6B v3 (CC-BY-4.0) streaming the two VHF channels; RF-DETR Nano to Large (Apache-2.0) detecting vessels, barges and workers at the wharf edge; Roboflow trackers (Apache-2.0) for identity across frames; nomic-embed-text-v2-moe (Apache-2.0) for record retrieval |
| Compute | Two tiers inside the port's own network: sealed fanless on-device AI units, one per wharf camera group, for detection and tracking; one port server with two 80 GB HBM class GPUs (160 GB) for the language, speech and embedding models, sized at 58.4 GB of 4-bit weights and 70.1 GB with KV cache and activations; the closest approach and time to reach math is deterministic geometry, so no model call sits inside the ten second path |
| Rollout | Three phases carrying 19 scope items (11, 6 and 2), each earned at a gate, never a date: a shadow watch on one wharf group that records alarms without sounding anything, gated on the wharf camera reuse survey and the new cameras; the passing ship alarm and protective moves, gated on moves prepared, taken and shown; wharf fitness and the alarm truth and timing metrics in the morning brief; 3 of 3 requirements covered |
| Three-year cost | About 75,200 US dollars to own the two 80 GB cards for three years (a range of 70,500 to 78,500: cards, support and power at national average prices, host server excluded), against about 136,000 to rent the same two GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs a little over half of it, and about 361,600 on demand, against which it costs about a fifth. Renting is a price reference only, because every rented option would carry positions, transcripts and video outside the port's own network (Appendix A) |
| Human control | An alarm reaches the deputy harbor master's and wharf supervisors' screens within ten seconds of the first sign. The agents act on their own only to sound the wharf public address and send the evacuation text; the deputy harbor master approves the calls to the federal vessel traffic service and the fire department with one touch, the safety and emergency manager alone moves an alarm threshold, and the harbor master alone closes and reopens a wharf. Every close pass, alarm, decision and protective move is kept in an append only record and briefed to the harbor master every morning, false alarms included |

**Made with.** Reasoned on [CodeNinja Praxis](https://codeatoms.ai/praxis/), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](https://codeatoms.ai/hyper-ontology/), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show passing-vessel-safety-us`. Both are in beta; access by request.

## Abstract

*The Answer Already Exists in the Systems the Operation Runs*

Today a port's wharf supervisors hear about a ship in trouble from the radio, if they are listening, and the people on a moored passenger vessel hear about it from the ship's whistle. The design, one of CodeNinja's sovereign AI reference architectures, reads 10 source systems through 1 adapter family into one object model of 15 objects, runs 9 services over it and opens 6 surfaces to the people who decide, with 5 models placed where the data is. It is a watch system for a public river port in the United States that fuses the port's own vessel traffic receivers, the marine radio and the wharf cameras into a passing ship alarm on the deputy harbor master's and wharf supervisors' screens within ten seconds of the first sign, with the agents sounding the public address and sending the evacuation text on their own and every move that needs a person's name gated to that person. Everything runs on port-owned hardware inside the port's own network on United States origin open weights the port and its regulators can inspect, and every close pass, alarm, decision and protective move is kept in a record nobody can delete, counted, and briefed to the harbor master every morning.

The paper covers the operation and the problem its systems cannot answer, the constraints, the stack, the object model, ingestion, inference placement, the models and their licenses, the rollout and its proof, ownership, and finally how Praxis contextualized and reasoned the design.

## The object model

`ontology/objects.json` holds the 15 objects and 12 labelled typed links as Hyper Ontology input (format `hyper-ontology/1`, see [ONTOLOGY_PACKAGE.md](../ONTOLOGY_PACKAGE.md)). Designed with Praxis, implemented with Hyper Ontology.

| Kind | Objects |
|---|---|
| asset | Passing ship, Moored vessel, Wharf, Fender, mooring point or gangway |
| record | Radio call log entry, Close pass record, Work order |
| event | Passing ship alarm, Protective move |
| document | Morning brief |
| measure | Alarm threshold |
| actor | Harbor master, Deputy harbor master, Wharf supervisor, Safety and emergency manager |

## The model and equipment register

`register/models.csv`, read from the paper's model and equipment register (Table 4), the stack tables (Tables 3 and 7) and chapters 4 to 8: the five models, the site server and edge classes and the sizing rule, time synchronization, cameras, the event backbone, the platform components, sensing, the pattern and the ground the design stands on.

## Figures

`figures/figure_01.png` to `figure_09.png`, each with its caption in the matching `.txt`. The operator is described by class, never by name.

## How it was built

Designed on Praxis, CodeNinja's platform for designing physical AI systems. The platform scrubs the operator from text and figures and refuses to publish a file that still carries the operator's words. The country is the FDE's statement of where the design is written to run. This is an illustrative scenario.
