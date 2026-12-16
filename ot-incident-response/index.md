# OT incident response you own

Canonical: https://codeatoms.ai/ot-incident-response/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

OT incident response means answering three questions fast: which machine an intruder touched, what was sent to it on the wire, and what to do next, with the evidence kept for the audit. In the published design for a US electric utility, an owned system ties every alert to the device it implicates, the detection rule and ATT&CK for ICS technique behind it, and the packet capture that proves what happened, keeps every alert and capture against a three year retention clock, and a named OT security analyst decides every triage and case.

1 worked design · 1 sector · 1 country · $510K three year compute to own

## How an owned system answers an OT incident

1. **Listen to a copy, never probe.** Passive SPAN and TAP copies inside each electronic security perimeter capture the DNP3 and TASE.2 control traffic. Active scanning is ruled out, because an active probe writes packets into a control path, and a monitoring capability that can write is also a path an adversary can write. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/))
2. **Name the machine it touched.** Every device on the control networks behind more than 80 substations sits in one inventory with its address, protocol, vendor model, firmware version and last seen time, so an alert names the device it implicates, not just an address. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/))
3. **Tie the alert to its rule, technique and logs.** Each alert carries the detection rule that raised it, its MITRE ATT&CK for ICS technique, the activity group it is associated with and its severity, beside the SIEM, the OT detection tool and the IT monitoring platform, all read one way into the same model. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/))
4. **Keep every attempt.** An alert closed as a false positive keeps its record; an investigation case groups its alerts and locks the packet capture that proves what happened to itself; captures and logs are held against a three year retention clock, and a GNSS time card keeps sensor, capture and log clocks in agreement, even through a power loss. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/))
5. **Draft the next step, never take it.** Agents on the operator's own hardware draft triage notes, retrieve the incident response playbook as one whole passage and assemble the evidence package. Recommendations stop at the case and the playbook: nothing writes to the energy management system, a protection relay or the substation data platform. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/))
6. **A named person approves each action.** A named OT security analyst decides every triage, case and risk acceptance, a case can move to the vendor incident response retainer, and every decision is kept as the trail an auditor reads. ([Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the captures and cases live | In the vendor's cloud | Inside the utility's own data center: every weight, index, capture and case stays on hardware the operator owns |
| How the system reaches the network | Whatever connection the service needs | Passive copies of the traffic in, one way out of every perimeter, and nothing written into the control path |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model; the object model and the case record stay |
| Cost basis | Paid for as long as you use it | Server, support and power over three years, priced line by line in the design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/) | about 510,000 (426,000 to 600,000) | about 0.63 million, US East | about 1.66 million | Owning costs about four fifths of the deepest commitment; every rented option can stay in the United States, so the case is cost, control and a reasoning tier inside the operator's own boundary |

## Worked designs

| Design | Operation | Country | What it shows after an alert | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/) | An electric utility with more than 80 substations under NERC CIP | United States | The device each alert implicates, the detection rule and technique behind it, the packet capture locked to its case and the security logs, from 10 source systems through 2 adapter families | GLM 5.2 (MIT) for reasoning; Qwen3-Embedding-0.6B (Apache-2.0) for retrieval; detection stays in the procured sensors | One node of eight 141 GB HBM class GPUs in the operator's own data center: 753 GB of FP8 weights, 904 GB with the 1.2 planning factor, against 1,128 GB | About 510,000 to own (426,000 to 600,000), against about 0.63 million to rent | A named OT security analyst decides every triage, case and risk acceptance; agents draft |

## What it costs

### [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/)

- One server of eight 141 GB HBM class cards: 320,000 to 420,000, typical 370,000
- Support at 8 to 12 percent of hardware value a year: 77,000 to 151,000
- Power, 294,336 kWh at the US industrial average of 9.77 cents per kWh: 29,000
- Total: 426,000 to 600,000, typical 510,000
- The procured monitoring platform, collector servers, cabinets, time cards, switches and data diodes: carried the same in every option

## Build this with us

Bring your control networks and the systems that already log them and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/energy-and-utilities/). Watch the problem: [farm equipment cybersecurity, what an intruder touched](https://codeatoms.ai/blog/farm-equipment-cybersecurity-what-an-intruder-touched/). Related pages: [critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/), [SCADA security you own](https://codeatoms.ai/scada-security/) and [NERC CIP compliance evidence you own](https://codeatoms.ai/nerc-cip-compliance/). OT incident response is one part of [industrial AI](https://codeatoms.ai/industrial-ai/).

## Questions

**What does OT incident response take?** OT incident response means answering three questions fast: which machine an intruder touched, what was sent to it on the wire, and what to do next, with the evidence kept for the audit. In the published design for a US electric utility, an owned system ties every alert to the device it implicates, the detection rule and ATT&CK for ICS technique behind it, and the packet capture that proves what happened, keeps every alert and capture against a three year retention clock, and a named OT security analyst decides every triage and case.

**Does the system act on the control network during an incident?** No. In the published design the sensors read passive copies of the control traffic, nothing writes into an electronic security perimeter, and recommendations stop at the case and the playbook; a named OT security analyst decides every triage, case and risk acceptance.

**What does it cost to own?** In the published design, owning the reasoning node for three years costs about 510,000 US dollars, inside a range of 426,000 to 600,000, against about 0.63 million on the deepest rented commitment, about four fifths.

