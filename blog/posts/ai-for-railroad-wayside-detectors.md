---
{
 "title": "AI for Railroad Wayside Detectors: Catch Overheating Bearings Early",
 "subtitle": "In East Palestine, three detectors saw one bearing heating up and only the last raised the alarm. An AI the railroad owns follows each bearing across every detector, and a person decides every set out.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-12-09",
 "cover_photo": "freight-train-desert.jpg",
 "cover_position": "center",
 "cover_line": "Physical AI that follows every bearing across every trackside detector and ranks the cars to pull, with a person deciding every set out.",
 "cover_credit": "Photo by RDNE Stock project on Pexels (https://www.pexels.com/photo/7895390/), Pexels License",
 "tags": [
  "Physical AI",
  "Rail",
  "Predictive Maintenance",
  "Sovereign AI"
 ],
 "audience": "For freight railroad mechanical and track leaders who answer for every car that rolls through a town, their reliability and maintenance engineers, and the data and platform engineers who would build an owned AI that trends every wayside detector reading inside the railroad.",
 "description": "One overheated bearing derailed 38 cars in East Palestine. How an AI the railroad owns trends every wayside detector and flags bearings early.",
 "youtube_id": "UATm_8z2X3c",
 "video_url": "https://www.youtube.com/shorts/UATm_8z2X3c",
 "source_url": "https://www.pbcommercial.com/14-union-pacific-railcars-derail-near-humphrey/",
 "design_url": "https://codeatoms.ai/wayside-detector-trending-rail-us/",
 "cluster": "supply chain and logistics",
 "owned_keyword": "physical AI"
}
---

Watch the 90 second video: [AI for Railroad Wayside Detectors](https://www.youtube.com/shorts/UATm_8z2X3c)

Freight trains carry chemicals through small towns.

In East Palestine, Ohio, one overheated bearing derailed 38 cars, 11 with hazardous materials.

On Nov 18, 14 Union Pacific cars left the track in Arkansas.
It happened at about 2:30 in the morning, two miles southwest of Humphrey.

No one was hurt and nothing spilled.
The cause is under investigation.

## How it is done today

Today, trackside detectors read every passing axle.

An alarm sounds only when a single reading crosses a set line.

So warnings can come late.
In Ohio, three detectors saw that bearing heating up. Only the last raised the alarm.

## Why it is hard

Each reading is judged alone, apart from the work orders and car records.

No one system joins them.

The detector knows a temperature.
The maintenance system knows what was fixed.
The car records know which bearing sits on which axle.

For example, imagine a nurse who takes your temperature every hour but throws away each reading after she looks at it.
She only calls the doctor when one number crosses the line.
She never sees that you were climbing all night.

That is how most bearings are watched today.

## This is work AI can do.

It follows each bearing across every detector and flags those heating up early.

![Rail, tie plates and ballast: the stretch of track where a wayside detector reads every passing axle.](figures/rail-ties-ballast.jpg)

## What the railroad needs

For that, each railroad needs its own AI over its own fleet.

It reads every detector reading and keys it to the serialized bearing and wheelset it came from.

It keeps one map of the fleet: every car, every axle, every bearing, every work order and every reading the detectors took as that car rolled past.

It watches the trend, not the single number.

It ranks the cars to pull. A person decides every set out.

The stop alarm to the dispatcher stays exactly as it is.
The AI advises. It touches no signal and no train control.

Every bearing pulled, and what was found inside it, becomes a lesson the next ranking starts from.

## Why own it, not rent it

Owning that AI matters for two reasons.

Fleet records are sensitive, and the rules that pull a car should be code it can test.

And an AI you rent learns for its vendor.
An AI you own learns for you, and every bearing pulled sharpens the next call.

A better model ships every few months.
If the AI is yours, you swap the model in and keep every lesson it learned about your fleet.

So it runs inside the railroad, air gapped where it needs to be, on American open weight models and software it owns.

## The reference architecture

We published a design for exactly this work.
It is an open [reference architecture for wayside detector trending at a freight railroad in the United States](https://codeatoms.ai/wayside-detector-trending-rail-us/), written for the chief mechanical officer and the track leads. The railroad is described by class, never by name.

In short:

- **Sources.** Five named systems, all read only: the wayside detector network of 29 detectors (22 hot box and hot wheel detectors, 4 wheel impact load detectors, 2 acoustic bearing detectors and 1 automated wheel profile system), the maintenance system, the industry car registry and interchange services, the dispatcher advisory channel and the contractor track geometry and rail flaw reports.
- **Object model.** 14 typed objects with 13 typed links, from the freight car, locomotive, serialized axle bearing, wheelset and traction motor through the detector reading and the trend flag to the work order and the interchange record.
- **Models.** An American open weight language model for the ranked queue, an open time series model that forecasts each axle's trend with no training run, and open vision models at a new four camera yard entry portal. All Apache 2.0 licensed and self hosted.
- **Compute.** At the portal, a small edge box, so only detections and short evidence frames cross a cellular link that drops for hours. Centrally, one 141 GB GPU class card in one node in the railroad's own data center, holding the 65.2 GB model with room to spare.
- **Cost.** About 54,000 US dollars to own the central card for three years, a range of 52,000 to 57,000. Renting the smallest cloud instance that holds one such card runs to about 625,000 on the deepest three year commitment, and about 1.66 million on demand.
- **Who approves.** The system advises and never acts. A named person decides every set out and every slow order.

The design, its object model and its model register are free to reuse under CC BY 4.0.

## The close

In Ohio the warning was there, at three detectors, before the alarm.
No one system held those readings side by side.

A railroad that owns its AI follows every bearing across every detector, keeps its fleet records inside its walls, and puts a ranked list of cars in front of a person who decides.

That is how the next hot bearing comes off the train in a yard, not in a town.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [14 Union Pacific railcars derail near Humphrey, Pine Bluff Commercial](https://www.pbcommercial.com/14-union-pacific-railcars-derail-near-humphrey/)

Reference architecture: [https://codeatoms.ai/wayside-detector-trending-rail-us/](https://codeatoms.ai/wayside-detector-trending-rail-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)

A sibling design for a regional freight railroad: [Sovereign AI reference architectures for wayside bearing watch](https://codeatoms.ai/wayside-bearing-watch-us/).
