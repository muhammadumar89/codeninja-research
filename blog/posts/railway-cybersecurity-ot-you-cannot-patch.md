---
{
 "title": "Railway Cybersecurity: Can Railroads Defend OT They Cannot Patch?",
 "subtitle": "On Dec 11, the White House gave federal agencies 30 days to list every internet facing system, including the ones that control physical equipment. An AI the railroad owns ties every controller to the switch, signal and train it moves, flags a command the track does not explain, and a named dispatcher approves anything that moves a switch.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-12-13",
 "cover_photo": "rusty-switch-stand.jpg",
 "cover_position": "center",
 "cover_line": "Physical AI that ties every railroad controller to the switch, signal and train it moves, with a named dispatcher approving anything that moves a switch.",
 "cover_credit": "Photo by John Kostopoulos on Pexels (https://www.pexels.com/photo/35480458/), Pexels License",
 "tags": [
  "Physical AI",
  "OT Security",
  "Rail",
  "Sovereign AI"
 ],
 "audience": "For railroad operations and signal leaders who answer for switches, signals and train movements, their dispatchers and signal engineers, and the security and platform engineers who would build an owned AI that knows what every controller can move from inside the railroad.",
 "description": "The White House wants every OT system listed and a plan for those patching cannot secure. How an AI the railroad owns ties each controller to what it moves.",
 "youtube_id": "JWMjh2R_gsA",
 "video_url": "https://www.youtube.com/shorts/JWMjh2R_gsA",
 "source_url": "https://www.whitehouse.gov/presidential-actions/2026/12/national-security-presidential-memorandum-nspm-19/",
 "design_url": "https://codeatoms.ai/wayside-detector-trending-rail-us/",
 "cluster": "ot security",
 "owned_keyword": "physical AI"
}
---

Watch the 90 second video: [Railway Cybersecurity](https://www.youtube.com/shorts/JWMjh2R_gsA)

Is America's railway safe from cyber attacks?

On Dec 11, the White House gave federal agencies 30 days to list every internet facing system, including the ones that control physical equipment, and 90 days to plan for IT and OT systems that patching cannot secure.

## What happened

The memorandum is NSPM 19. Within 30 days, each federal civilian agency must keep a living inventory of its internet facing IT and OT systems, then assess the risk of each one.

And within 90 days, a plan for replacing or securing the IT and OT systems that conventional patching cannot secure.

For a railroad, that last line is the whole story.

Behind every one of those systems is a switch, a signal, and a train carrying freight or people through a town.

## How it is done today

A railroad is a long chain of wayside equipment.

Controllers in trackside cabinets move switches and drive signals, often from different vendors and different decades.
Dispatchers set the routes from a control center far away.

The security team keeps a list of devices.
The signal team keeps the drawings.
The dispatcher sees the trains.

## Why it is hard

On a railroad, many controllers that move switches and signals cannot simply be patched, and a list of devices does not say what each one can move.

A controller in a cabinet may run software older than the people who maintain it.
Taking it down to patch it can mean stopping trains on that line.

For example, imagine a hotel that keeps a list of every key it has ever cut, but not which door each key opens.
When a key goes missing, the list tells you nothing about which rooms are at risk.

A device inventory is that list of keys.
What a railroad needs to know is which switch, which signal and which train each controller can move.

That answer sits across the signal drawings, the dispatch system and the maintenance records, systems that never shared a key.

## This is work AI can do.

It can hold the whole railroad in one picture, check every command against what the track and the trains are doing, and remember every attempt.

![Railway tracks splitting at a set of switches beside a plain trackside cabinet: every switch on a line is something an attacker can try to move.](figures/yard-switches-cabinet.jpg)

## What the railroad needs

An AI the railroad owns ties every controller to the switch, signal and train it moves on one ontology.

That means one map of the railroad: every controller, every switch, every signal, every track segment, every train, every person who can issue a command, and how they connect.

It flags a command the track does not explain.
A switch told to move with no route set behind it, or a signal changing while no train is near, stands out at once.

It keeps every attempt, so the next one is caught faster.

The AI never moves anything itself. It reads, it explains, it drafts.
And a named dispatcher approves anything that moves a switch.

## Why own it, not rent it

That map stays inside the railroad.

A list of every controller and what it can move is the last file a railroad should send to someone else's cloud.
So it runs on the railroad's own hardware, air gapped where it needs to be, on open weight models.

An AI you rent learns for its vendor. One you own learns for you.

When a better open weight model ships, it swaps in and the memory stays,
with every lesson it learned about your railroad.

## The reference architecture

The video links the open CodeNinja Atoms [reference architecture for wayside detector trending at a freight railroad in the United States](https://codeatoms.ai/wayside-detector-trending-rail-us/).

It is built for maintenance, with the same pattern: track equipment tied to the trains it touches, read only, a named person deciding.

In short:

- **Sources.** Five systems, all read only: the wayside detector network of 29 detectors, the maintenance system, the rail interchange records, the dispatcher advisory channel and the contractor track reports.
- **Object model.** 14 typed objects with 13 typed links, from the freight car, locomotive, axle bearing and wheelset through the wayside detector, detector reading and track segment to the work order and the train.
- **Models.** Open weight models, all self hosted: a 117 billion parameter model of United States origin for the ranked queue and the agents that keep the ontology current, a forecasting model for per axle trends, and vision models at a yard entry camera portal. No training run.
- **Compute.** A small edge box at the yard portal, so only detections and short evidence frames cross the cellular link, and one 141 GB card in one node in the railroad's own data center.
- **Cost.** About 54,000 US dollars to own the central card for three years. Renting the smallest instance that holds one such card runs to about 625,000 on the deepest three year commitment and about 1.66 million on demand.
- **Who approves.** The system advises and never acts. It touches no signal, train control or PTC system, the stop alarm to the dispatcher is unchanged, and a named person decides every set out and every slow order.

The design, its object model and its model register are free to reuse under CC BY 4.0.

## The close

On Dec 11, the White House asked for every system that touches the physical world to be listed, and a plan for the ones patching cannot secure.

A railroad that owns its AI knows every controller and what it can move, checks each command against the track, keeps that map inside its own walls, and puts every switch move in front of a named dispatcher.

Secure the physical world on AI you own, air gapped where it needs to be, on open weight models.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [National Security Presidential Memorandum NSPM 19, The White House](https://www.whitehouse.gov/presidential-actions/2026/12/national-security-presidential-memorandum-nspm-19/)

Reference architecture: [https://codeatoms.ai/wayside-detector-trending-rail-us/](https://codeatoms.ai/wayside-detector-trending-rail-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)
