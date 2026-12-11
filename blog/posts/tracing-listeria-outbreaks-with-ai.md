---
{
 "title": "Tracing Listeria Outbreaks with AI: Cold Chain Lot Tracking You Own",
 "subtitle": "Five outbreaks were open with no food named, one with 51 Listeria cases. An AI the food company owns joins one batch from plant to store, checks every inferred batch against what arrived, and a person decides every hold.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-12-09",
 "cover_photo": "cold-room-soft-cheese.jpg",
 "cover_position": "center",
 "cover_line": "Physical AI that follows one batch of food from the plant to the store and learns each week where its guesses went wrong, with a person deciding every hold.",
 "cover_credit": "Photo by Anna Shvets on Pexels (https://www.pexels.com/photo/5953713/), Pexels License",
 "tags": [
  "Physical AI",
  "Food Safety",
  "Cold Chain",
  "Traceability",
  "Sovereign AI"
 ],
 "audience": "For quality and regulatory leads at refrigerated and frozen food makers who answer for every lot when an outbreak opens, their cold chain and logistics managers, and the data and platform engineers who would build an owned AI that joins one batch from plant to store.",
 "description": "Five outbreaks open, no food named, one with 51 Listeria cases. How an AI the food company owns traces one batch from plant to store.",
 "youtube_id": "R3WrfvakUsI",
 "video_url": "https://www.youtube.com/shorts/R3WrfvakUsI",
 "source_url": "https://www.foodworldnews.com/articles/81869/20261109/fda-food-lot-code-tracking-flexibilities-outbreaks.htm",
 "design_url": "https://codeatoms.ai/cold-chain-ontology-us/",
 "cluster": "supply chain and logistics",
 "owned_keyword": "physical AI"
}
---

Watch the 90 second video: [Tracing Listeria Outbreaks with AI](https://www.youtube.com/shorts/R3WrfvakUsI)

On November 4, the FDA had five multistate outbreaks open with no food yet named.

One of them holds 51 Listeria cases.
Another, a Salmonella outbreak, holds 65.

Behind each number is a person who got sick and a family still waiting to hear what it was.

## How it is done today

To find the food, investigators follow one batch from the plant to the store.

A lot code is the string of letters and numbers that names that batch.
The federal food traceability rule asks companies to record it when food is packed, changed or shipped.

But no company has to meet the full rule before July 20, 2028.
Until then, most records track food one step forward and one step back.

## Why it is hard

That record is split across the plant, the cold store, the truck and the retailer.

Each one speaks its own language.
The plant knows a lot.
The cold store knows a pallet label.
The truck knows a shipment line.
The retailer knows a receipt.

Join them by hand and producing one lot's record takes a week and three phone calls.

For mixed pallets, the FDA is weighing letting distributors record an inferred batch instead of scanning every case.

An inferred batch is a guess. What matters is whether the guess gets better.

For example, imagine a weather forecaster who never checks whether it rained.
She can forecast every day for ten years and never get any better.
The forecast only improves when someone writes down what actually happened next to what she said.

## This is work AI can do.

A system the company owns can check every trace against what actually arrived, and learn each week where its guesses went wrong.

![Rows of lettuce in an open field: where a trace of leafy greens ends, one step before the plant.](figures/lettuce-field-rows.jpg)

## What the company needs

For that, each food company needs its own AI over its own cold chain.

It reads the plant, the cold stores, the reefer readings on the trucks, the transport system and the retailer's receiving notices.

It keeps one map of the journey: every lot, every pallet, every dock, every truck and every temperature reading along the way.

When a retailer reports a bad case, it says which pallets shared that dock and that truck.

Agents draft. People decide, by name.
A traceability analyst confirms every join.
The quality manager approves every hold.
The regulatory lead sends every record to the regulator.

No agent places a hold or sends a record on its own.

Every join a person confirms becomes memory the next trace starts from.

## Why own it, not rent it

That loop only runs on software the company owns.

Lot records and partner data are sensitive, and the rules that place a hold should be code the company can test.

And an AI you rent learns for its vendor.
An AI you own learns for you, and every confirmed trace sharpens the next guess.

A better model ships every few months.
If the AI is yours, you swap the model in and keep every lesson it learned about your cold chain.

So it runs inside the company, air gapped where it needs to be, on open weight models and software it owns.

## The reference architecture

We published a design for exactly this work.
It is an open [reference architecture for a cold chain from plant to store in the United States](https://codeatoms.ai/cold-chain-ontology-us/), written for the quality and regulatory lead and the cold chain managers. The food maker is described by class, never by name.

In short:

- **Sources.** Eight read only systems across five custodians, entering through three adapter families: the plant execution system, the company's own and third party cold store warehouse systems, the carriers' reefer telematics, the transport system, the retailers' receiving notices, the quality hold and release system and the recall and complaint register. No adapter can write back.
- **Object model.** 16 typed objects with 13 typed links, from the product, lot, pallet and case through the dock, truck and reefer reading to the excursion, hold, complaint, receipt and traceability record. The pallet is the hinge where the five vocabularies meet.
- **Models.** GLM 5.3, a frontier class open weight model, self hosted as the work surface for three drafting agents: one maps identifiers, one watches temperature excursions, one drafts the trace record. Nothing is trained or fine tuned. It improves through the memory of confirmed joins.
- **Compute.** One node of eight 141 GB cards in the company's own server room, drawing about 10 kW and holding 756 GB of weights. No compute in freezers, on docks or in trucks. Inbound feeds only, no path out.
- **Cost.** About 591,000 US dollars to own the node for three years. Renting the same eight cards runs to about 625,000 on the deepest three year commitment, and about 1.66 million on demand.
- **Who approves.** A named analyst, quality manager and regulatory lead. The first gate is one lot's full record in hours instead of a week.

The design, its object model and its model register are free to reuse under CC BY 4.0.

## The close

Today an outbreak waits while people phone the plant, the cold store, the carrier and the store.

A company that owns its AI holds one batch's journey in one place, checks every guess against what arrived, and puts the answer in front of a person who decides.

That is how the next contaminated lot is named in hours, not after more people get sick.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [FDA Weighs Easing Lot Code Tracking Rules, Food World News](https://www.foodworldnews.com/articles/81869/20261109/fda-food-lot-code-tracking-flexibilities-outbreaks.htm)

Reference architecture: [https://codeatoms.ai/cold-chain-ontology-us/](https://codeatoms.ai/cold-chain-ontology-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)
