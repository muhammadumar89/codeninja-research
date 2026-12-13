---
{
 "title": "Pipeline Cybersecurity: Can Pipelines Keep Up With AI Driven Cyber Attacks?",
 "subtitle": "On Dec 5, the FBI warned that attackers use AI tools to automate break ins across critical infrastructure. An AI the operator owns puts every compressor, valve and command on one map, checks each command against the pressure and flow it should cause, and a named controller approves anything that moves a valve.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-12-12",
 "cover_photo": "yellow-gas-pipes-sky.jpg",
 "cover_position": "center",
 "cover_line": "Physical AI that keeps every compressor, valve and command of a gas pipeline on one map, with a named controller approving anything that moves a valve.",
 "cover_credit": "Photo by Mumtaz Niazi on Pexels (https://www.pexels.com/photo/36794533/), Pexels License",
 "tags": [
  "Physical AI",
  "OT Security",
  "Oil and Gas",
  "Sovereign AI"
 ],
 "audience": "For pipeline operations and integrity leaders who answer for compressor stations, valves and gas control, their pipeline controllers and OT security engineers, and the platform engineers who would build an owned AI that checks every command from inside the operator.",
 "description": "The FBI warns AI tools now automate break ins. How an AI the pipeline operator owns checks every command and a named controller approves each valve move.",
 "youtube_id": "6oYxClLMg-0",
 "video_url": "https://www.youtube.com/shorts/6oYxClLMg-0",
 "source_url": "https://www.ic3.gov/PSA/2026/PSA261205",
 "design_url": "https://codeatoms.ai/pipeline-integrity-gas-transmission-us/",
 "cluster": "ot security",
 "owned_keyword": "physical AI"
}
---

Watch the 90 second video: [Pipeline Cybersecurity](https://www.youtube.com/shorts/6oYxClLMg-0)

Are America's pipelines safe from cyber attacks?

On Dec 5, the FBI warned that attackers use AI tools to automate break ins across critical infrastructure.

One tool, ARTEX, took some intrusions from first probe to privileged access in under three hours.

## What happened

The FBI says these campaigns have run since at least October 2026, across several critical infrastructure sectors.

The tools scan, guess passwords and retry failed requests faster than any person can,
chaining small mistakes until they hold an administrator's keys.

So the FBI asks for two things.
Containment that runs on its own, at machine speed.
And no internal AI that reads outside data may change a system setting without a person checking it first.

For a gas pipeline, that second rule is the whole story.

Behind every login is a compressor, a valve and the pressure in a line that runs past homes and schools.

## How it is done today

A transmission pipeline is a long chain of stations.

Compressor stations push the gas. Meter stations count it. Valves open and close the segments between them.

Each station runs its own controllers, often from a different vendor and a different decade.
The control center sees alarms. The security team watches the network.

When something looks wrong, a controller reads the alarm, calls the field, and decides.

## Why it is hard

Three hours is less than one shift.

An attacker that moves at machine speed can be inside before anyone has finished reading the first alarm.

And the hardest part is not seeing the attack.
It is knowing whether a command is real.

A valve told to close looks the same on the wire whether a controller sent it or an attacker did.
The only test is physics: did the pressure and flow do what that command should cause?

That answer is spread across the historian, the alarm stream and the maintenance records, systems that never shared a key.

For example, imagine a bank that checks every payment against your balance and your habits.
A transfer you would never make stands out at once, however perfect the signature looks.

A pipeline needs that same check for every command. Most do not have one.

## This is work AI can do.

It can hold the whole pipeline in one picture, check every command against what the gas is physically doing, and remember every attempt.

![Rows of large welded steel pipe sections: every segment between two valves is something an attacker can try to command.](figures/steel-line-pipe-sections.jpg)

## What the operator needs

An AI the operator owns puts every compressor, valve and command on one ontology.

That means one map of the pipeline: every station, every segment, every compressor unit, every alarm, every person who can issue a command, and how they connect.

It checks each command against the pressure and flow it should cause.
A valve that closes while the pressure downstream says it is open, or a compressor told to speed up with no demand behind it, stands out at once.

It keeps every attempt in memory, so the next one is caught faster.

The AI never writes to a field device. It reads, it explains, it drafts.
And a named controller approves anything that moves a valve.

## Why own it, not rent it

That map stays inside the operator.

A list of every valve, every station and every way in is the last file a pipeline should send to someone else's cloud.
So it runs on the operator's own hardware, air gapped where it needs to be, on open weight models.

An AI you rent learns for its vendor. One you own learns for you.

When a better open weight model ships, it swaps in and the memory stays,
with every lesson it learned about your pipeline.

## The reference architecture

The video links the open CodeNinja Atoms [reference architecture for pipeline integrity at a natural gas transmission operator in the United States](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/).

In short:

- **Sources.** Four systems, all read only: the historian, the alarm and event stream, the maintenance system and the identity directory. Nothing ever addresses a field device.
- **Object model.** 14 typed objects with 13 typed links, from the compressor station, meter station, pipeline segment and compressor unit to the alarm, the leak event, the work order and the pipeline controller.
- **Models.** Four open weight models, all self hosted: a 675 billion parameter model for the control room assistant, a forecasting model that spots telemetry drifting, a vision model for station cameras, and an embedding model for search.
- **Compute.** Small edge modules at each station, in 7W to 60W envelopes inside hazardous area enclosures, and one node of eight 141 GB cards in the gas control center.
- **Cost.** About 465,000 US dollars to own the control center node for three years. The deepest three year cloud commitment for the same class runs to about 625,000, and about 1.66 million on demand.
- **Who approves.** The system never writes to a field device, and shutdown stays with the certified control paths. A hardware one way diode is the only way out of each station. A named controller confirms or clears every leak event.

The design, its object model and its model register are free to reuse under CC BY 4.0.

## The close

On Dec 5, the FBI said attackers now move at machine speed.

A pipeline that owns its AI knows every compressor, every valve and every command, checks each one against the physics, keeps that map inside its own walls, and puts every valve move in front of a named controller.

Secure the physical world on AI you own, air gapped where it needs to be, on open weight models.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector, FBI IC3](https://www.ic3.gov/PSA/2026/PSA261205)

Reference architecture: [https://codeatoms.ai/pipeline-integrity-gas-transmission-us/](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)
