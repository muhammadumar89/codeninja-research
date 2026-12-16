---
{
 "title": "Farm Equipment Cybersecurity: Can Machine Makers See What an Intruder Touched?",
 "subtitle": "On Nov 15, AGCO detected unauthorized access to the business and manufacturing systems of PTx, its precision farming unit. An AI the maker owns puts every machine, account and command on one ontology, flags a login or command no order explains, and a named engineer approves every action.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-12-14",
 "cover_photo": "red-harrow-plowed-field.jpg",
 "cover_position": "center",
 "cover_line": "Physical AI that puts every machine, account and command of a farm machine maker on one map, with a named engineer approving every action.",
 "cover_credit": "Photo by Sergej ***** on Pexels (https://www.pexels.com/photo/33557002/), Pexels License",
 "tags": [
  "Physical AI",
  "OT Security",
  "Agriculture",
  "Sovereign AI"
 ],
 "audience": "For manufacturing, product security and operations leaders at farm machine makers who answer for plants, orders and connected machines, their OT security engineers, and the platform engineers who would build an owned AI that sees what every account touched from inside the maker.",
 "description": "AGCO says the full scope of the PTx intrusion is not yet known. How an AI the maker owns shows what an intruder touched, with a named engineer approving.",
 "youtube_id": "Ak1lB9HjlD0",
 "video_url": "https://www.youtube.com/shorts/Ak1lB9HjlD0",
 "source_url": "https://www.sec.gov/Archives/edgar/data/880266/000110465926135257/agco-20261206x8k.htm",
 "design_url": "https://codeatoms.ai/ot-security-cip-evidence-us/",
 "cluster": "ot security",
 "owned_keyword": "physical AI"
}
---

Watch the 90 second video: [Farm Equipment Cybersecurity](https://www.youtube.com/shorts/Ak1lB9HjlD0)

Are America's farm machine makers safe from cyber attacks?

On Nov 15, AGCO detected unauthorized access to the business and manufacturing systems of PTx, its precision farming unit.
Some facilities went offline and customer orders are delayed.

Three weeks later, AGCO told the SEC the full scope was still not known, because machines, orders and access logs sit in separate systems.

## What happened

It says operations at certain PTx facilities are temporarily unavailable, and its ability to fill certain PTx orders is impacted.
It expects a material impact on its results for the fourth quarter and the full year 2026.

It believes the threat is contained within PTx, with no evidence that PTx products in the market were affected.

And still, three weeks in, the full scope, nature and impact are not yet known.

For a machine maker, that last line is the whole story.

Behind every one of those systems is a precision farming kit that a farmer is waiting on before the next season.

## How it is done today

A precision farming business is a long chain.

Plants build the hardware. Order systems track what each dealer and farmer bought.
Software goes out to machines in the field.

The IT team keeps the access logs.
The plant keeps its own controllers and records.
The order team sees the backlog.

When an intruder gets in, each team searches its own system, and someone stitches the answers together by hand.

## Why it is hard

The real question is what the intruder touched.
Which accounts, which machines, which orders, which commands.

A login in the access log does not say which production line it reached, or which order it could change.
That answer is spread across the access logs, the plant systems and the order records, systems that never shared a key.

For example, imagine a hospital where the door logs, the pharmacy records and the patient charts each sit in a different building.
Someone walks in at night. Each building knows who passed its own door.
None knows which medicine was touched, or which patient it was meant for.

That is why three weeks can pass and the scope is still not known.

## This is work AI can do.

It can hold the whole business in one picture, check every login and command against the work that should explain it, and remember every attempt.

![Frame, tine and packer rings of a tillage implement caked in soil: every machine a maker builds and ships is tied to an order, an account and a command.](figures/tillage-implement-detail.jpg)

## What the maker needs

An AI the maker owns puts every machine, account and command on one ontology.

That means one map of the business: every plant, every production line, every controller, every machine shipped, every order, every account that can issue a command, and how they connect.

It flags a login or command no order explains.
An account that reaches a production line with no work order behind it, or a change pushed to machines no dealer asked for, stands out at once.

So when something does go wrong, what the intruder touched is read from one map instead of stitched together by hand.

It keeps every attempt, so the next one is caught faster.

The AI never acts on its own. It reads, it explains, it drafts.
And a named engineer approves every action.

## Why own it, not rent it

That map stays inside the maker.

A list of every machine, every account and every way in is the last file a maker should send to someone else's cloud.
So it runs on the maker's own hardware, air gapped where it needs to be, on open weight models.

An AI you rent learns for its vendor. One you own learns for you.

When a better open weight model ships, it swaps in and the memory stays,
with every lesson it learned about your business.

## The reference architecture

The video links the open CodeNinja Atoms [reference architecture for OT security monitoring and NERC CIP evidence at a utility in the United States](https://codeatoms.ai/ot-security-cip-evidence-us/).

It was designed for a utility. It shares the pattern a machine maker needs: every device on the control networks on one map, abnormal behaviour flagged, read only, a named person deciding.

In short:

- **Sources.** 10 source systems, all read only and one way out of the control networks through 2 adapter families, from the security event system and an OT detection tool to the substation data platform.
- **Object model.** 14 typed objects with 14 typed links, with the OT asset at the center, from the substation and network sensor to the anomaly alert, the investigation case and the OT security analyst.
- **Models.** Two open weight models, both self hosted: a frontier class reasoning model under an MIT license, and an embedding model for search.
- **Compute.** One node of eight 141 GB cards in the operator's own data center. Nothing writes into a control network, and no data leaves the operator.
- **Cost.** About 510,000 US dollars to own the reasoning node for three years. The deepest three year cloud commitment for the same server runs to about 630,000, and about 1.66 million on demand.
- **Who approves.** Every triage, case and risk acceptance carries a named OT security analyst. The agents draft, the analyst decides.

The design and its object model are free to reuse under CC BY 4.0.

Related: [critical infrastructure cybersecurity](https://codeatoms.ai/critical-infrastructure-cybersecurity/) and [OT incident response](https://codeatoms.ai/ot-incident-response/).

## The close

On Nov 15, an intruder reached the systems behind precision farming machines. Three weeks later, the scope was still not known.

A maker that owns its AI knows every machine, every account and every command, checks each one against the order behind it, keeps that map inside its own walls, and puts every action in front of a named engineer.

Secure the physical world on AI you own, air gapped where it needs to be, on open weight models.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [AGCO Corporation Form 8K, Item 1.05 Material Cybersecurity Incidents, SEC](https://www.sec.gov/Archives/edgar/data/880266/000110465926135257/agco-20261206x8k.htm)

Reference architecture: [https://codeatoms.ai/ot-security-cip-evidence-us/](https://codeatoms.ai/ot-security-cip-evidence-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)

A design for a farm equipment maker in the United States: [Sovereign AI reference architectures for connected machine defense](https://codeatoms.ai/connected-machine-defence-us/).
