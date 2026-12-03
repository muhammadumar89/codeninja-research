---
{
 "title": "Ransomware at a Water Plant: AI That Sees Every Device on the Network",
 "subtitle": "Ransomware reached a US water plant from a machine nobody watched. An AI the utility owns can map every device on the plant's network, learn what normal looks like and put every case in front of a named analyst.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-12-02",
 "cover_photo": "aeration-tank.jpg",
 "cover_position": "center",
 "cover_line": "Industrial AI that sees every device on a water plant's network and hands each case to a named analyst.",
 "cover_credit": "Photo by Tom Fisk on Pexels (https://www.pexels.com/photo/5092287/), Pexels License",
 "tags": [
  "Industrial AI",
  "OT Security",
  "Water",
  "Sovereign AI"
 ],
 "audience": "For water and power utility leaders who answer for operational technology security, their OT security analysts and compliance leads, and the network and platform engineers who would build an owned AI that watches the plant's network from inside.",
 "description": "Ransomware hit a US water plant from a machine nobody watched. How an owned AI maps every device on the plant network and flags what is not normal.",
 "youtube_id": "YAuPpSL8DXg",
 "video_url": "https://www.youtube.com/watch?v=YAuPpSL8DXg",
 "source_url": "https://securityaffairs.com/204166/cyber-crime/booba-ransomware-attack-on-water-plant-reveals-monitoring-blind-spot.html",
 "design_url": "https://codeatoms.ai/ot-security-cip-evidence-us/",
 "cluster": "ot security",
 "owned_keyword": "industrial AI"
}
---

Watch the 90 second video: [Ransomware at a Water Plant](https://www.youtube.com/watch?v=YAuPpSL8DXg)

In November, ransomware hit a water treatment plant on the US East Coast.
From the plant, it spread into the network of the town that runs it.

Water kept flowing this time.

In July, an attack disrupted water systems in more than 30 Minnesota communities.
Across the country, some attacks have forced operators onto manual controls or into boil water notices.

## How it is done today

A plant like this is usually watched by outside security providers.

Here the network was split between two of them.
One watched the town's office systems. Another looked after the plant.

Each saw only its part.

The responding team learned how the network was split only after the call came in.

## Why it is hard

The encryption ran from a machine the responding team could not see.
It had none of their software on it.

To stop the spread, they cut off 40 workstations and eight servers at once.
They saved 45 machines. Three were already lost.

No one held the whole picture of the plant's network.

That is the hard part.
A plant has pumps, valves, controllers, sensors, office computers and remote links, added over decades by different people.
No single list of them exists, and no one knows what normal traffic between them looks like.

For example, imagine a building with two night guards.
Each watches the cameras on one floor.
A thief walks up the stairwell between them, and neither guard ever sees it.

## This is work AI can do.

It can see every device on the plant's network, learn what normal looks like, and flag what is not.

![Network cables plugged into a switch: every port is a device the plant has to know about.](figures/network-ports.jpg)

## What the utility needs

For that, the utility needs its own AI on its own network.

It reads one way out of the control systems.
It never writes back into them.

It keeps one map of the plant: every device, which network it sits on, what it talks to, which sensor watches it, and which known weaknesses it carries.

When a device does something it has never done, the AI opens a case.
It pulls the traffic, the alerts and the history into one place and drafts what it thinks happened.

A named analyst decides every case.
The AI drafts. The analyst confirms, closes or escalates it.

Every decision becomes a lesson the next case starts from.

## Why own it, not rent it

Owning it matters for two reasons.

A map of every device in a water plant is the last thing that should leave its walls.

And a better model ships every few months.
An AI you rent learns for its vendor. One you own learns for you.

If the AI is yours, you swap the model and keep everything it learned about your plant.

So the system runs inside the utility, air gapped where it needs to be, on open weight models and software it owns.

## The reference architecture

We published a design for this work at a utility in the United States.
It is an open [reference architecture for OT security monitoring and NERC CIP evidence](https://codeatoms.ai/ot-security-cip-evidence-us/), written for a power utility's control networks. A water utility's network asks the same questions.

In short:

- **Sources.** Ten source systems, including the security event system, an OT detection tool, an IT monitoring platform, the energy management system and the substation data platform, joined through two adapter families. All read only and one way out of the control networks.
- **Object model.** Fourteen kinds of object and fourteen links, with the OT asset at the centre: sites, assets, network sensors, alerts, cases, weaknesses, detection rules, threat reports, captured traffic and audit evidence.
- **Models.** GLM 5.2, an open weight reasoning model, and Qwen3 Embedding 0.6B for search, both self hosted. Detection stays in the sensors the utility already buys.
- **Compute.** One server of eight GPUs in the utility's own data center. Nothing writes into a protected network, and no data leaves the operator.
- **Cost.** About 510,000 US dollars to own the reasoning server for three years, about four fifths of the deepest three year cloud commitment for the same cards.
- **Who approves.** Every triage, case and accepted risk carries a named OT security analyst. Agents draft, the analyst decides.

The design, its object model and its model register are free to reuse under CC BY 4.0.

## The close

Attacks on American water systems keep coming, and most of those systems serve small towns.

A utility that owns its AI sees every device on its own network, keeps that map inside its walls, and puts every case in front of a named analyst.

That is how the next machine nobody watched gets seen.

That is what [industrial AI](https://codeatoms.ai/industrial-ai/) is for.

Source: [Booba ransomware attack on water plant reveals monitoring blind spot, Security Affairs](https://securityaffairs.com/204166/cyber-crime/booba-ransomware-attack-on-water-plant-reveals-monitoring-blind-spot.html)

Reference architecture: [https://codeatoms.ai/ot-security-cip-evidence-us/](https://codeatoms.ai/ot-security-cip-evidence-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)
