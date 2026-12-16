# Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States

Canonical: https://codeatoms.ai/connected-machine-defence-us/
PDF: https://codeatoms.ai/connected-machine-defence-us/paper/connected-machine-defence-us.pdf
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai), a fully owned subsidiary of CodeNinja

VERTICAL-DRIVEN ARCHITECTURES · DISCRETE MANUFACTURING & AUTOMOTIVE · DESIGNED WITH PRAXIS · DECEMBER 2026

# Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States

Connected Machine Defense: One Living Model of the Machines, Builds, Orders and Accounts a Farm Equipment Maker Already Runs, Defended at the Two Doors Every Outside Command Uses

Muhammad Umar, Cofounder, CodeNinja

For the leaders accountable for discrete manufacturing & automotive operations, their supervisors, and the data and platform engineers who would build and run it.

---

Vertical-Driven Architectures is a CodeNinja series of system designs. Every design in the series is driven by a real-world problem and scenario in a single industry, and every one is designed on Praxis, CodeNinja's platform for designing physical AI systems. Operations are described by class, never by name.

At a glance

## Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States

**What this is.** An open reference architecture for system design in physical AI, built for a farm equipment maker in the United States with two plants, a precision farming unit that builds guidance displays, steering kits and telematics modems, more than 40,000 connected machines in the field, an eleven person IT team and no security operations staff, where owning the one inference node that runs it costs about 477,000 US dollars over three years. When an intruder gets in, the design joins the logins, remote sessions, machine commands, firmware builds and orders that today sit in ten separate systems into one record, so the operator can name within a day every machine, account, build, order and command that was touched, and it holds every outside command at the two doors for a named person's yes. The models run entirely on the operator's own hardware in its in-country data center, under the national disclosure rules for cybersecurity incidents and the automotive quality management standard. It is written for the plant IT managers, the chief information officer and the general counsel, and the platform, data and security engineers who would build and run it. This is an illustrative scenario: the operator is described by class, never by name.

**The answer in numbers.**

| Part | The design |
| --- | --- |
| Sources | Ten sources read in place through three adapter families (ERP, integration, telemetry): the ERP, the manufacturing execution system at each of the two plants, the telematics platform and its command channel, the firmware build and signing server, the dealer portal, the identity directory, the remote access gateway and the ticketing system, plus the plant shift log and the precision unit support log; every source is read only, and the one added visibility is read-only SPAN capture at the two doors every outside command already uses |
| Object model | 15 typed objects with 12 typed links, from the plant, connected machine, telematics modem, display kit, line station and test bench through the production order, sales order, shipment, firmware build and ticket to the account, remote session, machine command and named approver; each anchored in exactly one system of record, published as JSON for reuse |
| Models | Three open weight models, self hosted on one node: GLM 5.3 (753B parameters filed, INT4, GLM-5.3 license permitting commercial use) as the frontier work surface; gpt-oss-120b (Apache-2.0, United States origin) for ontology maintenance and the touched list narrative; gpt-oss-20b (Apache-2.0, United States origin) for door event triage; the hold or pass decision is deterministic and no model call sits in the path of a command; nothing is trained, fine tuned or distilled |
| Compute | One inference tier in the operator's in-country data center, on its own hardware with no cloud service in the path: one node of eight 80 GB HBM class GPUs (640 GB), about 10 kW to plan, holding GLM 5.3's 376 GB of INT4 weights (452 GB with the 1.2 planning factor) and both smaller models; nothing is placed at the plants or on the machines |
| Rollout | Three phases carrying 19 scope items (10, 6 and 3), each earned at a gate, never a date: run the business on one living model, whose gate is plant managers reading the morning brief from their own records; watch-only at the two doors for ninety days, logging what the gate would have held beside what passed; then enforcing, decided in writing on that paired record, with an intrusion rehearsal and touched list drill; 6 of 6 requirements covered |
| Three-year cost | About 477,000 US dollars to own the node for three years (a range of 437,000 to 496,000: node, support and power at national average prices), against about 544,000 to rent the same eight GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs about seven eighths of it, and about 1.45 million on demand, against which it costs about a third. Renting is a price reference only, because every rented option would put the commands, sessions and orders outside the perimeter with a cloud service in the path (Appendix A) |
| Human control | Three deterministic checks (a thing we know, a move we allow, the named person's yes) hold or pass every outside command; five named approval roles disposition every hold in one queue tied to the identity directory; the gate runs watch-only for ninety days before enforcing; the doors fail to hold, never open; the touched list is written in the plant's own vocabulary so the general counsel can read it alone; and if the platform is switched off the plants keep building and the machines keep running exactly as today |

**Reuse it.** The object model, the model register and the figures are free to reuse under CC BY 4.0. Cite as <https://codeatoms.ai/connected-machine-defence-us/.>

**Made with.** Reasoned on [CodeNinja Praxis](<https://codeatoms.ai/praxis/>), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](<https://codeatoms.ai/hyper-ontology/>), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show connected-machine-defence-us`. Both are in beta; access by request.

ABSTRACT

## The Answer Already Exists in the Systems the Operation Runs

[Sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) start from a question an operation cannot answer, and this one belongs to a farm equipment maker in the United States whose machines, orders, firmware builds and access logs sit in separate systems, where nobody can put a login, a command and an order side by side without a week of work.

The design reads 10 source systems through 3 adapter families into one object model of 15 objects, runs 7 services over it and opens 5 surfaces to the people who decide, with 3 models placed where the data is. One living model over the eight systems of record the operator already runs holds its machines, modems, kits, firmware builds, orders, stations, benches, accounts, sessions, commands and tickets, each with its normal state listed first, and the same model then defends the business at the two doors every outside command already uses, with three deterministic checks (a thing we know, a move we allow, the named person's yes) running watch-only for ninety days before enforcing. When something gets through, the touched list, every machine, account, build, order and command the intruder touched, in order, with what each touch changed, is assembled from the one record within a day, read by the general counsel without a security engineer in the room, and every attempt, held or not, is kept. All of it runs on the operator's own hardware in its own data center in the United States, on open weights its engineers can inspect.

The paper covers the operation and the problem its systems cannot answer, the constraints, the stack, the object model, ingestion, inference placement, the models and their licenses, the rollout and its proof, ownership, and finally how Praxis contextualized and reasoned the design.

---

![Figure 1. Connected machine defense on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.](figures/figure_01.png)

Figure 1. Connected machine defense on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.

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

[Sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) for manufacturing are usually argued from a technology choice; this design is argued from a question the operator already owns and cannot answer. The abstract claimed the touched list can exist on the day an intruder is found, and this chapter sets out that question, the data it needs, the cost of leaving it unanswered, and the operation that must answer it with the people and systems it already has.

### 1.1  The Question and the Data It Requires

The question, in the operator's own words, is this: when an intruder touches its systems, name within a day every machine, account, order and command they touched, in order, with what each touch changed. Answering it requires no fact the operation does not already hold, only facts it holds apart: which account entered which system and when, which engineer or supplier opened a session into a plant system or the signing server, which firmware build was signed with which key inside or outside the build calendar, every command sent to every connected machine through the command channel, and the order, shipment and dealer standing behind each machine and kit. The answer must also satisfy two regimes. As a listed company in the United States, the operator is bound by national disclosure rules for cybersecurity incidents, which demand a prompt statement to shareholders when an incident is reasonably likely to be material. As a manufacturer certified under IATF 16949:2016, the quality management standard published by the International Automotive Task Force, the plants depend on traceable production and product records (Iatfglobaloversight 2016). An answer that cannot trace a held command to its order, or a touched kit to its test bench, fails both regimes at once.

### 1.2  The Documented Cost of Not Knowing

The operator's trigger is a public filing by a peer. In late 2026 a peer manufacturer in the same country disclosed unauthorized access by a third party to the business and manufacturing systems of one of its technology units; operations at some of that unit's facilities became temporarily unavailable, its ability to fulfill orders was impaired, and shareholders were told the incident was reasonably likely to have a material effect on the quarter and the year. Three weeks after detection, the full scope, nature and impact were still unknown. The operator read that filing and recognized itself: its machines, its orders, its firmware builds and its access logs sit in separate systems, and nobody can put a login, a command and an order side by side without a week of work. The pattern behind that silence is documented across the sector. Events that no system joins are events that no record holds: the head of the Safe in India Foundation found that auto sector businesses actively avoid reporting even serious accidents and injuries, so events go unrecorded rather than investigated (Indiaspend 2023). Where controls and records do fail, the cost carries a figure, as one manufacturing firm in the United Kingdom learned when it was fined £1.3 million after a worker was fatally struck by a machinery part, having admitted its failure of the employer duty (BBC 2025). For this operator the exposure is disclosure itself: it could not tell its dealers which machines were touched, its board which orders were lost, or its shareholders what it would cost.

### 1.3  The Operation as a Scenario

The operator is a farm equipment maker: tractors, planters and sprayers built at two plants by about 2,400 people. Its precision farming unit, about 300 people, builds the guidance displays, steering kits and telematics modems fitted to its own machines and sold as retrofit kits for other makers' machines. More than 40,000 machines in the field are connected through those modems and supported through about 190 dealers in fourteen states. It is a listed company, with a plant IT manager at each plant, a chief information officer, an eleven-person IT team and no security operations staff, and it has stated it will not hire one. The people in the loop, by role, are the plant IT managers and plant managers at both plants; the line and test staff at the stations and benches; the precision unit's engineering lead and support lead; five named approval roles who must give the yes before an outside command passes; and the general counsel, who must be able to read the answer alone. The physical environments are the two plants with their line stations and test benches, an in-country data center on the operator's own site, the dealer network, and the connected machines in the field. The scenario holds ten named source systems, two plants and the approval and leadership roles named above, and every decision in this paper works within those counts rather than adding to them.

PART I · CHAPTER 2

## Every System Sees One Slice of the Operation

Each system of record sees its own part of the answer and none sees the whole.

Chapter 1 established the question and the operation that must answer it. This chapter shows why no system the operator owns can answer it today, because each system of record sees one slice and the question lives in the joins between them.

### 2.1  What Each System Sees

The ERP sees the commercial skeleton: orders from dealers and end buyers, bills of material, shipments and invoices. It misses the physical life of what it sells, so it cannot say which machine or modem stands behind an order, which account touched that order, or which command reached those machines in the field. The manufacturing execution systems at the two plants see production from the inside: production orders, line stations, test benches, and the built, tested and boxed record for every display kit. They miss who opened a session into the plant to make a change, and everything that happens to a kit after it ships. The telematics platform and its command channel see the field: every connected machine, its modem, firmware version, last contact and every command sent to it. It misses the business behind the machine, meaning the order, the dealer and the account that requested the command, and it cannot tell a legitimate support push from an unusual one on its own. The firmware build and signing server sees what code exists: each signed build, its signing key and its slot in the build calendar. It misses where those builds went, which machines and kits carry them, and which sessions touched the keys. The dealer portal sees the commercial and support relationship: orders, warranty claims and the remote sessions dealers open into machines. It misses the plant and build side of those machines. The identity directory sees accounts, roles, supplier identity and normal working hours, but not what those accounts actually did in each system. The remote access gateway sees every session by engineers and suppliers into plant systems and the signing server, but not what a session's target system or order was. The ticketing system sees the work being tracked, but none of the events upstream of the ticket. The plant shift log and the precision unit support log see the plants' and the unit's own daily record, but not the digital events that should explain their entries. Figure 2 sets these views side by side, each system's slice converging on the question none of them can answer.

![Figure 2. Ten systems, each seeing one part of the answer. The question needs all of them in one place at once.](figures/figure_02.png)

Figure 2. Ten systems, each seeing one part of the answer. The question needs all of them in one place at once.

### 2.2  What None of Them See Together

No system holds a login, a session, a command, a build and an order in one argument, and that is precisely the shape of the answer the question demands. In practice the cost is paid in person-weeks: putting one login beside one command beside one order takes a week of manual extraction and reconciliation across ten systems, so an answer assembled after an incident arrives late and partially, which is the three-week pattern the operator watched a peer live through in public. The touched list the operator wants is not more monitoring; it is the join, made once and kept, so that the day it is needed the list already exists.

PART II · CHAPTER 3

## Four Constraints Shape Everything Downstream

The goals, the scoping decisions and the exclusions were fixed before any component was chosen.

Chapter 2 showed that the answer fails in the joins, not in any single system. This chapter fixes the four goals that shape everything downstream, the scoping decisions taken against them, and the alternatives the design set aside with reasons, all settled before any component was chosen.

### 3.1  Run the Business on One Living Model Before Defending It

The first goal is a single living model of the connected machine business: machines, modems, kits, firmware builds, orders, stations, benches, accounts, sessions, commands and tickets, each thing with its normal state listed first. It is hard in this industry because the ten source systems stay exactly where they are, each remaining the system of record for its own data, and the same physical thing is a different string in each: one machine is identified one way in the telematics platform, another in the ERP and a third in the gateway logs. A model that cannot reconcile those names names the wrong machine in the touched list, so reconciliation is a first-class deliverable and not a cleanup task.

### 3.2  Every Defense Decision Belongs to a Named Person

The second goal is to defend the business with the same model at the two doors every outside command already uses, the command channel and the remote access gateway, using three deterministic checks: a thing we know, a move we allow, and the named person's yes. It is hard because the operator has an eleven-person IT team, no security operations staff and a stated refusal to hire one, so an anomaly score that needs interpretation has nobody to interpret it. Five named approval roles must carry the approval load without fatigue, and the gate must first run watch-only for the ninety days the plan sets, holding nothing while it logs what it would have held beside what actually passed.

### 3.3  The Touched List Must Be Readable Alone, Within a Day

The third goal is the touched list: every machine, account, build, order and command the intruder touched, in order, with what each touch changed, assembled from one record within a day and read by the general counsel without a security engineer in the room, with every attempt, held or not, kept. It is hard because the underlying records live in ten formats of unproven completeness, and a record only a specialist can read fails the operator's own judgement line. Every hold, alarm and list entry must therefore be written in the plant's own vocabulary of machines, kits, orders and dealers, and every gap in the records must surface as a named gap rather than a silent hole.

### 3.4  The Intelligence Stays Inside the Boundary

The fourth goal is ownership: everything runs on the operator's own hardware in its in-country data center on United States-origin open weights, with no cloud service in the path, no new sensors on lines or machines, and never a seat in a line controller's loop or a machine's safety systems, so that if the system is switched off the plants keep building and the machines keep running exactly as today. This is the constraint that makes the design one of the sovereign AI reference architectures rather than another monitoring product: the weights, the record of decisions and the boundary all belong to the operator that produced them. It is hard in this industry because plant uptime and certified quality processes leave no room for new instrumentation or control-loop intervention, and listed-company data governance leaves no room for records leaving the boundary.

### 3.5  Scoping Decisions

Three scoping decisions carry the four goals, each buying something specific at a stated cost, and Table 1 records them as they were taken.

Table 1 · Scoping Decisions

| Decision | What it buys | What it costs |
| --- | --- | --- |
| Read all ten systems through adapters and replace none | The living model without a migration program, with every system of record keeping its own authority | Adapter maintenance, and the model inherits each system's record gaps and naming differences |
| A deterministic three-check gate with the named person's yes | Holds that a named person can defend to the board, and a decision record the next decision reads | Latency on every outside command, and an approval workload carried by five named roles |
| Watch-only at both doors before enforcing | A paired record of what the gate would have held against what passed, and a false-hold threshold set in writing | A watch period in which the gate observes and does not stop, and per-account, per-hour tuning work before cutover |

### 3.6  What the Design Chose Against

Each row in Table 2 records a place where a real alternative was weighed and set aside, and the last row fixes the boundary of the work itself.

Table 2 · What the Design Chose Against

| Where | What was picked | Instead of, and why |
| --- | --- | --- |
| Inference hosting | One node of eight 80 GB GPUs in the operator's own data center | A cloud inference service, because no cloud service may sit in the path and the weights must be weights the operator holds |
| Gate logic | Three deterministic checks: a thing we know, a move we allow, the named person's yes | An anomaly-scoring engine, because a score nobody owns cannot be defended by an IT team with no security operations staff |
| Model improvement | Open-weight models for triage, drafting and ontology work, improved through memory over their own decisions | Fine-tuned or trained weights, because nothing is trained into weights and the inspectable-weights posture is part of the ask |
| Visibility | Read-only SPAN capture at the two doors | New sensors on lines or machines, which the requirement forbids outright |
| Approvals | An in-system approval queue tied to the identity directory | An alarm box or emailed alerts, because five named roles must give the yes inside one queue |
| Scope boundary | Out of scope: replacing, rehosting or consolidating any system of record, and any seat in a line controller's loop or a machine's safety systems | A consolidation program or a control-loop seat, because each system stays the system of record and the plants must keep building with the system switched off |

PART II · CHAPTER 4

## One Stack Runs From the Systems of Record to the Surfaces

Systems of record below, one object model in the middle, services and surfaces above.

Chapter 3 fixed four constraints: no system of record replaced, no new sensors on lines or machines, no cloud service in the path, and a record a plant manager can read without a security engineer in the room. This chapter lays out the stack that satisfies all four at once: the pattern, the stages, and the one shape another team can lift whole.

### 4.1  Why the Layered Pattern Fits

The pattern is three layers with one direction of flow. Below sit ten sources: the eight systems of record, from the ERP and the manufacturing execution system at each of the two plants to the telematics platform and its command channel, the firmware build and signing server, the dealer portal, the identity directory, the remote access gateway and the ticketing system, plus two operational logs, the plant shift log and the precision unit support log. In the middle sits one object model of fifteen objects with typed links, covering machines, modems, kits, builds, orders, stations, benches, accounts, sessions, commands, tickets and approvers. Above sit seven services, five surfaces and the three models that power them.

The pattern fits because the operator's problem is a join problem, not a sensing problem: the records already exist, and nothing downstream can be built until they share one vocabulary. Figure 3 shows the layered stack with the counts at each layer and the single direction of flow, sources to surfaces, with no layer reaching past the one below it.

![Figure 3. The layered stack: 10 sources, 3 adapter families, 15 objects, 7 services and 5 surfaces.](figures/figure_03.png)

Figure 3. The layered stack: 10 sources, 3 adapter families, 15 objects, 7 services and 5 surfaces.

### 4.2  The Stack Stage by Stage

Table 3 walks the stack from the records the operation already trusts to the surfaces a named person reads. Two stages carry the design's weight. Sensing adds no device to any line or machine: the one added visibility is read-only capture at the two doors, the telematics command channel and the remote access gateway, where outside commands already pass. Inference runs entirely in the operator's own data center on one node of eight 80 GB GPUs, because every source sits on the same network and no plant needs a model of its own. Table 7 sets the same stack out layer by layer, component by component, with the choice at each layer and the reason for it, and the two tables read against each other: the stages here carry responsibility, the layers there carry decisions.

Table 3 · The Stack, Stage by Stage

| Stage | What it is responsible for | How |
| --- | --- | --- |
| Sources | Hold the operational truth: orders, builds, sessions, commands, tickets | Ten named systems, all read only, none replaced |
| Sensing | Watch the two doors every outside command uses | Read-only capture at the telematics command channel and the remote access gateway |
| Adapters | Own the contract from each source into the model | Three families: the ERP, integration and telemetry adapters |
| Object model | Make the join the systems never made | Fifteen objects with typed links in Hyper Ontology |
| Inference | Serve the three models where the data already is | GLM 5.3 open weights, gpt-oss-120b and gpt-oss-20b on vLLM, one node of eight 80 GB GPUs |
| Services | Turn the joined model into decisions | Seven services, from one living model to the touched list |
| Surfaces | Put each decision in front of a named person | Five surfaces: the morning brief, three approval queues, the plain-language record |

Table 7 · Architecture, Layer by Layer

| Layer | Component | Choice | Why |
| --- | --- | --- | --- |
| Event streaming and messaging | by class, no product named | Product | Apache Kafka 4.4 |
| The ontology or graph store | by class, no product named | Product | Hyper Ontology |
| Time series and telemetry storage | by class, no product named | Product | InfluxDB 3 Core |
| Video ingest, recording and management | by class, no product named | Not needed | No cameras anywhere in this design: no new sensors go on the lines or on the machines, and the design works with the records the operator already has. |
| Edge model serving | by class, no product named | Not needed | There is no edge: all inference runs in the in-country data center on the operator's own hardware, and the plants hold browser surfaces. |
| On site language model serving | by class, no product named | Product | vLLM |
| Object tracking and trajectory forecasting | by class, no product named | Not needed | No camera, radar or video tracking exists in this record-based design. |
| Edge orchestration of containers | by class, no product named | Product | Kubernetes |
| An air gapped artifact and model registry | by class, no product named | Product | Harbor |
| Labelling and retraining | by class, no product named | Not needed | Under system of context nothing is fine tuned, trained or distilled into weights: the system improves through memory loops over its own decisions and corrections, which is also what the operator's no-cloud, inspectable-weights posture favours. |
| Time synchronisation across sensors and systems | by class, no product named | Product | Chrony |
| Observability of the running system | by class, no product named | Product | Prometheus |

### 4.3  A Reusable Pattern

The shape a team can lift is the middle of this stack. Leave every system of record in place and read it through adapters that own their contracts; join everything in one object model; gate the two doors every outside command already uses; run the gates watch-only before enforcing; and hold the models, the backbone and the record on the operator's own hardware, on open weights. A team searching for sovereign AI reference architectures for manufacturing would swap the object vocabulary, the source list and the doors, and keep the read-only adapters, the fail-to-hold resting state and the plain-language record. What travels is the discipline, not the vocabulary.

PART II · CHAPTER 5

## Fifteen Objects Turn Operational Data Into One Argument

The object model is the join the systems never made.

Chapter 4 placed one object model at the center of the stack. This chapter opens it: every object by name, the typed links between them, where people enter the loop, and the one narrow write path the design allows.

### 5.1  Fifteen Objects and Their Typed Links

Fifteen objects carry the whole argument. Plant, connected machine, telematics modem, display kit, line station and test bench are the physical world; production order, sales order, shipment, firmware build and ticket are the record of that world; account, remote session, machine command and named approver are the people and their actions. Every object is anchored in exactly one system of record, as Table 8 lists, so each fact in the model has one home it can be checked against, which is also the traceability an IATF 16949 certification expects of an automotive supplier (Iatfglobaloversight 2016).

The typed links are the point. A query that starts at one login at an unusual hour traverses the remote session to its account, the account to the systems it has never touched, the machine commands it issued to their machines, each machine to its modem and firmware build, and the build to its calendar slot: one traversal in the model, where the same question across eight document stores is a week of manual work, and the peer incident the operator cites shows what that week costs. Figure 4 shows every object and its typed links, with the machine command as the focal object, because that is where the three deterministic checks and the named person's yes meet.

![Figure 4. The fifteen objects of the model and the typed links that let a query reach across them.](figures/figure_04.png)

Figure 4. The fifteen objects of the model and the typed links that let a query reach across them.

Table 8 · The Object Model

| Object | Anchored in | Typed links |
| --- | --- | --- |
| Plant | The manufacturing execution system at each plant | no typed link recorded |
| Connected Machine | The telematics platform | carries: Telematics Modem; runs: Firmware Build; receives: Machine Command |
| Telematics Modem | The telematics platform | runs: Firmware Build |
| Display Kit | The manufacturing execution system at each plant | built from: Firmware Build; tested on: Test Bench; belongs to: Production Order |
| Firmware Build | The firmware build and signing server | no typed link recorded |
| Production Order | The manufacturing execution system at each plant | occupies: Line Station; built at: Plant |
| Line Station | The manufacturing execution system at each plant | no typed link recorded |
| Test Bench | The manufacturing execution system at each plant | no typed link recorded |
| Sales Order | The ERP | ships as: Shipment |
| Shipment | The ERP | fulfills: Sales Order |
| Account | The identity directory | no typed link recorded |
| Remote Session | The gateway logs | opened by: Account |
| Machine Command | The telematics platform and command channel | no typed link recorded |
| Ticket | The ticketing system | no typed link recorded |
| Named Approver | The identity directory | no typed link recorded |

### 5.2  Where People Enter the Loop

People enter at two points, and the model never decides alone. Every held command, unexpected session and overdue hold lands in an approval queue tied to the identity directory through Keycloak, and a named person dispositions it: the plant IT manager for a supplier session into a plant system or the signing server, the precision unit's engineering lead for a firmware push. The touched list is the second point, written in the plant's own vocabulary of machines, kits, orders and dealers so the general counsel can read it without a security engineer in the room.

The hosting posture follows the constraints. Everything runs on the operator's own hardware in its own data center, inside the United States; identity federates to the existing directory; the surfaces open no external links; and the single write path is deliberately narrow. The design never writes to any system of record: the agents may write to the plant shift log, the precision unit support log and the ticketing system, which is how a hold or an alarm reaches the plant's own daily record.

### 5.3  One Object in Its Recorded Form

The plant record below shows the identifier, label, kind, anchor, properties, status vocabulary and typed links the platform prints for every object. The machine command, the object that carries the whole story, is recorded the same way: who asked, what for, which machine, the three-check result, and why anything was stopped.

```
{ "id": "plant", "label": "Plant", "kind": "site", "anchored_in": "The manufacturing execution system at each plant", "properties": [ "Plant name", "State", "MES instance", "Plant IT manager", "Plant manager", "Plant shift log" ], "status_vocabulary": [ "Building", "Line station held" ], "links": [] }
```

PART II · CHAPTER 6

## Every Source Enters Through an Adapter, Never Directly

Nothing reaches the object model except through an adapter that owns its contract.

Chapter 5 defined what the object model holds. This chapter defines how anything gets into it: through one of three adapter families that each own a contract, never directly, and never as a write.

### 6.1  Ten Sources and Their Provenance

Ten sources feed the model, and all ten carry the same provenance class: systems the operator already owns and trusts, read direction only. The ERP, the manufacturing execution system at each plant, the telematics platform and command channel, the firmware build and signing server, the dealer portal, the identity directory, the remote access gateway and the ticketing system are the systems of record; the plant shift log and the precision unit support log are operational logs with the same standing in the model. Figure 5 maps each named source to its adapter path and its provenance class.

The provenance matters more than it looks, because every object's anchor is a system the operator can check against, and none of the ten is a feed the design invents. The discipline of the records themselves is the honest risk: the auto sector is documented to leave even serious events unrecorded (Indiaspend 2023), and logs that nobody reads until something breaks may be incomplete. The first workstream is therefore a record inventory of how far each system's history actually goes and which fields it really carries, with every gap named in the touched list rather than smoothed over.

![Figure 5. The 10 named systems, the adapter path each one takes, and the object model they all map into.](figures/figure_05.png)

Figure 5. The 10 named systems, the adapter path each one takes, and the object model they all map into.

### 6.2  What the Adapter Tier Guarantees

Each of the three adapter families owns its contracts. The ERP adapter reads the ERP; the integration adapter reads both manufacturing execution system instances, the signing server, the dealer portal, the identity directory, the remote access gateway, the ticketing system and the two logs; the telemetry adapter reads the telematics platform and carries the read-only capture from the two doors. The tier guarantees four things. Sources are read only, so no adapter can corrupt a system of record. Each adapter maps its source's schema and entity naming onto the object model, and where one machine, modem or kit is a different string in two sources, the adapter proposes the match and a person at the plant or the precision unit confirms it, because a wrong join would name the wrong machine in the touched list. Failure is isolated: one source going down stalls nothing else. And every event is published to the backbone before it reaches the model, so the model can be rebuilt from the log without asking any source again.

### 6.3  The Event Backbone

Apache Kafka 4.4 is the event backbone. Events are keyed by machine serial, session identifier or order number, so each entity's events keep their order while different entities interleave freely. Delivery is at least once, and writes into the object model are idempotent on the event identifier, so a replay cannot count one command twice. Buffering is positional: when a plant link degrades, the adapter retains its offset and resynchronizes when the link returns, and the backbone retains the log so the object model can be reconstructed from it. Topics replicate inside the data center. Chrony, disciplined by an OCP Time Card grandmaster, aligns the sources' clocks so the touched list comes out in true order rather than the order the logs happened to arrive. Prometheus watches adapter lag and door capture, and pages the eleven-person IT team before a backlog becomes a blind spot.

PART II · CHAPTER 7

## Inference Belongs Where the Data Is

Each tier runs what its data and its link can carry.

Chapter 6 described how every source system enters through one of the three adapter families and rides the event backbone into the object model. This chapter places the models that read what the backbone carries: all of them run on the operator's own node in the in-country data center, and the arithmetic of that node is the whole placement decision.

### 7.1  One Tier, on the Operator's Own Hardware

The design has a single inference tier. Every model runs on one node of eight 80 GB HBM-class GPUs in the in-country data center, on the operator's own hardware, about 10 kW to plan. There is no edge tier: no compute is placed at the plants and none on the machines, and the plants hold browser surfaces for the morning brief and the approval queue, adding no inference load. Figure 6 shows this single tier and what crosses the network boundary to reach it, which is reads from the source systems, read-only SPAN capture from the two doors, and browser traffic from the plants, all inside the operator's own network.

The memory arithmetic fixes the node size. GLM 5.3 open weights, the frontier-class work surface model at 753 billion parameters filed, runs at INT4, meaning 4-bit integer precision at 0.5 bytes per parameter, so the weights alone occupy 376 GB. The sizing rule applies a 1.2 planning factor for KV cache and activations, the working memory a served model needs beside its weights, reserving about 75 GB; the GPUs must therefore hold 452 GB in total. One node of eight 80 GB GPUs provides 640 GB, leaving 264 GB beside the weights, several times the KV cache ceiling the plan reserves, and room for the two smaller models on the same node.

Beside the frontier model, gpt-oss-120b occupies a single 80 GB GPU: its checkpoint is 60.8 GiB, 65.2 GB of root safetensors, with its mixture-of-experts weights in MXFP4 at 4.25 bits and the remainder at 16 bit. Expanded to 16 bit it would occupy about 234 GB, capacity the node holds but has no reason to spend. gpt-oss-20b, 21 billion total parameters with 3.6 billion active, runs within 16 GB. Three models, one node, and nothing that leaves the building.

![Figure 6. Where each tier runs, what runs there, and the narrow set of outputs that cross the boundary.](figures/figure_06.png)

Figure 6. Where each tier runs, what runs there, and the narrow set of outputs that cross the boundary.

### 7.2  The Latency Budget

The budget divides by who waits. At the two doors, the hold-or-pass decision is deterministic: the three checks, a thing we know, a move we allow and the named person's yes, are rule lookups against the object model, so no model call ever sits in the path of a command. The model work at the doors is triage, where gpt-oss-20b classifies every command, session and deviation and drafts the plain-language line the approver reads. Its obligation is pace rather than single-event latency: the 16 GB model must keep up with the command and session stream so the queue never waits on the model. The frontier tier answers people rather than doors, because the approval queue waits for a named person, the morning brief is a daily read, and the touched list has the day the operator asked for, assembled from one record instead of a week of correlation. The ninety-day watch-only run sits in this budget too, since it pairs what the gate would have held against what actually passed and tunes the rules before any hold is real.

### 7.3  The Boundary and Its Failures

Only reads cross the network boundary, and only inside. The platform pulls from the source systems across no OT boundary it must protect with a diode, because it never sits in a line controller's loop, and the one added visibility is read-only SPAN capture at the two doors, the telematics command channel and the remote access gateway. No cloud service sits in the path, and no inference request leaves the operator's network.

The failure behavior is decided in advance. The hold state is the doors' resting state, so if the platform or the gate node goes down the doors fail to hold rather than fail open: commands queue at the doors, the plants keep building and the machines keep running exactly as they do today, and the eleven-person IT team is paged. The update path fails safe as well, because weights and artifacts arrive through the Harbor artifact and model registry, an air-gapped store inside the operator's boundary, so a broken update path cannot pull from outside at run time. Time is the fourth dependency: Chrony, disciplined by the OCP Time Card grandmaster, keeps one clock behind event order, so the touched list reads in order even when a source resynchronizes after an outage.

PART II · CHAPTER 8

## The License Decides What the Operator Can Own

Every model was chosen against its license before its accuracy.

Chapter 7 placed all inference on the operator's own node and showed the arithmetic that sizes it. This chapter reads the model stack from the license inward, because what each license permits decides what the operator can hold, inspect and keep. Figure 7, the model stack, shows the three models, their specifications and their jobs on the single node.

![Figure 7. The three models, their placement, and the work each one does.](figures/figure_07.png)

Figure 7. The three models, their placement, and the work each one does.

### 8.1  Three Open-Weight Models, Three Jobs

gpt-oss-20b is the door-event triage model: 21 billion total parameters with 3.6 billion active in a mixture-of-experts layout, served in MXFP4, with a checkpoint of 12.8 GiB, 13.8 GB of root safetensors, running within 16 GB. Apache-2.0 covers it, and like its sibling it is of United States origin, which matters to a board that asks where the weights come from. It was chosen over a smaller device model because it shares the gpt-oss family's function-calling shape and one serving stack on the same node: triage, drafting and the larger models all ride vLLM together, and the operator's engineers learn one stack rather than three.

gpt-oss-120b carries ontology maintenance and the touched-list narrative: 120 billion parameters, mixture-of-experts, MXFP4 at 4.25 bits with the remainder at 16 bit, a checkpoint of 60.8 GiB, 65.2 GB of root safetensors, fitting a single 80 GB GPU with a KV cache the card records at about 4.8 GB. Expanded to 16 bit it would occupy about 234 GB. Apache-2.0 covers it too, and its terms carry no field-of-use trigger, no usage fee and no obligation to call home, so the weights sit in the in-country data center and can be inspected by the operator's own engineers.

GLM 5.3 open weights is the work surface's model and the frontier tier: 753 billion parameters filed, at or above the 300 billion threshold that defines the frontier class, served at INT4, 376 GB of weights on the node. Its license is the GLM-5.3 bespoke license, which permits commercial use, fine tuning and redistribution. The design exercises none of the fine tuning, because under the system of context nothing is fine tuned, trained or distilled into weights, and improvement runs through memory loops over the system's own decisions and corrections; the license headroom is insurance, since the permission is already in hand if the operator ever tunes or redistributes.

Licenses come before accuracy because the operator's posture is own hardware, no cloud in the path, and weights its engineers can inspect. A stronger model under a license that metered usage or required an external call would break that posture at the first invoice, so each choice was screened on that ground first. The record the models produce, holds, briefs and the touched list, is written in the plant's own vocabulary of machines, kits, orders and dealers, in the same spirit a certification body reads under IATF 16949:2016 (Iatfglobaloversight 2016): records a named person can stand behind without a specialist interpreter.

### 8.2  The Model and Equipment Register

Table 4 gathers the register in one place: each model, the hardware classes and sizing rules, the sensing, the patterns the design stands on, and the ground it runs on.

Table 4 · Model and Equipment Register

| The choice | What was picked | Why here |
| --- | --- | --- |
| Door-event triage model | gpt-oss-20b, 21B total with 3.6B active, MXFP4, Apache-2.0 | First-pass classification and plain-language drafting on every command, session and deviation; shares the family's function-calling shape and one serving stack |
| Ontology and narrative model | gpt-oss-120b, MXFP4, one 80 GB GPU, Apache-2.0 | Ontology maintenance and touched-list narrative assembly beside the frontier tier; license obliges no external call |
| Work surface model | GLM 5.3 open weights, 753B at INT4, GLM-5.3 bespoke license | Frontier class for the surface; license permits commercial use, fine tuning and redistribution |
| Hardware class | 80 GB HBM GPU class, one node of eight, about 10 kW to plan | 640 GB holds the 452 GB the sizing demands, leaving 264 GB beside the weights for KV cache |
| Sizing rule | Frontier Model GPU Footprint Sizing Rule, 1.2 planning factor, vLLM | Weights, KV cache and activations computed from filed parameter counts, not vendor claims |
| Time hardware | OCP Time Card grandmaster under linuxptp | One clock behind event order across both doors and the event backbone |
| Sensing | No cameras and no new sensors; read-only SPAN capture at the two doors | The design works with records the operator already holds, and the two doors already exist |
| Pattern | Three deterministic checks, watch-only before enforcing | The model drafts and the named person decides; the ninety-day shadow tunes false holds before any hold is real |
| Pattern | One living model improved through agentic memory, with no fine tuning | Inspectable weights and no training pipeline to defend |
| Ground | The operator's own hardware in the in-country data center, no cloud in the path | Weights the operator owns outright, inside its own perimeter |

PART III · CHAPTER 9

## Shadow Mode Comes Before Any Flag Is Trusted

The rollout earns each phase at a gate the operator can read.

Chapter 8 fixed the model stack and its licenses, and with them where every inference runs and on whose terms. This chapter lays out how the operation moves from a living model nobody depends on yet to doors the plants build around, through three phases whose gates the operator can read without an engineer translating.

### 9.1  Phases, Item Counts and Exit Gates

Three phases carry the nineteen items, and each phase ends at a gate stated in the operator's own vocabulary. Phase one, run the business, holds ten items across four workstreams: one living model, run the business, compute and inspection, and defend at the two doors. Its items include the living ontology of machines, kits and orders, the agentic memory that carries decisions forward, and the read connectors to every system of record; it opens with a record inventory that establishes how far back each system's history reaches, what fields each record actually carries, and which accounts and machines have no history at all. The phase exits when the model runs the business side: plant managers read the morning brief built from their own records, and every command, session and build is already modeled. Phase two, watch-only at the two doors, holds six items across the approvals and defense workstreams, including the approval queue tied to the directory and the three-check gate at the command channel and at the access gateway. Its gate is the three-check gate at the command channel, running watch-only: the gate logs what it would have held beside what actually passed, and enforces nothing. Phase three, enforcing, holds three items: the watch-only evaluation and enforcing cutover, the intrusion rehearsal and touched-list drill, and the alignment mapping against the automotive quality management standard (Iatfglobaloversight 2016). Its gate is the watch-only evaluation and enforcing cutover, decided on the paired record in writing. Requirement coverage stands at six requirements covered, none partial, none gap, and Figure 8 lays the three phases, their item counts, their gates and that coverage on one page.

![Figure 8. The three phases and their gates, and coverage of the 6 requirements across them.](figures/figure_08.png)

Figure 8. The three phases and their gates, and coverage of the 6 requirements across them.

### 9.2  What the Rollout Measures

The watch-only window produces a paired record: for every command and session at the two doors, what the three checks would have held beside what actually passed. Against that record the rollout measures the false-hold rate on legitimate dealer support sessions, with the threshold written down before enforcing begins and tuning applied per account and per hour band, so a rule tuned too tight cannot quietly delay thousands of legitimate sessions a day. It measures the upheld rate on known-answer probes, fabricated legitimate-looking holds injected into the normal approval queue, which is the honest test of whether the five named approvers are reading what they disposition rather than rubber-stamping it. It measures the confirmation rate on machine-proposed entity matches, where one machine, modem or kit carries a different string in the telematics platform, the MES, the ERP and the gateway logs. It measures record completeness against the phase-one inventory, so every gap becomes a named gap rather than a silent hole. And it measures the doors' failure behavior in the drill: with the platform down, the hold state must be the doors' resting state, the eleven-person IT team must be paged, and the plants must keep building and the machines keep running exactly as today while commands queue.

### 9.3  Failure Modes and What the Design Does

The design does not assume the gates hold themselves; Table 5 states what fails and what the design does about each, and every row is a live obligation across all three phases rather than a one-time check.

Table 5 · Failure Modes

| What fails | What the design does |
| --- | --- |
| Approval fatigue: five named approvers rubber-stamp holds they did not ask for | The queue copy states the hold is a preliminary check and the approver is the final decision-maker; fabricated known-answer probes are injected into the normal queue and the upheld rate is measured |
| False holds on legitimate dealer support sessions | The watch-only window logs what the gate would have held beside what passed; the false-hold rate threshold is set in writing before enforcing and tuned per account and per hour band |
| Entity resolution: one machine is a different string in four systems | Naming reconciliation is its own deliverable, machine-proposed matches are routed to human confirmation, and the touched list names its own unconfirmed joins |
| Record gaps behind the baselines, because nobody reads these logs until something breaks | The phase-one record inventory turns each gap into a named gap in the touched list rather than a silent hole |
| Gate failure once enforcing: a platform outage must not silently reopen the doors | The hold state is the doors' resting state on platform loss, the eleven-person IT team is paged, and the drill proves the plants keep building while commands queue |
| Nobody to operate it: an eleven-person IT team with no security operations staff | Every hold, alarm and touched-list entry is written in the plant's vocabulary, and the rehearsal runs with the support lead and the general counsel in the room |

### 9.4  Lessons

**Shadow the doors before anyone trusts them.** The paired watch-only record is the evidence that a hold rule works, because a demonstration shows a rule can fire and a paired record shows how often it would have fired wrongly. The enforcing cutover is decided on that record in writing, and on nothing else.

**A hold that cannot name its own uncertainty is worse than no hold.** Each hold states that it is a preliminary check, each unconfirmed join in the touched list is labeled as unconfirmed, and each record gap is named rather than smoothed over, so the reader can weigh the record instead of trusting it blindly.

**Fail to hold, never to open.** If the platform goes down once enforcing, the doors' resting state is hold: an outage becomes an inconvenience measured in queued commands, whereas a silent fail-open is the loss of the entire guarantee, and the drill exists to prove the difference.

**Write the record in the plant's own vocabulary.** A record only a security engineer can read fails the operator's own judgement line, so holds and alarms speak of machines, kits, orders and dealers, and the intrusion rehearsal seats the support lead and the general counsel, the two people who would carry the answer on the day.

### 9.5  What Is Still Open

Three questions remain open, and none of them blocks the first gate. The first is whether the false-hold threshold can be met across every hour band and account type, or only with per-dealer tuning; settling it changes how much of the queue the named approvers see at enforcing, and how much dealer patience the system spends. The second is how deep and how clean the history behind the baselines actually is: the record inventory bounds what normal looks like, and a shallower history moves more of the touched list into named gaps than anyone wants, which changes what the general counsel can honestly tell the board. The third is whether five named approvers can sustain the queue at enforcing volume without rubber-stamping; the probe upheld rate settles it, and the answer decides whether the approval step is a real decision or a signature. Each question is measured, not argued, and each is answered by the same paired record the cutover gate reads.

PART III · CHAPTER 10

## The Intelligence Should Stay with the Operation That Produced It

What the design builds belongs to the operator.

Chapter 9 showed how the rollout earns its gates and what each phase must measure before the doors enforce. This chapter settles the quieter question underneath all of it: once the phases have run, who owns what the design built.

### 10.1  What the Operator Owns

The operator owns the object model outright: fifteen objects with typed links and status vocabularies, held in a graph store the operator runs, exportable in a plain format and rehostable without the design's services, so the model of the business is not a tenancy in someone else's platform. The weights are the operator's property on the operator's own hardware: the two smaller models carry the Apache-2.0 license, and the frontier model's license permits commercial use, fine tuning and redistribution, so the right to change the weights stays with the operator even though this design never exercises it. Nothing is fine tuned, trained or distilled into weights anywhere in the design; improvement runs through the kept decision record, which is therefore the operator's second asset: every hold, approval, refusal, probe and touched list, written in the plant's own vocabulary, readable by the general counsel without a security engineer in the room, and read by the next decision before it acts. The boundary is the operator's fourth holding: the perimeter, sign-on through its own identity directory, read-only capture at the two doors, and the rule that nothing leaves it. The design adds no seat in any line controller's loop or machine safety system, so the existing systems and their safety posture remain exactly as they are, owned and answerable as before.

### 10.2  The Offer Behind the Design

This design maps to CodeNinja's offer for sovereign AI reference architectures. Decision Systems is the three-check gate and the touched list, the ranking, attribution and reconciliation a named person dispositions and decides rather than a model silently acting. Hyper Ontology is the object model at the center of everything above. Hyper Pragma is the work surface on which the operator's own people build and run their agents, from the approval queue to the morning brief to the touched list itself. Sovereign Infrastructure is the posture the operator demanded from the first line of its requirement: its own hardware, open-weight licenses it can hold outright, and every inference inside its own country boundary with no cloud service in the path. Praxis is the platform on which the design was produced, and the record of that reasoning, set out in the next chapter, is part of what the operator keeps.

PART IV · CONCLUSION

## The Pattern Repeats Wherever Systems of Record Do Not Meet

Seen whole, the design is one object model over the systems a farm equipment maker in the United States already runs, with inference placed where the data is and every decision left to a named person.

Running the same shape elsewhere takes the same four things: the named systems, an object model anchored in them, a first gate that can stop the work cheaply, and the license posture that lets the operator own what it learns.

PART IV · CHAPTER 11

## How Praxis Contextualized and Reasoned This Design

Every choice above traces back to something Praxis recorded reading.

Chapter 10 settled who owns what the design builds, from the object model to the boundary. This chapter turns the design over and shows how it was reasoned, so that any choice above can be traced back to what justified it. Every design in this series is produced on Praxis, and this chapter exists so a reader can audit the reasoning rather than take it on authority. Figure 9 shows the whole path: the ask, the family and industry, what Praxis read, the eight lenses, the patterns that survived and the equipment classes the reasoning landed on.

### 11.1  Contextualizing the Ask

The ask, in the operator's own words, was to run the connected machine business on one living model and then defend it with the same model, so that when an intruder touched its systems the operator could name within a day every machine, account, order and command that was touched. Praxis assigned the design to the system-of-context family in discrete manufacturing and automotive, which pinned the architecture before any tool was chosen: one object model between the systems of record and the surfaces, a work surface for named people, and memory loops instead of weight updates. Praxis read the operator's requirement record, the register of ten named sources, the object register with its fifteen objects and typed links, the stack card, the model register and the phase plan, and nothing in the reasoning reached beyond them.

![Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.](figures/figure_09.png)

Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.

### 11.2  The Lenses

Praxis read through eight lenses, and Table 6 states what each could see, what it cited and what it contributed; a lens that returned nothing is shown as a gap, and the history lens, which cited nothing, is shown as one.

Table 6 · The Lenses and What They Contributed

| Lens | Could see | Cited | What it contributed |
| --- | --- | --- | --- |
| First principles | no corpus shelf | 5 | The discrete manufacturing brief supplied the ISA-95 Level-3 framing (model the MES orders, line stations and test benches, never the safety functions) and the entity resolution warning that one machine is a different string in four systems. |
| Case studies | the case study shelf | 3 | Published cases of contextualization as the product, one model built once and compounding across a fleet, and of answers drawn across many systems with permission aware citations, shaped the one object model and the touched list. |
| Tooling and recency | the tooling and recency shelf | 6 | The gpt-oss-120b and gpt-oss-20b open weights, the nomic-embed-text-v2-moe embedding model, vLLM, Apache Kafka 4.4 and a network traffic analysis tool for the read-only capture at the two doors. |
| Hardware and equipment | the hardware and equipment shelf | 3 | One eight-card 80 GB HBM inference node for the in-country data center is the design's new equipment class; the sizing rule and class entry confirm gpt-oss-120b's ~61 GB of MXFP4 weights plus KV cache hold on that node with headroom beside the frontier model. |
| Rules and regulations | the rules and regulations shelf | 3 | The national cross-sector cybersecurity performance goals (version 2.0), the federal guide to operational technology security (NIST SP 800-82 Rev. 3), and the national disclosure rule for material cybersecurity incidents (Form 8-K, Item 1.05). |
| Approach | the approach shelf | 1 | The operator's own phasing, watch-only for the first ninety days and enforcing after that, is the shadow mode before control pattern read from the corpus: mirror the door streams and log what the gate would have done beside what passed. |
| History | the history shelf | 0 | No history note was read for this design; the peer incident the operator cites, a public disclosure by another manufacturer in the same country, is the operator's own evidence from its requirement, not a corpus history entry. |
| Domain fusion | no corpus shelf | 2 | Every capability taken from system of context maps to a requirement clause or a domain principle: the ontology's objects with their normal state map to the requirement to list every object's normal state first, and the sense and decide loop maps to the three-check gate at the two doors. |

### 11.3  Patterns Adopted and Set Aside

Three patterns were adopted. One object model sits between the systems of record and the surfaces, so no source is replaced and no join is done by hand. Watch-only precedes enforcing, so a gate earns trust on a paired record of what it would have held. Deterministic checks carry a named person's yes, so no model output blocks a command on its own. Four were set aside with reasons: fine tuning and weight updates, because the operator's no-cloud, inspectable-weights posture favors improvement through decision memory; edge inference, because the plants hold browser surfaces and all inference runs centrally; one-way transfer hardware, because the platform pulls reads across no OT boundary it must protect with a diode; and video and trajectory tracking, because the requirement forbids new sensors and the records already carry what the argument needs.

### 11.4  Where the Reasoning Lands

The reasoning lands on three equipment classes. The 80 GB HBM GPU class holds the frontier model's 753 billion parameters at INT4: 376 GB of weights, 452 GB with the 1.2 planning factor for KV cache and activations, against 640 GB on one node of eight GPUs. The frontier model footprint sizing rule, as used by vLLM and SGLang, produced that arithmetic and fixed the hardware class before any vendor was discussed. The PTP grandmaster on the Open Time Card with linuxptp orders every event the touched list reads, so the day's answer has a defensible sequence. Everything shown in this chapter was recorded reading: the ask, the records read, the lens citations, the patterns and the equipment classes all come from what Praxis read, and nothing is inferred beyond it.

Appendix A

## What the Farm Equipment Maker's Own Inference Node Costs Over Three Years

The paper is written for a farm equipment maker in the United States, with every model running on the operator's own hardware in its in-country data center, with no cloud service in the path (chapter 1, section 1.3; chapter 3, section 3.4; chapter 7, section 7.1). This appendix therefore prices for the United States, with the national average commercial and industrial electricity prices for power and the AWS US East (N. Virginia) region, us-east-1, as the rental reference. The design has one hardware line: a single inference tier of "one node of eight 80 GB HBM-class GPUs ... about 10 kW to plan" carrying GLM 5.3 open weights, gpt-oss-120b and gpt-oss-20b on vLLM (chapter 7, section 7.1; Table 4, "Hardware class"). There is no edge tier and nothing is placed at the plants or on the machines. The node is priced two ways: owned, from a published builder price with support and power added, and rented, from the AWS price files for us-east-1, on demand and on the two three year all upfront plans. Every input is dated and cited, and the arithmetic is shown.

### A.1 The Answer

Owning the node for three years costs **about 477,000 US dollars**, inside a range of 437,000 to 496,000. Renting the same eight H100 80 GB cards around the clock costs **about 544,000 dollars** on the deepest three year commitment (an AWS EC2 Instance Savings Plan, all upfront, for p5.48xlarge in US East (N. Virginia)), **about 964,000 dollars** on the three year Compute Savings Plan, all upfront, and **about 1.45 million dollars** on demand. Against the deepest commitment, ownership costs **about seven eighths** (476,745 / 543,866 = 0.88, and 0.80 to 0.91 across the range); against on demand, about a third (476,745 / 1,446,451 = 0.33). Renting is a price reference only: every rented option would carry the commands, sessions, orders and the touched list outside the operator's perimeter and put a cloud service in the path, which the operator's own constraint rules out (chapter 3, section 3.4; chapter 7, section 7.3; Table 4, "Ground"). gpt-oss-120b and gpt-oss-20b carry Apache-2.0 and GLM 5.3 carries a bespoke license that permits commercial use (chapter 8, section 8.1; Table 4), so there is no license fee line.

### A.2 What the Hardware Would Cost

| Option | Basis | Three year cost (USD) |
| --- | --- | --- |
| Owned, in the operator's in-country data center | One 8x H100 SXM5 80 GB node with support and power, broken out below | 437,000 to 496,000, typical 477,000 |
| AWS, US East (N. Virginia), on demand | p5.48xlarge, eight H100 cards, 640 GB of HBM3 (AWS 2026c), at 55.04 dollars an hour (AWS 2026b), 26,280 hours; outside the perimeter | 1,446,451 |
| AWS, US East (N. Virginia), three year Compute Savings Plan, all upfront | p5.48xlarge at 36.67866 dollars an hour (AWS 2026a), 26,280 hours; outside the perimeter | 963,915 |
| AWS, US East (N. Virginia), three year EC2 Instance Savings Plan, all upfront | p5.48xlarge at 20.69504 dollars an hour, the deepest three year plan for this instance in the region (AWS 2026a), 26,280 hours; outside the perimeter | 543,866 |

The purchase option priced as the rental reference is the three year EC2 Instance Savings Plan, all upfront, the lowest three year rate the us-east-1 file lists for p5.48xlarge: the partial upfront and no upfront three year Instance plans list 22.016 and 23.77728 dollars an hour (578,580 and 624,867 over three years) (AWS 2026a). Egress, storage, the network link to the region and the operating system's own support are excluded, and the all upfront plans are paid in full on day one, so every rented figure is a floor.

The owned line, item by item:

| Line | Basis | Three year cost (USD) |
| --- | --- | --- |
| Node | Exxact TensorEX 8U HGX H100 server, TS4-193475697, eight NVIDIA H100 SXM5 GPUs with 80 GB of HBM3 each, two AMD EPYC 9004 series processors, six 3000 W power supplies, at its published starting price of 319,924 dollars (Exxact 2026) | 319,924 |
| Support | 8 to 12 percent of hardware value a year (Introl 2026), 10 percent typical, over three years | 76,782 to 115,173, typical 95,977 |
| Power | The paper's own figure for the node, "about 10 kW to plan" (chapter 7, section 7.1; Table 4, "Hardware class"), consistent with the 10.2 kW maximum NVIDIA gives for its own eight H100 system (NVIDIA 2026b) and eight cards of up to 700 W each (NVIDIA 2026a): 10 kW x 26,280 hours = 262,800 kWh, times a power usage effectiveness of 1.6 (above the 1.54 industry average, Uptime Institute 2025) = 420,480 kWh, at the United States average industrial price of 9.64 cents per kWh or the average commercial price of 14.47 cents per kWh, August 2026 (EIA 2026) | 40,534 to 60,843, typical 60,843 |
| **Total** | Low: 8 percent support, industrial price. High: 12 percent, commercial price. Typical: 10 percent, commercial price, because the paper names no state and an in-country data center on the operator's own site is billed with the plants and offices as a commercial load unless the plants' industrial tariff is extended to it | **437,240 to 495,940, typical 476,745** |

The power line is a ceiling: it takes the paper's 10 kW around the clock, while the frontier model answers people rather than doors (chapter 7, section 7.2) and the triage model runs within 16 GB, so the node will rarely hold eight cards at full draw. It uses the national average price because the paper names no state; the operator's own tariff will differ. The builder's starting price is before sales tax, freight and installation, and a written quote will differ.

Why this hardware: the paper's sizing line is explicit, "GLM 5.3 open weights ... at 753 billion parameters filed, runs at INT4 ... so the weights alone occupy 376 GB. The sizing rule applies a 1.2 planning factor ... the GPUs must therefore hold 452 GB in total. One node of eight 80 GB GPUs provides 640 GB" (chapter 7, section 7.1), and Table 4 fixes the class as "80 GB HBM GPU class, one node of eight, about 10 kW to plan". Eight H100 cards at 80 GB are 640 GB, and that is the node priced, as Exxact's HGX H100 server and as p5.48xlarge, whose eight H100 cards carry the same 640 GB (AWS 2026c).

### A.3 What the Price Does Not Include

- **Export control, which is not a line here.** The node is bought and run inside the United States, and the paper makes no export claim; nothing is priced or asserted for it.
- **The OCP Time Card grandmaster and the read-only SPAN capture at the two doors**, which the paper names (Table 4, "Time hardware" and "Sensing") but does not size or count beyond one clock and two doors.
- **The servers for the rest of the stack**: Apache Kafka 4.4, Hyper Ontology, InfluxDB 3 Core, Kubernetes, Harbor, Keycloak, Chrony and Prometheus are chosen by product but not sized in the paper (chapter 4, Table 7; chapter 5, section 5.2).
- **Facilities work** for the node's load and cooling in the operator's data center, which the paper does not discuss beyond "about 10 kW to plan" (chapter 7, section 7.1).
- **Everything the paper's scope boundary keeps out**: replacing, rehosting or consolidating any system of record, and any seat in a line controller's loop or a machine's safety systems (Table 2, "Scope boundary"). The ten source systems and the more than 40,000 connected machines are the operator's own and carry no line here.
- **People**: the eleven person IT team, the five named approvers, the plant IT managers and the general counsel who run, approve and read the record, whom every option carries.
- **Sales tax, freight and installation** on the hardware, which a written quote settles, and residual value at the end of three years.
- **Warranty cover.** The builder's page states no warranty term for this system, so the support line is priced in full and no cover is netted against it.
- **A closed model token comparison**, which is not printed because the paper states no token volume for the work surface.

### A.4 Sources for This Appendix

- AWS. 2026a. EC2 Instance and Compute Savings Plans price file, region index and us-east-1, version 20261214215943 (published 14 December 2026), as read 16 December 2026; p5.48xlarge, Linux, RunInstances: 3 year All Upfront p5 EC2 Instance Savings Plan 20.69504, Partial Upfront 22.016, No Upfront 23.77728; 3 year All Upfront Compute Savings Plan 36.67866 dollars an hour. <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/current/region_index.json> and <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/20261214215943/us-east-1/index.json>
- AWS. 2026b. EC2 on demand price data for the AWS pricing page, Linux, shared tenancy, US East (N. Virginia), published 14 December 2026, as read 16 December 2026; p5.48xlarge 55.04 dollars an hour. <https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia>)/Linux/index.json
- AWS. 2026c. Amazon EC2 P5 instances, p5.48xlarge, eight NVIDIA H100 GPUs, 640 GB HBM3, as read 8 November 2026 for the ep40 appendices and not re-read. <https://aws.amazon.com/ec2/instance-types/p5/>
- EIA. 2026. Electric Power Monthly, Table 5.6.A, Average Price of Electricity to Ultimate Customers by End-Use Sector, August 2026 data, U.S. Total: commercial 14.47 and industrial 9.64 cents per kWh, as read 8 November 2026 for the ep40 appendices and not re-read. <https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a>
- Exxact. 2026. Exxact TensorEX 8U HGX H100 Server, TS4-193475697, eight NVIDIA H100 SXM5 80 GB HBM3 GPUs, two AMD EPYC 9004 series processors, six 3000 W power supplies, starting at 319,924.00 dollars, as read 8 November 2026 for the ep40 appendices and not re-read. <https://www.exxactcorp.com/Exxact-TS4-193475697-E193475697>
- Introl. 2026. GPU infrastructure TCO model, "Vendor support agreements typically cost 8-12% of hardware value annually", as read 2 November 2026 for the ep34 appendices. <https://introl.com/blog/gpu-infrastructure-tco-model-5-year-enterprise-ai-deployment>
- NVIDIA. 2026a. H100 specifications, H100 SXM, 80 GB, maximum thermal design power up to 700 W (configurable), as read 8 November 2026. <https://www.nvidia.com/en-us/data-center/h100/>
- NVIDIA. 2026b. DGX H100/H200 User Guide, Introduction, Table 3 Power Specifications, "10.2 kW max", and 8 x NVIDIA H100 GPUs with 640 GB total GPU memory, as read 8 November 2026. <https://docs.nvidia.com/dgx/dgxh100-user-guide/introduction-to-dgxh100.html>
- Uptime Institute. 2025. Global Data Center Survey 2025, average annual PUE of 1.54, as read 2 November 2026 for the ep34 appendices. <https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025>

SOURCES

## Source Register

BBC. 2025. Telford firm fined £1.3m after worker fatally struck in head by machinery part, BBC News. <https://www.bbc.co.uk/news/articles/cn4we1jkkz3o>

Indiaspend. 2023. ‘Auto Sector Businesses Actively Avoid Reporting Even Serious Accidents, Injuries’. <https://www.indiaspend.com/indiaspend-interviews/auto-sector-businesses-actively-avoid-reporting-even-serious-accidents-injuries-883001>

Iatfglobaloversight. 2016. IATF 16949:2016, Frequently Asked Questions (FAQs). <https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/06/IATF-16949-FAQs_June-2026.pdf>

---

### About CodeNinja

CodeNinja is a Middle Eastern American artificial intelligence lab and system of context company. It builds sovereign self-improving systems that organizations own, run inside their own boundary and improve with every decision they make.

[codeatoms.ai](https://codeatoms.ai)
