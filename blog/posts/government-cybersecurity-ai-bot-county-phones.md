---
{
 "title": "Government Cybersecurity: An AI Bot Broke Into a New York County Through Its Phones",
 "subtitle": "At about 2:30 a.m. on Dec 19, an attack came in through Erie County's internet phone system and reached about 20 of its 300 servers. With every phone, server and login on one ontology the county owns, a desk phone reaching into the clerk's records in the middle of the night is flagged as it happens, and a named IT lead approves cutting it off.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-12-23",
 "cover_photo": "ip-phone-server-room.jpg",
 "cover_position": "center",
 "cover_line": "Physical AI that keeps every phone, server and login of a government on one map it owns, so a phone reaching into records at night is flagged as it happens, with a named IT lead approving the cut.",
 "cover_credit": "Photo by panumas nikhomkhai on Pexels (https://www.pexels.com/photo/17636234/), Pexels License",
 "tags": [
  "Physical AI",
  "OT Security",
  "Government",
  "Sovereign AI"
 ],
 "audience": "For county and city IT leaders who answer for phones, servers and the logins of thousands of employees, their chief information officers and clerks, and the security and platform engineers who would build an owned AI that sees a device reach where it never should, as it happens.",
 "description": "An AI bot came into a New York county through its phones and reached 20 servers. How an owned AI flags that path as it happens, a named IT lead deciding.",
 "youtube_id": "Dw0UXKIs-bY",
 "video_url": "https://www.youtube.com/shorts/Dw0UXKIs-bY",
 "source_url": "https://www.wgrz.com/article/news/crime/cyberattack-causes-erie-county-service-delays/71-f66ac996-ceaf-47a5-bc6c-1bba8dfc3d50",
 "design_url": "https://codeatoms.ai/connected-machine-defence-us/",
 "cluster": "ot security",
 "owned_keyword": "physical AI"
}
---

Watch the 90 second video: [Government Cybersecurity](https://www.youtube.com/shorts/Dw0UXKIs-bY)

"It appears that it was an AI bot that actually performed the attack, not an individual."

That was the Erie County Executive on Dec 21, after an attack that came in through the county's internet phone system at about 2:30 a.m. on Dec 19.

It reached about 20 of the county's 300 servers before it was stopped.

## What happened

It was a Saturday, long before anyone was at a desk.
From the phones it spread to a server in the County Clerk's Office and other internal systems.

The county's IT team stopped it before the whole system was taken, and restored from a Friday evening backup.

But employee logins were taken. About 5,000 employees needed new passwords.

At the clerk's office, pistol permits and land records were put on hold.

Whether data was carried off is still under investigation, so the county is assuming it was.

Behind every one of those lines is a resident waiting for a deed, a permit or a filing.

## How it is done today

A county runs on hundreds of servers, its desk phones, and the logins of every clerk, deputy and vendor.

Each lives in its own system.
The phones in one console, the servers in another, the logins in the directory.

Each sees its own piece. None sees the path from one to the next.

## Why it is hard

A phone talking to a server is normal. A login opening a record is normal.

What is not normal is a desk phone reaching into the clerk's records at 2:30 in the morning.

That only shows up when the phone, the server and the login sit side by side.
Today the path is pieced together after the fact, from logs, by hand.

And an AI bot does not wait for business hours.

For example, imagine a county building at night.
The guard sees a cleaner's badge open the records room at 2:30 a.m. and walks over at once.
A building with no guard finds out on Monday, from the lock logs.

## This is work AI can do.

With every phone, server and login on one ontology the county owns, a desk phone reaching into the clerk's records in the middle of the night is flagged as it happens.

And a named IT lead approves cutting it off.

![Rows of server racks with cabling overhead: phones, servers and logins sit in separate systems, so a strange path between them is found late.](figures/server-racks-row.jpg)

## What the county needs

One map: every phone, every server, every account and every session, and how they connect.

Each one with its normal state written down first.
So the map knows that a desk phone talks to the call server, and never to the land records.

When a device steps outside its normal path, the AI sees it as it happens and explains it in plain words.

The AI never cuts anything off by itself. It reads, it explains, it drafts.
The decision is held for one named IT lead, who says yes or no.

If something gets through, the same map lists everything that was touched, in order.

## Why own it, not rent it

The County Executive said AI can find and use weaknesses faster than people.

That speed is why the defense belongs inside the county, on open weight models it owns.

Logins and land records stay on the county's own hardware, air gapped where needed.

An AI you rent learns for its vendor. One you own learns for you.

When a better open weight model ships, it swaps in and the memory stays,
with every lesson it learned about your network.

## The reference architecture

The video links an open [reference architecture for connected machine defense at a farm equipment maker in the United States](https://codeatoms.ai/connected-machine-defence-us/).
It was designed for a maker with more than 40,000 connected machines and an eleven person IT team, described by class. A county would use the same pattern.

- **Sources.** Ten systems it already runs, all read only, from the identity directory and the remote access gateway to the ticketing system.
- **Object model.** 15 typed objects with 12 typed links, from the connected machine and line station to the account, remote session, command and named approver.
- **Models.** Three open weight models, self hosted on one node: GLM 5.3 as the main work surface, and gpt-oss-120b and gpt-oss-20b of United States origin under Apache 2.0. The hold or pass decision is a fixed rule, with no model in its path.
- **Compute.** One node of eight 80 GB GPUs in its own data center, about 10 kW to plan. No cloud service in the path.
- **Cost.** About 477,000 US dollars to own the node for three years, against about 544,000 on the deepest three year cloud commitment and about 1.45 million on demand.
- **Who approves.** Every outside command is held until a named person says yes, across five named approval roles. It runs watch only for ninety days before it enforces, and within a day it names everything an intruder touched.

The design is free to reuse under CC BY 4.0.

The plain version: [OT incident response](https://codeatoms.ai/ot-incident-response/), what an owned system checks and who approves.
To see where your network is exposed today: [run the free OT exposure check](https://codeatoms.ai/ot-exposure-check/).

## The close

On Dec 19, an AI bot came into a New York county through its phones and reached 20 servers before it was stopped.

A government that owns its AI sees that path as it happens, and puts the cut in front of a named IT lead.

Secure the physical world on AI you own, air gapped where it needs to be, on open weight models.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [WGRZ, Erie County cyberattack infiltrated 20 servers, officials suspect AI bot, 21 December 2026](https://www.wgrz.com/article/news/crime/cyberattack-causes-erie-county-service-delays/71-f66ac996-ceaf-47a5-bc6c-1bba8dfc3d50)

Reference architecture: [https://codeatoms.ai/connected-machine-defence-us/](https://codeatoms.ai/connected-machine-defence-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)
