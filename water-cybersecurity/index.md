# Water cybersecurity you own

Canonical: https://codeatoms.ai/water-cybersecurity/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Water cybersecurity means keeping a utility's control network segregated, so nothing reached through the enterprise side can send it a command, while every alarm still ties to the pump, station and pressure zone behind it. In the published design an owned system reads the control network only through a hardware data diode, holds no credentials in it and no write path toward any system of record, runs on two 48 GB cards in the utility's own server room for about 59,000 US dollars over three years, and a named operator, engineer or compliance manager decides. In the second, for a utility running water, wastewater and gas, every command at the three doors into the plant is held until a named person says yes, on one 80 GB class GPU with a warm spare at the water plant for about 73,800 US dollars.

2 worked designs · 1 sector · 1 country · $59K to $74K three year cost to own

## How an owned system watches a water utility's control network

1. **Read the control network one way.** The historian is read only through a mirror in the demilitarized zone behind a hardware data diode, which makes the read a physical property of the link that cannot be misconfigured into a write. Only telemetry crosses: tag values, alarms and event history. In the water, wastewater and gas design evidence leaves the plant one way over a hardware data diode with no return path. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/))
2. **Refuse every write.** The platform holds no credentials in the control network and no write path toward any system of record; its single write path ends at a confirmation record in memory. A demilitarized zone feed held by firewall rules alone was set aside, and so was writing work orders back into the maintenance system: no agent sends a control command or changes a work order or a permit report without a named approval. The water, wastewater and gas design never sits in the control loop and writes only shift log entries and work orders; every command at the remote access connection, the engineering workstation and the cellular modems is held until it is a known thing, an allowed move and a yes from a named person. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/))
3. **Tie every alarm to its asset.** Six read only sources, the historian, the maintenance system, the GIS, the laboratory system, the permit records and the condition sensing, bind into 16 typed objects and 14 typed links, so each alarm tag leads to the pump it measures, the station and pressure zone it serves, the open work on it and the permit limits on its zone. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/))
4. **Watch condition, not cameras.** Permanent vibration on critical pump and motor frames, motor current at the starter panels, and reservoir level and discharge pressure from existing instrumentation; no cameras or video anywhere. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/))
5. **Fail in plain view.** If the link fails, a 15 minute staleness alarm on the historian mirror fires, the command center drops into an explicit degraded mode, and the raw alarm list stands alone throughout. Updates arrive as artifacts brought inside the boundary through an offline registry, never as live pulls from outside it. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/))
6. **A named person decides.** Agents draft and named staff decide: the engineer confirms each tag mapping, the operator on shift confirms each alarm context pack, and the compliance manager approves the monthly permit report draft before any figure leaves the room. In the water, wastewater and gas design operators on duty approve held commands, and the board receives a plain report on every crossing and command within one hour of an office outage. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the record lives | In the vendor's cloud | In the utility's own server room: no data leaves the boundary and the inference path makes no external calls |
| How the system reaches the network | Whatever connection the service needs | One way through a hardware data diode, with no credentials in the control network and no write path back |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model through the offline registry; the object model and the memory stay |
| Cost basis | Paid for as long as you use it | Servers, cards, support and power over three years, priced line by line in each design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/) | about 59,000 (57,000 to 61,000) | about 104,000 for the same card class, US East | about 276,000 | Owning costs a little under three fifths of the same card class commitment (0.57); one rented 96 GB card of a different class is about 33,000, against which owning costs about 1.8 times as much; renting would carry the utility's records outside its boundary |
| [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/) | about 73,800 (70,500 to 78,500) | about 136,000, US East | about 361,600 | Owning the two cards costs a little over half of the deepest commitment for two GPUs (0.54) and about a fifth of on demand (0.20); renting only the live GPU (about 68,000) costs about the same as owning both; every rented option would put the record of every crossing and command outside the plant |

## Gas distribution cybersecurity, at the regulator stations

For a utility that also runs natural gas distribution, the published design watches the gas side through the gas pressure monitoring system the utility already runs: inlet and outlet pressure, flow and setpoint bands at every city gate station and district regulator, every minute, read only. The city gate regulator station and the district regulator station are two of the 16 typed objects on one plant side object model, beside the water plant, the wastewater plant and their stations.

The pressure system never sees a command, a setpoint write or the person behind one, so the design watches the three doors into the plant instead: the integrator's remote access connection, the engineering workstation and the cellular modems. Every command there is held until it is a known thing, an allowed move and a yes from a named person, and every crossing and command is kept on a record that lives at the plant.

Within one hour of an office outage the board receives a plain report: did the three services keep running, and did anyone reach a pump, a chlorine feed or a gas regulator. The water, wastewater and gas superintendents and the general manager build and approve the approval chains, operators on duty approve held commands, and the platform never writes to a controller; switched off, every plant runs as it does today.

It runs on one 80 GB class GPU at the water plant with a warm spare, gpt-oss-120b and Nomic Embed Text v2 MoE, United States origin open weights with nothing trained, for about 73,800 US dollars over three years to own against about 136,000 to rent two GPUs on the deepest three year commitment.

## Worked designs

| Design | Operation | Country | What it watches | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/) | A municipal water utility in the middle of a control system migration | United States | Every alarm tag tied to the pump it measures, the station and pressure zone it serves, the open work and the permit limits on its zone, read through a hardware data diode; a 15 minute staleness alarm on the historian mirror | gpt-oss-120b for the tag mapping, alarm context and compliance drafting agents; Nomic Embed Text v2 MoE for cited retrieval; United States origin weights | One air cooled node of two 48 GB PCIe cards (96 GB) in the utility's own server room; no inference at the stations or wells | About 59,000 to own (57,000 to 61,000), against about 104,000 to rent the same card class | The engineer confirms each tag mapping, the operator on shift confirms each alarm context pack, and the compliance manager approves the monthly permit report draft |
| [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/) | A municipal utility running water, wastewater and gas from one office, with about sixty people and no security staff | United States | Every crossing of the office to plant line and every command at the three doors, held until it is a known thing, an allowed move and a yes from a named person, from eleven systems read only plus passive taps; the board's plain report within one hour of an office outage | gpt-oss-120b as the work surface for the briefs, approval chains and held command review; Nomic Embed Text v2 MoE for retrieval; United States origin weights, nothing trained | One 80 GB HBM class GPU on the live server at the water plant and a second server as the warm spare; no edge tier; evidence out one way through a hardware data diode | About 73,800 to own (70,500 to 78,500), against about 136,000 to rent | Operators on duty approve held commands, two instrument technicians own the platform, and the board receives the report; switched off, every plant runs as it does today |

## What it costs

### [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/)

- A 2U server that supports two GPUs, at its published starting price: 16,475
- Two 48 GB L40S cards: 19,764
- Support at 8 to 12 percent a year: 8,697 to 13,046, typical 10,872
- Power at the US average commercial price, taken at the 2000 W supply rating as a ceiling: 12,169
- Total: 57,106 to 61,454, typical 59,280
- The hardware data diode, the historian mirror, the time card and the condition sensing: named by class and not sized in the paper

### [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/)

- Two H100 80 GB PCIe cards, one per server, at the published reseller price: 54,591
- Support at 8 to 12 percent a year: 13,102 to 19,653, typical 16,377
- Power, 29,434 kWh at the US average industrial or commercial price: 2,837 to 4,259
- Total: 70,530 to 78,503, typical 73,805
- Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 135,966 for two instances, 67,983 for the live one alone; on demand: 361,613
- The two host servers, the data diode, the time card grandmaster, the OT firewall, the passive sensors and the UPS: named in the paper and not sized

## Build this with us

Bring your plant, stations and the systems behind them and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/energy-and-utilities/). Watch the problem in [water utility cybersecurity against AI coded malware](https://codeatoms.ai/blog/water-utility-cybersecurity-ai-coded-malware/). The same pattern across power, pipelines, rail, ports and plants: [critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/). Water cybersecurity runs on a [physical AI](https://codeatoms.ai/physical-ai/) system you own.

Watch the simulation: [water utility cybersecurity, proving the plant was untouched, simulated in Praxis](https://www.youtube.com/watch?v=fCctEmeoSDM).

Not sure where you stand? [Run the free OT exposure check](https://codeatoms.ai/ot-exposure-check/): ten yes or no questions with your plant or IT manager, two minutes, and your answers never leave your browser.

## Questions

**What does water cybersecurity take?** Water cybersecurity means keeping a utility's control network segregated, so nothing reached through the enterprise side can send it a command, while every alarm still ties to the pump, station and pressure zone behind it. In the published design an owned system reads the control network only through a hardware data diode, holds no credentials in it and no write path toward any system of record, runs on two 48 GB cards in the utility's own server room for about 59,000 US dollars over three years, and a named operator, engineer or compliance manager decides. In the second, for a utility running water, wastewater and gas, every command at the three doors into the plant is held until a named person says yes, on one 80 GB class GPU with a warm spare at the water plant for about 73,800 US dollars.

**Can an owned AI system send a command into a water utility's control network?** Not in the published designs. The historian is read through a hardware data diode, the platform holds no credentials in the control network and no write path toward any system of record, and no agent sends a control command or changes a work order or a permit report without a named approval. The water, wastewater and gas design never sits in the control loop and holds every command at the doors for a named person's yes.

**Does it cover natural gas distribution?** Yes, in the water, wastewater and gas design. It reads the gas pressure monitoring system at every city gate station and district regulator every minute, read only, holds every command at the three doors into the plant for a named person's yes, and the board's report within one hour of an office outage says whether anyone reached a gas regulator.

**What does it cost to own?** About 59,000 US dollars over three years for the server, two 48 GB cards, support and power (57,000 to 61,000), against about 104,000 to rent the same card class on the deepest three year commitment. For the water, wastewater and gas design, owning the two 80 GB cards costs about 73,800 (70,500 to 78,500) against about 136,000 to rent two on the deepest commitment. Renting is a price reference only, because every rented option would carry the utility's records outside its boundary.

