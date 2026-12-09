---
{
 "title": "Grain Bin Safety: AI That Locks the Auger While a Farmer Is Inside",
 "subtitle": "Two farmers died inside grain bins on the same day in December. An AI the farm owns can read every bin's sensors before anyone climbs in, and hold the unloading auger locked while a person is inside.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-12-08",
 "cover_photo": "grain-bins-winter.jpg",
 "cover_position": "center",
 "cover_line": "Physical AI that reads every grain bin before anyone climbs in and keeps the auger locked while a person is inside.",
 "cover_credit": "Photo by Deneen L Treble on Pexels (https://www.pexels.com/photo/11248975/), Pexels License",
 "tags": [
  "Physical AI",
  "Agriculture",
  "Farm Safety",
  "Sovereign AI"
 ],
 "audience": "For farm owners and grain operation managers who answer for the people who work their bins, their safety leads, and the engineers who would build an owned AI that watches the bins and the auger controls from inside the farm.",
 "description": "Two US farmers died inside grain bins on Dec 1. How an AI the farm owns reads every bin and holds the auger locked while a person is inside.",
 "youtube_id": "JSC52q9T5DM",
 "video_url": "https://www.youtube.com/shorts/JSC52q9T5DM",
 "source_url": "https://www.feedandgrain.com/safety/worker-safety/news/16579920/wisconsin-man-dies-in-grain-bin-entrapment",
 "design_url": "https://codeatoms.ai/vegetation-mapping-lidar-us/",
 "cluster": "agriculture",
 "owned_keyword": "physical AI"
}
---

Watch the 90 second video: [Grain Bin Safety](https://www.youtube.com/shorts/JSC52q9T5DM)

On Dec 1, two farmers died inside grain bins a few hours apart.

One was 76, in Illinois. The other was 74, in Wisconsin.

Rescuers dug through the grain for hours.

In Wisconsin the call came in at 2:38 in the afternoon.
Responders took a large amount of shelled corn out of the bin before they found him beneath it.

He died at the scene.

## How it is done today

A grain bin is a tall steel drum full of corn or beans.

When grain crusts or clogs, someone climbs in to break it loose.

At the bottom, an auger pulls the grain out.
When it runs, the grain flows down, and a person standing on it goes down with it.

So the safety plan is mostly people.
Someone switches the auger off and puts a lock on it.
Someone else stands outside and watches.

## Why it is hard

Every one of those steps depends on a person remembering it, on a cold day, in a rush, often alone.

The farm has no single place that knows which bin someone is in, what the grain inside is doing, and whether the auger under it can start.

For example, imagine a lift in an old building.
The only thing stopping the doors from closing on you is a neighbour promising not to press the button.

That is how most bins are kept safe today.

## This is work AI can do.

It can read every bin's sensors before anyone climbs in, and hold the unloading auger locked while a person is inside.

![Shelled corn: the grain a person stands on inside a bin, and the grain the auger pulls down.](figures/shelled-corn.jpg)

## What the farm needs

For that, the farm needs its own AI on its own network.

It reads the bins: grain level, temperature, moisture, and whether the grain has crusted.

It keeps one map of the farm: every bin, every auger and fan, every sensor, and every person who goes in.

Before anyone enters, it checks that bin and says what it sees.

While a person is inside, it holds the auger under that bin locked.

Nothing restarts until a named person approves it.

Every decision is kept on a permanent record, and every entry becomes a lesson the next one starts from.

## Why own it, not rent it

Owning it matters for two reasons.

The farm's records stay on the farm.
What is in each bin, and when, is the farm's business.

And a better model ships every few months.
An AI you rent learns for its vendor. One you own learns for you.

If the AI is yours, you swap the model and keep everything it learned about your bins.

So it runs on the farm, air gapped where it needs to be, on open weight models and software it owns.

## The reference architecture

We have not yet published a grain bin safety design.
The nearest one is our open [reference architecture for vegetation mapping at an agriculture operator in the United States](https://codeatoms.ai/vegetation-mapping-lidar-us/).

It shows the pattern a farm starts from: one model of the site, owned by the operator, joined from the records it already has.

In short:

- **Sources.** Four named sources joined through two adapter families.
- **Object model.** Sixteen typed objects with the flight mission at the centre: the site, its units, the sensor systems, the products they deliver and the people who accept them. A bin safety system adds the bin, the auger, the sensor and the entry as its objects.
- **Models.** None served. The analysis stays with the operator's own analysts.
- **Compute.** Nothing runs in a cloud the operator does not control. The object model lives in the operator's own mapping system.
- **Cost.** No compute to price. The work is priced against the operator's own task table.
- **Who approves.** The operator's project manager accepts each deliverable against its accuracy report.

The design, its object model and its model register are free to reuse under CC BY 4.0.

## The close

Two farmers died on the same day this month, doing work farmers do every winter.

A farm that owns its AI knows which bin a person is in, what the grain inside is doing, and keeps the auger under them locked until a named person says it can run.

That is how the next farmer climbs back out.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [Wisconsin man dies in grain bin entrapment, Feed & Grain](https://www.feedandgrain.com/safety/worker-safety/news/16579920/wisconsin-man-dies-in-grain-bin-entrapment)

Reference architecture: [https://codeatoms.ai/vegetation-mapping-lidar-us/](https://codeatoms.ai/vegetation-mapping-lidar-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)
