---
{
 "title": "Hospital Cybersecurity: North Carolina Hospital Back on Paper After a Cyber Incident",
 "subtitle": "A week after a cybersecurity incident on Dec 14, Dosher Memorial Hospital in Southport, North Carolina is still on downtime procedures. A hospital that keeps every device, login and order on an ontology it owns can prove which machines are clean and bring them back first, one approval from a named manager at a time.",
 "author": "Muhammad Umar",
 "author_role": "Cofounder, CodeNinja Atoms",
 "author_url": "https://codeatoms.ai/about/#muhammad-umar-bilal",
 "date": "2026-12-21",
 "cover_photo": "doctor-paper-chart-downtime.jpg",
 "cover_position": "center",
 "cover_line": "Physical AI that keeps every device, login and order of a hospital on one map it owns, so the clean machines come back first, with a named manager approving each one.",
 "cover_credit": "Photo by RDNE Stock project on Pexels (https://www.pexels.com/photo/6129043/), Pexels License",
 "tags": [
  "Physical AI",
  "OT Security",
  "Healthcare",
  "Sovereign AI"
 ],
 "audience": "For hospital and imaging leaders who answer for safe care during a cyber outage, their clinical engineering, IT and security teams, and the platform engineers who would build an owned AI that proves which analyzers, scanners and servers are clean before they come back.",
 "description": "A North Carolina hospital is on paper a week after a cyber incident. How an owned AI proves which machines are clean so they come back first.",
 "youtube_id": "3C_X8oojxGw",
 "video_url": "https://www.youtube.com/shorts/3C_X8oojxGw",
 "source_url": "https://www.dosher.org/getpage.php?name=Systems_Impacted_at_Dosher_Memorial_Hospital",
 "design_url": "https://codeatoms.ai/hospital-imaging-defence-us/",
 "cluster": "ot security",
 "owned_keyword": "physical AI"
}
---

Watch the 90 second video: [Hospital Cybersecurity](https://www.youtube.com/shorts/3C_X8oojxGw)

How long can a hospital run on paper?

A week after a cybersecurity incident on Dec 14, Dosher Memorial Hospital in Southport, North Carolina is still on downtime procedures.

Its blood draw lab closed, some procedures were put off, and emergency patients were told to expect longer waits.

## What happened

On the morning of Monday, Dec 14, the hospital lost access to some of its computer systems.
It moved at once to downtime procedures to keep caring for patients.

Downtime means the paper way.
Staff document care, register patients and talk to each other without the systems that went down.

Some departments could not give care as usual.
The blood draw lab at its wellness center was closed for part of the week. In the Dec 21 update it has reopened.

Some diagnostic services may be limited or take longer.

Whether patient information was reached is still under investigation.

Behind every one of those lines is a person waiting for a test, a scan or a bed.

## How it is done today

A hospital runs on hundreds of machines.

Lab analyzers, scanners, pumps and the servers that move orders and results.
Behind them, the logins of every nurse, doctor and vendor.

Each lives in its own system.
The lab knows its analyzers, IT knows its servers, clinical engineering knows its devices.

After an attack, experts go through them one by one.

## Why it is hard

Before any analyzer, scanner or server comes back, someone has to prove it is clean.

That proof is spread across device logs, login records, orders and vendor sessions.
None of them share a key, so nobody can ask one question and get one answer.

So the safe choice is to keep everything off until everything is checked.
And patients wait.

For example, imagine a food recall at a grocery store.
The grocer who knows which batch every can came from pulls only the bad batch and keeps the store open.
The grocer who does not know has to empty every shelf.

## This is work AI can do.

It can hold the whole hospital in one picture, and show what every machine actually did.

![An empty hospital corridor with beds along the wall: while the systems are checked one by one, care slows and patients wait.](figures/hospital-corridor-empty-beds.jpg)

## What the hospital needs

A hospital that keeps every device, login and order on an ontology it owns, with what each one actually did, can bring the clean machines back first.

That means one map: every analyzer, scanner and server, every account, every order and every vendor session, and how they connect.

So the question has an answer.
Which machines did the intruder touch, and which ran only the orders they were given?
The ones with a clean record come back first.

The AI never switches anything on by itself. It reads, it explains, it drafts.
One approval from a named manager at a time.

## Why own it, not rent it

On Dec 18 a billing firm that serves utilities said an AI assisted attack knocked it offline.

That speed is why the defense belongs inside the hospital, on open weight models it owns.

So it runs on the hospital's own hardware, air gapped where it needs to be.

An AI you rent learns for its vendor. One you own learns for you.

When a better open weight model ships, it swaps in and the memory stays,
with every lesson it learned about your machines.

## The reference architecture

The video links an open [reference architecture for hospital imaging continuity and defense at an outpatient imaging group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/).
It was designed for an imaging group of about a dozen centers, described by class, never by name. A hospital would use the same pattern.

- **Sources.** Nine systems the group already runs, all read only, from the image archive to each scanner's own service logs and the remote service gateway.
- **Object model.** 15 typed objects with 11 typed links, from the imaging center and scanner through the order, study and report to the account, login and remote service session.
- **Models.** Two open weight models of United States origin under Apache 2.0, both self hosted: a 120 billion parameter model that writes the briefs and triage, and a small embedding model so every answer cites its record.
- **Compute.** One server with four 48 GB cards in the group's own machine room. Patient information never leaves its network.
- **Cost.** About 53,700 US dollars to own the four cards for three years, against about 103,700 on the deepest three year cloud commitment and about 275,700 on demand.
- **Who approves.** Every change to a scanner, a worklist, the interface server or an account is held until a named person says yes. Center managers and lead technologists approve. Within five minutes it tells a fault from an attack, and the medical director and compliance officer get a plain one hour report after any disconnect.

The design, its object model and its model register are free to reuse under CC BY 4.0.

The plain version for your own hospital or imaging center: [medical device cybersecurity](https://codeatoms.ai/medical-device-cybersecurity/), what an owned system watches and what it costs.

Build this with us: [co build a healthcare ontology](https://codeatoms.ai/co-build/healthcare/).

## The close

On Dec 14, a North Carolina hospital went back to paper. A week later it is still there.

A hospital that owns its AI knows every device, every login and every order, can prove which machines are clean, brings them back first, and puts every step in front of a named manager.

Secure the physical world on AI you own, air gapped where it needs to be, on open weight models.

That is what [physical AI](https://codeatoms.ai/physical-ai/) is for.

Source: [Dosher Memorial Hospital, Systems Impacted at Dosher Memorial Hospital, updates from 17 to 21 December 2026](https://www.dosher.org/getpage.php?name=Systems_Impacted_at_Dosher_Memorial_Hospital)

Reference architecture: [https://codeatoms.ai/hospital-imaging-defence-us/](https://codeatoms.ai/hospital-imaging-defence-us/)

Learn more at [https://codeatoms.ai](https://codeatoms.ai)
