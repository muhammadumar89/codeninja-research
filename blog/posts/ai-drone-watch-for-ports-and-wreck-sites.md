---
{
 "title": "AI Drone Watch for Ports and Wreck Sites: Sheen, Debris and Safety Zones",
 "subtitle": "After a riverboat capsized at a busy port, people and boats watch the wreck day and night. An AI the port owns can read every drone frame and hand each finding to a named responder.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-11-30",
 "cover_photo": "river-barge-aerial.jpg",
 "cover_position": "center",
 "cover_line": "Physical AI that watches a wreck site for sheen, debris and boats in the zone.",
 "cover_credit": "Photo by Tom Fisk on Pexels (https://www.pexels.com/photo/31727391/), Pexels License",
 "tags": [
  "Physical AI",
  "Maritime and Ports",
  "Sovereign AI"
 ],
 "audience": "For port and harbor leaders who answer for safety and pollution on the water, their environmental and marine operations teams, and the GIS and data engineers who would build an owned AI that reads drone footage over the port's own map.",
 "description": "A riverboat capsized at a busy US port with fuel aboard. How an owned AI reads drone footage for sheen, debris and boats in the safety zone.",
 "youtube_id": "ramQrVY9UY4",
 "video_url": "https://www.youtube.com/watch?v=ramQrVY9UY4",
 "source_url": "https://www.cruisenews.io/coast-guard-plans-fuel-removal-from-capsized-american-heritage/",
 "design_url": "https://codeatoms.ai/port-digital-twin-us/",
 "cluster": "maritime and ports",
 "owned_keyword": "physical AI"
}
---

Watch the 90 second video: [AI Drone Watch for Ports and Wreck Sites](https://www.youtube.com/watch?v=ramQrVY9UY4)

On Nov 13 a tanker struck a riverboat docked at the Port of New Orleans, and the riverboat capsized.

Everyone survived, but more than 30 people went to hospital.

## The problem

The wreck still held about 16,000 gallons of fuel.
Divers pumped it out while responders watched the river for pollution.

A boom rings the wreck as a precaution.
A safety zone reaches 500 feet from the bank, and no boat enters it without permission.

The river stays open around it.
Ships and barges keep passing just outside it while divers work.

## How it is done today

Today that watch is people and boats.
They look for sheen, debris and any boat entering a 500 foot safety zone.

A responder stands on the bank or rides a small boat around the boom.
What they see goes into a radio call, a log book or a photo on a phone.

## Why it is hard

It is hard because the watch can never stop.
Salvage could take months, and one missed sheen puts divers and the river at risk.

A sheen can be thin, short lived and hard to see in glare.
Debris drifts with the current, and a boat can slip into the zone between two rounds.

For example, imagine a lifeguard on a beach that never closes.
One person can watch well for an hour. Nobody can watch every wave for months.

![A thin film of fuel on a wet surface: the kind of sheen a responder has to spot, often in glare.](figures/fuel-sheen.jpg)

## This is work AI can do.

Drones fly the site on a schedule, and AI reads every frame for sheen, debris, damage and people in the zone.

The same flight path, at the same height, round after round.
So the AI can compare this pass with the last one and show what changed.

## What the port needs

Each finding becomes a job for a named responder.
It is pinned on the port's own map, and a person decides what happens next.

The AI drafts the finding: what it saw, where, when, and the frame that shows it.
The responder confirms or rejects it, and decides whether to send a boat, call the salvage crew or stop work.

No agent moves a boat on its own.
The AI watches. A named person decides.

## Why own it, not rent it

That AI belongs on the port's own hardware.
Its cameras see the river and the people who work there; that video stays inside.

It runs on open weight models, American first, not one lab's closed model.
An AI you rent learns for its vendor; one you own learns for you.

Every finding a responder confirms or rejects teaches it what a real sheen looks like on that river.
When a better model ships, the port swaps it in and keeps every lesson.
How the object model and the record of every shift stay with the port while the model changes: [a port digital twin you own](https://codeatoms.ai/port-digital-twin/#memory).

How long a box waits before it leaves by rail or by truck, and the records that explain the wait: [intermodal dwell time at the port](https://codeatoms.ai/intermodal-dwell-time/).

So the system runs inside the port, air gapped where it needs to be, on open weight models and software it owns.

## The reference architecture

We published a design for a landlord port authority in the United States.
It is an open [reference architecture for a port digital twin](https://codeatoms.ai/port-digital-twin-us/): one governed map of the port that a drone watch would pin its findings onto.

That twin is the ground an owned AI stands on.
The drone reading is what an owned AI adds on top.

In short:

- **Sources.** Eight operational systems, five live sensor feeds and one finance backbone, including the port community system, the GIS estate, AIS vessel tracking, the gate system and environmental sensors.
- **Object model.** Thirteen kinds of object and thirteen links, with the berth at the center, from the navigation channel and environmental sensor feed to vessel and truck movements.
- **Models.** One self hosted open model, BGE-M3, for finding documents; no generative model in the published design.
- **Compute.** No equipment bought: about 1.1 GB of model weights on the port's existing virtual machines, inside the continental United States.
- **Cost.** No hardware line to price over three years: the design adds software and integration work to servers the port already runs.
- **Who approves.** The twin shows; pilots, berth planners, engineers and finance staff decide in their own systems, and nothing writes back into a system of record.
- **Rollout.** Four phases, each closed by a gate.

The design, its object model and its model register are free to reuse under CC BY 4.0.

## The close

A wreck on a working river is watched for months, and one missed sheen is one too many.

A port that owns its AI keeps every frame inside its own walls, puts every finding on its own map in front of a named responder, and gets sharper with every flight.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [Coast Guard Plans Fuel Removal From Capsized American Heritage, Cruise News](https://www.cruisenews.io/coast-guard-plans-fuel-removal-from-capsized-american-heritage/)

Reference architecture: [https://codeatoms.ai/port-digital-twin-us/](https://codeatoms.ai/port-digital-twin-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)
