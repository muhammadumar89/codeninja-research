# Water cybersecurity you own

Canonical: https://codeatoms.ai/water-cybersecurity/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Water cybersecurity means keeping a utility's control network segregated, so nothing reached through the enterprise side can send it a command, while every alarm still ties to the pump, station and pressure zone behind it. In the published design an owned system reads the control network only through a hardware data diode, holds no credentials in it and no write path toward any system of record, runs on two 48 GB cards in the utility's own server room for about 59,000 US dollars over three years, and a named operator, engineer or compliance manager decides.

1 worked design · 1 sector · 1 country · About $59K three year cost to own the server

## How an owned system watches a water utility's control network

1. **Read the control network one way.** The historian is read only through a mirror in the demilitarized zone behind a hardware data diode, which makes the read a physical property of the link that cannot be misconfigured into a write. Only telemetry crosses: tag values, alarms and event history. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/))
2. **Refuse every write.** The platform holds no credentials in the control network and no write path toward any system of record; its single write path ends at a confirmation record in memory. A demilitarized zone feed held by firewall rules alone was set aside, and so was writing work orders back into the maintenance system: no agent sends a control command or changes a work order or a permit report without a named approval. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/))
3. **Tie every alarm to its asset.** Six read only sources, the historian, the maintenance system, the GIS, the laboratory system, the permit records and the condition sensing, bind into 16 typed objects and 14 typed links, so each alarm tag leads to the pump it measures, the station and pressure zone it serves, the open work on it and the permit limits on its zone. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/))
4. **Watch condition, not cameras.** Permanent vibration on critical pump and motor frames, motor current at the starter panels, and reservoir level and discharge pressure from existing instrumentation; no cameras or video anywhere. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/))
5. **Fail in plain view.** If the link fails, a 15 minute staleness alarm on the historian mirror fires, the command center drops into an explicit degraded mode, and the raw alarm list stands alone throughout. Updates arrive as artifacts brought inside the boundary through an offline registry, never as live pulls from outside it. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/))
6. **A named person decides.** Agents draft and named staff decide: the engineer confirms each tag mapping, the operator on shift confirms each alarm context pack, and the compliance manager approves the monthly permit report draft before any figure leaves the room. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the record lives | In the vendor's cloud | In the utility's own server room: no data leaves the boundary and the inference path makes no external calls |
| How the system reaches the network | Whatever connection the service needs | One way through a hardware data diode, with no credentials in the control network and no write path back |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model through the offline registry; the object model and the memory stay |
| Cost basis | Paid for as long as you use it | Server, two cards, support and power over three years, priced line by line in the design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/) | about 59,000 (57,000 to 61,000) | about 104,000 for the same card class, US East | about 276,000 | Owning costs a little under three fifths of the same card class commitment (0.57); one rented 96 GB card of a different class is about 33,000, against which owning costs about 1.8 times as much; renting would carry the utility's records outside its boundary |

## Worked designs

| Design | Operation | Country | What it watches | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/) | A municipal water utility in the middle of a control system migration | United States | Every alarm tag tied to the pump it measures, the station and pressure zone it serves, the open work and the permit limits on its zone, read through a hardware data diode; a 15 minute staleness alarm on the historian mirror | gpt-oss-120b for the tag mapping, alarm context and compliance drafting agents; Nomic Embed Text v2 MoE for cited retrieval; United States origin weights | One air cooled node of two 48 GB PCIe cards (96 GB) in the utility's own server room; no inference at the stations or wells | About 59,000 to own (57,000 to 61,000), against about 104,000 to rent the same card class | The engineer confirms each tag mapping, the operator on shift confirms each alarm context pack, and the compliance manager approves the monthly permit report draft |

## What it costs

### [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/)

- A 2U server that supports two GPUs, at its published starting price: 16,475
- Two 48 GB L40S cards: 19,764
- Support at 8 to 12 percent a year: 8,697 to 13,046, typical 10,872
- Power at the US average commercial price, taken at the 2000 W supply rating as a ceiling: 12,169
- Total: 57,106 to 61,454, typical 59,280
- The hardware data diode, the historian mirror, the time card and the condition sensing: named by class and not sized in the paper

## Build this with us

Bring your plant, stations and the systems behind them and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/energy-and-utilities/). Watch the problem in [water utility cybersecurity against AI coded malware](https://codeatoms.ai/blog/water-utility-cybersecurity-ai-coded-malware/). The same pattern across power, pipelines, rail, ports and plants: [critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/). Water cybersecurity runs on a [physical AI](https://codeatoms.ai/physical-ai/) system you own.

## Questions

**What does water cybersecurity take?** Water cybersecurity means keeping a utility's control network segregated, so nothing reached through the enterprise side can send it a command, while every alarm still ties to the pump, station and pressure zone behind it. In the published design an owned system reads the control network only through a hardware data diode, holds no credentials in it and no write path toward any system of record, runs on two 48 GB cards in the utility's own server room for about 59,000 US dollars over three years, and a named operator, engineer or compliance manager decides.

**Can an owned AI system send a command into a water utility's control network?** Not in the published design. The historian is read through a hardware data diode, the platform holds no credentials in the control network and no write path toward any system of record, and no agent sends a control command or changes a work order or a permit report without a named approval.

**What does it cost to own?** About 59,000 US dollars over three years for the server, two 48 GB cards, support and power (57,000 to 61,000), against about 104,000 to rent the same card class on the deepest three year commitment. Renting is a price reference only, because every rented option would carry the utility's records outside its boundary.

