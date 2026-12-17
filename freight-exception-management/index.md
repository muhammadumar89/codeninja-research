# Freight exception management you own

Canonical: https://codeatoms.ai/freight-exception-management/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Freight exception management means catching a late, broken down or refused load, working out what it does to the next stops, and fixing it with the carrier, the appointments and the shipper before the first missed window. In the published design for a US third party logistics provider, an owned system joins the shipment, the live tracking, the appointment windows, the carrier's scorecard and contract, the claims record and the past threads where the same exception was worked into one argument, on hardware in the operator's own facility for about 606,000 US dollars over three years, and a named exception coordinator approves every carrier message, appointment change and shipper notice.

1 worked design · 1 sector · 1 country · About $606K three year cost to own both tiers

## How an owned system works a freight exception

1. **Read what the desk already runs.** Seven read only systems of record and the working threads enter through one integration adapter family: the transportation management system, the carrier tracking and visibility platform, the appointment scheduling tool, the claims system, the carrier scorecards and contracts, the customer order feeds, and the email and chat threads where exceptions are worked. Every record is stamped with its provenance, its ordering and the shipper's data terms. ([A Self-Improving AI System for Carrier Exception Handling in the United States](https://codeatoms.ai/carrier-exceptions-us/))
2. **Put the freight on one object model.** 16 typed objects with 13 typed links, from the shipper, order, shipment, stop and appointment through the carrier, driver and tracking event to the exception, action, resolution, standing fix, claim and scorecard entry, each anchored in the system that owns it. ([A Self-Improving AI System for Carrier Exception Handling in the United States](https://codeatoms.ai/carrier-exceptions-us/))
3. **Read the threads no system reads.** Qwen3.8 27B on one 48 GB card parses years of archived email and chat and the live threads, and Qwen3-Embedding 0.6B finds the past exception that matches this one, returning only what the asking coordinator could already open. ([A Self-Improving AI System for Carrier Exception Handling in the United States](https://codeatoms.ai/carrier-exceptions-us/))
4. **Draft the recovery.** When a truck breaks down on a multi stop load at night, GLM 5.3 on the node in the operator's own facility drafts the triage, the cascade to the next stops, the carrier swap, the appointment changes and the shipper notice, each citing the records behind it. ([A Self-Improving AI System for Carrier Exception Handling in the United States](https://codeatoms.ai/carrier-exceptions-us/))
5. **Write one thing, behind an approval.** The design writes one thing, the approved appointment change request into the scheduling tool, and nothing else anywhere. No inference call, retrieval or draft leaves the building; only approved carrier messages and shipper notices cross. ([A Self-Improving AI System for Carrier Exception Handling in the United States](https://codeatoms.ai/carrier-exceptions-us/))
6. **A named coordinator decides.** The exception coordinator confirms the triage draft and approves the carrier message, the appointment change and the shipper notice, the operations manager approves each standing fix, and the approver is recorded on the action object. Every confirmed outcome becomes memory the next exception reads, measured against a baseline recorded before any draft reaches a coordinator. ([A Self-Improving AI System for Carrier Exception Handling in the United States](https://codeatoms.ai/carrier-exceptions-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the freight data lives | In the vendor's cloud | In the operator's own facility: shipper and carrier data and the threads never leave its hardware |
| Who the desk learns for | The vendor's product, across every customer it serves | You: every confirmed outcome becomes memory the next exception on your lanes reads |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model; the object model and the memory stay |
| Cost basis | Paid for as long as you use it | Node, card, support and power over three years, priced line by line in the design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [A Self-Improving AI System for Carrier Exception Handling in the United States](https://codeatoms.ai/carrier-exceptions-us/) | about 606,000 (577,000 to 665,000) | about 644,000, US East | about 1.71 million | Owning costs about 94 percent of the deepest commitment (0.94) and about a third of on demand (0.35); renting is a price reference only, because every rented option would carry shippers' freight data and the threads out of the operator's facility |

## Worked designs

| Design | Operation | Country | What it joins | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [A Self-Improving AI System for Carrier Exception Handling in the United States](https://codeatoms.ai/carrier-exceptions-us/) | A third party logistics provider tracking tens of thousands of truckload and less than truckload shipments a month across hundreds of contracted carriers | United States | The shipment and its stops, live tracking, appointment windows, the carrier's scorecard and contract, the claims record and the past threads on the same exception, from seven read only systems of record and the working threads | GLM 5.3 for triage, recovery and review drafting and the command center; Qwen3.8 27B parsing years of threads and notes; Qwen3-Embedding 0.6B for retrieval; nothing trained into weights | One node of eight 141 GB HBM cards (1,128 GB) in the operator's own facility, holding 753 GB of FP8 weights; one 48 GB PCIe card for parsing and embedding; no edge tier and no cameras | About 606,000 to own both tiers (577,000 to 665,000), against about 644,000 to rent | The exception coordinator confirms every triage and approves every carrier message, appointment change and shipper notice; the operations manager approves each standing fix |

## What it costs

### [A Self-Improving AI System for Carrier Exception Handling in the United States](https://codeatoms.ai/carrier-exceptions-us/)

- One eight card H200 node, as configured: 407,660
- Node support at 8 to 12 percent a year: 97,838 to 146,758, typical 122,298
- Node power, 630,720 kWh at the US average industrial or commercial price: 60,801 to 91,265
- One 48 GB L40S card: 7,569 to 12,999, typical 10,584
- Card support at 8 to 12 percent a year: 1,817 to 4,680, typical 3,175
- Card power, 14,717 kWh at the same two prices: 1,419 to 2,130
- Total: 577,104 to 665,491, typical 605,937
- Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 643,835; on demand: 1,712,326
- The host server for the card and the servers for the rest of the stack: named in the paper and not sized

## Build this with us

Bring your exception desk, the systems it works in and its threads, and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/supply-chain-and-logistics/). Read the full design: [a self improving AI system for carrier exception handling in the United States](https://codeatoms.ai/carrier-exceptions-us/). Freight exception management runs on a [physical AI](https://codeatoms.ai/physical-ai/) system you own.

## Questions

**What is freight exception management?** Freight exception management means catching a late, broken down or refused load, working out what it does to the next stops, and fixing it with the carrier, the appointments and the shipper before the first missed window. In the published design for a US third party logistics provider, an owned system joins the shipment, the live tracking, the appointment windows, the carrier's scorecard and contract, the claims record and the past threads where the same exception was worked into one argument, on hardware in the operator's own facility for about 606,000 US dollars over three years, and a named exception coordinator approves every carrier message, appointment change and shipper notice.

**Does the system change records in the transportation management system?** No. In the published design the seven systems of record and the threads are read only, and the system writes one thing, the approved appointment change request into the scheduling tool. The exception coordinator approves every carrier message, appointment change and shipper notice before it leaves.

**What does it cost to own?** About 606,000 US dollars over three years for the node, the card, support and power (577,000 to 665,000), against about 644,000 on the deepest three year rented commitment, about 94 percent, and about 1.71 million on demand. Renting is a price reference only, because every rented option would carry shippers' freight data and the threads out of the operator's facility.

