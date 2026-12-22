# SCADA security you own

Canonical: https://codeatoms.ai/scada-security/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

SCADA security means knowing every device on the control networks and seeing abnormal behaviour on them without touching the control path, then deciding what each vendor advisory means for the devices it touches. In two published designs for US electric utilities, an owned system listens to passive copies of control network traffic, reads one way out of every electronic security perimeter, drafts the apply or mitigate call for each advisory on hardware the utility owns, and a named analyst, asset owner or compliance manager decides.

2 worked designs · 1 sector · 1 country · $477K to $510K three year compute to own

## How an owned system secures a utility's control networks

1. **Listen to a copy, never probe.** Procured OT monitoring sensors take passive SPAN and TAP copies of control network traffic. Active scanning inside the control networks is set aside, because an active probe writes packets into a control path, which the one way rule forbids outright. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/))
2. **Know every device.** Every device on the control networks behind more than 80 substations is discovered passively, and sensor rollout does not scale past 95 percent measured inventory coverage, because an inventory that reaches the audit incomplete is the failure the build exists to prevent. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/))
3. **Detect in the platform, reason above it.** Signature, heuristic and ATT&CK for ICS detection and baseline deviation alerting stay in a procured OT monitoring platform; the open weight model above it drafts triage notes, retrieves playbooks and assembles evidence, and alerts are held to a false positive rate gate per input. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/))
4. **One way out of every perimeter.** Every flow is a read out of a source and nothing writes into an electronic security perimeter; egress from the highest impact perimeters passes hardware data diodes, with a constrained DMZ conduit elsewhere. The patch design keeps SCADA and telemetry integration out of scope, because it would pull the design across the segregation boundary. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/))
5. **Decide each advisory against the inventory.** When a vendor advisory lands, the patch design joins it to the device inventory, the verified configuration baseline and the decisions made the last time that vendor's advisories touched these devices, drafts apply or mitigate with its outage window and change request, and refuses data older than an agreed age rather than guessing from a stale baseline. ([A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/))
6. **A named person decides.** An OT security analyst decides every triage, case and risk acceptance; the compliance engineer confirms each applicability decision, the asset owner approves each disposition and its change request, and the compliance manager confirms each evidence package. No agent applies a patch, changes a baseline or closes a change. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the record lives | In the vendor's cloud | Inside the utility's own data center: both designs keep the asset, vulnerability and decision record inside the operator's network |
| How the system reaches the network | Whatever connection the service needs | Passive copies of the traffic in, one way out of every perimeter, and nothing written into the control path |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model; the object model and the decision record stay |
| Cost basis | Paid for as long as you use it | Server, support and power over three years, priced line by line in each design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/) | about 510,000 (426,000 to 600,000) | about 0.63 million, US East | about 1.66 million | Owning costs about four fifths of the deepest commitment; every rented option can stay in the United States, so the case is cost, control and a reasoning tier inside the operator's own boundary |
| [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/) | about 477,000 (437,000 to 496,000) | about 544,000, US East | about 1.45 million | Owning costs about seven eighths of the deepest commitment (0.88) and about a third of on demand (0.33) |

## Worked designs

| Design | Operation | Country | What it watches | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/) | An electric utility with more than 80 substations under NERC CIP | United States | Passive copies of control network traffic: every device, abnormal behaviour and the CIP evidence an audit asks for, from 10 source systems through 2 adapter families | GLM 5.2 (MIT) for reasoning; Qwen3-Embedding-0.6B (Apache-2.0) for retrieval; detection stays in the procured sensors | One node of eight 141 GB HBM class GPUs in the operator's own data center: 753 GB of FP8 weights, 904 GB with the 1.2 planning factor, against 1,128 GB | About 510,000 to own (426,000 to 600,000), against about 0.63 million to rent | A named OT security analyst decides every triage, case and risk acceptance; agents draft |
| [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/) | An electric utility's protective relays and engineering workstations under the critical infrastructure protection standards | United States | Which devices each vendor advisory touches and why, the apply or mitigate disposition, its change request and the evidence package, from seven systems of record | gpt-oss-120b (Apache-2.0, United States origin) for the applicability, disposition and evidence agents; Nomic Embed Text v2 MoE for retrieval memory | One node of eight 80 GB HBM cards (640 GB, about 10 kW) in the utility's own data center; no edge tier | About 477,000 to own (437,000 to 496,000), against about 544,000 to rent | The compliance engineer confirms each applicability decision, the asset owner approves each disposition and change request, and the compliance manager confirms each evidence package |

## What it costs

### [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/)

- One server of eight 141 GB HBM class cards: 320,000 to 420,000, typical 370,000
- Support at 8 to 12 percent of hardware value a year: 77,000 to 151,000
- Power, 294,336 kWh at the US industrial average of 9.77 cents per kWh: 29,000
- Total: 426,000 to 600,000, typical 510,000
- The procured monitoring platform, collector servers, cabinets, time cards, switches and data diodes: carried the same in every option

### [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/)

- One eight card HGX H100 server, 80 GB per card, at its published starting price: 319,924
- Support at 8 to 12 percent a year: 76,782 to 115,173, typical 95,977
- Power, 420,480 kWh at the national average industrial or commercial price: 40,534 to 60,843
- Total: 437,240 to 495,940, typical 476,745
- The data diode, the servers for the rest of the stack and facilities work: not sized in the paper

## Build this with us

Bring your substations and control networks and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/energy-and-utilities/). Watch each problem: [seeing every device on the network](https://codeatoms.ai/blog/ai-for-water-plant-network-visibility/) and [utility OT patch management](https://codeatoms.ai/blog/ai-for-utility-ot-patch-management/). Related pages: [critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/) and [NERC CIP compliance evidence you own](https://codeatoms.ai/nerc-cip-compliance/). SCADA security is one part of [industrial AI](https://codeatoms.ai/industrial-ai/).

Not sure where you stand? [Run the free OT exposure check](https://codeatoms.ai/ot-exposure-check/): ten yes or no questions with your plant or IT manager, two minutes, and your answers never leave your browser.

## Questions

**What does SCADA security take?** SCADA security means knowing every device on the control networks and seeing abnormal behaviour on them without touching the control path, then deciding what each vendor advisory means for the devices it touches. In two published designs for US electric utilities, an owned system listens to passive copies of control network traffic, reads one way out of every electronic security perimeter, drafts the apply or mitigate call for each advisory on hardware the utility owns, and a named analyst, asset owner or compliance manager decides.

**Does the monitoring touch the control path?** No. In the published design the sensors read passive SPAN and TAP copies of control network traffic, active scanning is ruled out because a probe writes packets into a control path, and nothing writes into an electronic security perimeter.

**What does it cost to own?** In the published designs, owning the reasoning node for three years costs about 510,000 US dollars against about 0.63 million on the deepest rented commitment for OT security monitoring, about four fifths, and about 477,000 against about 544,000 for the OT patch cycle, about seven eighths.

