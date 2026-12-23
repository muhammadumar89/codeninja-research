# Intermodal dwell time at the port, on a twin you own

Canonical: https://codeatoms.ai/intermodal-dwell-time/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Intermodal dwell time is how long a container waits at the port before it leaves by rail or by truck. At the San Pedro Bay port complex in Southern California, rail dwell averaged 7.19 days in September 2026 against 3.18 days for local truck dwell, by the Pacific Merchant Shipping Association's count. The records that explain a wait, vessel calls, terminal assignments, gate in and out times and cargo movement messages, already sit in the port's own systems, held apart. An owned port twin puts them on one object model on the virtual machines the port already runs, never writes back, and leaves every decision to the people who make it today.

1 worked design · 1 sector · 1 country · No hardware runs on the port's existing virtual machines

## How a port twin puts dwell on one record

1. **Read the movement records the port already holds.** The Port Community System holds vessel calls, truck appointments, gate in and out times, terminal assignments and cargo movement messages; the terminal and gate systems and an AIS feed extend it, and nothing writes back. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
2. **Keep every movement as a fact.** Vessel movements, truck movements and port community system messages land as timestamped facts that are never edited, on an open Kafka backbone the port owns, where any record can be replayed. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
3. **Bind movements to the berth.** Thirteen typed objects with the berth as the focal object, so a query that starts at a berth reaches the vessel movements that touch it and the truck movements on the parcels around it. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
4. **Project over what tenants run.** A landlord port does not own the terminal operating systems, gate systems or crane controllers its tenants run, so the twin replaces none of them and reads the movement records they share. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
5. **Publish services the port runs itself.** Every required capability arrives as one of ten services and seven surfaces the port operates on its own, inside the continental United States. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/))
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

## Rail dwell against truck dwell

In September 2026 rail dwell at the San Pedro Bay ports averaged 7.19 days, up from 6.75 days in August, and local truck dwell averaged 3.18 days, up from 2.95 days, in the Pacific Merchant Shipping Association's monthly count released on 15 October 2026. A container leaving by rail waited more than twice as long as one leaving by truck.

A monthly average says how long boxes waited across the complex. Which berth, which vessel call and which terminal assignment each box waited behind sits in the records the port already holds: the Port Community System carries vessel calls, truck appointments, gate in and out times, terminal assignments and cargo movement messages, and the terminal and gate systems extend that movement detail.

In the published design those records arrive as timestamped facts that are never edited, on a backbone the port owns where any record can be replayed, bound to one object model with the berth at its center. Whether a box leaves by on dock rail, near dock rail or truck, a rail interchange feed would join that backbone as one more source through the same adapter families; that is the build work we take on with you.

Source: Pacific Merchant Shipping Association, [San Pedro Bay Ports Container Dwell Times for September 2026](https://www.pmsaship.com/maritime-insights-blog/san-pedro-bay-ports-container-dwell-times-for-september-2026), released 15 October 2026.

## Worked designs

| Design | Operation | Country | What it joins | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Port Twin](https://codeatoms.ai/port-digital-twin-us/) | A landlord port authority | United States | Berths, channel, vessel and truck movements, bathymetry, parcels, leases, capital projects, inspections and drawings, from 8 operational systems, 5 live sensor feeds and 1 finance backbone | BGE-M3 (568M parameters) for document retrieval; no generative model and no token stream | No equipment bought: about 1.1 GB of fp16 weights on the port's existing enterprise virtual machines | No hardware line: software and integration work on servers the port already runs | Pilots, berth planners, engineers and finance staff decide in their own systems; nothing writes back into a system of record |

## What it costs

### [Port Twin](https://codeatoms.ai/port-digital-twin-us/)

- No hardware and no model service: the embedding weights, about 1.1 GB at fp16, fit a virtual machine the port already runs
- If the drawing and inspection corpus grows into millions of pages: a server of eight 48 GB class cards is about 85,000
- If a later phase adds a generative work surface: one node of eight 141 GB class GPUs, 320,000 to 420,000

## From ship to train in 24 hours

A container that leaves the ship and is on a train within a day has to be seen as one record from the moment its vessel is called: which berth it lands at, which terminal it is assigned to and when it moves. In September 2026 a box leaving the San Pedro Bay ports by rail waited 7.19 days on average, against 3.18 days for one leaving by truck, in the count cited above.

In the published port twin design the sources are already named: the Port Community System with vessel calls, truck appointments, gate in and out times, terminal assignments and cargo movement messages, the terminal and gate systems and an AIS feed. It runs one open weight model on virtual machines the port already operates, with no hardware to buy.

What the twin adds is the join: every movement bound to its berth and vessel call as a timestamped fact that is never edited, so a late box shows what it waited behind. A rail interchange feed joins the same backbone as one more source, built with you. The twin shows; pilots, berth planners, engineers and finance staff decide in their own systems, and nothing writes back.

## Build this with us

Bring your berths, terminals, gates and the rail interchange behind them and we design and build the twin with you, on your servers: [Build this with us](https://codeatoms.ai/co-build/maritime-and-ports/). The full design: [a port digital twin you own](https://codeatoms.ai/port-digital-twin/). A port twin runs on an [ontology](https://codeatoms.ai/ontologies/) of the port.

## Questions

**What is intermodal dwell time?** Intermodal dwell time is how long a container waits at the port before it leaves by rail or by truck. At the San Pedro Bay port complex in Southern California, rail dwell averaged 7.19 days in September 2026 against 3.18 days for local truck dwell, by the Pacific Merchant Shipping Association's count. The records that explain a wait, vessel calls, terminal assignments, gate in and out times and cargo movement messages, already sit in the port's own systems, held apart. An owned port twin puts them on one object model on the virtual machines the port already runs, never writes back, and leaves every decision to the people who make it today.

**How long was rail dwell at the San Pedro Bay ports?** 7.19 days on average in September 2026, up from 6.75 days in August, against 3.18 days for local truck dwell, by the Pacific Merchant Shipping Association's count released on 15 October 2026.

**What does a port twin cost?** In the published design no hardware is bought: the one model needs about 1.1 GB of weights at fp16 on virtual machines the port already runs, so the cost is software and integration work. A generative work surface added later would be one node of eight 141 GB class GPUs, 320,000 to 420,000 US dollars.

