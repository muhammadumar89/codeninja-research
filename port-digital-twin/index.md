# A port digital twin you own

Canonical: https://codeatoms.ai/port-digital-twin/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

A port digital twin binds the port's operational systems, live sensor feeds and finance records into one governed model of its berths, channel, vessel and truck movements, parcels and documents, so land, water and money show in one picture. An owned twin runs on the virtual machines the port already operates inside the continental United States, reads every system of record without writing back, and leaves every decision to the pilots, berth planners, engineers and finance staff in their own systems.

1 worked design · 1 sector · 1 country · No hardware runs on the port's existing virtual machines

## How a port digital twin works

1. **Read what you already run.** The Port Community System, the GIS estate, finance and real estate systems, an AIS feed, terminal and gate systems, up to five environmental sensor feeds, pilot navigation software and the document store enter through three adapter families, and nothing writes back. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
2. **Stream live feeds on one backbone.** An open Kafka backbone carries the live feeds into the ArcGIS services the port already operates, so the port owns the backbone instead of renting it. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
3. **Bind everything to one object model.** Thirteen typed objects with the berth as the focal object: a query that starts at a berth reaches the vessel movements that touch it, the channel it adjoins and the current bathymetric surface, and so the under keel condition a pilot or berth planner needs. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
4. **Link documents to the map.** One self hosted embedding model searches drawings, inspections and messages, so each drawing and inspection sits on the asset it belongs to. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
5. **Publish ten services and seven surfaces.** Every required capability arrives as a service the port operates on its own, inside the continental United States. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
6. **People decide in their own systems.** The twin shows; pilots, berth planners, engineers and finance staff decide in their own systems, and no system of record is replaced. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))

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

## Swap the model, keep the memory of every shift

The object model is the port's own. The thirteen typed objects with their links, status vocabularies and provenance, the adapters, the model weights and the decision record all transfer to the port at closeout, and the port runs the twin on its own after the support period.

The memory is the record. Every vessel movement, truck movement and port community system message lands as a timestamped fact that is never edited, on a backbone the port owns where any record can be replayed. Each decision carries the identity of the person who made it, so the trail of who decided what on which evidence, shift after shift, stays with the port.

The model is the part that can change. The design runs one open embedding model, used off the shelf with no fine tune. When a better one ships, the port swaps it in over the same object model and the same record, so nothing the port has learned about its berths, channel and documents is lost in the change.

## Worked designs

| Design | Operation | Country | What it joins | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Port Twin](https://codeatoms.ai/port-digital-twin-us/) | A landlord port authority | United States | Berths, channel, vessel and truck movements, bathymetry, parcels, leases, capital projects, inspections and drawings, from 8 operational systems, 5 live sensor feeds and 1 finance backbone | BGE-M3 (568M parameters) for document retrieval; no generative model and no token stream | No equipment bought: about 1.1 GB of fp16 weights on the port's existing enterprise virtual machines | No hardware line: software and integration work on servers the port already runs | Pilots, berth planners, engineers and finance staff decide in their own systems; nothing writes back into a system of record |

## What it costs

### [Port Twin](https://codeatoms.ai/port-digital-twin-us/)

- No hardware and no model service: the embedding weights, about 1.1 GB at fp16, fit a virtual machine the port already runs
- If the drawing and inspection corpus grows into millions of pages: a server of eight 48 GB class cards is about 85,000
- If a later phase adds a generative work surface: one node of eight 141 GB class GPUs, 320,000 to 420,000

## Build this with us

Bring your berths, channel and the systems behind them and we design and build the twin with you, on your servers: [Build this with us](https://codeatoms.ai/co-build/maritime-and-ports/). How long boxes wait before rail or truck: [intermodal dwell time at the port](https://codeatoms.ai/intermodal-dwell-time/). A port twin runs on an [ontology](https://codeatoms.ai/ontologies/) of the port.

The same port, in the American Stack: [American Stack: ports](https://americanstack.ai/american-sovereign-ai/ports/).

## Questions

**What is a port digital twin?** A port digital twin binds the port's operational systems, live sensor feeds and finance records into one governed model of its berths, channel, vessel and truck movements, parcels and documents, so land, water and money show in one picture. An owned twin runs on the virtual machines the port already operates inside the continental United States, reads every system of record without writing back, and leaves every decision to the pilots, berth planners, engineers and finance staff in their own systems.

**What does a port digital twin cost?** In the published design no hardware is bought: the one model needs about 1.1 GB of weights at fp16 on virtual machines the port already runs, so the cost is software and integration work. A generative work surface added later would be one node of eight 141 GB class GPUs, 320,000 to 420,000 US dollars.

**Who decides in a port digital twin?** The people who decide today: pilots, berth planners, engineers and finance staff, in their own systems. The twin shows the picture and never writes back into a system of record.

