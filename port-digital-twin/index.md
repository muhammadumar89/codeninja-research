# A port digital twin you own

Canonical: https://codeatoms.ai/port-digital-twin/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

A port digital twin binds the port's operational systems, live sensor feeds and finance records into one governed model of its berths, channel, vessel and truck movements, parcels and documents, so land, water and money show in one picture. An owned twin runs on the virtual machines the port already operates inside the continental United States, reads every system of record without writing back, and leaves every decision to the pilots, berth planners, engineers and finance staff in their own systems. In the second published design the same kind of living picture watches the river: the port's own vessel traffic receivers, berth system, marine radio and wharf cameras raise a passing ship alarm within ten seconds of the first sign, on two 80 GB cards the port owns for about 75,200 US dollars over three years.

2 worked designs · 1 sector · 1 country · No hardware to $75K three year cost to own

## How a port digital twin works

1. **Read what you already run.** The Port Community System, the GIS estate, finance and real estate systems, an AIS feed, terminal and gate systems, up to five environmental sensor feeds, pilot navigation software and the document store enter through three adapter families, and nothing writes back. The passing ship watch reads the port's own vessel traffic receivers, the berth management system, the marine radio channels and the existing wharf cameras through one adapter family. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/), [Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/))
2. **Stream live feeds on one backbone.** An open Kafka backbone carries the live feeds into the ArcGIS services the port already operates, so the port owns the backbone instead of renting it. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
3. **Bind everything to one object model.** Thirteen typed objects with the berth as the focal object: a query that starts at a berth reaches the vessel movements that touch it, the channel it adjoins and the current bathymetric surface, and so the under keel condition a pilot or berth planner needs. The passing ship watch binds 15 objects with the wharf at the center, so one query crosses a passing ship, the wharves it could reach and the supervisor who must be warned first. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/), [Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/))
4. **Link documents to the map.** One self hosted embedding model searches drawings, inspections and messages, so each drawing and inspection sits on the asset it belongs to. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
5. **Publish ten services and seven surfaces.** Every required capability arrives as a service the port operates on its own, inside the continental United States. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
6. **People decide in their own systems.** The twin shows; pilots, berth planners, engineers and finance staff decide in their own systems, and no system of record is replaced. In the passing ship watch the agents sound only the wharf public address and the evacuation text on their own; the deputy harbor master approves the outside calls and the harbor master alone closes a wharf. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/), [Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the twin lives | In the vendor's cloud | On virtual machines the port already operates inside the continental United States |
| Who owns the object model | The vendor's schema | The port: everything the design builds transfers to it |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight embedding model; the object model stays |
| Cost basis | Paid for as long as you use it | No hardware: software and integration work on servers the port already runs |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Port Twin](https://codeatoms.ai/port-digital-twin-us/) | no hardware line: the twin runs on virtual machines the port already operates | not priced: nothing is rented | not priced | If a later phase adds a generative work surface, one node of eight 141 GB class GPUs is 320,000 to 420,000 |
| [Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/) | about 75,200 (70,500 to 78,500) | about 136,000, US East | about 361,600 | Owning the two cards costs a little over half of the deepest three year commitment (0.55) and about a fifth of on demand (0.21); every rented option would carry positions, radio transcripts and video outside the port's network |

## Swap the model, keep the memory of every shift

The object model is the port's own. The thirteen typed objects with their links, status vocabularies and provenance, the adapters, the model weights and the decision record all transfer to the port at closeout, and the port runs the twin on its own after the support period.

The memory is the record. Every vessel movement, truck movement and port community system message lands as a timestamped fact that is never edited, on a backbone the port owns where any record can be replayed. Each decision carries the identity of the person who made it, so the trail of who decided what on which evidence, shift after shift, stays with the port.

The model is the part that can change. The design runs one open embedding model, used off the shelf with no fine tune. When a better one ships, the port swaps it in over the same object model and the same record, so nothing the port has learned about its berths, channel and documents is lost in the change.

## Worked designs

| Design | Operation | Country | What it joins | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Port Twin](https://codeatoms.ai/port-digital-twin-us/) | A landlord port authority | United States | Berths, channel, vessel and truck movements, bathymetry, parcels, leases, capital projects, inspections and drawings, from 8 operational systems, 5 live sensor feeds and 1 finance backbone | BGE-M3 (568M parameters) for document retrieval; no generative model and no token stream | No equipment bought: about 1.1 GB of fp16 weights on the port's existing enterprise virtual machines | No hardware line: software and integration work on servers the port already runs | Pilots, berth planners, engineers and finance staff decide in their own systems; nothing writes back into a system of record |
| [Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/) | A public river port whose wharves berth river cruise vessels, excursion boats, barges and break bulk ships | United States | A passing ship alarm within ten seconds of the first sign, from the port's own vessel traffic receivers, the berth management system, the marine radio and the wharf cameras on 15 typed objects; the wharf public address and the evacuation text sounded on their own | gpt-oss-120b as the work surface, Parakeet TDT 0.6B v3 for the radio, RF-DETR and the Roboflow trackers at the wharf edge, nomic-embed-text-v2-moe for retrieval; open weights, nothing trained | Sealed edge units, one per wharf camera group, and one port server with two 80 GB HBM class GPUs in the port's own room; the close pass math is deterministic geometry | About 75,200 to own (70,500 to 78,500), against about 136,000 to rent | The deputy harbor master approves the outside calls, the safety and emergency manager alone moves a threshold, and the harbor master alone closes a wharf |

## What it costs

### [Port Twin](https://codeatoms.ai/port-digital-twin-us/)

- No hardware and no model service: the embedding weights, about 1.1 GB at fp16, fit a virtual machine the port already runs
- If the drawing and inspection corpus grows into millions of pages: a server of eight 48 GB class cards is about 85,000
- If a later phase adds a generative work surface: one node of eight 141 GB class GPUs, 320,000 to 420,000

### [Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/)

- Two H100 80 GB PCIe cards in one port server, at the published reseller price: 54,591
- Support at 8 to 12 percent a year: 13,102 to 19,653, typical 16,377
- Power, 29,434 kWh at the US average industrial or commercial price: 2,837 to 4,259
- Total: 70,530 to 78,503, typical 75,227
- Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 135,966 for two instances; on demand: 361,613
- The host server, the wharf edge units, cameras, thermal pairs, fibre and the PTP grandmaster: named in the paper and not sized

## Build this with us

Bring your berths, channel and the systems behind them and we design and build the twin with you, on your servers: [Build this with us](https://codeatoms.ai/co-build/maritime-and-ports/). How long boxes wait before rail or truck: [intermodal dwell time at the port](https://codeatoms.ai/intermodal-dwell-time/). A port twin runs on an [ontology](https://codeatoms.ai/ontologies/) of the port.

The same port, in the American Stack: [American Stack: ports](https://americanstack.ai/american-sovereign-ai/ports/).

## Questions

**What is a port digital twin?** A port digital twin binds the port's operational systems, live sensor feeds and finance records into one governed model of its berths, channel, vessel and truck movements, parcels and documents, so land, water and money show in one picture. An owned twin runs on the virtual machines the port already operates inside the continental United States, reads every system of record without writing back, and leaves every decision to the pilots, berth planners, engineers and finance staff in their own systems. In the second published design the same kind of living picture watches the river: the port's own vessel traffic receivers, berth system, marine radio and wharf cameras raise a passing ship alarm within ten seconds of the first sign, on two 80 GB cards the port owns for about 75,200 US dollars over three years.

**What does a port digital twin cost?** In the published design no hardware is bought: the one model needs about 1.1 GB of weights at fp16 on virtual machines the port already runs, so the cost is software and integration work. A generative work surface added later would be one node of eight 141 GB class GPUs, 320,000 to 420,000 US dollars.

**Who decides in a port digital twin?** The people who decide today: pilots, berth planners, engineers and finance staff, in their own systems. The twin shows the picture and never writes back into a system of record.

**Can a port twin warn of a ship that loses steering near the wharves?** In the passing ship watch design, yes: the port's own vessel traffic receivers, the berth management system, the marine radio and the wharf cameras join on one object model, and a passing ship alarm reaches the deputy harbor master's and wharf supervisors' screens within ten seconds of the first sign. Owning its two 80 GB cards costs about 75,200 US dollars over three years against about 136,000 to rent the same two GPUs on the deepest commitment.

