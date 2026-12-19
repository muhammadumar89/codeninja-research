---
{
 "title": "Uranium Mine Cyberattack: Why Backups Are Not Enough for OT Security",
 "subtitle": "On Nov 20, a cyber attack hit the control systems of a uranium mine in Wyoming, and the operator shut the whole mine down. A backup brings the software back, not what the mine learned. An AI the mine owns keeps every well, pump and command on one ontology, remembers every attempt, and a named engineer approves every change.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-12-15",
 "cover_photo": "mineral-plant-conveyors-aerial.jpg",
 "cover_position": "center",
 "cover_line": "Physical AI that keeps every well, pump and command of a mine on one map and remembers every attempt, with a named engineer approving every change.",
 "cover_credit": "Photo by Volker Braun on Pexels (https://www.pexels.com/photo/32507735/), Pexels License",
 "tags": [
  "Physical AI",
  "OT Security",
  "Mining",
  "Sovereign AI"
 ],
 "audience": "For mine operations and site leaders who answer for wellfields, plants and control systems, their OT security and control engineers, and the platform engineers who would build an owned AI that remembers every attack from inside the mine.",
 "description": "A cyber attack shut a Wyoming uranium mine. Backups restored the software, not the lessons. How an AI the mine owns remembers every attempt.",
 "youtube_id": "_jWIkVM3wbU",
 "video_url": "https://www.youtube.com/shorts/_jWIkVM3wbU",
 "source_url": "https://announcements.asx.com.au/asxpdf/20261130/pdf/0777cc8n2rjqp7.pdf",
 "design_url": "https://codeatoms.ai/tailings-monitoring-us/",
 "cluster": "ot security",
 "owned_keyword": "physical AI"
}
---

Watch the 90 second video: [Uranium Mine Cyberattack](https://www.youtube.com/shorts/_jWIkVM3wbU)

Are America's mines safe from cyber attacks?

On Nov 20, a cyber attack hit the control systems of the Lance uranium mine near Gillette, Wyoming, and the operator shut the whole mine down to keep its workers safe.

Ten days later the software was back from backups, with four to six more weeks to full operations.

## What happened

The operator restored the software that runs its plant and wellfield control systems from its backup systems.

It says nobody was hurt and no plant or equipment was damaged.
The local logic controllers were not compromised.

Wellfield extraction and the ion exchange circuit were set to restart within three to five days.
Then a staged return, verified step by step, over the next four to six weeks.

For a mine, that is the good outcome. And it still means weeks of lost production.

Behind every one of those weeks is a crew, a plant and a supply of uranium that the country is counting on.

## How it is done today

A wellfield mine is a long chain.

Wells pump solution out of the ground. Pipelines carry it to the plant.
The plant pulls the uranium out and sends the water back.

Each part runs its own control system.
The control room watches the alarms. The IT team keeps the backups.

When an attack hits, the plan is to shut down safely, restore from backup, and restart one stage at a time.

## Why it is hard

A backup brings the software back, not what the mine learned from the attack.

The restored system is the same system that was attacked.
It does not know which well, which pump or which screen the attacker reached first.

That knowledge lives in the forensic report, the alarm logs and the heads of the engineers who were there.
Systems that never shared a key.

For example, imagine a house that was broken into.
You replace the broken lock with the exact same lock from the hardware store.
The door works again. But the house has no memory of how the thief got in, so the next one tries the same window.

## This is work AI can do.

It can hold the whole mine in one picture, check every command against what the mine is physically doing, and remember every attempt.

![Benches and haul roads of a mine seen from above, trucks and a loader on the road: every well, pump and command at a mine is something an attacker can try to reach.](figures/open-pit-benches-haul-roads.jpg)

## What the mine needs

An AI the mine owns keeps every well, pump and command on one ontology.

That means one map of the mine: every well, pump, pipeline, controller and screen, every person who can issue a command, and how they connect.

It remembers every attempt, so the next command that does not fit is caught sooner.
A pump told to speed up with no flow change behind it, or a well opened at a time no plan explains, stands out at once.

So when the mine restores from backup, the software comes back and the lessons stay.

The AI never writes to a controller. It reads, it explains, it drafts.
And a named engineer approves every change.

## Why own it, not rent it

That map of every weak point stays inside the mine.

A list of every well, every pump and every way in is the last file a mine should send to someone else's cloud.
So it runs on the mine's own hardware, air gapped where it needs to be, on open weight models.

An AI you rent learns for its vendor. One you own learns for you.

When a better open weight model ships, it swaps in and the memory stays,
with every lesson it learned about your mine.

## The reference architecture

The video links the open CodeNinja Atoms [reference architecture for tailings storage facility monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/).

It was designed for a mine's tailings facility. It shares the pattern every mine needs: every instrument and reading on one map, read only, every confirmed pattern kept as memory, a named engineer deciding.

In short:

- **Sources.** Eight systems, all read only, through two adapter families, from the instrument historian to the daily inspection app. The existing alarm path keeps firing untouched.
- **Object model.** 15 typed objects with 12 typed links, from the embankment section and instrument to the reading, the trigger, the response draft and the engineer of record.
- **Models.** Four open weight models, all self hosted under Apache 2.0 licenses: a 117 billion parameter reasoning model for the agents, two forecasting models that screen readings and build trend baselines, and an embedding model for search.
- **Compute.** Edge units at the logger network and one node of eight 80 GB cards in the site server room. The hardware stays in the United States.
- **Cost.** About 456,000 US dollars to own the node for three years. The deepest three year cloud commitment for the same eight cards runs to about 544,000, and about 1.45 million on demand.
- **Who approves.** The tailings engineer confirms every pattern, the responsible facility engineer approves every response, and the engineer of record approves every regulator submission. The agents draft, people decide.

The design, its object model and its model register are free to reuse under CC BY 4.0.

Related: [mining cybersecurity](https://codeatoms.ai/mining-cybersecurity/), [tailings monitoring](https://codeatoms.ai/tailings-monitoring/) and [critical infrastructure cybersecurity](https://codeatoms.ai/critical-infrastructure-cybersecurity/).

## The close

On Nov 20, an attack shut a uranium mine. Ten days later, backups brought the software back.

A mine that owns its AI knows every well, every pump and every command, remembers every attempt, keeps that map inside its own walls, and puts every change in front of a named engineer.

Secure the physical world on AI you own, air gapped where it needs to be, on open weight models.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [Peninsula Energy, ASX announcement on restoring Lance operations after the cyber security incident, 30 November 2026](https://announcements.asx.com.au/asxpdf/20261130/pdf/0777cc8n2rjqp7.pdf)

Reference architecture: [https://codeatoms.ai/tailings-monitoring-us/](https://codeatoms.ai/tailings-monitoring-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)

A design for a mine of the same shape, an in situ recovery uranium mine in the United States: [Sovereign AI reference architectures for wellfield control and defense](https://codeatoms.ai/in-situ-recovery-uranium-us/).

The wellfields of a mine like this on one owned model: [ISR uranium mining on AI you own](https://codeatoms.ai/isr-uranium-mining/).
