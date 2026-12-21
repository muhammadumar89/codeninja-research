---
{
 "title": "Is Your Port Safe From Cyber Attacks? AI That Checks Every Command",
 "subtitle": "A US port says it faces hundreds, sometimes thousands, of hacking attempts a day. An AI the port owns can check every command against what the equipment is physically doing, and a named supervisor approves every action.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-12-09",
 "cover_photo": "port-cranes-silhouette.jpg",
 "cover_position": "center",
 "cover_line": "Physical AI that knows every crane, gate and berth, checks every command against the equipment, and remembers every attempt.",
 "cover_credit": "Photo by ainc T on Pexels (https://www.pexels.com/photo/21826216/), Pexels License",
 "tags": [
  "Physical AI",
  "Maritime and Ports",
  "Cyber Defense",
  "Sovereign AI"
 ],
 "audience": "For port directors and chief information security officers who answer for a port's cranes, gates and berths, their operations and security teams, and the engineers who would build an owned AI that watches every command from inside the port.",
 "description": "A US port faces hundreds, sometimes thousands, of hacking attempts a day. How an owned AI checks every command and a named supervisor approves.",
 "youtube_id": "VxRCwRszEB8",
 "video_url": "https://www.youtube.com/shorts/VxRCwRszEB8",
 "source_url": "https://thehill.com/policy/technology/6235972-us-ports-ai-cyberattacks/",
 "design_url": "https://codeatoms.ai/port-digital-twin-us/",
 "cluster": "maritime and ports",
 "owned_keyword": "physical AI"
}
---

Watch the 90 second video: [Is Your Port Safe From Cyber Attacks?](https://www.youtube.com/shorts/VxRCwRszEB8)

Is your port safe from cyber attacks?

The Port of Corpus Christi says it faces hundreds, sometimes thousands, of hacking attempts a day.

It is the largest passage of oil exports in the United States.

Its chief executive, Kent Britton, put it simply.
They are poking at the port's systems, looking for weak points.
With AI, he said, it will only get more complicated.

Some attackers send messages posing as senior executives, to trick staff into letting them in.

## It is not one port

The Port of Los Angeles, the busiest in the country, said it stopped 120 million attempted attacks on its networks in August.

Its executive director, Gene Seroka, said an attacker only has to get it right one time.

And on Nov 30, CISA warned that attackers now use AI agents to break in faster and at greater scale.

## How it is done today

A port is a city of machines.

Cranes lift the boxes. Gates let the trucks in and out. Berths hold the ships. Pumps, pipes and sensors run behind all of it.

Each of these runs on its own control system, often from a different vendor and a different decade.

The security team watches the networks.
The operators watch the equipment.
Most of the time, they watch from different rooms, on different screens.

## Why it is hard

An attacker does not need to break the crane.
They only need to send the crane one command that looks normal.

A network alarm sees traffic. It does not see whether the crane is loaded, or whether a truck is under it.

For example, imagine a large building where every door has its own guard.
Each guard checks badges. None of them talk to each other.
A stranger who gets past one door can walk the halls, because no one holds the whole building in their head.

That is how most ports are defended today.

## This is work AI can do.

It can hold the whole port in one picture, check every command against what the equipment is physically doing, and remember every attempt.

![A crane on a quay at dusk: every crane, gate and berth is a machine an attacker can try to command.](figures/quay-crane-twilight.jpg)

## What the port needs

A sovereign AI stack the port owns brings every crane, gate and berth onto one ontology.

That means one map of the port: every machine, every control system, every feed, every person who can issue a command, and how they connect.

It checks every command against what the equipment is physically doing.
A crane told to move while it is locked out, or a gate told to open with no truck booked, stands out at once.

It remembers every attempt so the next one is caught faster.

The control systems are read one way. The AI watches; it does not reach back into them.

And a named supervisor approves every action.
The AI drafts the response. The supervisor checks it, signs it or sends it back.

Every signed decision becomes a lesson the next one starts from.

## Why own it, not rent it

Owning it matters for two reasons.

That map of every weak point stays inside the port.
A list of every machine, every gap and every way in is the last thing a port should send to someone else's cloud.

So it runs inside the port, air gapped where it needs to be, on open weight models.

And a better model ships every few months.
An AI you rent learns for its vendor. One you own learns for you.

If the AI is yours, you swap the model and keep every lesson it learned about your port.
How the object model and the record of every shift stay with the port while the model changes: [a port digital twin you own](https://codeatoms.ai/port-digital-twin/#memory).

How long a box waits before it leaves by rail or by truck, and the records that explain the wait: [intermodal dwell time at the port](https://codeatoms.ai/intermodal-dwell-time/).

## The reference architecture

The nearest design we have published is our open [reference architecture for a governed digital twin at a landlord port authority in the United States](https://codeatoms.ai/port-digital-twin-us/).

It builds the one map a port's defense starts from: every asset, feed and record joined into one model the port owns.

In short:

- **Sources.** Eight operational systems, five live sensor feeds and one finance backbone, including the port community system, the GIS estate, AIS vessel tracking, the gate system and environmental sensors.
- **Object model.** Thirteen typed objects and thirteen links, with the berth as the focal object. A cyber defense layer adds the control system, the command and the attempt as its objects.
- **Models.** One self hosted open model, BGE M3, for document retrieval.
- **Compute.** No equipment bought: about 1.1 GB of fp16 weights on the port's existing enterprise virtual machines, inside the continental United States.
- **Cost.** No hardware line to price over three years. The design adds software and integration work to servers the port already runs.
- **Who approves.** The twin shows; pilots, berth planners, engineers and finance staff decide in their own systems, and nothing writes back into a system of record.

The design, its object model and its model register are free to reuse under CC BY 4.0.

## The close

A port defending itself has to get it right every time.
An attacker only has to get it right once.

A port that owns its AI knows every crane, gate and berth, checks every command against the machine it is meant for, and puts every action in front of a named supervisor.

Secure the physical world on AI you own, air gapped where it needs to be, on open weight models.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [US ports face onslaught of cyber attacks, The Hill](https://thehill.com/policy/technology/6235972-us-ports-ai-cyberattacks/)

Reference architecture: [https://codeatoms.ai/port-digital-twin-us/](https://codeatoms.ai/port-digital-twin-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)
