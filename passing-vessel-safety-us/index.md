# Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States

Canonical: https://codeatoms.ai/passing-vessel-safety-us/
PDF: https://codeatoms.ai/passing-vessel-safety-us/paper/passing-vessel-safety-us.pdf
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai), a fully owned subsidiary of CodeNinja

VERTICAL-DRIVEN ARCHITECTURES · MARITIME & PORTS · DESIGNED WITH PRAXIS · DECEMBER 2026

# Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States

One Living Picture of the Operation: for a public river port in the United States, the design fuses the port's own vessel traffic receivers, the marine radio and the wharf cameras into a passing ship alarm on the deputy harbor master's and wharf supervisors' screens within ten seconds of the first sign.

Muhammad Umar, Cofounder, CodeNinja

For the leaders accountable for maritime & ports operations, their supervisors, and the data and platform engineers who would build and run it.

---

Vertical-Driven Architectures is a CodeNinja series of system designs. Every design in the series is driven by a real-world problem and scenario in a single industry, and every one is designed on Praxis, CodeNinja's platform for designing physical AI systems. Operations are described by class, never by name.

At a glance

## Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States

**What this is.** An open reference architecture for system design in physical AI, built for a public river port in the United States whose wharves berth river cruise vessels, excursion boats, barges, break bulk ships and tank barge fleets while thousands of ship and tow movements pass each month, where owning the two inference GPUs that run it costs about 75,200 US dollars over three years. When a passing ship loses steering, propulsion or power near a moored passenger vessel, today the wharf supervisors hear about it from the radio, if they are listening, and the people aboard hear the ship's whistle. The design joins the port's own vessel traffic picture, the berth management system, the marine radio and the wharf cameras into one object model, raises a passing ship alarm within ten seconds of the first sign, sounds the wharf public address and sends the evacuation text on its own, and holds every other move, including closing a wharf, for the named person who owns it. It is written for the harbor master, the deputy harbor masters, the wharf supervisors, the safety and emergency manager and the engineers who would build and run it. This is an illustrative scenario: the operator is described by class, never by name.

**The answer in numbers.**

| Part | The design |
| --- | --- |
| Sources | Ten sources the port already holds or reaches, read through one integration adapter family: the port's own vessel traffic receivers, the berth management system, the marine radio channels and the hand logged radio log, the security video system, the emergency notification system, the maintenance system, the facility security and emergency response plans, and the two outside calls, the federal vessel traffic service and the fire department; no new sensors on any vessel |
| Object model | 15 typed objects with 12 labelled typed links, from the passing ship, moored vessel, wharf and fender, mooring point or gangway through the radio call log entry, close pass record and work order to the passing ship alarm, protective move, morning brief and alarm threshold, and four actors who carry authority: the harbor master, the deputy harbor master, the wharf supervisor and the safety and emergency manager; published as JSON for reuse |
| Models | Five open weight models, self hosted, nothing trained: gpt-oss-120b (117B parameter mixture of experts, MXFP4, Apache-2.0) as the work surface for the alarm narrative and the morning brief; Parakeet TDT 0.6B v3 (CC-BY-4.0) streaming the two VHF channels; RF-DETR Nano to Large (Apache-2.0) detecting vessels, barges and workers at the wharf edge; Roboflow trackers (Apache-2.0) for identity across frames; nomic-embed-text-v2-moe (Apache-2.0) for record retrieval |
| Compute | Two tiers inside the port's own network: sealed fanless on-device AI units, one per wharf camera group, for detection and tracking; one port server with two 80 GB HBM class GPUs (160 GB) for the language, speech and embedding models, sized at 58.4 GB of 4-bit weights and 70.1 GB with KV cache and activations; the closest approach and time to reach math is deterministic geometry, so no model call sits inside the ten second path |
| Rollout | Three phases carrying 19 scope items (11, 6 and 2), each earned at a gate, never a date: a shadow watch on one wharf group that records alarms without sounding anything, gated on the wharf camera reuse survey and the new cameras; the passing ship alarm and protective moves, gated on moves prepared, taken and shown; wharf fitness and the alarm truth and timing metrics in the morning brief; 3 of 3 requirements covered |
| Three-year cost | About 75,200 US dollars to own the two 80 GB cards for three years (a range of 70,500 to 78,500: cards, support and power at national average prices, host server excluded), against about 136,000 to rent the same two GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs a little over half of it, and about 361,600 on demand, against which it costs about a fifth. Renting is a price reference only, because every rented option would carry positions, transcripts and video outside the port's own network (Appendix A) |
| Human control | An alarm reaches the deputy harbor master's and wharf supervisors' screens within ten seconds of the first sign. The agents act on their own only to sound the wharf public address and send the evacuation text; the deputy harbor master approves the calls to the federal vessel traffic service and the fire department with one touch, the safety and emergency manager alone moves an alarm threshold, and the harbor master alone closes and reopens a wharf. Every close pass, alarm, decision and protective move is kept in an append only record and briefed to the harbor master every morning, false alarms included |

**Reuse it.** The object model, the model register and the figures are free to reuse under CC BY 4.0. Cite as <https://codeatoms.ai/passing-vessel-safety-us/.>

**Made with.** Reasoned on [CodeNinja Praxis](<https://codeatoms.ai/praxis/>), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](<https://codeatoms.ai/hyper-ontology/>), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show passing-vessel-safety-us`. Both are in beta; access by request.

ABSTRACT

## The Answer Already Exists in the Systems the Operation Runs

Today a port's wharf supervisors hear about a ship in trouble from the radio, if they are listening, and the people on a moored passenger vessel hear about it from the ship's whistle.

The design, one of CodeNinja's sovereign AI reference architectures, reads 10 source systems through 1 adapter family into one object model of 15 objects, runs 9 services over it and opens 6 surfaces to the people who decide, with 5 models placed where the data is. It is a watch system for a public river port in the United States that fuses the port's own vessel traffic receivers, the marine radio and the wharf cameras into a passing ship alarm on the deputy harbor master's and wharf supervisors' screens within ten seconds of the first sign, with the agents sounding the public address and sending the evacuation text on their own and every move that needs a person's name gated to that person. Everything runs on port-owned hardware inside the port's own network on United States origin open weights the port and its regulators can inspect, and every close pass, alarm, decision and protective move is kept in a record nobody can delete, counted, and briefed to the harbor master every morning.

The paper covers the operation and the problem its systems cannot answer, the constraints, the stack, the object model, ingestion, inference placement, the models and their licenses, the rollout and its proof, ownership, and finally how Praxis contextualized and reasoned the design.

---

![Figure 1. The passing ship watch on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.](figures/figure_01.png)

Figure 1. The passing ship watch on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.

## Contents

Each chapter is tagged for the reader it serves most directly: Executive, Team Lead, FDE, Reference.

|  |  |  |
| --- | --- | --- |
|  | Abstract · The Answer Already Exists in the Systems the Operation Runs | Executive |
| PART I · THE PROBLEM | | |
| 1 | [A Daily Question Goes Unanswered in the Systems That Hold the Data](#ch1) | Executive |
| 2 | [Every System Sees One Slice of the Operation](#ch2) | ExecutiveTeam Lead |
| PART II · THE DESIGN | | |
| 3 | [Four Constraints Shape Everything Downstream](#ch3) | Team Lead |
| 4 | [One Stack Runs From the Systems of Record to the Surfaces](#ch4) | Team LeadFDE |
| 5 | [Fifteen Objects Turn Operational Data Into One Argument](#ch5) | FDE |
| 6 | [Every Source Enters Through an Adapter, Never Directly](#ch6) | FDE |
| 7 | [Inference Belongs Where the Data Is](#ch7) | FDE |
| 8 | [The License Decides What the Operator Can Own](#ch8) | FDEExecutive |
| PART III · THE ROLLOUT | | |
| 9 | [Shadow Mode Comes Before Any Flag Is Trusted](#ch9) | Team LeadExecutive |
| 10 | [The Intelligence Should Stay with the Operation That Produced It](#ch10) | Executive |
| PART IV · HOW IT WAS DESIGNED | | |
|  | Conclusion · The Pattern Repeats Wherever Systems of Record Do Not Meet | Executive |
| 11 | [How Praxis Contextualized and Reasoned This Design](#ch11) | Team LeadFDE |
|  | [Sources](#sources) | Reference |

PART I · CHAPTER 1

## A Daily Question Goes Unanswered in the Systems That Hold the Data

The operation holds every fact the question needs and no system answers it.

The abstract promised a watch in which a ship that loses steering near a moored passenger vessel is seen, called and acted on in seconds. This chapter states the question the operation needs answered, the documented cost of leaving it unanswered, and the operation itself as the scenario the design must fit.

### 1.1  The Question and the Data It Requires

The question is narrow and continuous: for every vessel passing the wharves at this moment, is it under control, and if it is not, which wharves can it reach, in how many seconds, and who must be told first. Answering it needs four kinds of fact held at the same time. The passing vessel's position, speed, heading and rate of turn, refreshed every two to ten seconds, come from the port's own vessel traffic receivers. Which wharves are occupied, by what, and how many people each moored vessel has declared aboard come from the berth management system. The bridge-to-bridge and port radio channels carry the first spoken sign of trouble, a report of lost steering, propulsion or power. The fixed wharf cameras carry the evidence a deputy needs before acting. The regulatory regimes shape how any answer must be carried: United States Coast Guard rules require notification of hazardous conditions, covering arrival and dangerous cargoes (ECFR n.d.), and a preparedness communications rule begins with a notification requirement covering ports, facilities and vessels (ECFR n.d.b). An alarm the design raises must therefore agree with the port's facility security plan and emergency response plan, and every outside call it prepares must be one a named person places on the port's behalf.

### 1.2  The Documented Cost of a Late Answer

The cost of a late answer is recorded in two registers. In the regulatory register, a master was fined for failing to report a main engine breakdown without delay, because the breakdown affected the safety of the vessel; the delay in reporting, not the breakdown itself, carried the penalty (Maritime-executive 2020). Other flag states enforce the same discipline, with casualties reportable to the authority within two hours (MPA 2026), and accident investigators treat the response interval itself as a causal question to be examined (Nzcity 2022). In the physical register, a large tanker that lost steering on a river while making a small turn struck a moored river cruise vessel within about two minutes, and the passenger vessel capsized with people injured. Wharf supervisors of the kind this design serves heard about that ship from the radio, if they were listening, and the people on the moored vessel heard about it from the whistle. The gap is not an absence of data; it is an absence of a join.

### 1.3  The Operation as a Scenario

A public river port runs a string of wharves along a busy river. The wharves berth river cruise vessels, excursion boats, barges, break bulk ships and tank barge fleets. Thousands of ship and tow movements pass the wharves each month, many of them large tankers and bulk carriers travelling at 8 to 12 knots, and on a busy day several passenger vessels lie alongside with hundreds of people aboard between them. The people in the loop, by role, are a harbor master; a small roster of deputy harbor masters covering the clock; a team of wharf supervisors in a wharf operations office; a port police and security office with a facility security officer; a safety and emergency manager; an engineering department that keeps the wharves, fenders and gangways; and a small IT team with no data staff. The physical environments are the wharf decks, the river approach and the gangways, at night, in fog and against backglare off the water. The regulatory ground is the United States Coast Guard regime for hazardous conditions and preparedness communications, over a facility security plan and an emergency response plan the port already keeps. The design counts ten named source systems, seven named roles, and the wharves themselves as the places it must join into one argument.

PART I · CHAPTER 2

## Every System Sees One Slice of the Operation

Each system of record sees its own part of the answer and none sees the whole.

Chapter 1 stated the question and the cost of leaving it unanswered. This chapter shows why no existing system can answer it, by walking each system of record through what it sees and what it misses.

### 2.1  What Each System Sees

The port's own vessel traffic receivers see every passing ship's position, speed, heading and rate of turn, refreshed every two to ten seconds, but they miss which wharf is occupied, by what, and how many people are aboard, and they miss the radio entirely. The berth management system sees every moored vessel, its gangway, its mooring lines, its declared people aboard and its wharf alongside, but it misses everything moving in the river. The marine radio channels carry the first sign of trouble, a call reporting lost steering, propulsion or power, but they miss anyone not listening, and the only transcript is a hand written log in the harbor master's office. The security video system sees every wharf deck continuously, but it misses the traffic picture, and its recordings are reviewed after the fact rather than watched live. The emergency notification system can sound the wharf public address and send texts to a moored vessel's master and staff, but it misses a trigger, because today the trigger is a person deciding, seconds or minutes after the first sign. The maintenance system sees fender, mooring point and gangway fitness from inspection records, but it misses the traffic that tests them. The federal vessel traffic service and the fire department hold the outside response, but they miss the port's own wharves until a named person calls them. The facility security plan and the emergency response plan describe the protective moves, but as documents they see nothing in real time.

### 2.2  What None of Them See Together

What no system sees is the join: a track that stops matching its turn, a wharf holding hundreds of people within a quarter mile, a radio call half heard, and a camera that could verify all of it in one glance, held together at the same instant. Figure 2 sets the systems side by side around that question. The cost in practice is the interval between the first sign and the first protective move, an interval bounded today by a supervisor's ear and a deputy's judgment rather than by any system. The incident record in Chapter 1 shows what roughly two minutes of that interval did to a moored passenger vessel, and a port with the same wharves and the same traffic has no system reason to expect a shorter one.

![Figure 2. Six of the systems, each seeing one part of the answer; the question needs all of them in one place at once.](figures/figure_02.png)

Figure 2. Six of the systems, each seeing one part of the answer; the question needs all of them in one place at once.

PART II · CHAPTER 3

## Four Constraints Shape Everything Downstream

The goals, the scoping decisions and the exclusions were fixed before any component was chosen.

Chapter 2 showed that every system of record sees one slice and none sees the join. This chapter fixes the goals, the scoping decisions and the exclusions that every component choice downstream had to satisfy.

### 3.1  Ten Seconds From First Sign to Alarm

The first goal is an alarm on the deputy harbor master's and the wharf supervisors' screens within ten seconds of the first sign, whether the sign is a track that stops matching its turn or a radio call reporting trouble. This is hard in this industry because the first sign is spoken, degraded by distance and weather, and heard only if someone is listening; because the receivers have coverage gaps along the river front that must be surveyed before any threshold is set; and because verification needs a camera that works at night, in fog and against backglare. A cloud round trip cannot sit inside the budget, so the whole path from sign to screen has to run on the port's own network.

### 3.2  Every Move That Needs a Person Carries That Person's Name

The second goal is that every move requiring judgment is gated to the named person who owns it: the deputy harbor master approves the outside calls, the safety and emergency manager alone changes alarm thresholds, and the harbor master alone closes and reopens a wharf. This is hard because port authority is personal and regulatory, and because speed pulls toward automation while accountability pulls against it. The design splits the difference deliberately: the agents act on their own only to sound the wharf public address and send the evacuation text, and every other move is prepared, shown, and waiting on a name.

### 3.3  The Intelligence Stays Inside the Port's Own Network

The third goal is that everything runs on port-owned hardware inside the port's own network, on United States origin open weights the port and its regulators can inspect, with no data leaving the estate. This is the boundary condition that [sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) impose, and it is hard here because the operator has a small IT team with no data staff, because radio transcripts and camera streams are sensitive, and because the weights must be both inspectable and runnable on hardware the port can house in its own server room.

### 3.4  The Record Is Indelible, Counted and Briefed Every Morning

The fourth goal is a record nobody can delete of every close pass, alarm, decision and protective move, with the seconds from first sign to alarm and from alarm to the first move counted and briefed to the harbor master every morning, including every alarm a person found to be nothing. This is hard because today's radio log is hand written, the recordings are scattered across systems, and trust depends on counting the false alarms as openly as the true ones.

### 3.5  Scoping Decisions

Three scoping decisions fix the shape of the work before any component is chosen; Table 1 records what each buys and what it costs.

Table 1 · Scoping Decisions

| Decision | What it buys | What it costs |
| --- | --- | --- |
| Read only from every system of record | No system of record is replaced and nobody rekeys anything | An adapter tier the small IT team must be able to run |
| Agents act on their own only on the wharf public address and the evacuation text | The first protective moves happen without waiting for a person | Trust must be earned in shadow mode before anyone acts on the screen |
| Reuse the existing fixed wharf cameras before placing new ones | The port's own camera estate carries the first coverage | A per camera reuse survey, and frame rates set by that survey |

### 3.6  What the Design Chose Against

Each alternative below was weighed and set aside for a stated reason, and the last row records what is out of scope entirely; Table 2 holds the register.

Table 2 · What the Design Chose Against

| Where | What was picked | Instead of, and why |
| --- | --- | --- |
| Where the models run | One port server in the port's own room, on port-owned hardware | Cloud inference or in-country colocation, because the ten second budget and the boundary both fail if a round trip leaves the estate |
| Event backbone | One streaming backbone inside the port's own network, chosen as a class | A heavier external streaming platform, which traces to no verified entry on the tooling shelf and adds a dependency a small IT team cannot own |
| Model origin and license | United States origin, Apache-2.0 open weights the port and its regulators can inspect | Embedders of other origin and restrictive licenses, which fail the origin constraint and the inspection right |
| Camera plan | The existing fixed wharf cameras reused first, with a thermal pair on the passenger wharves | A new camera estate everywhere, which buys little the reuse survey does not and costs construction on working wharves |
| Radio watch | A streaming transducer running the live channels | Batch transcription, which suits files and not a live stream, since the first sign is spoken, not stored |
| Out of scope | No new sensors on any vessel, no tag based positioning of people, and no training into weights | Vessel fit comes from the port's own receivers and the requirement bars new sensors aboard; improvement comes from calibration and memory, never a training run |

PART II · CHAPTER 4

## One Stack Runs From the Systems of Record to the Surfaces

Systems of record below, one object model in the middle, services and surfaces above.

Chapter 3 fixed the constraints that shape everything downstream: no cloud dependence, no replacement of the systems of record, ten seconds from the first sign to an alarm, and a named person behind every move that needs one. This chapter lays out the stack that meets them, layer by layer.

### 4.1  The Pattern and Why It Fits

The pattern is three tiers. Below sit the port's systems of record and channels, unchanged: berth management, maintenance, emergency notification, security video, marine radio, and the facility security and emergency response plans. In the middle sits one object model of 15 objects that joins them, the single place where a passing ship, the wharf it threatens and the supervisor who must act become one argument. Above sit nine services and their agents, and six surfaces that put the argument in front of named people. Figure 3 shows the layered stack with its counts: ten sources, one adapter family, 15 objects, nine services, six surfaces.

The fit follows from the port's own shape. A small IT team with no data staff cannot own point to point integrations between every pair of systems; a middle model means each source is integrated once and every service reads the same join. It also keeps authority legible rather than buried in code: preparedness communication among ports, facilities and vessels is itself a regulatory expectation (ECFR n.d.b), and the stack treats those channels as sources it reads, never channels it replaces. Table 7 records the component choice at each layer and the reason for it, and should be read beside Figure 3.

![Figure 3. The layered stack: 10 sources, 1 adapter family, 15 objects, 9 services and 6 surfaces.](figures/figure_03.png)

Figure 3. The layered stack: 10 sources, 1 adapter family, 15 objects, 9 services and 6 surfaces.

Table 7 · Architecture, Layer by Layer

| Layer | Component | Choice | Why |
| --- | --- | --- | --- |
| Event streaming and messaging | by class, no product named | Class | Downgraded to a class: a heavier streaming product was proposed but traces to no verified shelf entry. One backbone inside the port's own network carries vessel positions every two to ten seconds, continuous radio transcripts and camera detections. |
| The ontology or graph store | by class, no product named | Product | the ontology and graph store |
| Time series and telemetry storage | by class, no product named | Product | InfluxDB 3 Core |
| Video ingest, recording and management | by class, no product named | Product | MediaMTX with Frigate NVR |
| Edge model serving | by class, no product named | Product | ONNX Runtime |
| On site language model serving | by class, no product named | Product | vLLM |
| Object tracking across frames | by class, no product named | Product | Roboflow trackers (ByteTrack, OC-SORT, BoT-SORT) |
| Edge orchestration of containers | by class, no product named | Product | K3s |
| An air gapped artifact and model registry | by class, no product named | Product | Harbor |
| Labelling and retraining | by class, no product named | Not needed | Under system of context nothing is trained into weights for this operator: the design uses pretrained and zero shot models, and the system improves through the memory of decisions and threshold calibration against retained history, never through a training run. |
| Time synchronisation across sensors and systems | by class, no product named | Product | Linuxptp with chrony |
| Observability of the running system | by class, no product named | Product | Prometheus, Grafana and Loki |

### 4.2  The Stack Stage by Stage

Table 3 walks the same stack stage by stage, from the sources to the surfaces, naming the component at each stage. Two placements carry the ten second budget. Perception runs at the wharf edge, on sealed fanless units beside the cameras, so detections never queue behind the site server; language and the work surface run on one port server holding two GPUs of the 80 GB HBM class, where the work surface model's 117B parameters at INT4 are about 58 GB of weights and the remaining memory serves concurrent alarm and brief sessions. The alarm math itself is deterministic geometry over the port's own vessel traffic track, not a learned forecaster, which is why a deputy can approve what it computes.

Table 3 · The Stack, Stage by Stage

| Stage | What it is responsible for | How |
| --- | --- | --- |
| Sources | Holding the port's systems of record and channels unchanged | Berth management, maintenance, emergency notification and security video systems, the marine radio channels and the hand logged radio log, the federal vessel traffic service, the fire department, the security and emergency plans, and the port's own vessel traffic receivers |
| Sensing | Turning the river and the wharves into timed signals | Fixed wharf cameras with a thermal pair on the passenger wharves, the bridge to bridge working channel and port channel radios, and a GNSS disciplined PTP grandmaster clock |
| Adapters | Owning every contract in and out of the model | One integration adapter family: purpose built read adapters, and granted write paths only into the emergency notification and maintenance systems |
| Object model | Holding the joined argument in 15 objects | The governed object model with typed links, append only event records, and actor objects that carry authority |
| Inference | Running each model where its latency lives | Perception at the wharf edge on ONNX Runtime with the detector and trackers; language on the port server under vLLM, with the streaming transducer on the radio channels and the embedder for record retrieval |
| Services | Turning the joined picture into alarms and protective moves | Nine services: passing ship watch, wharf cameras, radio listening, alarm and protective moves, records and brief, calibration and trust, wharf fitness, people and adoption, and port network and sovereignty |
| Surfaces | Putting the argument in front of named people | Six surfaces: the deputy alarm screen, the wharf supervisor screen, the morning brief, the threshold and false alarm review, the wharf fitness panel, and the camera reuse and coverage view |

### 4.3  A Reusable Pattern

The reusable shape is this: sources stay where they are, adapters own every contract, one object model makes the join, deterministic math over the operator's own sensor truth raises the alarm, models are used only where perception or language is needed, and every action that touches the world waits on a named person, with the whole record append only. A team carrying a similar brief swaps the sources and the sensing: a rail yard or a mine brings its own dispatch, gate and maintenance systems, its own cameras and its own radio net, and the same shape holds. What they keep is the adapter tier, the actor objects carrying authority, the granted write rule, and the split between edge perception and site reasoning. The one element they must not swap out is the deterministic alarm math over their own sensor truth, because that computation, not a model's guess, is the thing the named person is approving.

PART II · CHAPTER 5

## Fifteen Objects Turn Operational Data Into One Argument

The object model is the join the systems never made.

The stack put one object model in the middle of everything. This chapter opens that model: fifteen objects, the typed links between them, where the human loop lives, and the single path by which anything is written.

### 5.1  Fifteen Objects and Their Links

The model holds four assets, three records, two events, one document, one measure and four actors. The assets are the passing ship, the moored vessel, the wharf, and the fender, mooring point or gangway. The records are the radio call log entry, the close pass record and the work order. The events are the passing ship alarm and the protective move. The document is the morning brief, the measure is the alarm threshold, and the actors are the harbor master, the deputy harbor master, the wharf supervisor and the safety and emergency manager. The typed links are what make the argument: a passing ship links to every wharf it could reach and to the supervisor whose wharf it threatens, a moored vessel links to the wharf it lies alongside, an alarm links to each protective move it spawned, and the harbor master links to the wharves only that office may close. Figure 4 shows every object and link, with the wharf, the object most links reach, at the center. Table 8 gives each object's anchoring system and its typed links, and should be read with Figure 4 open.

The reach of a query is the point of the shape. The question a deputy actually asks, which named supervisors must be warned within the next minute, crosses passing ship, wharf and supervisor in one traversal, filtered by the ship's time to reach each wharf. A document store would need a join across separate collections to answer it, and no document would carry the supervisor's authority to stop cargo or passenger work, because in this model authority lives in the actor objects themselves, not in the records about them.

![Figure 4. The fifteen objects of the model and the typed links that let a query reach across them.](figures/figure_04.png)

Figure 4. The fifteen objects of the model and the typed links that let a query reach across them.

Table 8 · The Object Model

| Object | Anchored in | Typed links |
| --- | --- | --- |
| Passing ship | The port's own vessel traffic receivers (the vessel traffic picture) | could reach: Wharf; alarms: Wharf supervisor |
| Moored vessel | The berth management system | alongside: Wharf |
| Wharf | The berth management system | supervised by: Wharf supervisor |
| Radio call log entry | The hand logged radio log in the harbor master's office, beside the machine transcript | flags into: Passing ship alarm |
| Passing ship alarm | The passing ship watch record store (this design's own append only record) | spawns: Protective move |
| Protective move | The passing ship watch record store | no typed link recorded |
| Close pass record | The passing ship watch record store | counts against: Wharf |
| Morning brief | The passing ship watch record store | reports against: Alarm threshold |
| Fender, mooring point or gangway | The port's maintenance system | fitted at: Wharf |
| Work order | The port's maintenance system | opened for: Wharf |
| Alarm threshold | The passing ship watch record store (measure) | no typed link recorded |
| Deputy harbor master | The port's own accounts (actor) | no typed link recorded |
| Harbor master | The port's own accounts (actor) | closes: Wharf |
| Wharf supervisor | The port's own accounts (actor) | stops: Work order |
| Safety and emergency manager | The port's own accounts (actor) | no typed link recorded |

### 5.2  The Human Loop and the Hosting Posture

The human loop is not bolted on; it is modeled. Each actor object carries a name, a duty state and an authority, so a protective move that needs a person holds a waiting status until that person acts, and the two outside calls, to the federal vessel traffic service and the fire department, are prepared by the agents and placed only on a deputy's one touch approval, since notification of a hazardous condition is a duty the port itself carries under United States Coast Guard regulations (ECFR n.d.). The hosting posture follows the same line: everything runs on port owned hardware inside the port's own network, identity is an on site service holding the port's own accounts, no analytics leave the estate, and the only write path into any system of record is the granted adapter path. The alarm record store is append only, so no alarm, decision or protective move can be deleted by anyone, including the port's own administrators.

### 5.3  One Object in Its Recorded Form

One object shows the recorded shape all fifteen follow, and the code block below gives it in full: the passing ship, with its identifier, label, kind, properties, status vocabulary and links.

```
{ "id": "passing-ship", "label": "Passing ship", "kind": "asset", "anchored_in": "The port's own vessel traffic receivers (the vessel traffic picture)", "properties": [ "MMSI", "Length in feet", "Speed over ground in knots", "Heading", "Rate of turn", "Position fix every two to ten seconds", "Closest point of approach to each moored vessel", "Time it could reach each wharf" ], "status_vocabulary": [ "Clear of the wharves", "Within the quarter mile watch", "Alarm raised", "Past and clear" ], "links": [ { "to": "wharf", "label": "could reach" }, { "to": "wharf-supervisor", "label": "alarms" } ] }
```

PART II · CHAPTER 6

## Every Source Enters Through an Adapter, Never Directly

Nothing reaches the object model except through an adapter that owns its contract.

The object model holds the joined argument. This chapter is about how data reaches it: every source enters through an adapter that owns its contract, and nothing is written to the systems of record except through a granted path.

### 6.1  Ten Sources, One Adapter Family

The design draws on ten sources: eight are held in the port's own estate, and the two outside responders are reached only by a call a named person places, with nothing supplied from outside. The port's own vessel traffic receivers give the position truth, every passing ship's position, speed, heading and rate of turn, extended from a few wharf roofs to every wharf. The berth management system says which wharves are occupied, by what, and with how many people aboard. The marine radio channels carry the bridge to bridge working channel and the port channel, and the hand logged radio log in the harbor master's office stands beside the machine transcript as its own source. The security video system gives the alarm its evidence without its recordings being replaced. The emergency notification system is the destination of the agents' granted actions, the wharf public address and the evacuation text. The federal vessel traffic service and the fire department are the two outside calls, prepared by the system and placed on a named person's approval, a discipline that matters because a master's delay in reporting an engine failure has itself drawn a fine (Maritime-executive 2020) and notification of hazardous conditions is a standing duty (ECFR n.d.). The maintenance system supplies fender, mooring point and gangway fitness, and the facility security plan and emergency response plan, with every revision, keep the protective moves in agreement with what the port already keeps. Figure 5 maps each source to its adapter path.

![Figure 5. The named systems (the hand logged radio log travels with the marine radio channels), the adapter path each one takes, and the object model they all map into.](figures/figure_05.png)

Figure 5. The named systems (the hand logged radio log travels with the marine radio channels), the adapter path each one takes, and the object model they all map into.

### 6.2  What the Adapter Tier Guarantees

One integration adapter family owns every contract in both directions. Each adapter declares the schema, the units and the clock of its source, stamps every item it emits with its provenance and a timestamp disciplined by the PTP grandmaster, and validates what it reads before anything reaches the object model, so a berth record with an impossible date is rejected at the boundary rather than joined into an argument. No source writes to the model directly and no service writes to a source directly; the only granted write paths are into the emergency notification system, for the public address and the evacuation text, and into the maintenance system, for work orders after a strike or close pass. On failure an adapter degrades loudly: it marks its data stale with a flag on the deputy's screen instead of letting silence look like an empty river.

### 6.3  The Event Backbone

One event backbone, chosen as a class rather than a product and sized to the port's own room, carries everything between the adapters, the model and the services inside the port's network: vessel positions every two to ten seconds, continuous radio transcripts, and camera detections. Ordering rests on grandmaster time rather than arrival order, so a radio call logged late still sits at its true moment beside the position fixes around it. Delivery is at least once, with consumers made idempotent on the fix time so replay cannot double count a ship. Edge units buffer on the wharf when a fibre link drops and replay on resynchronization, and the append only record store keeps a replicated copy within the estate, so the record of every close pass, alarm and decision survives the loss of any single node.

PART II · CHAPTER 7

## Inference Belongs Where the Data Is

Each tier runs what its data and its link can carry.

Chapter 6 described how every source enters through one adapter family onto a single event backbone inside the port's own network. This chapter places the computing that consumes that stream, and shows why each model runs where its data already sits.

### 7.1  Two Tiers, Each Holding Its Own Data

The design runs inference on two tiers: the wharf edge and one site server, with nothing in between and nothing outside the port. Figure 6 shows both tiers, what runs on each and what crosses the boundary between them, which is only video detections, positions and radio text moving inward over fibre the port owns.

The edge tier is a class of on-device AI units, one per wharf camera group, in sealed fanless marine enclosures with sunshields, rigid mounts above the river's flood stage and a UPS that shuts each unit down cleanly before its battery runs out, with NUT v2.8.5 running that shutdown. Each unit runs RF-DETR vessel, barge and worker detection on its NPU and the Roboflow trackers (ByteTrack, OC-SORT, BoT-SORT) that associate detections across frames as camera-side identity. The Apache licensed Nano to Large detection checkpoints are about 61 to 68 MB at 16 bit, so the weights sit comfortably in an edge unit's memory beside the video pipeline, and the closest point of approach and time-to-reach math is deterministic geometry over the passing ship track, not a learned forecaster.

The site tier is one port server with two 80 GB HBM class GPUs, sized by the memory the largest model needs. The work surface model, gpt-oss-120b, is a mixture of experts with 116.8B total parameters and 5.1B active at MXFP4, about 61 GB: its checkpoint is 60.8 GiB with the MoE weights in MXFP4 at 4.25 bits and the rest at 16 bit, and its KV cache is about 4.8 GB. The sizing line the design files is 117B parameters at INT4, 0.5 bytes per parameter, equals 58.4 GB of weights; multiplied by a 1.2 planning factor for KV cache and activations, the GPUs must hold 70.1 GB. One node of 2 x 80 GB, that is 160 GB, holds the weights with room beside them for concurrent alarm and brief sessions. The same server carries the radio transcription model, Parakeet TDT 0.6B v3, at 714 MB in its 8 bit build, and the nomic-embed-text-v2-moe embedder, about 0.95 GB at FP16 with all 475 million parameters resident, keeping the memory index small through Matryoshka truncation to 256 dimensions.

![Figure 6. Where each tier runs, what runs there, and the narrow set of outputs that cross the boundary.](figures/figure_06.png)

Figure 6. Where each tier runs, what runs there, and the narrow set of outputs that cross the boundary.

### 7.2  The Latency Budget

The requirement fixes the budget: the alarm reaches the deputy harbor master's screen and the wharf supervisors' screens within ten seconds of the first sign, where the first sign is either a track that stops matching its turn or a keyword heard on the working channel. The position fixes arrive every two to ten seconds, so at the slowest cadence the fix interval itself consumes most of the budget, and every stage after the fix must add as little as the design can guarantee. This is why the transcription model is a streaming transducer rather than a batch model: the keywords are spotted as the words arrive, not after a file is closed. The alarm is raised as an event on the backbone the screens subscribe to, which keeps the raising and the showing one hop apart, and the closest point of approach and time-to-reach figures are deterministic geometry, so no queue of model calls sits between the first sign and the screen. The one touch approvals are outside this budget by design, because a person's name on a decision is not a stage to compress.

### 7.3  What Crosses the Boundary, and What Fails

No analytics leave the port's own network: there is no zone outside the estate, no diode is needed to guard a boundary that does not exist, and the only crossing the design prepares is the human one, the calls to the federal vessel traffic service and the fire department, placed on the port's behalf on the deputy harbor master's one touch approval. If a wharf edge unit loses its fibre link, it keeps detecting and buffers what it cannot send, and the watch degrades to the passing ship track and the radio channel, with every uncovered wharf marked plainly on the deputy's screen rather than hidden. If power fails at a wharf, the UPS carries the unit while it flushes its state and then NUT shuts it down cleanly before the battery runs out, so it resynchronizes rather than corrupts when power returns. If the update path fails, the air gapped Harbor registry still holds the artifacts the port has already carried in and verified, the running versions stay pinned, and the watch keeps operating on the versions it has, because an update path that is down must never become an alarm path that is down.

PART II · CHAPTER 8

## The License Decides What the Operator Can Own

Every model was chosen against its license before its accuracy.

Chapter 7 placed the two inference tiers and sized the site server by the memory the work surface model needs. This chapter takes each model in turn and shows that the license, not the accuracy, decided what the operator could own before a single benchmark was weighed. Figure 7 shows the model stack: the work surface model and the transcription model on the port server, the detection model and the trackers on the wharf edge units, and the embedder beside the work surface where the record is read. Five models, each held under a license that permits the port to keep its weights, inspect them and show them to its regulators. The work surface model is gpt-oss-120b, a 117B parameter mixture of experts, 116.8B total and 5.1B active, served at MXFP4 on two 80 GB HBM class GPUs in the port's own server room. Its license is Apache 2.0 with no revenue trigger, so the port holds the weights outright, whatever its traffic or its income becomes. It was chosen because the roles the requirement already names, the alarm narrative, the protective moves shown as taken and waiting, and the harbor master's morning brief, are agentic work surface work, and because its United States origin open weights are weights a critical infrastructure port may inspect and self host. The transcription model is Parakeet TDT 0.6B v3, a 600M parameter token-and-duration transducer from a United States vendor, licensed CC-BY-4.0, which requires only that attribution be carried. It runs two continuous VHF channels, the bridge to bridge working channel and the port channel, on the same port server, well inside the ten second budget. It was chosen over a batch transcription model because the radio watch is a live stream: a file that closes after the alarm is needed is no watch at all. The detection model is RF-DETR, the Apache 2.0 licensed checkpoints from Nano to Large, run closed-set on the wharf edge units' NPUs with the COCO boat class for vessels and barges. The choice is deliberate about its boundary: the XL and 2XL checkpoints sit under the Platform Model License 1.0 and are excluded, so every weight on a wharf is Apache 2.0. It needs no training for this operator, which is the point: this design never trains weights. The embedder is nomic-embed-text-v2-moe, a 475M parameter mixture of experts under Apache 2.0, run at FP16 on the port server with Matryoshka truncation to 256 dimensions. It was chosen because the usual embedder candidates are not of United States origin and fail the operator's origin constraint; the memory and record retrieval for the brief needs a permissive, inspectable embedder the port can hold. The trackers are the Roboflow trackers, ByteTrack, OC-SORT and BoT-SORT, Apache 2.0, run camera-side on the edge units; they associate detections across frames, and the geometry of closest approach stays deterministic over the passing ship track.

![Figure 7. The five models, their placement, and the work each one does.](figures/figure_07.png)

Figure 7. The five models, their placement, and the work each one does.

### 8.1  The Model and Equipment Register

Table 4 records every choice the design stands on: each model with its license terms, the hardware classes and their sizing rules, the sensing, the patterns the design runs on, and the ground all of it runs on. It is the register a regulator or an engineer reads to check that nothing in the stack can pull the port's intelligence outside its boundary, and it is the shape another port can carry into its own brief as one of the sovereign AI reference architectures the series exists to show, swapping its own receivers, cameras and plans for this one's.

Table 4 · Model and Equipment Register

| The choice | What was picked | Why here |
| --- | --- | --- |
| Work surface model | gpt-oss-120b, 117B parameter MoE at MXFP4, Apache 2.0 | No revenue trigger; two 80 GB GPUs hold 70.1 GB against 160 GB; United States origin weights the port and its regulators can inspect |
| Radio transcription | Parakeet TDT 0.6B v3 transducer, CC-BY-4.0 | Streaming, not batch; two continuous VHF channels inside the ten second budget; attribution carried |
| Edge detection | RF-DETR Nano to Large, Apache 2.0 | Closed-set, no training for this operator; XL and 2XL checkpoints excluded under the Platform Model License 1.0 |
| Embeddings | nomic-embed-text-v2-moe, 475M, Apache 2.0, FP16 | United States origin permissive embedder; 256 dimension truncation keeps the record index small |
| Tracking | Roboflow trackers (ByteTrack, OC-SORT, BoT-SORT), Apache 2.0 | Camera-side identity across frames; closest approach stays deterministic geometry |
| Edge compute class | On-device AI units per wharf camera group, sealed fanless marine enclosure | Detection and tracking at the data; no part number, the class is chosen by role |
| Site inference server | One port server, 2 x 80 GB HBM class GPUs | Sized by the memory the largest model needs, 70.1 GB against 160 GB, never by a product name |
| Time synchronization | OCP Time Card class GNSS grandmaster with linuxptp and chrony | One clock disciplines the receivers, radios, cameras and alarms so the ten seconds are counted once |
| Cameras | Reuse the existing fixed wharf cameras first, then purpose placed fixed cameras and a thermal pair on the passenger wharves | Night, fog and backglare; no federal license is needed within the United States for a fixed thermal camera on the port's own wharf |
| Enclosures and power | Marine rated sealed enclosures with sunshields, mounts above flood stage, UPS with NUT v2.8.5 | Clean shutdown before the battery runs out, so units resynchronize rather than corrupt |
| Sensing | The port's own receivers on every wharf, the bridge to bridge and port channel radios, the PTP grandmaster | Position truth for every passing ship, and the radio call that is half of the first sign |
| Pattern: no training run | Pretrained and zero shot models only, with a kept record of decisions and outcomes that the next decision reads, and threshold calibration against retained history | The system improves through its record, never through weights |

PART III · CHAPTER 9

## Shadow Mode Comes Before Any Flag Is Trusted

The rollout earns each phase at a gate the operator can read.

Chapter 8 settled the models and the licenses that let the operator hold its own weights. This chapter settles the order in which the watch earns trust: each phase ends at a gate the operator can read, and nothing that sounds a public address or closes a wharf runs before the phase behind that gate has passed.

### 9.1  Phases, Workstreams and Gates

The rollout carries nineteen items across three phases, and every item belongs to one of the nine workstreams named in Chapter 4. Figure 8 shows the three phases, their item counts, their gates and the requirement coverage: all three requirements in the ask, seen, called and acted on, are covered by at least one item, with none partial and none a gap.

Phase 1, shadow watch on one wharf group, carries eleven items across five workstreams: passing ship watch, wharf cameras, radio listening, port network and sovereignty, and calibration and trust. The items include the ontology foundation layer, the agentic memory, the port's own vessel traffic receivers extended to cover every wharf, the fibre plant survey and the camera placement. Its exit gate reads on the wharf camera reuse survey and the new cameras placed to close what the survey finds: thresholds are not set before coverage is measured, and in this phase the watch records alarms without sounding anything, so the port's people watch it learn without depending on it.

Phase 2 carries six items across alarm and protective moves, people and adoption, port network and sovereignty, and records and brief. The items include the passing ship alarm on the deputy harbor master's and wharf supervisors' screens, the protective moves prepared and taken, and the named person approvals behind the one touch outside call. Its exit gate is protective moves prepared, taken and shown: the deputy's screen must show the moves already taken and the moves waiting before any of them fires on its own.

Phase 3 carries two items across records and brief and wharf fitness: fender, mooring point and gangway fitness drawn from the maintenance records, and the alarm truth and timing metrics standing in the harbor master's morning brief, read against the retained history.

![Figure 8. The three phases and their gates, and coverage of the 3 requirements across them.](figures/figure_08.png)

Figure 8. The three phases and their gates, and coverage of the 3 requirements across them.

### 9.2  What the Rollout Measures

The watch measures two clock readings above everything: seconds from the first sign to the alarm raised, and seconds from the alarm to the first protective move. Those two numbers appear in the morning brief beside every close pass, every alarm and every alarm a person found to be nothing, so the harbor master reads the watch's truth daily rather than at an annual review. The measurement matters outside the port as well as inside it: regulators treat the delay in reporting a casualty or a hazardous condition as an offence in its own right, as the fine against a master who reported a main engine breakdown late shows (Maritime-executive 2020), and United States Coast Guard rules require notification of hazardous conditions without delay (ECFR n.d.). The brief also counts the alarms a person closed as nothing, which is the number that tells the safety and emergency manager whether the thresholds are set at the right edge.

### 9.3  Lessons

**Shadow the alarms before anyone acts on them.** The phase one gate exists because a screen that cries wolf is worse than no screen: the watch records every alarm and every closing reason for a full phase before a single public address depends on it, and the adoption workstream teaches the deputies and supervisors to read the record, not to trust the label.

**Prefer the false alarm over the miss.** A steering gear can pass its morning test and still fail, and the mumbled radio call reporting it may be half heard in weather: the confidence threshold is set so that the machine errs toward raising the alarm a person closes, never toward silence.

**Gate every threshold to one name.** Thresholds drift when anyone can tune them, so the alarm threshold object carries the last changed by and change reason properties, and only the safety and emergency manager can move a value, with the change visible in the next morning brief.

### 9.4  What Is Still Open

Three questions remain open. Where no retained radio logs exist, the keyword tuning must run on live shadow listening, and settling it changes how conservative the confidence threshold must be. The threshold values themselves cannot be set until the coverage survey returns the real receiver picture along the river front, and settling them fixes the balance between the false alarm count and the miss risk. The order in which the deputy's screen ranks the waiting protective moves is a preference question only the deputies can answer, and settling it changes the alarm narrative the work surface drafts. None of the three blocks a gate; each is answered inside the phase whose items raise it.

Table 5 · Failure Modes

| What fails | What the design does |
| --- | --- |
| Receiver coverage gaps on the river | Phase one coverage survey and receiver siting before thresholds are set, with every uncovered stretch marked plainly on the deputy's screen |
| VHF audio degraded at distance and in weather | Keywords tuned on retained radio logs before the watch sounds anything, a confidence threshold that prefers a false alarm over a miss, and the hand logged radio log kept beside the machine transcript |
| False alarms erode the supervisors' trust | Every threshold change gated to the safety and emergency manager alone, and every alarm a person found to be nothing counted in the morning brief |
| The clock drifts across receivers, radios and cameras | The PTP grandmaster disciplines the time stamps of every source, and a sync fault raises an alarm rather than passing silently |
| The update path fails | The artifact and model registry sits inside the port's network, updates arrive as signed artifacts on site, and the watch keeps running on the weights it already holds |

PART III · CHAPTER 10

## The Intelligence Should Stay with the Operation That Produced It

What the design builds belongs to the operator.

Chapter 9 ended at the gate where the watch's truth stands in the harbor master's morning brief. This chapter settles who holds what the watch produced, because a system that watches the river for the port is worth little to the port if the intelligence inside it belongs to someone else.

### 10.1  What the Operator Holds

The operator holds four things outright. The first is the object model: fifteen objects with their typed links, built on the port's own berth, maintenance, radio and security records, and changeable by the port's own people through the work surface without anyone outside the estate. The second is the weights: gpt-oss-120b runs under Apache-2.0, which has no revenue trigger and permits self hosting and inspection, and Parakeet TDT 0.6B v3 runs under CC-BY-4.0 with attribution carried in the artifact, so the port may hold, inspect and run every model the watch uses, and its regulators may inspect them too. There are no fine-tunes to own: nothing is trained into weights, and the watch improves through its memory of decisions and the calibration of thresholds against retained history. The third is the decision record: every close pass, alarm, protective move and named person's approval is kept in a record nobody can delete, a record that also carries the port's notification duties, since federal rules require prompt notice of hazardous conditions (ECFR n.d.) and preparedness communications between ports, facilities and vessels (ECFR n.d.b). The fourth is the boundary: every receiver, camera, server and screen runs inside the port's own network, and no position, transcript or video leaves the estate, so the question of who else holds the port's data does not arise.

### 10.2  The Offer Behind the Design

CodeNinja designs systems of this shape for operators that must own the intelligence their operations produce, and this design maps onto that offer directly: Adaptive Operations covers the sensing of passing ships and the closest approach geometry over their tracks from the port's own receivers and cameras; Decision Systems covers the ranked protective moves a named deputy harbor master or wharf supervisor decides on; Hyper Ontology holds the governed object model; Hyper Pragma is the work surface on which the port's own people build and adjust their agents; and Sovereign Infrastructure is the ground the whole watch runs on, port-owned hardware, inspectable open weights and an operation that never leaves the port's boundary. The design itself was produced on Praxis.

PART IV · CONCLUSION

## The Pattern Repeats Wherever Systems of Record Do Not Meet

Seen whole, the design is one object model over the systems a public river port in the United States already runs, with inference placed where the data is and every decision left to a named person.

Running the same shape elsewhere takes the same four things: the named systems, an object model anchored in them, a first gate that can stop the work cheaply, and the license posture that lets the operator own what it learns.

PART IV · CHAPTER 11

## How Praxis Contextualized and Reasoned This Design

Every choice above traces back to something Praxis recorded reading.

Chapter 10 closed the argument for keeping the intelligence with the operator that produced it. This chapter opens the record of how the design was reached, so that a reader can trace any choice above back to the reading that justified it rather than take it on trust. Every design in this series is produced on Praxis, the platform for designing physical AI systems, and this chapter lets a reader trace any choice back to what justified it. Figure 9 carries that record on one page: the ask, the family and industry Praxis assigned, what it read, the eight lenses, the patterns adopted and set aside, and the equipment classes the reasoning landed on.

### 11.1  Contextualizing the Ask

The ask arrived as a safety requirement in the operator's own words: run passing vessel safety along river wharves, so a ship that loses steering near a moored passenger vessel is seen, called and acted on in seconds, not minutes. Praxis assigned it to the physical AI family, with system of context as its adopted pattern, and to the Maritime and Ports industry. The plan read the recorded ask with the port's own description of its wharves, traffic and people; the named source systems with their provenance classes and directions; the model register with each license and footprint; the stack shelf with a choice, class or product, for every layer; the hardware classes and sizing rules; and the public casualty record that set the requirement.

![Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.](figures/figure_09.png)

Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.

### 11.2  The Lenses

Table 6 records the eight lenses, what each could see, what each cited and what each contributed. One lens returned nothing and is shown as a gap.

Table 6 · The Lenses and What They Contributed

| Lens | Could see | Cited | What it contributed |
| --- | --- | --- | --- |
| First principles | no corpus shelf | 4 | The maritime and ports brief's container terminal world is the wrong shape for a river wharf port, so its terminal, equipment control and gate items were set aside while its physical constraints carried straight in: salt air, wind, night, fog and flood stage. |
| Case studies | the case study shelf | 2 | The terminal builds on the shelf do not match this watch, but a port authority's storm surge recovery record carried over: flood depth is a design load for wharf electrics, edge units and the operations room. |
| Tooling and recency | the tooling and recency shelf | 4 | Four United States origin open weight models, each checked against its card: gpt-oss-120b (116.8B total, Apache 2.0, about 61 GB at MXFP4, held on two 80 GB HBM class GPUs), Parakeet TDT 0.6B v3 (CC-BY-4.0, streaming), RF-DETR Nano to Large and nomic-embed-text-v2-moe (both Apache 2.0). |
| Hardware and equipment | the hardware and equipment shelf | 4 | Four equipment entries shaped the ground: an Open Time Card class PTP grandmaster, rugged enclosures with a UPS and NUT shutdown, fixed thermal cameras for night and fog, and the decision to reuse the existing wharf cameras first. |
| Rules and regulations | the rules and regulations shelf | 3 | 33 CFR 105.275 (monitoring, lighting and surveillance), 33 CFR 101.650 (cybersecurity measures) and 33 CFR 101.305 (reporting of incidents and breaches of security) set what the facility must watch, protect and report. |
| Approach | the approach shelf | 5 | Shadow mode before control, sunset and rollback, ordering events by synchronized time, override with loud degradation, and phases earned at gates: the watch records alarms without sounding anything until coverage is measured. |
| History | the history shelf | 0 | No history note was opened; the requirement's own cited incident, a steering failure and strike on a moored river cruise vessel, is the incident record the design answers. |
| Domain fusion | no corpus shelf | 2 | The system of context pattern, an ontology projected over the systems of record, fused with the sector's rule never to stand in front of the berth and maintenance systems: the watch reads them and never replaces them. |

### 11.3  Patterns Adopted and Set Aside

The design adopted the layered pattern with one adapter family between the systems of record and the object model, on the argument that the port's berth, maintenance and emergency systems stay exactly as they are and are reached by purpose built read and granted write adapters. It set aside the one way data transfer pattern because the whole watch runs inside the port's network and no analytics zone exists outside it. It set aside tag based positioning of people because the requirement bars new sensors on vessels and positions come from the port's own picture. It downgraded the event streaming layer to a class rather than a product, and it set aside a frontier inference cluster, because a single node of two 80 GB HBM class GPUs holds the work surface weights with KV room beside them.

### 11.4  Where the Reasoning Lands

The reasoning lands on equipment classes rather than part numbers: one port server with two 80 GB HBM class GPUs holding the work surface weights, sealed fanless on-device AI units per wharf camera group, an OCP Time Card class GNSS grandmaster for time, fixed and thermal cameras on the passenger wharves, and fibre along wharves the port already owns, so nothing contended sits inside the ten second path. Every choice traced above rests on recorded reading, and nothing in this design is inferred beyond it.

Appendix A

## What the Port's Own Inference GPUs Cost Over Three Years

The paper is written for a public river port in the United States, with every model running on port-owned hardware inside the port's own network and nothing leaving the estate (chapter 3, section 3.3; chapter 7). This appendix therefore prices for the United States, with the national average commercial and industrial electricity prices for power and the AWS US East (N. Virginia) region, us-east-1, as the rental reference. The design has one GPU hardware line: "one port server, 2 x 80 GB HBM class GPUs" (Table 4, "Site inference server"), serving gpt-oss-120b, Parakeet TDT 0.6B v3 and nomic-embed-text-v2-moe (chapter 7, section 7.1; chapter 8). The wharf edge units are named by class, "one per wharf camera group", without a count or a part (chapter 7, section 7.1; Table 4, "Edge compute class"), so they carry no line here. The paper sizes the cards, not the server around them, and gives no power figure, so this appendix prices the two cards with support and their maximum power draw and leaves the host chassis out rather than guess one. The cards are priced two ways: owned, from a published reseller price with support and power added, and rented, from the AWS price files for us-east-1, on demand and on the two three year all upfront plans. Every input is dated and cited, and the arithmetic is shown.

### A.1 The Answer

Owning the two cards for three years costs **about 75,200 US dollars**, inside a range of 70,500 to 78,500. Renting the same two 80 GB GPUs around the clock costs **about 136,000 dollars** on the deepest three year commitment (AWS EC2 Instance Savings Plans, all upfront, for two p5.4xlarge in US East (N. Virginia)), **about 241,000 dollars** on the three year Compute Savings Plan, all upfront, and **about 361,600 dollars** on demand. Against the deepest commitment, ownership of the cards costs **a little over half** (75,227 / 135,966 = 0.55, and 0.52 to 0.58 across the range); against on demand, about a fifth (75,227 / 361,613 = 0.21). The rented instances include their host servers and the owned line does not, so these ratios favour ownership by the price of one host server, which the paper does not size. Renting is a price reference only: every rented option would carry the vessel positions, the radio transcripts, the wharf video detections and the decision record outside the port's own network, which its own requirement rules out (chapter 3, section 3.3; Table 2, "Where the models run"; chapter 7, section 7.3). gpt-oss-120b and nomic-embed-text-v2-moe carry Apache-2.0 and Parakeet TDT 0.6B v3 carries CC-BY-4.0, which asks only for attribution (chapter 8; Table 4), so there is no license line.

### A.2 What the Hardware Would Cost

| Option | Basis | Three year cost (USD) |
| --- | --- | --- |
| Owned, in the port's own server room | Two NVIDIA H100 80 GB PCIe cards in one server, with support and power, host server excluded, broken out below | 70,500 to 78,500, typical 75,200 |
| AWS, US East (N. Virginia), on demand | Two p5.4xlarge, each one NVIDIA H100 with 80 GB of HBM3 (AWS 2026c), at 6.88 dollars an hour each (AWS 2026b), 26,280 hours; outside the port's network | 361,613 |
| AWS, US East (N. Virginia), three year Compute Savings Plan, all upfront | Two p5.4xlarge at 4.58483 dollars an hour each (AWS 2026a), 26,280 hours; outside the port's network | 240,979 |
| AWS, US East (N. Virginia), three year EC2 Instance Savings Plan, all upfront | Two p5.4xlarge at 2.58688 dollars an hour each, the deepest three year plan for this instance in the region (AWS 2026a), 26,280 hours; outside the port's network | 135,966 |

The purchase option priced as the rental reference is the three year EC2 Instance Savings Plan, all upfront, the lowest three year rate the us-east-1 file lists for p5.4xlarge: the partial upfront and no upfront three year Instance plans list 2.752 and 2.97216 dollars an hour (144,645 and 156,217 for two instances over three years) (AWS 2026a). Two one GPU instances are priced because AWS lists no two GPU H100 instance; together they carry the 160 GB the paper's node holds (chapter 7, section 7.1), though as two hosts rather than one, which the tensor parallel split of the work surface model across both cards would have to bridge. Egress, storage, the network link to the region and the operating system's own support are excluded, and the all upfront plans are paid in full on day one, so every rented figure is a floor.

The owned line, item by item:

| Line | Basis | Three year cost (USD) |
| --- | --- | --- |
| Cards | Two Supermicro GPU-NVH100-80, NVIDIA H100 80 GB HBM3 PCIe 5.0 cards (NVIDIA part 900-21010-0000-000), 350 W each, listed at 27,295.40 dollars each and marked out of stock with orders taken on contact (Supermicro 2026) | 54,591 |
| Support | 8 to 12 percent of hardware value a year (Introl 2026), 10 percent typical, over three years | 13,102 to 19,653, typical 16,377 |
| Power | 2 x 350 W (Supermicro 2026) x 26,280 hours = 18,396 kWh, times a power usage effectiveness of 1.6 (above the 1.54 industry average, Uptime Institute 2025) = 29,434 kWh, at the United States average industrial price of 9.64 cents per kWh or the average commercial price of 14.47 cents per kWh, August 2026 (EIA 2026) | 2,837 to 4,259, typical 4,259 |
| **Total** | Low: 8 percent support, industrial price. High: 12 percent, commercial price. Typical: 10 percent, commercial price, because a public port buys power as a commercial customer, though the paper names no state and no tariff | **70,530 to 78,503, typical 75,227** |

The power line is a ceiling: it takes both cards' maximum draw around the clock, while the work surface model drafts alarm narratives and a morning brief on demand and the alarm math itself is deterministic geometry that needs no GPU (chapter 7, sections 7.1 and 7.2), so the cards will rarely hold full draw. It uses national average prices because the paper names no state; the port's own tariff will differ. The card price is the one read for the ep77 appendices on 15 December 2026; the store refused a scripted read on 22 December, so it was not re-read, and a written quote will differ. The price is before sales tax, freight and installation.

Why this hardware: the paper's sizing line is explicit, "117B parameters at INT4, 0.5 bytes per parameter, equals 58.4 GB of weights; multiplied by a 1.2 planning factor for KV cache and activations, the GPUs must hold 70.1 GB. One node of 2 x 80 GB, that is 160 GB, holds the weights with room beside them for concurrent alarm and brief sessions" (chapter 7, section 7.1), and Table 4 fixes "One port server, 2 x 80 GB HBM class GPUs". The H100 at 80 GB of HBM3 is that card class, as Supermicro's PCIe listing and as p5.4xlarge, whose one H100 carries the same 80 GB (AWS 2026c).

### A.3 What the Price Does Not Include

- **Export control, which is not a line here.** The cards are bought and run inside the United States, and the paper makes no export claim beyond noting that a fixed thermal camera on the port's own wharf needs no federal license (Table 4, "Cameras"); nothing is priced or asserted for it.
- **The host server for the cards**, which the paper names as one port server without sizing a chassis, processor, memory or storage (chapter 7, section 7.1; Table 4). The rented instances include theirs.
- **The wharf edge units, cameras, thermal pairs, enclosures, UPS units, fibre and the PTP grandmaster**, which the paper names by class (Table 4) but does not count, because the camera reuse survey and the coverage survey of Phase 1 set those numbers (chapter 9, section 9.1).
- **The software of the rest of the stack**: the event backbone (a class), InfluxDB 3 Core, MediaMTX with Frigate NVR, ONNX Runtime, vLLM, K3s, Harbor, linuxptp with chrony, and Prometheus, Grafana and Loki are chosen but not sized (chapter 4, Table 7).
- **Everything the paper's scope boundary keeps out**: new sensors on any vessel, tag based positioning of people, and any training into weights (Table 2, "Out of scope"). The berth management, maintenance, emergency notification and security video systems are the port's own and carry no line here.
- **People**: the harbor master, the deputy harbor masters, the wharf supervisors, the safety and emergency manager and the small IT team, whom every option carries.
- **Sales tax, freight and installation** on the hardware, which a written quote settles, and residual value at the end of three years.
- **A closed model token comparison**, which is not printed because the paper states no token volume for the work surface.

### A.4 Sources for This Appendix

- AWS. 2026a. EC2 Instance and Compute Savings Plans price file, region index and us-east-1, version 20261218201744 (published 18 December 2026, 20:17 UTC, still the current version in the region index on 22 December 2026), as read 22 December 2026; p5.4xlarge, Linux, RunInstances, shared tenancy: 3 year All Upfront p5 EC2 Instance Savings Plan 2.58688, Partial Upfront 2.752, No Upfront 2.97216; 3 year All Upfront Compute Savings Plan 4.58483 dollars an hour. <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/current/region_index.json> and <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/20261218201744/us-east-1/index.json>
- AWS. 2026b. EC2 on demand price data for the AWS pricing page, Linux, shared tenancy, US East (N. Virginia), published 22 December 2026, 00:01 UTC, as read 22 December 2026; p5.4xlarge 6.88 dollars an hour, 16 vCPU, 256 GiB of memory. <https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia>)/Linux/index.json
- AWS. 2026c. Amazon EC2 P5 instances, p5.4xlarge, one NVIDIA H100 GPU with 80 GB of HBM3, as read 15 December 2026 for the ep77 appendices. <https://aws.amazon.com/ec2/instance-types/p5/>
- EIA. 2026. Electric Power Monthly, Table 5.6.A, Average Price of Electricity to Ultimate Customers by End-Use Sector, August 2026 data, U.S. Total: commercial 14.47 and industrial 9.64 cents per kWh, as read 8 November 2026 for the ep40 appendices and not re-read. <https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a>
- Introl. 2026. GPU infrastructure TCO model, "Vendor support agreements typically cost 8-12% of hardware value annually", as read 2 November 2026 for the ep34 appendices. <https://introl.com/blog/gpu-infrastructure-tco-model-5-year-enterprise-ai-deployment>
- Supermicro. 2026. Supermicro NVIDIA H100 PCIe Gen 5.0 x16 Graphics Card, GPU-NVH100-80, NVIDIA part 900-21010-0000-000, 80 GB HBM3, 350 W TDP, listed at 27,295.40 dollars, out of stock, as read 15 December 2026 and refused to a scripted read on 22 December 2026. <https://store.supermicro.com/us_en/supermicro-nvidia-h100-pcie-gen-5-0-x16-graphics-card-gpu-nvh100-80.html>
- Uptime Institute. 2025. Global Data Center Survey 2025, average annual PUE of 1.54, as read 2 November 2026 for the ep34 appendices. <https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025>

SOURCES

## Source Register

MPA. 2026. Reporting of Marine Casualties and Incidents under Section 107 of the Merchant Shipping Act 1995, Shipping Circular No. 16 of 2026. <https://www.mpa.gov.sg/api/media/08c97ee9-bee5-4feb-9d4e-a5b9c8610614/sa_no_16_of_2026.pdf>

ECFR. n.d. eCFR, 33 CFR Part 160 Subpart C, Notification of Arrival, Hazardous Conditions, and Certain Dangerous Cargoes. <https://www.ecfr.gov/current/title-33/chapter-I/subchapter-P/part-160/subpart-C?toc=1>

ECFR. n.d.b. eCFR, 33 CFR Part 101 Subpart C, Communication (Port, Facility, Vessel). <https://www.ecfr.gov/current/title-33/chapter-I/subchapter-H/part-101/subpart-C>

Maritime-executive. 2020. Master Fined for Delay in Reporting Main Engine Failure. <https://maritime-executive.com/article/master-fined-for-delay-in-reporting-main-engine-failure>

Nzcity. 2022. The Transport Accident Investigation Commission believes emergency service delays didn't contribute to a fatal boat capsize in 2022. NZ City news. <https://home.nzcity.co.nz/news/article.aspx?id=419850>

---

### About CodeNinja

CodeNinja is a Middle Eastern American artificial intelligence lab and system of context company. It builds sovereign self-improving systems that organizations own, run inside their own boundary and improve with every decision they make.

[codeatoms.ai](https://codeatoms.ai)
