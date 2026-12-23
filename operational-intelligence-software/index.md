# Operational intelligence software for physical operations

Canonical: https://codeatoms.ai/operational-intelligence-software/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Operational intelligence software is one program that watches an operator's sites as they run, joins what each system already records into one picture, and decides with a named person approving. CodeNinja Atoms builds it on hardware the operator owns, and four published US designs, a port twin, a passing ship watch, a water and gas utility and a freight railroad's bearing watch, show the sources, models, compute, three year cost and approver for each.

4 worked designs · 3 sectors · 1 country · No hardware to $75K three year cost to own

## How one operational intelligence program runs across sites

1. **Read what each site already runs.** Every source is read only. The port twin reads the Port Community System, the GIS estate, an AIS feed and the terminal and gate systems; the passing ship watch reads the port's own vessel traffic receivers, the berth management system, the marine radio and the wharf cameras; the utility reads its control systems, historian and logs plus passive taps; the railroad reads 47 existing wayside detectors one way over a hardware data diode. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/), [Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/), [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/))
2. **One object model per operation.** Each design binds its records to typed objects anchored in a system of record: 13 with the berth at the center for the twin, 15 with the wharf at the center for the passing ship watch, 16 from the plants to the board report for the utility, and 14 down to the individual bearing for the railroad. ([Port Twin](https://codeatoms.ai/port-digital-twin-us/), [Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/), [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/))
3. **Watch the operation as it runs.** A passing ship alarm within ten seconds of the first sign; a warming bearing shown two detectors before the alarm line; every command at the utility's three doors held and the board's plain report within one hour of an office outage. ([Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/), [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/))
4. **Run open weight models on owned hardware.** gpt-oss-120b is the work surface on the port, utility and railroad servers, beside an embedding model for retrieval and Chronos-2 for the bearing trends; the port twin runs one embedding model on virtual machines the port already operates. Nothing is trained. ([Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/), [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/), [Port Twin](https://codeatoms.ai/port-digital-twin-us/))
5. **A named person approves.** The deputy harbor master approves the outside calls, operators on duty approve held commands, a dispatcher approves every set out and slow order, and at the port twin pilots, berth planners, engineers and finance staff decide in their own systems. ([Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/), [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/), [Port Twin](https://codeatoms.ai/port-digital-twin-us/))
6. **Switched off, the sites run as today.** Switched off, every plant runs as it does today, the detectors keep alarming, and nothing writes back into the port's systems of record. ([Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/), [Port Twin](https://codeatoms.ai/port-digital-twin-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the records live | In the vendor's cloud | On the operator's own servers: the port's virtual machines, the water plant, the dispatch center, the port's own room |
| Who the memory belongs to | The vendor's product, across every customer it serves | The operator: every approval and decision record stays on its own hardware |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model; the object model and the record stay |
| Cost basis | Paid for as long as you use it | Cards, support and power over three years, priced line by line in each design, or no hardware at all for the port twin |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Port Twin](https://codeatoms.ai/port-digital-twin-us/) | no hardware line: the twin runs on virtual machines the port already operates | not priced: nothing is rented | not priced | If a later phase adds a generative work surface, one node of eight 141 GB class GPUs is 320,000 to 420,000 |
| [Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/) | about 75,200 (70,500 to 78,500) | about 136,000, US East | about 361,600 | Owning the two cards costs a little over half of the deepest three year commitment (0.55) and about a fifth of on demand (0.21); every rented option would carry positions, radio transcripts and video outside the port's network |
| [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/) | about 73,800 (70,500 to 78,500) | about 136,000, US East | about 361,600 | Owning the two cards costs a little over half of the deepest commitment for two GPUs (0.54) and about a fifth of on demand (0.20); renting only the live GPU (about 68,000) costs about the same as owning both; every rented option would put the record of every crossing and command outside the plant |
| [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/) | about 53,500 for the two cards, support and power (46,100 to 59,100); host servers excluded | about 86,400, US East | about 229,700 | Owning the cards costs about three fifths of the deepest commitment (0.62) and a little under a quarter of on demand (0.23); the rented instances include their host servers, so the ratios favour ownership by two hosts the paper does not size |

## Worked designs

| Design | Operation | Country | What it watches | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Port Twin](https://codeatoms.ai/port-digital-twin-us/) | A landlord port authority | United States | Berths, channel, vessel and truck movements, bathymetry, parcels, leases, capital projects, inspections and drawings, from 8 operational systems, 5 live sensor feeds and 1 finance backbone | BGE-M3 (568M parameters) for document retrieval; no generative model and no token stream | No equipment bought: about 1.1 GB of fp16 weights on the port's existing enterprise virtual machines | No hardware line: software and integration work on servers the port already runs | Pilots, berth planners, engineers and finance staff decide in their own systems; nothing writes back into a system of record |
| [Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/) | A public river port whose wharves berth river cruise vessels, excursion boats, barges and break bulk ships | United States | A passing ship alarm within ten seconds of the first sign, from the port's own vessel traffic receivers, the berth management system, the marine radio and the wharf cameras on 15 typed objects; the wharf public address and the evacuation text sounded on their own | gpt-oss-120b as the work surface, Parakeet TDT 0.6B v3 for the radio, RF-DETR and the Roboflow trackers at the wharf edge, nomic-embed-text-v2-moe for retrieval; open weights, nothing trained | Sealed edge units, one per wharf camera group, and one port server with two 80 GB HBM class GPUs in the port's own room; the close pass math is deterministic geometry | About 75,200 to own (70,500 to 78,500), against about 136,000 to rent | The deputy harbor master approves the outside calls, the safety and emergency manager alone moves a threshold, and the harbor master alone closes a wharf |
| [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/) | A municipal utility running water, wastewater and gas from one office, with about sixty people and no security staff | United States | Every crossing of the office to plant line and every command at the three doors, held until it is a known thing, an allowed move and a yes from a named person, from eleven systems read only plus passive taps; the board's plain report within one hour of an office outage | gpt-oss-120b as the work surface for the briefs, approval chains and held command review; Nomic Embed Text v2 MoE for retrieval; United States origin weights, nothing trained | One 80 GB HBM class GPU on the live server at the water plant and a second server as the warm spare; no edge tier; evidence out one way through a hardware data diode | About 73,800 to own (70,500 to 78,500), against about 136,000 to rent | Operators on duty approve held commands, two instrument technicians own the platform, and the board receives the report; switched off, every plant runs as it does today |
| [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/) | A regional freight railroad of close to 900 route miles | United States | Every wheel bearing followed across 47 existing wayside detectors, so the dispatcher sees a warming bearing two detectors before the alarm line | gpt-oss-120b drafts the ranked list's wording and never decides; Chronos-2 for per bearing trend forecasting; a deterministic layer ranks and gates; no training run | One 80 GB HBM class GPU and one 48 GB PCIe card at the railroad's dispatch center; nothing installed beside the track | About 53,500 to own the two cards (46,100 to 59,100), against about 86,400 to rent | A dispatcher approves every set out and slow order with car identity re confirmed; the chief mechanical officer owns the thresholds; switched off, the detectors keep alarming |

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

### [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/)

- Two H100 80 GB PCIe cards, one per server, at the published reseller price: 54,591
- Support at 8 to 12 percent a year: 13,102 to 19,653, typical 16,377
- Power, 29,434 kWh at the US average industrial or commercial price: 2,837 to 4,259
- Total: 70,530 to 78,503, typical 73,805
- Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 135,966 for two instances, 67,983 for the live one alone; on demand: 361,613
- The two host servers, the data diode, the time card grandmaster, the OT firewall, the passive sensors and the UPS: named in the paper and not sized

### [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/)

- One H100 80 GB PCIe card: 27,295
- Its support at 8 to 12 percent a year: 6,551 to 9,826, typical 8,189
- Its power, 350 W for 26,280 hours at the US industrial or commercial average: 1,419 to 2,130, typical 2,130
- One L40S 48 GB PCIe card: 7,569 to 12,999, typical 10,584
- Its support at 8 to 12 percent a year: 1,817 to 4,680, typical 3,175
- Its power, 350 W at the same two prices: 1,419 to 2,130, typical 2,130
- Total: 46,069 to 59,059, typical 53,502
- Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 86,372; on demand: 229,713
- Host servers for both cards, the hardware data diode and the time card: named in the paper and not sized

## Build this with us

Bring your sites and the systems behind them, and we design and build the program with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/). The single designs: [a port digital twin you own](https://codeatoms.ai/port-digital-twin/), [water cybersecurity you own](https://codeatoms.ai/water-cybersecurity/) and [hot box detector readings, trended per axle](https://codeatoms.ai/hot-box-detector/). Operational intelligence is one part of [industrial AI](https://codeatoms.ai/industrial-ai/).

## Questions

**What is operational intelligence software?** Operational intelligence software is one program that watches an operator's sites as they run, joins what each system already records into one picture, and decides with a named person approving. CodeNinja Atoms builds it on hardware the operator owns, and four published US designs, a port twin, a passing ship watch, a water and gas utility and a freight railroad's bearing watch, show the sources, models, compute, three year cost and approver for each.

**Who decides in an owned operational intelligence program?** A named person at each site. In the published designs the deputy harbor master approves the outside calls, operators on duty approve held commands at the utility, a dispatcher approves every set out and slow order, and at the port twin pilots, berth planners, engineers and finance staff decide in their own systems.

**What does it cost to own?** In the four published designs, from no hardware at all for the port twin, which runs on virtual machines the port already operates, to about 75,200 US dollars over three years for the passing ship watch's two 80 GB cards; the utility is about 73,800 and the railroad about 53,500, host servers excluded.

