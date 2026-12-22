# IT OT segmentation you own

Canonical: https://codeatoms.ai/it-ot-segmentation/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

IT OT segmentation keeps the office network and the plant controls apart, so an outage or an intruder on the office side cannot reach a pump, a valve or a relay, and the utility can prove afterwards that the plant was untouched. In the three published designs, two US water utilities (one also running wastewater and gas) and a US electric utility, an owned system reads the control network only one way, holds no credentials and no write path inside it, keeps every alarm, device and alert on one object model as it happens, and a named operator or analyst signs off.

3 worked designs · 1 sector · 1 country · $59K to $510K three year cost to own

## How an owned system keeps the proof that the plant was untouched

1. **Keep the control network segregated.** The water utility keeps its control network segregated from its enterprise systems, the direction state utility regulators have formalized in published cybersecurity baselines. The electric utility writes nothing into an electronic security perimeter, and any future write back is a separate perimeter change request, so the shape of the perimeter stays the operator's decision. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/))
2. **Cross the boundary once, one way.** The water utility's historian is read only through a mirror in the demilitarized zone behind a hardware data diode, which makes the read a physical property of the link that cannot be misconfigured into a write; a feed held by firewall rules alone was set aside. At the electric utility every flow is a read out of a source, egress from each zone is a constrained broker conduit, and hardware data diodes carry it at the highest impact perimeters. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/))
3. **Hold no credentials inside.** The platform holds no credentials in the control network and no write path toward any system of record, so segregation is a property of the architecture rather than of a firewall rule. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/))
4. **Write the proof as it happens.** Every alarm tag is tied to the pump it measures, the station and pressure zone it serves and the open work on it, on one object model of 16 typed objects. At the electric utility every device on the control networks sits in one inventory, an alert closed as a false positive keeps its record, and captures and logs are held against a three year retention clock. The water, wastewater and gas design keeps every crossing of the office to plant line, every command at the three doors and every approval on a record at the plant that survives an office outage, and produces the board's plain report within one hour. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/))
5. **Fail in plain view.** If the one way link fails, a 15 minute staleness alarm on the historian mirror puts the command center into an explicit degraded mode, and the raw alarm list stands alone throughout. The water, wastewater and gas design alarms on its own silent stop, and switched off, every plant runs as it does today. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/))
6. **A named person signs off.** The operator on shift confirms each alarm context pack and the compliance manager approves the monthly permit report before any figure leaves the room. At the electric utility a named OT security analyst decides every triage, case and risk acceptance. At the water, wastewater and gas utility operators on duty approve every held command at the doors. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the proof lives | In the vendor's cloud | Inside the utility's own server room or data center, on hardware it owns |
| How the system reaches the plant | Whatever connection the service needs | One way out of the control network, through a hardware data diode or a one way conduit, with no credentials and no write path inside |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model; the object model and the record stay |
| Cost basis | Paid for as long as you use it | Server, support and power over three years, priced line by line in each design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/) | about 59,000 (57,000 to 61,000) | about 104,000 for the same card class, US East | about 276,000 | Owning costs a little under three fifths of the same card class commitment (0.57); one rented 96 GB card of a different class is about 33,000, against which owning costs about 1.8 times as much; renting would carry the utility's records outside its boundary |
| [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/) | about 510,000 (426,000 to 600,000) | about 0.63 million, US East | about 1.66 million | Owning costs about four fifths of the deepest commitment; every rented option can stay in the United States, so the case is cost, control and a reasoning tier inside the operator's own boundary |
| [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/) | about 73,800 (70,500 to 78,500) | about 136,000, US East | about 361,600 | Owning the two cards costs a little over half of the deepest commitment for two GPUs (0.54) and about a fifth of on demand (0.20); renting only the live GPU (about 68,000) costs about the same as owning both; every rented option would put the record of every crossing and command outside the plant |

## Worked designs

| Design | Operation | Country | What it keeps | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/) | A municipal water utility in the middle of a control system migration | United States | Every alarm tag tied to the pump it measures, the station and pressure zone it serves, the open work and the permit limits on its zone, read through a hardware data diode; a 15 minute staleness alarm on the historian mirror | gpt-oss-120b for the tag mapping, alarm context and compliance drafting agents; Nomic Embed Text v2 MoE for cited retrieval; United States origin weights | One air cooled node of two 48 GB PCIe cards (96 GB) in the utility's own server room; no inference at the stations or wells | About 59,000 to own (57,000 to 61,000), against about 104,000 to rent the same card class | The engineer confirms each tag mapping, the operator on shift confirms each alarm context pack, and the compliance manager approves the monthly permit report draft |
| [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/) | An electric utility with more than 80 substations under NERC CIP | United States | Every device on the control networks, abnormal behaviour on them, and the CIP evidence an audit asks for, from 10 source systems through 2 adapter families | GLM 5.2 (MIT) for reasoning; Qwen3-Embedding-0.6B (Apache-2.0) for retrieval; detection stays in the procured sensors | One node of eight 141 GB HBM class GPUs in the operator's own data center: 753 GB of FP8 weights, 904 GB with the 1.2 planning factor, against 1,128 GB | About 510,000 to own (426,000 to 600,000), against about 0.63 million to rent | A named OT security analyst decides every triage, case and risk acceptance; agents draft |
| [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/) | A municipal utility running water, wastewater and gas from one office, with about sixty people and no security staff | United States | Every crossing of the office to plant line and every command at the three doors, held until it is a known thing, an allowed move and a yes from a named person, from eleven systems read only plus passive taps; the board's plain report within one hour of an office outage | gpt-oss-120b as the work surface for the briefs, approval chains and held command review; Nomic Embed Text v2 MoE for retrieval; United States origin weights, nothing trained | One 80 GB HBM class GPU on the live server at the water plant and a second server as the warm spare; no edge tier; evidence out one way through a hardware data diode | About 73,800 to own (70,500 to 78,500), against about 136,000 to rent | Operators on duty approve held commands, two instrument technicians own the platform, and the board receives the report; switched off, every plant runs as it does today |

## What it costs

### [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/)

- A 2U server that supports two GPUs, at its published starting price: 16,475
- Two 48 GB L40S cards: 19,764
- Support at 8 to 12 percent a year: 8,697 to 13,046, typical 10,872
- Power at the US average commercial price, taken at the 2000 W supply rating as a ceiling: 12,169
- Total: 57,106 to 61,454, typical 59,280
- The hardware data diode, the historian mirror, the time card and the condition sensing: named by class and not sized in the paper

### [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/)

- One server of eight 141 GB HBM class cards: 320,000 to 420,000, typical 370,000
- Support at 8 to 12 percent of hardware value a year: 77,000 to 151,000
- Power, 294,336 kWh at the US industrial average of 9.77 cents per kWh: 29,000
- Total: 426,000 to 600,000, typical 510,000
- The procured monitoring platform, collector servers, cabinets, time cards, switches and data diodes: carried the same in every option

### [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/)

- Two H100 80 GB PCIe cards, one per server, at the published reseller price: 54,591
- Support at 8 to 12 percent a year: 13,102 to 19,653, typical 16,377
- Power, 29,434 kWh at the US average industrial or commercial price: 2,837 to 4,259
- Total: 70,530 to 78,503, typical 73,805
- Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 135,966 for two instances, 67,983 for the live one alone; on demand: 361,613
- The two host servers, the data diode, the time card grandmaster, the OT firewall, the passive sensors and the UPS: named in the paper and not sized

## Build this with us

Bring your control network, the systems behind it and the person who signs off, and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/energy-and-utilities/). Watch the problem: [a utility office outage and proving the plant was untouched](https://codeatoms.ai/blog/water-utility-cyber-outage-proving-plant-untouched/). Related pages: [water cybersecurity you own](https://codeatoms.ai/water-cybersecurity/), [SCADA security you own](https://codeatoms.ai/scada-security/), [OT incident response you own](https://codeatoms.ai/ot-incident-response/) and [critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/). IT OT segmentation is one part of [industrial AI](https://codeatoms.ai/industrial-ai/).

Watch the simulation: [proving the plant was untouched after an office outage, simulated in Praxis](https://www.youtube.com/watch?v=fCctEmeoSDM).

## Questions

**What does IT OT segmentation take?** IT OT segmentation keeps the office network and the plant controls apart, so an outage or an intruder on the office side cannot reach a pump, a valve or a relay, and the utility can prove afterwards that the plant was untouched. In the three published designs, two US water utilities (one also running wastewater and gas) and a US electric utility, an owned system reads the control network only one way, holds no credentials and no write path inside it, keeps every alarm, device and alert on one object model as it happens, and a named operator or analyst signs off.

**Can an office network outage reach the plant through the owned system?** Not in the published designs. The water utility's platform reads the control network only through a hardware data diode and holds no credentials and no write path inside it, and the electric utility's design writes nothing into an electronic security perimeter, with any future write back a separate perimeter change request. The water, wastewater and gas design never sits in the control loop and writes only shift log entries and work orders.

**What does it cost to own?** About 59,000 US dollars over three years for the water utility's server, two 48 GB cards, support and power (57,000 to 61,000), against about 104,000 to rent the same card class on the deepest three year commitment, and about 510,000 for the electric utility's reasoning node (426,000 to 600,000), about four fifths of the deepest rented commitment; the water, wastewater and gas design's two 80 GB cards cost about 73,800 (70,500 to 78,500), a little over half of renting two on the deepest commitment.

