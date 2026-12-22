# OT incident response you own

Canonical: https://codeatoms.ai/ot-incident-response/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

OT incident response means answering three questions fast: which machine an intruder touched, what was sent to it on the wire, and what to do next, with the evidence kept for the audit. In the published design for a US electric utility, an owned system ties every alert to the device it implicates, the detection rule and ATT&CK for ICS technique behind it, and the packet capture that proves what happened, keeps every alert and capture against a three year retention clock, and a named OT security analyst decides every triage and case. In the published design for a US farm equipment maker, an owned system names within a day every machine, account, build, order and command an intruder touched, and holds every outside command for a named person's yes.

2 worked designs · 2 sectors · 1 country · $477K to $510K three year compute to own

## How an owned system answers an OT incident

1. **Listen to a copy, never probe.** Passive SPAN and TAP copies inside each electronic security perimeter capture the DNP3 and TASE.2 control traffic. Active scanning is ruled out, because an active probe writes packets into a control path, and a monitoring capability that can write is also a path an adversary can write. The connected machine design reads its ten source systems read only, and its one added visibility is read only SPAN capture at the two doors every outside command already uses. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States](https://codeatoms.ai/connected-machine-defence-us/))
2. **Name the machine it touched.** Every device on the control networks behind more than 80 substations sits in one inventory with its address, protocol, vendor model, firmware version and last seen time, so an alert names the device it implicates, not just an address. The connected machine design keeps every connected machine, telematics modem, firmware build, account, remote session and machine command in one object model of 15 objects, each anchored in one system of record. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States](https://codeatoms.ai/connected-machine-defence-us/))
3. **Tie the alert to its rule, technique and logs.** Each alert carries the detection rule that raised it, its MITRE ATT&CK for ICS technique, the activity group it is associated with and its severity, beside the SIEM, the OT detection tool and the IT monitoring platform, all read one way into the same model. In the connected machine design three deterministic checks hold or pass every outside command against what the model knows, and no model call sits in the path of a command. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States](https://codeatoms.ai/connected-machine-defence-us/))
4. **Keep every attempt.** An alert closed as a false positive keeps its record; an investigation case groups its alerts and locks the packet capture that proves what happened to itself; captures and logs are held against a three year retention clock, and a GNSS time card keeps sensor, capture and log clocks in agreement, even through a power loss. In the connected machine design every attempt, held or not, is kept, and the touched list, every machine, account, build, order and command the intruder touched, in order, is assembled from the one record within a day. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States](https://codeatoms.ai/connected-machine-defence-us/))
5. **Draft the next step, never take it.** Agents on the operator's own hardware draft triage notes, retrieve the incident response playbook as one whole passage and assemble the evidence package. Recommendations stop at the case and the playbook: nothing writes to the energy management system, a protection relay or the substation data platform. In the connected machine design the touched list is written in the plant's own vocabulary, so the general counsel can read it without a security engineer in the room. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States](https://codeatoms.ai/connected-machine-defence-us/))
6. **A named person approves each action.** A named OT security analyst decides every triage, case and risk acceptance, a case can move to the vendor incident response retainer, and every decision is kept as the trail an auditor reads. In the connected machine design five named approval roles disposition every hold in one queue, and the gate runs watch only for ninety days before enforcing. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States](https://codeatoms.ai/connected-machine-defence-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the captures and cases live | In the vendor's cloud | Inside the operator's own data center: every weight, index, capture and case stays on hardware the operator owns |
| How the system reaches the network | Whatever connection the service needs | Passive copies of the traffic in, one way out of every perimeter, and nothing written into the control path |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model; the object model and the case record stay |
| Cost basis | Paid for as long as you use it | Server, support and power over three years, priced line by line in each design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/) | about 510,000 (426,000 to 600,000) | about 0.63 million, US East | about 1.66 million | Owning costs about four fifths of the deepest commitment; every rented option can stay in the United States, so the case is cost, control and a reasoning tier inside the operator's own boundary |
| [Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States](https://codeatoms.ai/connected-machine-defence-us/) | about 477,000 (437,000 to 496,000) | about 544,000, US East | about 1.45 million | Owning costs about seven eighths of the deepest commitment (0.88) and about a third of on demand (0.33); every rented option would put the commands, sessions and orders outside the perimeter |

## Worked designs

| Design | Operation | Country | What it shows after an alert | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/) | An electric utility with more than 80 substations under NERC CIP | United States | The device each alert implicates, the detection rule and technique behind it, the packet capture locked to its case and the security logs, from 10 source systems through 2 adapter families | GLM 5.2 (MIT) for reasoning; Qwen3-Embedding-0.6B (Apache-2.0) for retrieval; detection stays in the procured sensors | One node of eight 141 GB HBM class GPUs in the operator's own data center: 753 GB of FP8 weights, 904 GB with the 1.2 planning factor, against 1,128 GB | About 510,000 to own (426,000 to 600,000), against about 0.63 million to rent | A named OT security analyst decides every triage, case and risk acceptance; agents draft |
| [Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States](https://codeatoms.ai/connected-machine-defence-us/) | A farm equipment maker with two plants and more than 40,000 connected machines in the field | United States | Every machine, account, build, order and command an intruder touched, named within a day from ten source systems read only, with every outside command held at the two doors for a named person's yes | GLM 5.3 as the frontier work surface; gpt-oss-120b for ontology maintenance and the touched list narrative; gpt-oss-20b for door event triage; the hold or pass decision is deterministic; no training run | One node of eight 80 GB HBM class GPUs (640 GB, about 10 kW) in the operator's in-country data center; nothing at the plants or on the machines | About 477,000 to own (437,000 to 496,000), against about 544,000 to rent | Five named approval roles disposition every hold; watch only for ninety days before enforcing; the doors fail to hold, never open |

## What it costs

### [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/)

- One server of eight 141 GB HBM class cards: 320,000 to 420,000, typical 370,000
- Support at 8 to 12 percent of hardware value a year: 77,000 to 151,000
- Power, 294,336 kWh at the US industrial average of 9.77 cents per kWh: 29,000
- Total: 426,000 to 600,000, typical 510,000
- The procured monitoring platform, collector servers, cabinets, time cards, switches and data diodes: carried the same in every option

### [Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States](https://codeatoms.ai/connected-machine-defence-us/)

- One server of eight H100 SXM5 80 GB cards, at its published starting price: 319,924
- Support at 8 to 12 percent a year: 76,782 to 115,173, typical 95,977
- Power, 420,480 kWh at the US average industrial or commercial price: 40,534 to 60,843
- Total: 437,240 to 495,940, typical 476,745
- Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 543,866; on demand: 1,446,451
- The time card grandmaster, the read only SPAN capture at the two doors and the servers for the rest of the stack: named in the paper and not sized

## Build this with us

Bring your control networks and the systems that already log them and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/energy-and-utilities/) for utilities, or build it with us for [manufacturing](https://codeatoms.ai/co-build/discrete-manufacturing-and-automotive/). Watch the problem: [farm equipment cybersecurity, what an intruder touched](https://codeatoms.ai/blog/farm-equipment-cybersecurity-what-an-intruder-touched/). Related pages: [critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/), [SCADA security you own](https://codeatoms.ai/scada-security/) and [NERC CIP compliance evidence you own](https://codeatoms.ai/nerc-cip-compliance/). OT incident response is one part of [industrial AI](https://codeatoms.ai/industrial-ai/).

Not sure where you stand? [Run the free OT exposure check](https://codeatoms.ai/ot-exposure-check/): ten yes or no questions with your plant or IT manager, two minutes, and your answers never leave your browser.

## Questions

**What does OT incident response take?** OT incident response means answering three questions fast: which machine an intruder touched, what was sent to it on the wire, and what to do next, with the evidence kept for the audit. In the published design for a US electric utility, an owned system ties every alert to the device it implicates, the detection rule and ATT&CK for ICS technique behind it, and the packet capture that proves what happened, keeps every alert and capture against a three year retention clock, and a named OT security analyst decides every triage and case. In the published design for a US farm equipment maker, an owned system names within a day every machine, account, build, order and command an intruder touched, and holds every outside command for a named person's yes.

**Does the system act on the control network during an incident?** No. In the published design the sensors read passive copies of the control traffic, nothing writes into an electronic security perimeter, and recommendations stop at the case and the playbook; a named OT security analyst decides every triage, case and risk acceptance. In the connected machine design the doors fail to hold, never open, and every held command waits for a named person's yes.

**What does it cost to own?** In the published design, owning the reasoning node for three years costs about 510,000 US dollars, inside a range of 426,000 to 600,000, against about 0.63 million on the deepest rented commitment, about four fifths. For the connected machine design, owning the node costs about 477,000 (437,000 to 496,000) against about 544,000, about seven eighths, and about a third of the 1.45 million on demand.

