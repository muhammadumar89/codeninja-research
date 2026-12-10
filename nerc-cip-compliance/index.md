# NERC CIP compliance evidence you own

Canonical: https://codeatoms.ai/nerc-cip-compliance/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

NERC CIP compliance takes a current inventory of every device on the control networks, change and configuration records, patch and access evidence, and security logs kept ready for the audit. An owned system assembles that evidence from the systems the utility already runs, read only and inside its own boundary, and a named compliance manager confirms every evidence package before it reaches the auditor.

2 worked designs · 1 sector · 1 country · $477K to $510K three year compute to own

## How NERC CIP compliance evidence is assembled

1. **Know every device.** Sensors watching a copy of the control network traffic discover every device passively, and the inventory carries address, protocol, vendor, model, firmware version and CIP categorization for each one. Sensor rollout does not scale past 95 percent inventory coverage, because an inventory that reaches the audit incomplete is the failure the build exists to prevent. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/))
2. **Read what you already run, one way.** The SIEM, the OT detection tool, the energy management system and the substation data platform are read one way out of the control networks, and nothing writes into an electronic security perimeter. The patch cycle design reads seven systems of record through their own APIs and exports; its only writes are draft change requests and confirmed evidence items. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/))
3. **Join patch, change and configuration evidence.** When a vendor advisory lands, the system joins it to the device inventory, the verified configuration baseline, the national vulnerability record and the decisions made the last time that vendor's advisories touched these devices, then drafts apply or mitigate with its outage window and change request. ([A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/))
4. **Keep logs and captures to the audit clock.** Security logs and packet captures are held against a three year retention clock, every investigation case locks its capture evidence to itself, and each evidence artefact carries the CIP standard it answers. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/))
5. **Assemble the evidence package.** Agents on the operator's own hardware draft triage notes, retrieve playbooks and assemble the evidence package, which lands in the evidence repository where audits already look. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/))
6. **A named person approves.** An OT security analyst decides every triage, case and risk acceptance; the asset owner approves each disposition and its change request; the compliance manager confirms each evidence package. A confirmed call becomes a precedent the next cycle retrieves. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the evidence lives | In the vendor's cloud | Inside the utility's own data center: both designs keep the asset, vulnerability and evidence record inside the operator's network |
| Who the model learns for | The vendor's product, across every customer it serves | The utility: every confirmed call becomes a precedent the next cycle retrieves |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model; the object model and the decision record stay |
| Cost basis | Paid for as long as you use it | Server, support and power over three years, priced line by line in each design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/) | about 510,000 (426,000 to 600,000) | about 0.63 million, US East | about 1.66 million | Owning costs about four fifths of the deepest commitment; every rented option can stay in the United States, so the case is cost, control and a reasoning tier inside the operator's own boundary |
| [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/) | about 477,000 (437,000 to 496,000) | about 544,000, US East | about 1.45 million | Owning costs about seven eighths of the deepest commitment (0.88) and about a third of on demand (0.33) |

## Worked designs

| Design | Operation | Country | What it evidences | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/) | An electric utility with more than 80 substations under NERC CIP | United States | Every device on the control networks, abnormal behaviour on them, and the CIP evidence an audit asks for, from 10 source systems through 2 adapter families | GLM 5.2 (MIT) for reasoning; Qwen3-Embedding-0.6B (Apache-2.0) for retrieval; detection stays in the procured sensors | One node of eight 141 GB HBM class GPUs in the operator's own data center: 753 GB of FP8 weights, 904 GB with the 1.2 planning factor, against 1,128 GB | About 510,000 to own (426,000 to 600,000), against about 0.63 million to rent | A named OT security analyst decides every triage, case and risk acceptance; agents draft |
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

Bring your substations and control networks and we design and build the evidence system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/energy-and-utilities/). NERC CIP evidence is one part of [industrial AI](https://codeatoms.ai/industrial-ai/).

## Questions

**What does NERC CIP compliance take?** NERC CIP compliance takes a current inventory of every device on the control networks, change and configuration records, patch and access evidence, and security logs kept ready for the audit. An owned system assembles that evidence from the systems the utility already runs, read only and inside its own boundary, and a named compliance manager confirms every evidence package before it reaches the auditor.

**Is it cheaper to own NERC CIP compliance software or rent it?** In the published designs, owning the reasoning node for three years costs about 510,000 US dollars against about 0.63 million on the deepest rented commitment for OT security monitoring and CIP evidence, about four fifths, and about 477,000 against about 544,000 for the OT patch cycle, about seven eighths.

**Who approves NERC CIP evidence the system drafts?** A named person, in both published designs: an OT security analyst decides every triage, case and risk acceptance, the asset owner approves each patch disposition and its change request, and the compliance manager confirms each evidence package.

