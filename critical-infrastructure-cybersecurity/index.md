# Critical infrastructure cybersecurity you own

Canonical: https://codeatoms.ai/critical-infrastructure-cybersecurity/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Critical infrastructure cybersecurity means knowing every device and every path into the networks that run water, power, pipelines, rail, ports, plants and mines, and having the evidence ready when a regulator or an auditor asks. In the seven published designs, an owned system runs on hardware or virtual machines the operator controls, reads the systems already running without writing into the process, drafts what a person should check, and a named engineer, controller or manager decides.

7 worked designs · 6 sectors · 1 country · $54K to $477K three year compute to own, priced designs

## How an owned system checks critical infrastructure

1. **Read what already runs, without writing into the process.** The water utility reads its historian only through a mirror behind a hardware data diode and holds no credentials in the control network; the depot reads every machine through read only OPC UA subscriptions; the port twin is a read only projection over the systems of record; the pipeline design never addresses a field device; the rail design reads its 29 wayside detectors read only and connects to no vital circuit, no train control path and no positive train control system; the mine reads eight systems of record and never writes into one, and its existing trigger alarm path keeps firing untouched. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [Depot Operating Object Model](https://codeatoms.ai/factory-ontology-rebuild-depot-us/), [Port Twin](https://codeatoms.ai/port-digital-twin-us/), [Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/), [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
2. **Know every device.** The pipeline design inventories every OT device passively from network taps, with its firmware version, address and approved logic fingerprint; the utility patch design joins every vendor advisory to the device inventory and its verified configuration baseline. ([Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/), [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/))
3. **One way out, one approved way in.** Telemetry and evidence leave each pipeline station zone through a hardware one way diode, and model updates arrive only through a separately approved change path; the water utility's diode makes the read a physical property that cannot be misconfigured into a write; the mine takes a hardware data diode if its logger network is segregated and carries every model update in through an offline registry. ([Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/), [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
4. **Run inside the operator's boundary.** Every model runs as open weights on hardware or virtual machines the operator controls: a utility server room, a utility data center, a gas control center, the railroad's own data center, the port's own infrastructure inside the continental United States, the depot's server room inside the government boundary, and the mine's own site server room, with identity served on site. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/), [Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/), [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Port Twin](https://codeatoms.ai/port-digital-twin-us/), [Depot Operating Object Model](https://codeatoms.ai/factory-ontology-rebuild-depot-us/), [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
5. **Draft the check, with its evidence.** Agents draft the alarm context pack and the permit report, the apply or mitigate disposition and its change request, and the evidence package, each citing the records behind it; the rail design ranks trend flags into one queue held under an alert budget agreed with the supervisors; the mine's agents draft each pattern, response and regulator submission, and every confirmed pattern is kept as memory the next trigger is read against. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/), [Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/), [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
6. **A named person decides.** The operator on shift confirms each alarm context pack, the asset owner approves each patch disposition, a pipeline controller decides every action, a named person on the railroad decides every set out and every slow order while dispatch keeps the stop decision, port pilots, planners and engineers decide in their own systems, the depot's test cell operator signs every release, and at the mine the tailings engineer, the responsible tailings facility engineer and the engineer of record approve every pattern, response and regulator submission. ([Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/), [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/), [Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/), [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Port Twin](https://codeatoms.ai/port-digital-twin-us/), [Depot Operating Object Model](https://codeatoms.ai/factory-ontology-rebuild-depot-us/), [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the record lives | In the vendor's cloud | Inside the operator's own boundary: every design keeps its records on hardware or virtual machines the operator controls |
| How the system reaches the network | Whatever connection the service needs | Read only toward the process: diodes, read only subscriptions and projections, and nothing written to a field device |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model; the object model and the decision record stay |
| Cost basis | Paid for as long as you use it | Server, support and power over three years, priced line by line in each design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/) | about 59,000 (57,000 to 61,000) | about 104,000 for the same card class, US East | about 276,000 | Owning costs a little under three fifths of the same card class commitment (0.57); one rented 96 GB card of a different class is about 33,000, against which owning costs about 1.8 times as much; renting would carry the utility's records outside its boundary |
| [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/) | about 477,000 (437,000 to 496,000) | about 544,000, US East | about 1.45 million | Owning costs about seven eighths of the deepest commitment (0.88) and about a third of on demand (0.33) |
| [Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/) | about 465,000 (432,000 to 485,000) | about 625,000, US East | about 1.66 million | Owning costs about three quarters of the deepest commitment (0.74); station hardware is priced by quotation |
| [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/) | about 54,000 for the card, support and power (52,000 to 57,000); host server by quotation | about 625,000, US East | about 1.66 million | No ratio is printed because the host server is quoted separately: it would have to cost more than about 571,000 before owning matched the deepest commitment |
| [Port Twin](https://codeatoms.ai/port-digital-twin-us/) | no hardware line: the twin runs on virtual machines the port already operates | not priced: nothing is rented | not priced | If a later phase adds a generative work surface, one node of eight 141 GB class GPUs is 320,000 to 420,000 |
| [Depot Operating Object Model](https://codeatoms.ai/factory-ontology-rebuild-depot-us/) | about 67,000 (62,000 to 70,000) | about 104,000 for the same card class, US East | about 276,000 | Owning costs a little under two thirds of the same card class commitment (0.64) and about twice the cheapest rental that holds the model (2.01), so ownership is chosen for the government boundary, not the price |
| [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/) | about 456,000 (437,000 to 496,000) | about 544,000, US East | about 1.45 million | Owning costs about five sixths of the deepest commitment (0.84) and a little under a third of on demand (0.32); renting is a price reference only, because every rented option would carry instrument, survey and inspection data off the owner's hardware |

## Worked designs

| Design | Operation | Country | What it checks | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/) | A municipal water utility in the middle of a control system migration | United States | Every alarm tag tied to the pump it measures, the station and pressure zone it serves, the open work and the permit limits on its zone, read through a hardware data diode; a 15 minute staleness alarm on the historian mirror | gpt-oss-120b for the tag mapping, alarm context and compliance drafting agents; Nomic Embed Text v2 MoE for cited retrieval; United States origin weights | One air cooled node of two 48 GB PCIe cards (96 GB) in the utility's own server room; no inference at the stations or wells | About 59,000 to own (57,000 to 61,000), against about 104,000 to rent the same card class | The engineer confirms each tag mapping, the operator on shift confirms each alarm context pack, and the compliance manager approves the monthly permit report draft |
| [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/) | An electric utility's protective relays and engineering workstations | United States | Which devices each vendor advisory touches, joined to the device inventory and its verified configuration baseline, with the apply or mitigate disposition, change request and evidence package, from seven systems of record | gpt-oss-120b (United States origin) for the applicability, disposition and evidence agents; Nomic Embed Text v2 MoE for retrieval memory | One node of eight 80 GB HBM cards (640 GB, about 10 kW) in the utility's own data center; no edge tier | About 477,000 to own (437,000 to 496,000), against about 544,000 to rent | The compliance engineer confirms each applicability decision, the asset owner approves each disposition and change request, and no agent applies a patch |
| [Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/) | A natural gas transmission operator with compressor stations and gas control centers | United States | The OT network at every station from passive taps, with every device as inventoried, behind a hardware one way diode out of each station zone, and security directive evidence written by the monitoring | Mistral Large 3 675B for the control room assistant and the compliance agent; Chronos-2 for telemetry forecasting; RF-DETR for station cameras; BGE-M3 for retrieval | Edge modules in 7W to 60W envelopes at each station; one node of eight 141 GB HBM class GPUs in the gas control center | About 465,000 to own (432,000 to 485,000), against about 625,000 to rent | A named controller confirms or clears every leak event and decides every action; nothing writes to a field device |
| [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/) | A freight railroad | United States | Every reading from 29 existing wayside detectors trended per axle, read only, with advisories reaching the dispatcher through a channel that touches no signal, train control or PTC system | gpt-oss-120b for the ranked queue; Chronos-2 for per axle trend forecasting; D-FINE and PP-OCRv6 at the yard portal; no training run | One 141 GB GPU card in the railroad's own data center; an NPU edge box at the four camera yard portal | About 54,000 to own the central card (52,000 to 57,000), against about 625,000 to rent | A named person decides every set out and every slow order; dispatch keeps the stop decision, the single reading stop alarm is unchanged, and advisories change no inspection frequency and no job duty |
| [Port Twin](https://codeatoms.ai/port-digital-twin-us/) | A landlord port authority | United States | One governed picture of berths, channel, vessel and truck movements, leases and documents, a read only projection over 8 operational systems, 5 live sensor feeds and 1 finance backbone | BGE-M3 (568M parameters) for document retrieval; no generative model and no token stream | No equipment bought: about 1.1 GB of fp16 weights on the port's existing enterprise virtual machines | No hardware line: software and integration work on servers the port already runs | Pilots, berth planners, engineers and finance staff decide in their own systems; nothing writes back into a system of record |
| [Depot Operating Object Model](https://codeatoms.ai/factory-ontology-rebuild-depot-us/) | A government vehicle rebuild depot | United States | A power pack failing its scripted test run traced the same day to its part lots, the machine that cut them and that machine's condition, from five read only systems | gpt-oss-120b for the work surface; Chronos-2 for machine condition forecasting; nomic-embed-text-v2-moe for retrieval; no training run | Fanless DIN rail edge boxes beside each machine group; two 48 GB PCIe cards in the depot's own server room | About 67,000 to own (62,000 to 70,000), against about 104,000 to rent the same card class | The test cell operator signs every release or return, a planner approves every maintenance work order, and no machine, test cell or site control is ever written to |
| [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/) | A mining company running one high consequence tailings storage facility | United States | Every instrument, reading, trigger and response on one object model of 15 objects, read only from eight systems of record, with the existing alarm path untouched and every update carried in through an offline registry | gpt-oss-120b for the pattern, response and reporting agents; Granite Tiny Time Mixers screening readings at the edge; Chronos-2 for trend baselines; Nomic Embed Text v2 MoE for cited retrieval; nothing trained into weights | CPU class edge units at the logger network; one node of eight 80 GB GPUs (640 GB, about 10 kW) in the site server room, holding 70.1 GB by the sizing rule | About 456,000 to own (437,000 to 496,000), against about 544,000 to rent | The tailings engineer confirms every pattern, the responsible tailings facility engineer approves every response, and the engineer of record approves every regulator submission |

## What it costs

### [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/)

- A 2U server that supports two GPUs, at its published starting price: 16,475
- Two 48 GB L40S cards: 19,764
- Support at 8 to 12 percent a year: 8,697 to 13,046, typical 10,872
- Power at the US average commercial price, taken at the 2000 W supply rating as a ceiling: 12,169
- Total: 57,106 to 61,454, typical 59,280
- The hardware data diode, the historian mirror, the time card and the condition sensing: named by class and not sized in the paper

### [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/)

- One eight card HGX H100 server, 80 GB per card, at its published starting price: 319,924
- Support at 8 to 12 percent a year: 76,782 to 115,173, typical 95,977
- Power, 420,480 kWh at the national average industrial or commercial price: 40,534 to 60,843
- Total: 437,240 to 495,940, typical 476,745
- The data diode, the servers for the rest of the stack and facilities work: not sized in the paper

### [Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/)

- One server of eight H200 cards of 141 GB, at its published starting price: 325,000
- Support at 8 to 12 percent a year: 78,000 to 117,000, typical 98,000
- Power, 294,336 kWh at the US average industrial or commercial price: 29,000 to 43,000
- Total: 432,000 to 485,000, typical 465,000
- Station edge modules, hazardous area enclosures, cameras, data diodes, passive network taps, methane and vibration sensors and clocks: by quotation

### [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/)

- One 141 GB GPU card: 39,774
- Support at 8 to 12 percent a year: 9,546 to 14,319
- Power for 26,280 hours at the US industrial average: 2,465
- Total: 51,785 to 56,558, typical 54,171
- Host server, portal edge box, four portal cameras and pilot locomotive sensing: by quotation

### [Port Twin](https://codeatoms.ai/port-digital-twin-us/)

- No hardware and no model service: the embedding weights, about 1.1 GB at fp16, fit a virtual machine the port already runs
- If the drawing and inspection corpus grows into millions of pages: a server of eight 48 GB class cards is about 85,000
- If a later phase adds a generative work surface: one node of eight 141 GB class GPUs, 320,000 to 420,000

### [Depot Operating Object Model](https://codeatoms.ai/factory-ontology-rebuild-depot-us/)

- Two card 48 GB L40S server, as configured: 47,191
- Support at 8 to 12 percent a year: 11,326 to 16,989, typical 14,157
- Power, 37,843 kWh at the US average industrial or commercial price: 3,697 to 5,499
- Total: 62,214 to 69,678, typical 66,847
- Edge boxes, sensors, observation cameras, time card, switches and UPS units: by quotation

### [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/)

- One eight card HGX H100 server, 80 GB per card, at its configured price: 319,924
- Support at 8 to 12 percent a year: 76,782 to 115,173, typical 95,977
- Power, 420,480 kWh at the US average industrial or commercial price: 40,534 to 60,843
- Total: 437,240 to 495,940, typical 456,435
- The edge units, the site tier server, the servers for the rest of the stack, any data diode and the room survey: named by class and not sized in the paper

## Build this with us

Bring your control networks and the systems behind them and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/energy-and-utilities/) for water and power, or build it with us for [oil and gas](https://codeatoms.ai/co-build/oil-and-gas/), [rail](https://codeatoms.ai/co-build/rail-transport/), [ports](https://codeatoms.ai/co-build/maritime-and-ports/), [manufacturing](https://codeatoms.ai/co-build/discrete-manufacturing-and-automotive/) or [mining](https://codeatoms.ai/co-build/mining/).

Watch each problem: [water utility cybersecurity](https://codeatoms.ai/blog/water-utility-cybersecurity-ai-coded-malware/), [utility OT patch management](https://codeatoms.ai/blog/ai-for-utility-ot-patch-management/), [pipeline cybersecurity](https://codeatoms.ai/blog/pipeline-cybersecurity-ai-driven-cyber-attacks/), [railway cybersecurity](https://codeatoms.ai/blog/railway-cybersecurity-ot-you-cannot-patch/), [port cyber defense](https://codeatoms.ai/blog/port-cyber-defense-ai-you-own/), [factory cybersecurity](https://codeatoms.ai/blog/factory-cybersecurity-battery-plants-ai-cyber-attacks/) and [a uranium mine cyberattack](https://codeatoms.ai/blog/uranium-mine-cyberattack-backups-not-enough/). Related pages: [NERC CIP compliance evidence you own](https://codeatoms.ai/nerc-cip-compliance/), [pipeline cybersecurity you own](https://codeatoms.ai/pipeline-cybersecurity/), [water cybersecurity you own](https://codeatoms.ai/water-cybersecurity/), [SCADA security you own](https://codeatoms.ai/scada-security/), [OT incident response you own](https://codeatoms.ai/ot-incident-response/), [mining cybersecurity you own](https://codeatoms.ai/mining-cybersecurity/) and [IT OT segmentation you own](https://codeatoms.ai/it-ot-segmentation/).

For imaging centers and other healthcare operators, watch the problem in [medical imaging cybersecurity](https://codeatoms.ai/blog/medical-imaging-cybersecurity-ai-driven-intrusions/), read the published design for an outpatient imaging group, which keeps every center reading through an intrusion and tells a fault from an attack in five minutes: [medical device cybersecurity you own](https://codeatoms.ai/medical-device-cybersecurity/), and [build it with us for healthcare](https://codeatoms.ai/co-build/healthcare/).

Not sure where you stand? [Run the free OT exposure check](https://codeatoms.ai/ot-exposure-check/): ten yes or no questions with your plant or IT manager, two minutes, and your answers never leave your browser.

## Questions

**What does critical infrastructure cybersecurity take?** Critical infrastructure cybersecurity means knowing every device and every path into the networks that run water, power, pipelines, rail, ports, plants and mines, and having the evidence ready when a regulator or an auditor asks. In the seven published designs, an owned system runs on hardware or virtual machines the operator controls, reads the systems already running without writing into the process, drafts what a person should check, and a named engineer, controller or manager decides.

**Does an owned AI system write into the control network?** Not in any of the seven published designs. The water utility reads its historian through a hardware data diode and holds no credentials in the control network, the pipeline design never addresses a field device, the rail design connects to no vital circuit, train control path or positive train control system, the depot reads machines through read only subscriptions, the port twin never writes back into a system of record, in the utility patch design no agent applies a patch, and the mine reads its systems of record and never writes into them.

**Who approves what the system drafts?** A named person, in every design: the operator on shift and the compliance manager at the water utility, the asset owner and the compliance manager at the electric utility, a pipeline controller, a named person on the railroad for every set out and slow order, the port's pilots, planners and engineers in their own systems, the test cell operator and planner at the depot, and the tailings engineer, the responsible tailings facility engineer and the engineer of record at the mine.

