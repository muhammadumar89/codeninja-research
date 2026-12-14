# Tailings monitoring you own

Canonical: https://codeatoms.ai/tailings-monitoring/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Tailings monitoring reads the piezometers, inclinometers, survey prisms, seepage weirs, pond level gauges and weather stations on a tailings storage facility, with satellite radar surveys and the daily inspection walks, so the engineers see an embankment section drifting before it reaches a trigger. An owned system joins each reading to the deposition, the rain and the instruments around it into one argument for the section, on the owner's own hardware, and a named engineer confirms every pattern before anyone acts on it.

1 worked design · 1 sector · 1 country · About $456K three year cost to own the node

## How tailings monitoring readings become one argument

1. **Read what you already run.** Eight systems of record are read only through two adapter families: the instrumentation data logger network and its historian, the satellite radar deformation reports, the daily inspection app, the trigger action response plan, the engineer of record's reports and drawings, the deposition and raise plans, the water balance model and the regulator's correspondence. Nothing writes into a system of record. ([Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
2. **Screen every reading at the edge.** Granite Tiny Time Mixers screens every reading for anomalies on CPU class edge units at the logger network, inside the reading interval, and keeps screening against the local model when the link to the server room fails. ([Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
3. **Build trend baselines.** Chronos-2 builds trend baselines zero shot with rainfall and pond level as covariates, so a piezometer rising slowly after a deposition change and a wet month shows as a residual against its own conditions. ([Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
4. **Join the reading into one section story.** The pattern agent joins the reading to the deposition that moved the beach toward it, the rain that fell, the inclinometer two hundred feet away, last quarter's radar survey and the matching past episodes, in an object model anchored on the engineer of record's section definitions. ([Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
5. **Keep the alarm path you trust.** The existing trigger action response plan alarm path keeps firing untouched. Pattern drafts sit beside it, held to an alert budget per engineer per shift and a false trigger rate gate. ([Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))
6. **A named engineer decides.** The tailings engineer confirms every pattern draft, the responsible tailings facility engineer approves every response draft, and the engineer of record approves every regulator submission. Every confirmed pattern and its outcome is kept as memory the next trigger is read against. ([Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the record lives | In the vendor's cloud | On the owner's own hardware in the United States: instrument, survey and inspection data never leave it |
| Who the model learns for | The vendor's product, across every customer it serves | You: every confirmed pattern and its outcome is kept as memory the next trigger is read against |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model; the object model and the memory stay |
| Cost basis | Paid for as long as you use it | Node, support and power over three years, priced line by line in the design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/) | about 456,000 (437,000 to 496,000) | about 544,000, US East | about 1.45 million | Owning costs about five sixths of the deepest commitment (0.84) and a little under a third of on demand (0.32); renting is a price reference only, because every rented option would carry instrument, survey and inspection data off the owner's hardware |

## Worked designs

| Design | Operation | Country | What it watches | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/) | A mining company running one high consequence tailings storage facility | United States | Piezometers, inclinometers, survey prisms, seepage weirs, pond level, weather, radar surveys and inspection walks, joined into one story per embankment section from eight read only systems of record | gpt-oss-120b for the pattern, response and reporting agents; Granite Tiny Time Mixers screening readings at the edge; Chronos-2 for trend baselines; Nomic Embed Text v2 MoE for cited retrieval; nothing trained into weights | CPU class edge units at the logger network; one node of eight 80 GB GPUs (640 GB, about 10 kW) in the site server room, holding 70.1 GB by the sizing rule | About 456,000 to own (437,000 to 496,000), against about 544,000 to rent | The tailings engineer confirms every pattern, the responsible tailings facility engineer approves every response, and the engineer of record approves every regulator submission |

## What it costs

### [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/)

- One eight card HGX H100 server, 80 GB per card, at its configured price: 319,924
- Support at 8 to 12 percent a year: 76,782 to 115,173, typical 95,977
- Power, 420,480 kWh at the US average industrial or commercial price: 40,534 to 60,843
- Total: 437,240 to 495,940, typical 456,435
- The edge units, the site tier server, the servers for the rest of the stack, any data diode and the room survey: named by class and not sized in the paper

## Build this with us

Bring your instruments, inspections and the engineer of record's reports and we design and build the monitoring system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/mining/). Tailings monitoring runs on a [physical AI](https://codeatoms.ai/physical-ai/) system you own.

## Questions

**What is tailings monitoring?** Tailings monitoring reads the piezometers, inclinometers, survey prisms, seepage weirs, pond level gauges and weather stations on a tailings storage facility, with satellite radar surveys and the daily inspection walks, so the engineers see an embankment section drifting before it reaches a trigger. An owned system joins each reading to the deposition, the rain and the instruments around it into one argument for the section, on the owner's own hardware, and a named engineer confirms every pattern before anyone acts on it.

**What does it cost to own a tailings monitoring system?** In the published design, owning the reasoning node for three years costs about 456,000 US dollars (437,000 to 496,000) against about 544,000 on the deepest rented commitment, about five sixths, and about 1.45 million on demand. Renting is a price reference only, because every rented option would carry instrument, survey and inspection data off the owner's hardware.

**Who decides on a tailings trigger?** A named engineer, every time: the tailings engineer confirms every pattern the system drafts, the responsible tailings facility engineer approves every response, and the engineer of record approves every regulator submission. The existing alarm path keeps firing untouched.

