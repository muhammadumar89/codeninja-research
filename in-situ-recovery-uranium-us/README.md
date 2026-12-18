# Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States

*VERTICAL-DRIVEN ARCHITECTURES · MINING · DESIGNED WITH CODENINJA PRAXIS · DECEMBER 2026*

The Living Model: one living model over the eight existing systems of record of an in situ recovery uranium operation in the United States. One of the [sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) in the series: it gives the shift operator a morning brief, watches the flow balance and the monitoring well ring, and holds every outside command at the two doors the operation already uses until it passes three checks, all on the operator's own plant hardware.

**Canonical page:** https://codeatoms.ai/in-situ-recovery-uranium-us/
**Paper:** [PDF](paper/in-situ-recovery-uranium-us.pdf) · [HTML](paper/in-situ-recovery-uranium-us.html) · [Word](paper/in-situ-recovery-uranium-us.docx) · [Appendix A, what ownership costs over three years](paper/appendix_a_cost.md)
**Cite:** Muhammad Umar, CodeNinja. 2026. Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States. https://codeatoms.ai/in-situ-recovery-uranium-us/

**Licence:** CC BY 4.0. Cite the canonical page.

## At a glance

| Part | The design |
|---|---|
| Sources | Nine sources through two adapter families (an integration adapter for the databases, logs, register and shift log; a telemetry adapter reading the control system and historian over the OPC UA class at a one-minute grid): the plant and wellfield control system, the header house and plant controllers, the data historian, the wellfield records database, the remote access logs, the maintenance system, the operator shift log and the asset and account register spreadsheet, all read only, plus the new write-once record of every command attempt; no camera and no new sensor |
| Object model | 16 typed objects with 14 typed links, from the wellfield, header house, injection or recovery well, monitoring well, elution circuit, dryer, pump, controller and setpoint to the remote session, command attempt, person or vendor account, backup, work order, shift log entry and write-once record; each anchored in exactly one system of record, published as JSON for reuse |
| Models | Three open weight models, Apache-2.0, self hosted: gpt-oss-120b (117B parameters, MXFP4, United States origin) as the work surface for the morning brief, the gate queue and the refusal record; Chronos-2 forecasting flow balance, pump drift and column pressure drop zero-shot over the historian; nomic-embed-text-v2-moe for retrieval on CPU; nothing is trained, fine tuned or distilled |
| Compute | One tier in the plant equipment room, on the operator's own hardware with no internet dependence: one node of two 80 GB HBM class GPUs holding gpt-oss-120b's 58.4 GB of INT4 weights (70.1 GB with the 1.2 planning factor) inside 160 GB; updates arrive one way through a hardware data diode, time from a GNSS grandmaster with holdover; no edge tier |
| Rollout | Three phases carrying 18 scope items (10, 4 and 4), each earned at a gate, never a date: one living model, whose gate is the model reading the remote access logs nobody reads today; watch-only at the doors, whose gate is the gate holding and refusing in watch-only with every would-be block reviewed; enforcing and restore drill, with a rehearsed manual override; 4 of 4 requirements covered |
| Three-year cost | About 73,800 US dollars to own the two 80 GB cards for three years (a range of 70,500 to 78,500: cards, support and power at national average prices, host server excluded), against about 136,000 to rent the same two GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs a little over half of it, and about 361,600 on demand, against which it costs about a fifth; the rented instances include host servers the owned line leaves out. Renting is a price reference only, because every rented option would put the historian, the access logs and the command record outside the plant network (Appendix A) |
| Human control | The platform never writes toward a controller or a setpoint; it writes only shift log entries, work orders and the write-once record. The shift operator approves held commands and header house restarts, the plant superintendent and wellfield manager approve logic downloads and setpoint moves outside their bands, the radiation safety officer owns the excursion watch, and the general manager approves reopening a closed vendor account; the gate is watch-only for ninety days and fails closed with a manual override a named person performs at the plant |

**Made with.** Reasoned on [CodeNinja Praxis](https://codeatoms.ai/praxis/), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](https://codeatoms.ai/hyper-ontology/), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show in-situ-recovery-uranium-us`. Both are in beta; access by request.

## Abstract

*Sovereign AI Reference Architectures Begin at the Plant Boundary*

An in situ recovery uranium operator in the United States needs one question answered that none of its eight systems of record can answer together: what normal looked like the hour before an event, which door was used, which command did not fit, and who was logged in at the time. The question became urgent when a same-shaped mine in the United States found on 20 November 2026 that the operating software for its plant and wellfield control systems had been attacked, shut the whole operation down, and took ten days to restore that software from backups, with a restart of extraction inside three to five days and full operations over four to six weeks; the local logic controllers and the corporate systems were untouched, so the attack lived entirely in the one layer between the people and the controllers. Sovereign AI reference architectures close that gap by keeping every model, every record and every decision inside the operator's boundary, on hardware the operator owns, under licenses the controls integrator and the state licensing agency can inspect.

The design joins nine sources through two adapter families into one object model of sixteen objects, served by four services (one living model, run the operation, defend the operation, evidence and license) and presented on eight surfaces, from the morning brief and gate approval queue to the refusal record that is the first screen after a restore. Three models carry the inference: a 117 billion-parameter open-weight work surface model served at MXFP4 precision, where 58.4 GB of weights with the 1.2 planning factor for KV cache and activations fits one node of two 80 GB-class GPUs on a site server in the plant equipment room; a zero-shot multivariate forecaster over the historian's minute-resolution flows and pressures; and a retrieval embedding model running on CPU beside the server. An event backbone, a time series store, an ontology store, an offline artifact registry, a GNSS time grandmaster and a one-way data diode complete the plant-local stack, and write-once command attempt records survive any restore. The gate holds commands at the two existing doors, watch-only for the first ninety days and enforcing after that, with a rehearsed manual override.

Part I sets out the industry problem and the join failure across the eight systems of record. Part II designs the stack, the sixteen-object model, ingestion through adapters, inference placement, and the three models and their licenses. Part III covers the rollout in three phases with eighteen items and exit gates, what the rollout measures, failure modes, lessons and open questions, and who owns what the design builds. Part IV closes with how Praxis contextualized and reasoned this design, tracing every choice to the recorded reading behind it.

## The object model

`ontology/objects.json` holds the 16 objects and 14 typed links as Hyper Ontology input (format `hyper-ontology/1`, see [ONTOLOGY_PACKAGE.md](../ONTOLOGY_PACKAGE.md)). Designed with Praxis, implemented with Hyper Ontology.

| Kind | Objects |
|---|---|
| site | Wellfield |
| asset | Header House, Injection or Recovery Well, Monitoring Well, Elution Circuit, Dryer, Pump, Controller |
| measure | Setpoint |
| event | Remote Session, Command Attempt |
| actor | Person or Vendor Account |
| record | Backup, Work Order, Shift Log Entry, Write-once Record |

## The model and equipment register

`register/models.csv`, read from the paper's model and equipment register (Table 4), the stack tables (Tables 3 and 7) and chapters 4 to 8: the three models, the GPU class and sizing rule, the serving runtime, the one-way update path, the time base, the platform components, sensing, the pattern and the ground the design stands on.

## Figures

`figures/figure_01.png` to `figure_09.png`, each with its caption in the matching `.txt`. The operator is described by class, never by name.

## How it was built

Designed on Praxis, CodeNinja's platform for designing physical AI systems. The platform scrubs the operator from text and figures and refuses to publish a file that still carries the operator's words. The country is the FDE's statement of where the design is written to run. This is an illustrative scenario.
