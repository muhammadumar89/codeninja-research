# Sovereign AI Reference Architectures for Rail Switch Command Defense at a Regional Freight Railroad in the United States

*VERTICAL-DRIVEN ARCHITECTURES · RAIL AND TRANSPORTATION · DESIGNED WITH CODENINJA PRAXIS · DECEMBER 2026*

Sovereign AI for Rail Dispatch That Explains Every Switch Command: one system over the existing systems of a regional freight railroad in the United States. One of the [sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) in the series: it keeps a living inventory of every controller that can move a switch or signal, alarms the dispatcher within ten seconds on any command the dispatch record cannot explain, and drafts ranked protection for the controllers that cannot be patched, all on hardware the railroad owns in its dispatch office, with no cloud.

**Canonical page:** https://codeatoms.ai/rail-switch-command-defence-us/
**Paper:** [PDF](paper/rail-switch-command-defence-us.pdf) · [HTML](paper/rail-switch-command-defence-us.html) · [Word](paper/rail-switch-command-defence-us.docx) · [Appendix A, what ownership costs over three years](paper/appendix_a_cost.md)
**Cite:** Muhammad Umar, CodeNinja. 2026. Sovereign AI Reference Architectures for Rail Switch Command Defense at a Regional Freight Railroad in the United States. https://codeatoms.ai/rail-switch-command-defence-us/

**Licence:** CC BY 4.0. Cite the canonical page.

## At a glance

| Part | The design |
|---|---|
| Sources | Nine systems the railroad already runs, read only through one integration adapter family of custom connectors: the computer aided dispatch system, the positive train control back office server, the code line and radio network, the wayside controller event logs, the remote access gateway, the directory, the maintenance management system, the spreadsheet register of controllers, modems and servers, and the detector and crossing servers; eight existing feeds; no new sensors and no software at the wayside |
| Object model | 15 typed objects with 13 labelled typed links, from the control, wayside controller, cellular modem, powered switch, signal, crossing site, detector site and station through the train, track authority, work order and employee and contractor account to the remote session, command record and internet facing system; one query walks from an unexplained switch movement to the modem, the account and the train nearest the point; published as JSON for reuse |
| Models | Two open weight models, self hosted, nothing trained: gpt-oss-120b (117B parameter mixture of experts, MXFP4, Apache-2.0) as the work surface for the morning brief, the one day intrusion report and the drafted protection plan; nomic-embed-text-v2-moe (475M parameters, Apache-2.0) for retrieval over command records, logs, work orders and register entries |
| Compute | One operator-owned server in the conditioned dispatch office room: one 141 GB HBM class card for gpt-oss-120b, sized at 58.4 GB of 4-bit weights and 70.1 GB with KV cache and activations, and one 48 GB PCIe class card for the embedding model; no compute at the wayside; the ten second comparison is a deterministic join, so no model call sits inside it |
| Rollout | Three phases carrying 16 scope items (5, 8 and 3), each earned at a gate, never a date: the living inventory, reconciled against the register; the ten second comparison in listen mode with every protective change gated to a named approval before any alarm is trusted; the ranked protection plan for every controller that cannot be patched, the one day intrusion report and a rehearsed isolation and drill playbook; 1 of 1 requirement covered |
| Three-year cost | About 58,900 US dollars to own the two cards for three years (a range of 51,800 to 72,600: cards, support and power at national average prices, host server excluded). AWS rents its 141 GB cards only eight to an instance, so the deepest three year commitment in US East (N. Virginia) is about 625,400 and on demand about 1.66 million; no owned against rented ratio is printed, and the host server would have to cost more than about 566,500 over three years before owning matched the deepest commitment. Renting is a price reference only, because every rented option would carry the command records and the inventory of weak points outside the railroad's network (Appendix A) |
| Human control | The platform never sits in the path of a command and fails open to today's operation. The unexplained command alarm reaches the dispatcher on duty within ten seconds with the controller, the switch, the train and where the command came from; the signal and communications manager reads the morning brief and approves every hold on a contractor session, the one protective write; the chief engineer owns the ranked protection plan; the superintendent of operations reads the one day report. Nothing is written to the wayside, and every command and session is kept as evidence that cannot be changed |

**Made with.** Reasoned on [CodeNinja Praxis](https://codeatoms.ai/praxis/), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](https://codeatoms.ai/hyper-ontology/), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show rail-switch-command-defence-us`. Both are in beta; access by request.

## Abstract

*A Command the Dispatcher Did Not Request Should Alarm Someone Within Ten Seconds*

Sovereign AI for rail dispatch, on a regional freight railroad in the United States, comes down to one question: which controller can move which switch or signal, and can every command that reaches one be explained by the dispatch request, the nearest train and the open work orders? The answer is scattered across a computer aided dispatch system, a code line and radio network, wayside controller event logs, contractor remote sessions and a spreadsheet register that no single system joins, while a presidential memorandum of 11 December 2026 directs federal agencies to obtain a dynamically maintained inventory of every internet facing information technology and operational technology system and a risk assessment of each one. Many of the railroad's wayside controllers cannot simply be patched: they run old firmware, some sit behind cellular modems the signal contractor reaches remotely, and taking one down stops trains through that control.

The design, one of CodeNinja's sovereign AI reference architectures, gives the operator one system, built from 9 read only source systems, 1 adapter family, 15 objects in one governed object model, 7 services, 5 surfaces and 2 open weight models, all of it running on the operator's own hardware in the dispatch office server room with no cloud and no software added at the wayside. Nothing moves a switch, changes firmware or closes a contractor session without a named approval on record, every attempt and session is kept as evidence that cannot be changed, and the rollout runs 3 phases carrying 16 items with gates, at the end of which the chief engineer holds a ranked, drafted protection plan for every controller that cannot be patched.

The paper covers the industry problem and the join failure across the railroad's existing systems, then the design: the constraints, the layered stack, the object model, ingestion through adapters, inference placement and the latency budget, and the models and licenses. It then covers the rollout in phases with gates, what it measures and its failure modes, the ownership of the inventory, the evidence and the weights, and how Praxis contextualized and reasoned the design.

## The object model

`ontology/objects.json` holds the 15 objects and 13 labelled typed links as Hyper Ontology input (format `hyper-ontology/1`, see [ONTOLOGY_PACKAGE.md](../ONTOLOGY_PACKAGE.md)). Designed with Praxis, implemented with Hyper Ontology.

| Kind | Objects |
|---|---|
| site | Control, Crossing site, Detector site, Station |
| asset | Wayside controller, Cellular modem, Powered switch, Signal, Train, Internet facing system |
| record | Track authority, Work order, Employee and contractor account |
| event | Remote session, Command record |

## The model and equipment register

`register/models.csv`, read from the paper's model and equipment register (Table 4), the stack tables (Tables 3 and 7) and chapters 4 to 8: the two models, the two GPU classes and the sizing rule, the time reference, enclosure and power, sensing, the event backbone, the platform components, the patterns and the ground the design stands on.

## Figures

`figures/figure_01.png` to `figure_09.png`, each with its caption in the matching `.txt`. The operator is described by class, never by name.

## How it was built

Designed on Praxis, CodeNinja's platform for designing physical AI systems. The platform scrubs the operator from text and figures and refuses to publish a file that still carries the operator's words. The country is the FDE's statement of where the design is written to run. This is an illustrative scenario.
