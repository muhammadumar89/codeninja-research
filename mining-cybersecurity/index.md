# Mining cybersecurity you own

Canonical: https://codeatoms.ai/mining-cybersecurity/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Mining cybersecurity means keeping a mine's instruments, records and decisions in the mine's own hands, because after an attack a backup brings the software back, not what the mine learned. In the published design for a US mine, an owned system keeps every instrument, reading, trigger and response on one object model on the mine's own hardware, reads eight systems of record without ever writing into them, takes every update through an offline registry, keeps every confirmed pattern as memory, and a named engineer approves every response.

1 worked design · 1 sector · 1 country · About $456K three year cost to own the node

## How an owned system keeps a mine's map inside the mine

1. **Read, never write.** Eight systems of record are read only through two adapter families that record every source's provenance class and read direction: the instrumentation data logger network and its historian, the satellite radar reports, the inspection app, the trigger action response plan, the engineer of record's reports and drawings, the deposition and raise plans, the water balance model and the regulator's correspondence. The platform never writes into a system of record. ([Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
2. **One map of the mine, kept inside it.** 15 typed objects with 12 typed links, from the embankment section, raise and instrument through the reading, trigger level and trigger to the pattern draft, response draft and regulator submission, so every instrument and every reading has one place on one object model. Every model runs on the owner's own hardware on site, and no third party model service is called. ([Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
3. **One way out, credentials kept on site.** If the site segregates its logger network, a hardware data diode is the drop in that keeps it that way, and identity is served on site, so credentials never leave the operation. ([Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
4. **Updates carried in, never pulled.** Every artifact and model update arrives through an air gapped registry installed offline, so the update path crosses no external boundary; when the update path fails, the running versions continue until an update can be carried in. Edge units at the logger network keep screening readings against the local model when the link to the server room fails. ([Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
5. **Keep the alarm path, remember every pattern.** The existing trigger action response plan alarm path keeps firing untouched. Every confirmed pattern and its outcome is kept as memory the next trigger is read against, so what the engineers learned stays with the mine and the next reading that does not fit is read against all of it. ([Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
6. **A named engineer approves every change.** The single write path into the systems of record is a named person approving a draft: the tailings engineer confirms every pattern draft, the responsible tailings facility engineer approves every response draft, and the engineer of record approves every regulator submission. ([Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the mine's map lives | In the vendor's cloud | On the owner's own hardware on site: instrument, survey and inspection data never leave it, and identity is served on site |
| How the system reaches the site | Whatever connection the service needs | Read only toward every system of record, a hardware data diode if the logger network is segregated, and updates carried in through an offline registry |
| Who the memory belongs to | The vendor's product, across every customer it serves | The mine: every confirmed pattern and its outcome is kept on the mine's own hardware |
| Cost basis | Paid for as long as you use it | Node, support and power over three years, priced line by line in the design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/) | about 456,000 (437,000 to 496,000) | about 544,000, US East | about 1.45 million | Owning costs about five sixths of the deepest commitment (0.84) and a little under a third of on demand (0.32); renting is a price reference only, because every rented option would carry instrument, survey and inspection data off the owner's hardware |

## Worked designs

| Design | Operation | Country | What it keeps | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/) | A mining company running one high consequence tailings storage facility | United States | Every instrument, reading, trigger and response on one object model of 15 objects, read only from eight systems of record, with the existing alarm path untouched and every update carried in through an offline registry | gpt-oss-120b for the pattern, response and reporting agents; Granite Tiny Time Mixers screening readings at the edge; Chronos-2 for trend baselines; Nomic Embed Text v2 MoE for cited retrieval; nothing trained into weights | CPU class edge units at the logger network; one node of eight 80 GB GPUs (640 GB, about 10 kW) in the site server room, holding 70.1 GB by the sizing rule | About 456,000 to own (437,000 to 496,000), against about 544,000 to rent | The tailings engineer confirms every pattern, the responsible tailings facility engineer approves every response, and the engineer of record approves every regulator submission |

## What it costs

### [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/)

- One eight card HGX H100 server, 80 GB per card, at its configured price: 319,924
- Support at 8 to 12 percent a year: 76,782 to 115,173, typical 95,977
- Power, 420,480 kWh at the US average industrial or commercial price: 40,534 to 60,843
- Total: 437,240 to 495,940, typical 456,435
- The edge units, the site tier server, the servers for the rest of the stack, any data diode and the room survey: named by class and not sized in the paper

## Build this with us

Bring your instruments, control systems and the records behind them and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/mining/). Watch the problem: [uranium mine cyberattack, why backups are not enough](https://codeatoms.ai/blog/uranium-mine-cyberattack-backups-not-enough/). Related pages: [tailings monitoring you own](https://codeatoms.ai/tailings-monitoring/), [critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/) and [OT incident response you own](https://codeatoms.ai/ot-incident-response/). Mining cybersecurity runs on a [physical AI](https://codeatoms.ai/physical-ai/) system you own.

## Questions

**What does mining cybersecurity take?** Mining cybersecurity means keeping a mine's instruments, records and decisions in the mine's own hands, because after an attack a backup brings the software back, not what the mine learned. In the published design for a US mine, an owned system keeps every instrument, reading, trigger and response on one object model on the mine's own hardware, reads eight systems of record without ever writing into them, takes every update through an offline registry, keeps every confirmed pattern as memory, and a named engineer approves every response.

**Does an owned AI write into the mine's systems?** Not in the published design. The platform reads eight systems of record and never writes into them, the existing trigger action response plan alarm path keeps firing untouched, and the single write path is a named person approving a draft.

**Why is a backup not enough?** A backup brings the software back, not what the mine learned. In the published design every confirmed pattern and its outcome is kept as memory on the mine's own hardware, and the next trigger is read against it.

**What does it cost to own?** In the published design, owning the reasoning node for three years costs about 456,000 US dollars (437,000 to 496,000) against about 544,000 on the deepest rented commitment, about five sixths, and about 1.45 million on demand. Renting is a price reference only, because every rented option would carry instrument, survey and inspection data off the owner's hardware.

