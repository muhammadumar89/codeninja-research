# Water Utility Cybersecurity: Kentucky Outage and Proving the Plant Was Untouched

*On Dec 13, Paintsville Utilities in eastern Kentucky found a catastrophic outage of its computer systems, and two days later called it a cybersecurity incident. The water and gas kept flowing. An AI the utility owns puts every pump, valve, meter and command on one ontology, so a command that does not match what the pipes are doing shows up at once, and a named operator signs off on each action.*

Canonical: https://codeatoms.ai/blog/water-utility-cyber-outage-proving-plant-untouched/
Author: Muhammad Umar, Cofounder, CodeNinja Atoms
Published: 2026-12-17
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai), a fully owned subsidiary of CodeNinja
Watch the 90 second video: [Water Utility Cybersecurity](https://www.youtube.com/shorts/Oqj9GNQQxUk)

After a cyber attack, how does a utility prove the plant was never touched?

On Dec 13, Paintsville Utilities in eastern Kentucky found a catastrophic outage of its computer systems.
Two days later it called it a cybersecurity incident.

It serves more than 8,000 water customers plus wastewater and gas.
Card payments stopped while the water and gas kept flowing.

## What happened

The outage was found at about noon on Dec 13.

On Dec 15 the utilities commission met in an emergency session.
It said the outage hit its office work, not its core service: water production, treatment and distribution, wastewater collection and gas all kept running.

It brought in outside cybersecurity specialists to find out what happened and how far it went.

The tap still runs and the stove still lights. But the question every customer and every commission member is now asking is simple.
Did the attacker get anywhere near the water or the gas?

## How it is done today

A utility like this runs on two worlds.

The office world holds billing, payments, email and the records.
The plant world holds the pumps, the valves, the meters and the controllers that move water and gas.

The office network and the plant controls sit in separate systems.
That separation is what kept the water flowing this week.

After an incident, the team pulls logs from each system and lines them up by hand.

## Why it is hard

Proving an attacker never reached a pump or a gas valve is slow work.

The proof is spread across alarm logs, controller histories, work orders and the operators on shift.
None share a key, so nobody can ask one question and get one answer.

For example, imagine a bank that finds a broken window in its front office.
The vault looks fine. But to prove nobody opened it, someone has to match every camera, door log and guard's notebook minute by minute.
Until that is done, customers are asked to trust.

![A yellow shut off valve on a gas line, close up: every valve, pump and meter at a utility is something an attacker would want to reach, and something the utility must prove was never touched.](https://codeatoms.ai/blog/water-utility-cyber-outage-proving-plant-untouched/figures/yellow-gas-shutoff-valve.jpg)

## This is work AI can do.

It can hold the whole utility in one picture and check every command against what the pipes are actually doing.

## What the utility needs

With every pump, valve, meter and command on one ontology the utility owns, a command that does not match what the pipes are doing shows up at once.

That means one map: every well, pump, valve, meter, controller and screen, every person who can issue a command, and how they all connect.

So after an outage the question has an answer.
Which commands reached the plant this week, and did each match a plan, a work order and the flow that followed?
If the answer is yes, the proof is already written.

The AI never writes to a controller. It reads, it explains, it drafts.
And a named operator signs off on each action.

## Why own it, not rent it

Paintsville keeps that record of its weak points at home.

A map of every way in is the last file a utility should send to someone else's cloud.
So it runs on the utility's own hardware, air gapped where it needs to be, on open weight models.

An AI you rent learns for its vendor. One you own learns for you.

When a better open weight model ships, it swaps in and the memory stays,
with every lesson it learned about your pipes.

## The reference architecture

We published a design for this work.
It is an open [reference architecture for an industrial data ontology at a water utility in the United States](https://codeatoms.ai/water-utility-ontology-us/). The utility is described by class, never by name.

It is built for this split between office and plant:

- **Sources.** Six, all read only, with the plant historian reached only through a mirror behind a hardware data diode, a one way link. The platform holds no credentials in the control network, so it can never become the attacker's way in.
- **Object model.** 16 typed objects with 14 typed links, from the treatment plant, well, reservoir, pump station and pressure zone through the pump, pipe segment, PLC, RTU, tag and alarm to the work order, lab result and permit limit.
- **Models.** An open weight model of United States origin, 117 billion parameters, plus an open embedding model so every answer cites its record. Both Apache 2.0, both self hosted.
- **Compute.** One air cooled server with two 48 GB cards in the utility's own server room. No data leaves the boundary.
- **Cost.** About 59,000 US dollars to own the server for three years, against about 104,000 to rent the same card class on the deepest three year commitment and about 276,000 on demand.
- **Who approves.** Agents draft and named staff decide. The engineer confirms each tag mapping, the operator on shift confirms each alarm context, and the compliance manager approves every report before any figure leaves the room.

The design, its object model and its model register are free to reuse under CC BY 4.0.

Want the plain version for your own utility? Read [water cybersecurity](https://codeatoms.ai/water-cybersecurity/), what an owned system watches and what it costs.

## The close

On Dec 13, a Kentucky utility lost its computer systems. The water and gas kept flowing.

A utility that owns its AI knows every pump, every valve, every meter and every command, can show what an attacker did and did not reach, keeps that map inside its own walls, and puts every action in front of a named operator.

Secure the physical world on AI you own, air gapped where it needs to be, on open weight models.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [The Paintsville Herald, law firm hired to investigate Paintsville Utilities cybersecurity incident](https://www.paintsvilleherald.com/news/law-firm-hired-to-investigate-paintsville-utilities-cybersecurity-incident/article_673f4458-1029-4030-9c0f-dcbe34f972cc.html)

Reference architecture: [https://codeatoms.ai/water-utility-ontology-us/](https://codeatoms.ai/water-utility-ontology-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)

The split between office and plant, in plain terms: [IT OT segmentation you own](https://codeatoms.ai/it-ot-segmentation/), how a one way path and one object model keep the proof that the plant was untouched.
