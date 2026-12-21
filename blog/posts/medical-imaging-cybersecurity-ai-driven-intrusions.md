---
{
 "title": "Medical Imaging Cybersecurity: When AI Driven Intrusions Reach the Imaging Center",
 "subtitle": "On Dec 11, RadNet told the SEC it faces a rise in AI driven intrusion attempts, after three cyber incidents since October. An AI the imaging center owns puts every scanner, server, login and order on one ontology, checks every request against what the scanners are actually doing, and a named radiology manager approves every action.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-12-16",
 "cover_photo": "ct-scanner-empty-table.jpg",
 "cover_position": "center",
 "cover_line": "Physical AI that puts every scanner, server, login and order of an imaging center on one map, with a named radiology manager approving every action.",
 "cover_credit": "Photo by Donate on Pexels (https://www.pexels.com/photo/13176357/), Pexels License",
 "tags": [
  "Physical AI",
  "OT Security",
  "Healthcare",
  "Sovereign AI"
 ],
 "audience": "For imaging center operations leaders and radiology managers who answer for scanners, schedules and patient data, their IT and security engineers, and the platform engineers who would build an owned AI that tells a fault from an attack from inside the center.",
 "description": "RadNet reported three cyber incidents since October. How an AI the imaging center owns tells a fault from an attack, with a named manager approving.",
 "youtube_id": "wO5eoYgcbUo",
 "video_url": "https://www.youtube.com/shorts/wO5eoYgcbUo",
 "source_url": "https://www.sec.gov/Archives/edgar/data/790526/000168316826009451/radnet_8k.htm",
 "design_url": "https://codeatoms.ai/hospital-imaging-defence-us/",
 "cluster": "ot security",
 "owned_keyword": "physical AI"
}
---

Watch the 90 second video: [Medical Imaging Cybersecurity](https://www.youtube.com/shorts/wO5eoYgcbUo)

Are America's imaging centers safe from AI driven attacks?

On Dec 11, RadNet, the largest US provider of diagnostic imaging with 439 sites, told the SEC it faces a rise in AI driven intrusion attempts.

It reported three cyber incidents since October.
In December one forced services offline and interrupted clinical work at some of its own centers.

## What happened

In October, an old flaw in imaging software was used to reach the data of one customer of its software unit.

In November, a server that moves imaging data between systems was hit.
It was isolated and exposed logins were suspended.

In December, the attack reached the unit's cloud environment.
To contain it, environments were isolated and some services were taken offline.

The company says patient data may have been exposed, and the investigation is still going.

Behind every one of those services is a patient on a table, waiting for a scan a doctor needs to read today.

## How it is done today

An imaging center is a long chain.

A doctor orders a scan. The schedule books the patient.
The scanner takes the images. A server sends them on.
A radiologist reads them.

Each part is watched in its own system.
The scanner team sees the scanners. IT sees the servers and logins.
The cloud tools have their own dashboards.

## Why it is hard

When scanners, schedules and cloud tools are watched in separate systems, no one can quickly tell a fault from an attack.

A scanner that stops sending images could be a broken cable or an intruder.
A login at midnight could be a radiologist catching up, or a stolen password.

For example, imagine a hospital pharmacy where the door log, the stock count and the prescriptions each live in a different building.
A box of medicine goes missing.
No one knows if it was a counting mistake or a theft.

## This is work AI can do.

It can hold the whole center in one picture, check every request against what the machines are really doing, and remember every attempt.

![A brain MRI on a radiologist's reading screen: every image a scanner takes travels through servers, logins and orders before a doctor reads it.](figures/brain-mri-reading-screen.jpg)

## What the imaging center needs

An AI the imaging center owns puts every scanner, server, login and order on one ontology and checks every request against what the scanners are actually doing.

That means one map of the center: every scanner, every server that moves images, every account, every order and schedule slot, and how they connect.

A request to pull a stack of studies with no order behind it, or a login reaching a scanner that has no patient booked, stands out at once.

The AI never acts on its own. It reads, it explains, it drafts.
And a named radiology manager approves every action.

## Why own it, not rent it

That map of every weak point stays inside the center.

A list of every scanner, every server and every way in is the last file an imaging center should send to someone else's cloud.
So it runs on the center's own hardware, air gapped where it needs to be, on open weight models.

An AI you rent learns for its vendor. One you own learns for you.

When a better open weight model ships, it swaps in and the memory stays,
with every lesson it learned about your center.

## The reference architecture

The video links the open CodeNinja Atoms [reference architecture for connected machine defense at a farm equipment maker in the United States](https://codeatoms.ai/connected-machine-defence-us/).

It was designed for a farm equipment maker. An imaging center would use the same pattern: every machine, account and command on one map, read only, every outside command held for a named person's yes.

In short:

- **Sources.** Ten sources read in place through three adapter families, all read only, from the ERP to the remote access gateway.
- **Object model.** 15 typed objects with 12 typed links, from the plant and the connected machine to the order, the account, the remote session, the machine command and the named approver.
- **Models.** Three open weight models, all self hosted on one node: a frontier class reasoning model, and two smaller United States origin models under Apache 2.0 licenses.
- **Compute.** One node of eight 80 GB cards in the operator's own data center in the United States, with no cloud service in the path.
- **Cost.** About 477,000 US dollars to own the node for three years. The deepest three year cloud commitment for the same eight cards runs to about 544,000, and about 1.45 million on demand.
- **Who approves.** Five named approval roles clear every held command in one queue. The gate watches for ninety days before it enforces. The agents draft, people decide.

The design, its object model and its model register are free to reuse under CC BY 4.0.

Related: [critical infrastructure cybersecurity](https://codeatoms.ai/critical-infrastructure-cybersecurity/) and [OT incident response](https://codeatoms.ai/ot-incident-response/).

## The close

On Dec 11, the largest US provider of diagnostic imaging told the SEC that AI driven intrusions are rising.

An imaging center that owns its AI knows every scanner, every server, every login and every order, checks each request against what the scanners are doing, keeps that map inside its own walls, and puts every action in front of a named radiology manager.

Secure the physical world on AI you own, air gapped where it needs to be, on open weight models.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [RadNet, Inc. Form 8K, Item 8.01 Other Events, SEC, 11 December 2026](https://www.sec.gov/Archives/edgar/data/790526/000168316826009451/radnet_8k.htm)

Reference architecture: [https://codeatoms.ai/hospital-imaging-defence-us/](https://codeatoms.ai/hospital-imaging-defence-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)

A design for an outpatient imaging group in the United States: [Sovereign AI reference architectures for hospital imaging continuity and defense](https://codeatoms.ai/hospital-imaging-defence-us/).

A design for a farm equipment maker in the United States: [Sovereign AI reference architectures for connected machine defense](https://codeatoms.ai/connected-machine-defence-us/).
