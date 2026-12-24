# Sovereign AI Reference Architectures for Rail Switch Command Defense at a Regional Freight Railroad in the United States

Canonical: https://codeatoms.ai/rail-switch-command-defence-us/
PDF: https://codeatoms.ai/rail-switch-command-defence-us/paper/rail-switch-command-defence-us.pdf
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai), a fully owned subsidiary of CodeNinja

VERTICAL-DRIVEN ARCHITECTURES · RAIL & TRANSPORTATION · DESIGNED WITH PRAXIS · DECEMBER 2026

# Sovereign AI Reference Architectures for Rail Switch Command Defense at a Regional Freight Railroad in the United States

Sovereign AI for Rail Dispatch That Explains Every Switch Command: for a regional freight railroad in the United States, a system on the operator's own dispatch office hardware, with no cloud, that keeps a living inventory of every controller that can move a switch or signal, alarms within ten seconds on any command the dispatch record cannot explain, and drafts ranked protection for the controllers that cannot be patched.

Muhammad Umar, Cofounder, CodeNinja

For the chief engineer and the superintendent of operations, the chief dispatcher and the signal and communications manager, and the IT, data and platform engineers who would build and run it.

---

Vertical-Driven Architectures is a CodeNinja series of system designs. Every design in the series is driven by a real-world problem and scenario in a single industry, and every one is designed on Praxis, CodeNinja's platform for designing physical AI systems. Operations are described by class, never by name.

At a glance

## Sovereign AI Reference Architectures for Rail Switch Command Defense at a Regional Freight Railroad in the United States

**What this is.** An open reference architecture for system design in physical AI, built for a regional freight railroad in the United States whose dispatchers send commands to powered switches and signals through controllers that run old firmware, some behind cellular modems an outside signal contractor reaches remotely, where owning the two inference cards that run it costs about 58,900 US dollars over three years. Today an unexpected switch indication is treated as equipment trouble, because no system tells the dispatcher whether the command was asked for, and a federal memorandum of 11 December 2026 (NSPM-19) now asks for a living inventory and a risk assessment of every internet facing information technology and operational technology system. The design joins the railroad's own dispatch, train control, code line, gateway, directory, maintenance and register records into one object model, keeps a living inventory of every controller that can move a switch or signal, compares every command against the dispatch request, the nearest train and open work orders within ten seconds, and drafts ranked protection for the controllers that cannot be patched, with every protective change held for a named approval. It is written for the chief engineer, the superintendent of operations, the chief dispatcher, the signal and communications manager and the engineers who would build and run it. This is an illustrative scenario: the operator is described by class, never by name.

**The answer in numbers.**

| Part | The design |
| --- | --- |
| Sources | Nine systems the railroad already runs, read only through one integration adapter family of custom connectors: the computer aided dispatch system, the positive train control back office server, the code line and radio network, the wayside controller event logs, the remote access gateway, the directory, the maintenance management system, the spreadsheet register of controllers, modems and servers, and the detector and crossing servers; eight existing feeds; no new sensors and no software at the wayside |
| Object model | 15 typed objects with 13 labelled typed links, from the control, wayside controller, cellular modem, powered switch, signal, crossing site, detector site and station through the train, track authority, work order and employee and contractor account to the remote session, command record and internet facing system; one query walks from an unexplained switch movement to the modem, the account and the train nearest the point; published as JSON for reuse |
| Models | Two open weight models, self hosted, nothing trained: gpt-oss-120b (117B parameter mixture of experts, MXFP4, Apache-2.0) as the work surface for the morning brief, the one day intrusion report and the drafted protection plan; nomic-embed-text-v2-moe (475M parameters, Apache-2.0) for retrieval over command records, logs, work orders and register entries |
| Compute | One operator-owned server in the conditioned dispatch office room: one 141 GB HBM class card for gpt-oss-120b, sized at 58.4 GB of 4-bit weights and 70.1 GB with KV cache and activations, and one 48 GB PCIe class card for the embedding model; no compute at the wayside; the ten second comparison is a deterministic join, so no model call sits inside it |
| Rollout | Three phases carrying 16 scope items (5, 8 and 3), each earned at a gate, never a date: the living inventory, reconciled against the register; the ten second comparison in listen mode with every protective change gated to a named approval before any alarm is trusted; the ranked protection plan for every controller that cannot be patched, the one day intrusion report and a rehearsed isolation and drill playbook; 1 of 1 requirement covered |
| Three-year cost | About 58,900 US dollars to own the two cards for three years (a range of 51,800 to 72,600: cards, support and power at national average prices, host server excluded). AWS rents its 141 GB cards only eight to an instance, so the deepest three year commitment in US East (N. Virginia) is about 625,400 and on demand about 1.66 million; no owned against rented ratio is printed, and the host server would have to cost more than about 566,500 over three years before owning matched the deepest commitment. Renting is a price reference only, because every rented option would carry the command records and the inventory of weak points outside the railroad's network (Appendix A) |
| Human control | The platform never sits in the path of a command and fails open to today's operation. The unexplained command alarm reaches the dispatcher on duty within ten seconds with the controller, the switch, the train and where the command came from; the signal and communications manager reads the morning brief and approves every hold on a contractor session, the one protective write; the chief engineer owns the ranked protection plan; the superintendent of operations reads the one day report. Nothing is written to the wayside, and every command and session is kept as evidence that cannot be changed |

**Reuse it.** The object model, the model register and the figures are free to reuse under CC BY 4.0. Cite as <https://codeatoms.ai/rail-switch-command-defence-us/.>

**Made with.** Reasoned on [CodeNinja Praxis](<https://codeatoms.ai/praxis/>), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](<https://codeatoms.ai/hyper-ontology/>), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show rail-switch-command-defence-us`. Both are in beta; access by request.

ABSTRACT

## A Command the Dispatcher Did Not Request Should Alarm Someone Within Ten Seconds

Sovereign AI for rail dispatch, on a regional freight railroad in the United States, comes down to one question: which controller can move which switch or signal, and can every command that reaches one be explained by the dispatch request, the nearest train and the open work orders? No sovereign AI for rail dispatch can be assembled from what the railroad holds today, because the answer is scattered across a computer aided dispatch system, a code line and radio network, wayside controller event logs, contractor remote sessions and a spreadsheet register that no single system joins, while a presidential memorandum of 11 December 2026 directs federal agencies to obtain a dynamically maintained inventory of every internet-facing information technology and operational technology system and a risk assessment of each one, where a feasible fix must be made and an infeasible one must carry written controls. Many of this operator's wayside controllers cannot simply be patched: they run old firmware, some sit behind cellular modems the signal contractor reaches remotely, and taking one down stops trains through that control. The documented cost of losing this argument is not hypothetical, as cyber-related rail incidents, from radio transmitters to shared credentials and insiders, have killed more than 490 people in recorded counts (Control Global 2023).

The design, one of CodeNinja's sovereign AI reference architectures, gives the operator one system, built from 9 read-only source systems, 1 adapter family of custom integration adapters, 15 objects in one governed object model, 7 services, 5 surfaces and 2 open-weight models, all of it running on the operator's own hardware in the dispatch-office server room with no cloud and no software added at the wayside. The object model links every control, wayside controller, cellular modem, powered switch, signal, crossing site, detector, train, track authority, work order, account, remote session, command record, internet-facing system and station into one graph, and a correlation service compares every command reaching a controller against the dispatch request, the nearest train and open work orders within ten seconds, then alarms the dispatcher on duty with the controller, the switch, the train and where the command came from. Nothing moves a switch, changes firmware or closes a contractor session without a named approval on record, every attempt and session is kept as evidence that cannot be changed, and the rollout runs 3 phases carrying 16 items with gates, at the end of which the chief engineer holds a ranked, drafted protection plan for every controller that cannot be patched.

The paper covers the industry problem and the join failure across the railroad's existing systems, then the design: the constraints, the layered stack, the object model, ingestion through adapters, inference placement and the latency budget, and the models and licenses that let the operator hold its own weights. It then covers the rollout in phases with gates, what it measures and its failure modes, and the ownership of the inventory, the evidence and the weights. It closes with how Praxis contextualized and reasoned the design.

---

![Figure 1. The switch command watch on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.](figures/figure_01.png)

Figure 1. The switch command watch on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.

## Contents

Each chapter is tagged for the reader it serves most directly: Executive, Team Lead, FDE, Reference.

|  |  |  |
| --- | --- | --- |
|  | Abstract · A Command the Dispatcher Did Not Request Should Alarm Someone Within Ten Seconds | Executive |
| PART I · THE PROBLEM | | |
| 1 | [Sovereign AI for Rail Dispatch Begins with Knowing Every Controller](#ch1) | Executive |
| 2 | [Every Railroad System Sees One Slice of the Wayside](#ch2) | ExecutiveTeam Lead |
| PART II · THE DESIGN | | |
| 3 | [Four Constraints Make the Design Passive and Local](#ch3) | Team Lead |
| 4 | [One Stack Runs From the Code Line to the Screens](#ch4) | Team LeadFDE |
| 5 | [Fifteen Objects Turn Rail Records Into One Explanation](#ch5) | FDE |
| 6 | [Nine Sources Enter Through Read-Only Adapters](#ch6) | FDE |
| 7 | [All Reasoning Runs in the Dispatch Office](#ch7) | FDE |
| 8 | [Two Models Under Licenses the Operator Keeps](#ch8) | FDEExecutive |
| PART III · THE ROLLOUT | | |
| 9 | [Listen Mode Comes Before the Alarm Is Trusted](#ch9) | Team LeadExecutive |
| 10 | [The Railroad Keeps the Inventory and the Weights](#ch10) | Executive |
| PART IV · HOW IT WAS DESIGNED | | |
|  | Conclusion · The Railroad Owns the Argument Its Own Records Make | Executive |
| 11 | [How Praxis Contextualized and Reasoned This Design](#ch11) | Team LeadFDE |
|  | [Sources](#sources) | Reference |

PART I · CHAPTER 1

## Sovereign AI for Rail Dispatch Begins with Knowing Every Controller

A regional freight railroad must inventory and risk-assess every internet-facing system under a federal memorandum, catch commands its dispatch record does not explain, and keep trains moving through controls it cannot patch.

The abstract argued that sovereign AI for rail dispatch is an inventory problem before it is an intelligence problem: the operator must first know every controller that can move a switch, then judge every command against what its own people asked for. This chapter states the question in the operator's own words, the regulatory clocks now attached to it, and the railroad that must answer both at once.

### 1.1  The Question, the Data and the Regimes

The operator's ask has three parts, in its words: know every controller that can move a switch or a signal on the railroad, catch any command the track and the dispatcher do not explain, and keep the trains running while securing what cannot be patched. Answering it requires data the operation already holds but never joins: the register of controllers, modems and servers; every route request, track authority and signal indication from the computer aided dispatch system; movement authorities and speed restrictions from the positive train control back office; command and indication traffic on the code line and radio network; the controllers' own event logs; the session log of the remote access gateway; the account and login record in the directory; work orders and signal test records in the maintenance management system; and detector and crossing fault reports. Nothing in that list requires a new sensor, which matters because Chapter 3 forbids one.

Three regimes attach. A presidential memorandum dated 11 December 2026, NSPM-19, gave federal agencies 30 days to build a dynamically maintained inventory of every internet-facing information technology and operational technology system, meaning the programmable systems that interact with the physical world, and 90 days to assess the risk of each one; where a fix is feasible it must be made, where it is not, controls must be put in place and written down, unneeded internet exposure must be removed, and a 90-day plan must replace, or secure through a zero trust architecture, the systems that cannot be secured by patching (Federal News Network 2026). The same memorandum orders a review that may tie federal preparedness and resilience funding to minimum cybersecurity practices, and this operator takes federal grant money for track and crossing work, while its shippers and the Class I railroads it interchanges with are already asking what it has done. Separately, the Transportation Security Administration's Security Directive 1580/82-2022-01, effective October 24, 2022, sets cybersecurity mitigation actions and testing for designated rail operations (TSA 2022), and 49 CFR 236.1033 sets communications and security requirements that reach the signal systems themselves (ECFR 2010). Whether this operator is designated is unstated; the design is shaped to segmentation, access control, monitoring and patch-or-document, so designation would change reporting duties rather than architecture.

### 1.2  The Documented Cost

The cost of an unexplained command is recorded in deaths. A count of rail incidents tied to control system cyber problems reports more than 490 deaths from cyber-related rail incidents (Control Global 2023), and the mechanisms behind that count are mundane. Three residents faced a court, accused of stopping trains with a radio transmitter (Dziennik 2011). A student entered a high speed rail radio system and sent an emergency signal, stopping trains abruptly (KNEWS 2026). An engineer let unauthorized rail enthusiasts control the train involved in a deadly disaster (Los Angeles Times 2009). None of these needed a state actor: a transmitter, a shared credential or an authorized insider was enough. This operator's equivalents are a code line and radio network, contractor credentials on cellular modems, and dispatch agents that write under the dispatcher's identity.

### 1.3  The Operation as a Scenario

The operator is a regional freight railroad running several hundred route miles of main line and branch lines with its own locomotive fleet and cars online every day, moving bulk commodities and some hazardous materials in tank cars. It dispatches from one office. Dozens of locations carry powered switches and signals, many more carry crossing warning devices, some carry wayside detectors, and stations sit on the line. The people in the loop are train and engine crews, track and signal maintainers, mechanical staff, dispatchers, a chief dispatcher, a superintendent of operations, a signal and communications manager, a chief engineer, a hazardous materials officer, and a small IT team led by an IT manager; there is no security operations staff and none will be hired. An outside signal contractor programs and services the wayside controllers, reaching some remotely through cellular modems. The physical environments are open main line, control point bungalows, crossings, stations and one conditioned dispatch-office server room. Nine named systems of record feed the design, eight operational and technical roles sit in the loop, and four classes of place carry the assets. Many wayside controllers cannot simply be patched: they run old firmware, some sit behind cellular modems the contractor reaches remotely, and taking one down means stopping trains through that control point. A spreadsheet of devices, in the operator's own words, does not tell anyone what each one can do.

PART I · CHAPTER 2

## Every Railroad System Sees One Slice of the Wayside

The dispatch system, the code line, the controller logs, the gateway, the directory, the maintenance system and the register each hold one true slice of a command's story, and none of them can tell a dispatcher whether the command just sent was asked for.

Chapter 1 ended on the operator's own diagnosis, that a spreadsheet does not say what a controller can do. The deeper reason is structural: the answer is split across nine systems of record, each holding one true slice of a command's story, and none of them able to tell a dispatcher whether the command just sent was asked for.

### 2.1  What Each System Sees

The computer aided dispatch system is the system of record for every train, track authority, route request and signal indication, and it is what the ten-second comparison must ask first: what did dispatch request. It never sees what physically reached the controller, and because its dispatch log records agent writes under the dispatcher's identity, it cannot attribute an action to a person. The positive train control back office server holds track data, speed restrictions and every locomotive's movement authority, which places the nearest train at each control point; it sees neither code line commands nor contractor sessions. The code line and radio network carry every command from the office to the controls and every indication back, which makes it the primary sensing surface and the system of record for command records, though the message set may not identify where a command came from. The wayside controller event logs record what reached each controller and, alongside contractor service reports, are the only way firmware is confirmed without adding software to the wayside; they can be sparse, clock-skewed and late over the cellular modems. The remote access gateway is the door the signal contractor reaches the wayside through, and its session logs say who opened what and when; it knows nothing of train movement or dispatch intent. The directory holds every employee and contractor account and login, the join that turns a session into a named person; it does not know what the session did. The maintenance management system holds every work order, inspection and signal test record, the third leg of any explanation; it is not real time. The spreadsheet register lists every controller, modem and server with its maker, firmware, last change and who may reach it; it goes stale as soon as it is written and carries no live traffic. The detector and crossing servers report hot bearings, dragging equipment, high loads and device faults, with no command context at all. Figure 2 sets these nine systems side by side.

![Figure 2. Six of the nine systems, each seeing one part of the answer; the question needs all of them in one place at once.](figures/figure_02.png)

Figure 2. Six of the nine systems, each seeing one part of the answer; the question needs all of them in one place at once.

### 2.2  What None of Them See Together

What no system holds is the join: that a command addressed to this controller moved that switch at this time, that dispatch did or did not request it, that the nearest train was this one on this authority, that a work order was or was not open, that the session which could have sent it belonged to this named contractor account, and that the firmware the register claims matches what the controller's own log reports. The cost is paid daily. A dispatcher sees an unexpected switch indication and treats it as equipment trouble, calling a maintainer rather than treating it as a possible intrusion, because nothing on the desk says otherwise. A contractor session runs overnight and nobody connects it to the firmware state of the controller it touched. The register drifts from the field it describes, so the standing control written down for an unpatchable controller may describe a device that no longer runs that firmware. The ninety-day assessment the memorandum demands cannot be drafted, because ranking a controller's risk requires exactly the join no single system performs.

PART II · CHAPTER 3

## Four Constraints Make the Design Passive and Local

No cloud, no new wayside sensors or software, no security operations staff and no seat in the command path: these four requirements shape every layer, service and model choice downstream.

Chapter 2 showed the join failure: nine true slices and no whole. This chapter states the four requirements that shape every answer to that failure, and the scoping decisions and rejected alternatives that follow from them.

### 3.1  All Compute Stays on the Operator's Own Hardware

The operator's requirement is unqualified: everything runs inside its own network, on hardware it owns in its dispatch office, with no cloud, and what the system holds about its weak points never leaves its network. This is hard in this industry because the inventory the memorandum demands is itself a map of the railroad's weaknesses, from unpatchable firmware to remotely reachable modems, so the natural instinct to push storage or inference to a hosted service is exactly what the rule forbids. The consequence is one GPU node of the 141 GB HBM class in the conditioned dispatch-office server room, serving one model call site, with models and container artifacts held in an internal registry and brought in on approved media rather than pulled from the internet. A dedicated data center remains only a fallback if the office cannot power the node.

### 3.2  Nothing New at the Wayside

The design adds no new sensors and no software on the wayside controllers. This is hard because a railroad's sensing surface would otherwise be improved by instrumenting the field, and here the field is closed: the controllers run old firmware, some sit behind cellular modems, and an outage at a control point stops trains through it. The sensing surface is therefore fixed at what already exists: the code line command and indication feed, controller event logs arriving over the code line and the cellular modems, the remote access gateway session log, directory logins, detector and crossing fault reports, nightly backup completion state and feed heartbeats. All correlation happens in the office, and the engines must tolerate sparse, clock-skewed and late sources rather than demand clean ones.

### 3.3  No Security Operations Staff, Ever

The operator has no security operations staff and will not hire any, so the whole platform is run by its existing small IT team and read by dispatchers with no security training. This is hard because the standard industry answer to monitoring is a staffed security operations center, and any component that presupposes analysts will decay quietly once nobody tends it. The consequence is a stack of Docker hosts with no cluster, one GPU server, one call site for the model, alarms that each carry a documented required response so a signal with no action is never an alarm, and a false-alarm budget per dispatcher shift set before any alarm is trusted.

### 3.4  The Platform Never Sits in the Path of a Command

Nothing in the design may send a command to a switch or signal, and the platform is passive by design, failing open to today's operation if it stops. This is hard in this industry because enforcement is where a security design normally earns its keep, and an interposed device that can block a command is also a device whose failure blocks trains. The one protective write the design makes is the hold action on remote sessions at the gateway, which controls contractor access without touching train movement, and every protective change, from firmware plans to gateway holds, is gated to a named approval on record.

### 3.5  Scoping Decisions

Three scoping decisions carry the weight of the four constraints, and each buys something specific at a stated cost, as Table 1 records.

Table 1 · Scoping Decisions

| Decision | What it buys | What it costs |
| --- | --- | --- |
| Read-only feeds from all nine systems of record | The explanation join without touching any operational system | Custom connectors built and kept against each system's own interface, because no shelf product exists for rail dispatch or code line integration |
| A ten-second correlation deadline with a named-person alarm | A dispatcher with no security training can act before the next train passes the control point | Disciplined time synchronization, feed heartbeats and a false-alarm budget set per shift before the alarm is trusted |
| One write path, the hold action on remote sessions | Contractor access becomes controllable without entering the command path | A named approval workflow the chief dispatcher and signal and communications manager must actually staff, rehearsed under the drill playbook |

### 3.6  What the Design Chose Against

Each layer could have been built another way, and the reasons for rejecting those ways are as much a part of the design as the choices themselves. Table 2 states where the design decided, what it picked, and what it turned down and why, closing with what stays outside the work entirely: patching or replacing wayside controllers, new wayside software, security staff, cloud services, hardware and its support contracts, and third-party license fees, all of which remain the operator's or its signal contractor's to carry.

Table 2 · What the Design Chose Against

| Where | What was picked | Instead of, and why |
| --- | --- | --- |
| Inference | One on-site GPU node of the 141 GB class in the dispatch-office server room | Hosted model APIs, because the operator's own requirement forbids cloud and its weakness inventory never leaves its network |
| Sensing | The existing code line, controller logs, gateway, directory and detector feeds | New wayside sensors or cameras, because nothing may be added at the controls and an outage there stops trains |
| Command path | A passive correlation service that alarms and records but never commands | An interposing enforcement device, because a false block at a control point halts traffic and adds unqualified hardware at the wayside |
| Security operation | Alarms with a documented required response, run by the existing small IT team | A managed security operations center, because the operator will not hire security staff and tooling that needs analysts decays untended |
| Wayside change | Ranking, drafting and tracking protective changes for named approval | Executing patches or firmware changes itself, because firmware belongs to the signal contractor in a work window the chief engineer sets |
| Scope | Out of scope: patching or replacing wayside controllers, new wayside software, security staff, cloud services, hardware and third-party license fees | A broader security program, because the design's authority ends at knowing, explaining, recording and drafting |

PART II · CHAPTER 4

## One Stack Runs From the Code Line to the Screens

Sources below, one governed object model in the middle, services and surfaces above, with streaming, time series, serving, identity, registry and observability stages all inside the operator's own boundary.

Chapter 3 turned the operator's words into hard constraints: no cloud, no new sensors or software at the wayside, no security operations staff, and no authority over any command. This chapter sets the stack those constraints select, stage by stage, and shows why a small IT team can keep it running.

### 4.1  Why the Three-Deck Pattern Fits This Railroad

The design follows one pattern end to end: systems of record below, one governed object model in the middle, applications and agents above. Below sit the nine sources, unchanged: the computer aided dispatch (CAD) system, the positive train control back office server, the code line and radio network, the wayside controller event logs, the remote access gateway, the directory, the maintenance management system, the spreadsheet register and the detector servers. In the middle, the object model holds the fifteen objects and their typed links, InfluxDB 3 Core holds the time series, and Apache Kafka moves every event between the tiers. Above sit the seven services, among them the unexplained command defense and the contractor access control services, and the five surfaces, among them the unexplained-command alarm display at the dispatcher desks.

The pattern fits because it matches the operator's shape rather than a vendor's. Every stage runs as Docker Engine containers on the operator's own hardware in the dispatch office, with no orchestration cluster to maintain. One node of one 141 GB GPU serves gpt-oss-120b under vLLM: 117B parameters at INT4 is 58.4 GB of weights, and 70.1 GB once the 1.2 planning factor reserves room for the KV cache and activations, so one card holds the model and its working set. Harbor holds the models and container artifacts as an air gapped registry, so nothing is fetched from outside at run time. Chrony, disciplined by a receive-only PTP grandmaster with holdover, gives every source a common clock, which is what makes the ten-second comparison between a command and its dispatch request meaningful. Keycloak holds identity, Prometheus with Grafana and Loki exposes the platform's own health, Malcolm watches the office network, and Network UPS Tools watches the power beneath it all. Figure 3 shows these layers with the count at each level, and Table 7 records each layer's component, choice and reason.

![Figure 3. The layered stack: 9 sources, 1 adapter family, 15 objects, 7 services and 5 surfaces.](figures/figure_03.png)

Figure 3. The layered stack: 9 sources, 1 adapter family, 15 objects, 7 services and 5 surfaces.

Table 7 · Architecture, Layer by Layer

| Layer | Component | Choice | Why |
| --- | --- | --- | --- |
| Event streaming and messaging | Apache Kafka | Product | Ordering per controller, buffering of late feeds and replication on the office hardware |
| The ontology or graph store | The object model's graph store | Class | Holds the fifteen objects and their typed links |
| Time series and telemetry storage | InfluxDB 3 Core | Product | Feed heartbeats, arrival latency and command timing |
| Video ingest, recording and management | None | Not needed | No cameras exist or may be added: the design adds no new sensors and no software on the wayside controllers. |
| Edge model serving | None | Not needed | No edge or wayside compute exists in this design; all inference runs on dispatch office hardware and nothing is placed at the controls. |
| On site language model serving | vLLM | Product | Serves gpt-oss-120b on the one 141 GB card and keeps the loaded checkpoint serving if the update path fails |
| Object tracking and trajectory forecasting | None | Not needed | No cameras and no moving asset tracking; train position arrives from the CAD and PTC feeds, and the design never predicts movement. |
| Edge orchestration of containers | Docker Engine | Product | Single node containers a small IT team can run, with no cluster to maintain |
| An air gapped artifact and model registry | Harbor | Product | Models and container images arrive on approved media and are served from inside the boundary |
| Labelling and retraining | None | Not needed | Under system of context nothing is fine tuned, trained or distilled into weights; the agents improve through memory loops, and the requirement buys no training run. |
| Time synchronisation across sensors and systems | Chrony with a receive only PTP grandmaster | Product | One clock, so the ten second comparison holds across the code line, CAD, gateway and directory feeds |
| Observability of the running system | Prometheus 3.13 LTS with Grafana 13.3 and Loki 3.7 | Product | The platform's own health, read by the IT team |

### 4.2  The Stack Stage by Stage

Table 3 walks the stack from the sources to the screens, with the named component at each stage. Two stages deserve comment. The sensing stage is all-existing equipment: the code line command and indication feed, the CAD route request and train position feed, the controller event logs arriving over the code line and the cellular modems, the gateway session log, the directory login feed, the detector and crossing fault reports, the nightly backup completion state, and the feed heartbeats. The inference stage is deliberately small: one reasoning model, one embedding model, one card for each in one server, one call site.

Table 3 · The Stack, Stage by Stage

| Stage | What it is responsible for | How |
| --- | --- | --- |
| Sources | Holding the railroad's records of trains, authorities, controllers, accounts, work and faults | Nine named systems: the CAD system, the positive train control back office server, the code line and radio network, the wayside controller event logs, the remote access gateway, the directory, the maintenance management system, the spreadsheet register, the detector servers |
| Sensing | Turning physical and network events into timed, attributable feeds | Eight feeds: code line commands and indications, CAD route requests and train positions, controller event logs, gateway sessions, directory logins, detector and crossing faults, nightly backup completion state, feed heartbeats |
| Adapters | Bringing every source in read-only, with provenance and ordering, never in a command path | One integration adapter family: custom read-only connectors built against each system's own interface, on the office network |
| Object model | Governing every control, controller, switch, signal, modem, account, session and command as linked objects | the object model for the objects and links, InfluxDB 3 Core for time series, Apache Kafka as the event backbone |
| Inference | Serving the models the people and the agents call | vLLM serving gpt-oss-120b on one 141 GB GPU node, nomic-embed-text-v2-moe for retrieval, Harbor as the air gapped registry, Docker Engine as the runtime |
| Services | Correlating commands against intent, holding sessions, keeping evidence, drafting protection | Seven services: living signal inventory, unexplained command defense, evidence and reporting, contractor access control, agentic work surface, local resilience, unpatchable controller protection |
| Surfaces | Putting each decision in front of a named person who can act | Five surfaces: the unexplained-command alarm display, the morning brief, the firmware flags and held sessions, the one-day intrusion report, the ranked protection plan |

### 4.3  A Reusable Pattern

The reusable shape is not any product in the stack; it is the posture. Bring the systems of record in through read-only adapters into one governed object model, correlate events against operational intent on a fixed time budget, alarm a named non-specialist with the evidence attached, and hold every model and artifact in an internal registry on the operator's own hardware. A team carrying a similar brief swaps the nine sources for its own systems of record, swaps the model sizing for its workload, where a 48 GB PCIe inference GPU class serves a smaller reasoning model, and swaps the feeds for whatever sensing its operation already produces. What it keeps is the part that made this design survivable: the platform never sits in the path of a command, it fails open to today's operation, and it is sized for the staff that already exists rather than the staff a vendor would wish for.

PART II · CHAPTER 5

## Fifteen Objects Turn Rail Records Into One Explanation

Fifteen linked objects, from the control and its wayside controller to the command record and the remote session, let one query walk from an unexplained switch movement to the modem, the account and the train nearest the point.

Chapter 4 ended at the object model in the middle of the stack; this chapter opens it. Fifteen linked objects are what let one query walk from a switch that moved without a request to the modem, the account and the train nearest the point.

### 5.1  Fifteen Objects and Their Links

Name the fifteen: the control, the wayside controller, the cellular modem, the powered switch, the signal, the crossing site, the detector site, the train, the track authority, the work order, the employee and contractor account, the remote session, the command record, the internet-facing system and the station. Each is anchored in the system of record that owns it: the control, the signal, the train and the track authority in the CAD system; the wayside controller, the cellular modem, the crossing site, the internet-facing system and the station in the spreadsheet register; the powered switch in the positive train control back office server; the detector site in the detector servers; the work order in the maintenance management system; the account in the directory; the remote session in the remote access gateway; and the command record in the code line.

The typed links are the part a document store cannot hold. When a command record lands as unexplained, the model walks from that record to the powered switch or signal it addressed, to the control, to the trains routed over that switch and the track authorities in force at its milepost, and, on a second leg, to the wayside controller that accepted the command, the cellular modem that reaches it, the remote sessions held through that modem, and the employee or contractor account behind each session. Every leg is one typed link, and the answer arrives assembled rather than searched for. Figure 4 shows every object and every link, with the control, the object most links reach, in navy, and Table 8 gives each object's anchor and its typed links.

![Figure 4. The fifteen objects of the model and the typed links that let a query reach across them.](figures/figure_04.png)

Figure 4. The fifteen objects of the model and the typed links that let a query reach across them.

Table 8 · The Object Model

| Object | Anchored in | Typed links |
| --- | --- | --- |
| Control | Computer aided dispatch system | carries: Track Authority; protects: Crossing Site; feeds: Station |
| Wayside Controller | Spreadsheet register | serves: Control; reaches through: Cellular Modem |
| Cellular Modem | Spreadsheet register | carries: Remote Session |
| Powered Switch | Positive train control back office server | belongs to: Control |
| Signal | Computer aided dispatch system | no typed link recorded |
| Crossing Site | Spreadsheet register | no typed link recorded |
| Detector Site | Detector and crossing servers | no typed link recorded |
| Train | Computer aided dispatch system | no typed link recorded |
| Track Authority | Computer aided dispatch system | governs: Train |
| Work Order | Maintenance management system | references: Control |
| Employee and Contractor Account | Directory | no typed link recorded |
| Remote Session | Remote access gateway | authenticates as: Employee and Contractor Account |
| Command Record | Code line and radio network | addresses: Wayside Controller; moves: Powered Switch; changes: Signal |
| Internet-Facing System | Spreadsheet register | no typed link recorded |
| Station | Spreadsheet register | no typed link recorded |

### 5.2  The Human Loop and the Hosting Posture

The human loop lives at four desks. The unexplained-command alarm reaches the dispatcher on duty, with the controller, the switch, the train and where the command came from in one display; the morning brief and the held gateway sessions reach the signal and communications manager; the ranked protection plan belongs to the chief engineer; and the superintendent of operations reads the one-day report. The agents the chief dispatcher and the signal and communications manager build on the work surface write under their own named identities, never under the dispatcher's. The hosting posture follows the requirement's own words: everything runs on hardware the operator owns in the dispatch office, inside the United States, with no cloud, no hosted inference and no external links. Identity is local, through Keycloak. The only writes the design makes are the hold action on the remote access gateway and the tickets the agents open in the maintenance management system; nothing is ever written to the wayside, and the platform sits in no command path.

### 5.3  One Object in Its Recorded Form

The control, the control point every unexplained command is first tied to and the object most links reach, is recorded below in full: identifier, label, kind, properties, status vocabulary and links.

```
{ "id": "control", "label": "Control", "kind": "site", "anchored_in": "Computer aided dispatch system", "properties": [ "Control number", "Milepost and track", "Powered switches and signals at the point", "Dispatcher territory", "Hazardous traffic routes passing" ], "status_vocabulary": [ "Normal", "Restricted", "Suspect", "Out of service" ], "links": [ { "to": "track-authority", "label": "carries" }, { "to": "crossing-site", "label": "protects" }, { "to": "station", "label": "feeds" } ] }
```

PART II · CHAPTER 6

## Nine Sources Enter Through Read-Only Adapters

Every source system, from the computer aided dispatch system to the crossing fault servers, arrives through one adapter family that guarantees read-only access, provenance and ordering, and never sits in the path of a command.

Chapter 5 described what the object model holds; this chapter describes how data gets into it. Nine sources, all the operator's own, one adapter family, and a backbone that keeps every event ordered, attributable and evidenced.

### 6.1  Every Source and Its Provenance Class

Every source enters with the same provenance class: an operator system of record, read only, on the office network. The CAD system holds the trains, track authorities, route requests and signal indications, and answers the comparison's first question, what dispatch asked for. The positive train control back office server holds the track data, speed restrictions and movement authorities that place the nearest train at the control. The code line and radio network carries the commands out and the indications back, and is the primary sensing surface; the circuits it rides carry federal communications and security requirements (ECFR 2010). The wayside controller event logs record what reached the controllers, and with the contractor's service reports they are how firmware is confirmed without adding software at the wayside. The remote access gateway is the door the signal contractor reaches the wayside through, and its session logs tell the morning brief who opened what. The directory holds every employee and contractor account and login, the identity join behind every alarm. The maintenance management system holds the work orders, inspections and signal tests, the comparison's third leg. The spreadsheet register, the operator's own list of controllers, modems and servers, is digitized into the living inventory and kept authoritative. The detector servers report hot bearings, dragging equipment, high loads and crossing faults. Figure 5 shows each system, its class and its adapter path, and every adapter arrow points inward.

![Figure 5. The 9 named systems, the adapter path each one takes, and the object model they all map into.](figures/figure_05.png)

Figure 5. The 9 named systems, the adapter path each one takes, and the object model they all map into.

### 6.2  What the Adapter Tier Guarantees

The adapter tier is one family, the integration adapter, built as custom read-only connectors against each system's own interface, because no shelf product speaks rail CAD or code line. Its guarantees are five. Access is read only, on credentials scoped per source, so no adapter can command a switch or a signal, and the platform fails open to today's operation if it stops. No software is placed at the wayside; the event logs arrive over paths that already exist. Every record is stamped with its source system, its adapter and its ingest time, so provenance survives into the evidence. Each connector maps its source's schema onto the object model, so the correlation engine reads objects, not vendor formats. Ordering is preserved from source to backbone. The contractor's service reports arrive as documents and are matched against the register rather than piped.

### 6.3  The Event Backbone

Apache Kafka carries every event from the adapters to the services. Partitions are keyed by controller and source, so ordering holds per controller, which is the only ordering the ten-second comparison needs; global ordering is neither required nor bought. Delivery is at least once, and the object model deduplicates on event identity, so a replayed feed cannot double-count a command. Buffering absorbs the real weakness: event logs from old firmware arriving late over cellular modems, and code line feeds that stall. The feed heartbeats expose any silent source, and every alarm carries its evidence age, so a dispatcher can see when the comparison is working from stale ground. Replication runs across brokers on the office hardware, and the nightly backup completion state is itself one of the sensed feeds, so the evidence service verifies its own evidence. Time comes from Chrony disciplined by the PTP grandmaster, so code line commands, CAD requests and directory logins share one clock. This is the monitoring record the TSA's rail security directive expects an operator to be able to produce (TSA 2022): what moved, kept, ordered and explainable.

PART II · CHAPTER 7

## All Reasoning Runs in the Dispatch Office

No compute exists at the wayside and none may be added: the work surface model and the embedding model both run on one operator-owned server in the conditioned dispatch-office room, inside the ten-second latency budget for the alarm.

Chapter 6 described how every source enters through one adapter family and never directly; this chapter fixes where the reasoning over those feeds happens, and the answer is one room. Sovereign AI for rail dispatch, in this design, is a single operator-owned server in the conditioned dispatch-office room: no compute exists at the wayside and none may be added, because the requirement forbids new equipment at the control points and the platform must never sit in the path of a command.

### 7.1  The Two Inference Tiers and Their Memory Arithmetic

Figure 6 shows the placement: one central tier for the work surface model, one embedding tier beside it in the same conditioned room, and nothing at any control point. The central tier runs gpt-oss-120b, the agentic model that carries the work surface, on a single card of the 141 GB HBM GPU class. The memory arithmetic comes from the model's filed parameters: 117 billion parameters, the larger of the two counts the register files, quantized at 0.5 bytes per parameter under INT4, which is 58.4 GB of weights. A 1.2 planning factor reserves about 12 GB beside the weights for the KV cache, the memory attention keeps for the tokens currently in flight, and for activations, so the card must hold about 70.1 GB in all. One node of one 141 GB card holds it and leaves about 83 GB of headroom beside the weights, which is why long agent sessions on the work surface never force a second card or a smaller model. The embedding tier runs nomic-embed-text-v2-moe, a 475-million-parameter model occupying about 0.95 GB at fp16, on the 48 GB PCIe inference GPU class in the same room. All of its parameters must stay resident because every expert in its mixture participates in scoring, so the sizing holds the whole model in memory rather than paging any of it. There is no third tier: the stack card records that no edge or wayside compute exists in this design, train position arrives from the CAD and PTC feeds, and the design never predicts movement. The platform reads the code line and the radio network; it never addresses a controller.

![Figure 6. Where each tier runs, what runs there, and the narrow set of outputs that cross the boundary.](figures/figure_06.png)

Figure 6. Where each tier runs, what runs there, and the narrow set of outputs that cross the boundary.

### 7.2  The Latency Budget

The budget that governs everything is the ten-second alarm: a command reaching a controller is compared against the dispatch request, the nearest train and open work orders, and the dispatcher on duty is alarmed within ten seconds. That comparison is a deterministic join over the object model, fed by the Kafka backbone, and not a language model call, because a join can bound its latency and a generative call cannot. The language model serves the surfaces where a named person reads and acts: the morning brief, the one-day intrusion report, the drafted protection plan and the agent workflows on the work surface, all of which tolerate seconds rather than demand milliseconds. The embedding model sits between the two: it embeds a record, log line or register entry in milliseconds and returns the candidates an agent reads before it drafts anything. A receive-only hardware time reference with holdover, disciplined by PTP through linuxptp, keeps cross-system correlation off internet time, so the ten seconds are honest across the code line, CAD, gateway and directory feeds, and every alarm carries its own evidence age so a late source never masquerades as a clean correlation.

### 7.3  The Boundary and Its Three Failures

What crosses the network boundary is almost nothing: the read-only feeds arrive over paths that already exist, and the one protective write this design makes is the hold action at the remote access gateway, a named-approval gate on contractor sessions rather than a command path to any switch or signal. Model weights and container images arrive through the Harbor artifact registry inside the boundary, carried on approved media, because what the system holds about the railroad's weak points never leaves its network; there is no standing egress link to protect. When the link fails, per-feed heartbeats expose the dead or late source, the correlation engine tolerates late arrivals, and the alarm states how old its evidence is. When power fails, the enclosure and power layer runs Network UPS Tools, the local resilience service keeps the platform serving from local state while the conditioned room rides through, and nightly backup completion is itself a sensed feed. When the update path fails, vLLM keeps the loaded checkpoint serving and Harbor keeps serving from local copies, so the operator holds a known version rather than an unknown one.

PART II · CHAPTER 8

## Two Models Under Licenses the Operator Keeps

A 117-billion-parameter agentic model and a 475-million-parameter embedding model, both Apache-2.0, run on one 141 GB GPU class card, sized so the weights, the KV cache and the activations all fit beside each other on hardware the railroad owns.

Chapter 7 fixed where the reasoning runs: one conditioned room, one card of the 141 GB class, no wayside compute. This chapter names the two models that run there, the licenses they sit under, and the equipment register that makes the whole stack auditable against the inventory the chief engineer must hold. Figure 7 shows the model stack in one view: a work surface model above, an embedding model beside it, one GPU class each, a local artifact registry, and no cloud anywhere in the path.

![Figure 7. The two models, their placement, and the work each one does.](figures/figure_07.png)

Figure 7. The two models, their placement, and the work each one does.

### 8.1  The Work Surface Model and Its License

gpt-oss-120b is the agentic model that carries the work surface and maintains the ontology. It is filed at 117 billion parameters and built as a mixture-of-experts architecture, in which only a subset of experts fires per token, which is why a model of this size streams on a single card. Its checkpoint is 60.8 GiB, about 65.2 GB of root safetensors, with the expert weights in MXFP4 at 4.25 bits and the remainder at 16 bit; expanded to 16 bit the model would occupy about 234 GB, which is why the quantized form is the one the sizing uses at 0.5 bytes per parameter. It runs as the central tier on the one 141 GB card in the dispatch-office room, served by vLLM. The license is Apache-2.0, and its terms are the quiet load-bearing fact of the design: it is permissive, with no field-of-use restriction, no usage-based trigger and no telemetry obligation, so the operator may hold the weights, serve them, modify them and keep the modified copies without ever owing the licensor a report. That property is the one [sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) turn on, because the intelligence stays inside the boundary on terms that never claw it back. The model was chosen for the role the architecture assigns it: under system of context the work surface, a work surface where the operator's people build their own agents, is part of the stack and not an option, and it is the surface on which the chief dispatcher, the signal and communications manager, the superintendent of operations and the chief engineer build the agents that produce the morning brief, hold contractor sessions, draft protective changes and assemble the one-day report. The model sits below the frontier-class threshold, so one operator-owned card owns it outright.

### 8.2  The Embedding Model

nomic-embed-text-v2-moe is the second and smaller model: 475 million parameters, a mixture-of-experts embedding architecture, about 0.95 GB at fp16 and about 0.5 GB at 8 bit. The published weights are float32, so the download itself is about 1.9 GB, but the resident footprint is the fp16 figure, and every parameter must stay resident because every expert in the mixture participates in scoring. Its role is embedding for records, logs and register retrieval, and its placement is the 48 GB PCIe inference GPU class card in the same conditioned room, close to the object model it indexes. The license is Apache-2.0 on the same terms as the model above it. It was chosen because retrieval is how the agents reach command records, work orders, service reports and register entries, and the retrieval path has to run on the same boundary terms as the reasoning that reads its findings: on hardware the railroad owns, under a license it keeps.

### 8.3  The Model and Equipment Register

Table 4 closes the design's stack by putting every choice in one auditable place: each model, each hardware class and sizing rule, the sensing surface, each pattern the design stands on, and the ground the whole thing runs on. Read against the living inventory, the register is what lets the chief engineer answer an auditor with one document instead of a spreadsheet and a stack of vendor statements.

Table 4 · Model and Equipment Register

| The choice | What was picked | Why here |
| --- | --- | --- |
| Work surface model | gpt-oss-120b, 117 billion parameters, Apache-2.0, served by vLLM | Carries the agentic work surface and ontology maintenance on one card the operator owns, below the frontier-class threshold |
| Embedding model | nomic-embed-text-v2-moe, 475 million parameters, Apache-2.0 | Turns command records, logs, work orders and register entries into the retrieval space the agents read |
| Frontier-class GPU | 141 GB HBM GPU class, one node of one card | 58.4 GB of weights at 0.5 bytes per parameter, 1.2 planning factor, about 70.1 GB in all, with headroom for long sessions |
| Embedding GPU | 48 GB PCIe inference GPU class | Holds every expert of the embedding model resident with room for batch retrieval |
| Time reference | PTP grandmaster on the open time card, receive-only with holdover, linuxptp | The ten-second comparison never rests on internet time |
| Enclosure, mounting and power | Rugged enclosure with UPS under Network UPS Tools | The conditioned room rides through power events without losing evidence or service |
| Sensing | Code line command and indication feed, CAD route request and train position feed, controller event logs, remote access gateway session log, directory login feed, detector and crossing fault reports, nightly backup completion state, feed heartbeats | No new sensors and no wayside software; the sensing surface is what already exists |
| Pattern: read-only adapters | Custom read-only connectors to the named systems | The shelf holds no rail CAD or code line connector, so this layer is built work against each system's own interface |
| Pattern: the event backbone | Apache Kafka | Ordering, buffering and replication for every feed the comparison reads |
| Pattern: immutable evidence with named approval | Append-only command and session records; the hold action at the gateway | Every attempt and session is evidence that cannot be changed, and every protective change carries a named approval |
| Ground | Operator-owned dispatch-office hardware, the Harbor registry inside the boundary, no cloud | The requirement's own words: everything runs inside the network, on hardware the railroad owns |

PART III · CHAPTER 9

## Listen Mode Comes Before the Alarm Is Trusted

Three phases carrying sixteen items build the living inventory, gate every protective change to named approval, and rehearse the isolation playbook, with a false-alarm budget and feed audits standing between the engine and the dispatcher's trust.

Chapter 8 settled the models and the licenses that let the operator hold its own weights on its own dispatch-office node. This chapter sets out how the system reaches the dispatcher's screen in three phases carrying sixteen items, and what stands between the correlation engine and the trust of a small dispatch floor with no security training behind it.

### 9.1  Three Phases, Sixteen Items, Two Hard Gates

The rollout is sequenced so that nothing the dispatcher sees arrives before the ground under it is verified. Phase 1, the living inventory, carries 5 items under the living signal inventory workstream: the signal and switch ontology is built, the controller and modem register is digitized, internet-facing systems and their standing controls are tracked, the feeds are audited on recorded traffic, and every object is reconciled against the register. Its exit condition is an inventory in which every controller, modem, switch and signal the operator's own spreadsheet names is present, anchored and statused, with the confirmations the contractor has not supplied carried as named open items rather than silent blanks. Phase 2 carries 8 items across five workstreams: agentic work surface, contractor access control, evidence and reporting, local resilience, and unexplained command defense. Here the ten-second comparison goes live in listen mode, the alarm display is built, the gateway hold is exercised, and every command and session is kept as immutable evidence. The gate at the end of Phase 2 is absolute: every protective change, from holding a contractor session to isolating a modem, is gated to a named person's approval before it is trusted, and no alarm reaches the dispatcher that has not been tuned on real traffic. Phase 3 carries 3 items across evidence and reporting, local resilience and unpatchable controller protection: the ranked protection plan for every controller that cannot be patched is drafted, the one-day intrusion report is produced end to end, and the isolation and drill playbook is rehearsed, which is the phase gate. Figure 8 shows the three phases with their item counts, workstreams and gates. Requirement coverage is complete: the operator's single stated requirement is covered in full, with no partial coverage and no gaps, because the design answers every clause of the ask, from knowing every controller that can move a switch to keeping the trains running while the unpatchable is secured.

![Figure 8. The three phases and their gates, and coverage of the one requirement across them.](figures/figure_08.png)

Figure 8. The three phases and their gates, and coverage of the one requirement across them.

### 9.2  What the Rollout Measures

The measurements are chosen for a dispatch floor, not a security operations floor. The primary measure is the share of commands reaching the controls that the engine explains within ten seconds from the dispatch request, the nearest train and open work orders; the design treats any sustained fall in coverage as a feed fault, not a threat change. Alongside it runs the false-alarm budget: a ceiling on unexplained-command alarms per dispatcher shift, set before go-live, so that tuning has a number to hit rather than a mood to satisfy. Each alarm carries its own evidence age, so a dispatcher can see when the underlying feeds are stale. Per-feed heartbeats and the grandmaster-synchronized clocks measure arrival latency for every source, which exposes the late or clock-skewed controller logs before they can foul a comparison. Firmware confirmation is measured as the count of controllers whose firmware is verified against the register by event log or service report, with the remainder carried as open items with owners and dates. Backup completion state is measured nightly, and the drill itself is measured: time from an unexplained command to the alarm, from the alarm to the dispatcher's recorded response, and from a hold decision to the session actually closing.

### 9.3  Failure Modes and What the Design Does

The design's risks are stated as failure modes, each with a specific answer rather than a general intention. Table 5 sets them out.

Table 5 · Failure Modes

| What fails | What the design does |
| --- | --- |
| The code line message set may not carry where a command came from | Attribution rests on gateway, directory and radio correlation; Phase 1 audits attribution on recorded traffic before any alarm is trusted, and the drill exercises a command sent from a place it should not come from |
| Controller event logs from old firmware arrive sparse, clock-skewed or batched late over the cellular modems | The grandmaster clock and per-feed heartbeats expose late sources; the correlation engine tolerates late arrivals and every alarm carries its evidence age |
| False alarms on a small dispatch floor with no security training teach dispatchers to ignore the alarm | A false-alarm budget per dispatcher shift is set before go-live, listen mode tunes the engine on real traffic, and every alarm carries a documented required response |
| Firmware confirmation depends on contractor service reports the operator does not control | The register and event logs carry what can be confirmed without the contractor; missing confirmations become named open items with owners and due dates in the inventory itself |
| Designation of the operator under the rail security rule is unconfirmed, so reporting duties are unsettled | The design is shaped to the directive's segmentation, access control, monitoring and patch-or-document outcomes, so designation changes reporting duties, not architecture (TSA 2022) |
| A small IT team with no security operations staff must run the whole platform | Docker hosts with no cluster, one GPU server, one call site for the model, and screens a dispatcher with no security training can read and act on |

### 9.4  Lessons

**Listen mode comes before the alarm is trusted.** The correlation engine runs against live traffic without raising anything to the dispatcher until its explanations hold up on recorded and real commands alike, because the first false alarm on a dispatch floor costs more trust than a hundred silent true positives earn back. The Polish radio transmitter case and the Taiwan high speed rail radio incident both show that commands from outside dispatch are not hypothetical, which is exactly why the alarm must be right the first time it fires (Dziennik 2011; KNEWS 2026).

**A signal with no required response is never an alarm.** Every alarm the design raises names the controller, the switch or signal, the train and the command's source, and the documented action the dispatcher takes; the automation-bias failure this design guards against is a screen that trains its reader to click past it. The count of deaths tied to control-system cyber problems in rail makes the cost of an ignored alarm concrete (Control Global 2023).

**Keep the stack inside a small team's runbook.** Every component added to this platform is one more thing the small IT team must keep alive without security staff, so the design holds to single-node containers, one GPU server and one model call site, and rejects anything that would quietly decay into an unrunnable system.

### 9.5  What Is Still Open

Three questions remain open, and each has a named consequence if settled. Whether the code line message set itself identifies a command's origin is unconfirmed; if it does, attribution becomes a single field and the correlation simplifies, and if it does not, the gateway, directory and radio join carries the weight permanently and the drill's origin test becomes the standing proof it works. Whether the operator is designated under the rail security rule is unstated; designation would bring the TSA-approved plan and the reporting clock into scope and change the one-day report's routing, though not the architecture already shaped to the directive's four outcomes (TSA 2022). How promptly the signal contractor supplies service reports is outside the operator's control; cooperation accelerates firmware confirmation across the register, while its absence simply lengthens the list of named open items the inventory already carries. Settling any of the three changes a duty or a mechanism, never the shape of the design.

PART III · CHAPTER 10

## The Railroad Keeps the Inventory and the Weights

The object model, the evidence record, the decision history and the model weights all remain the operator's property inside its own boundary, run by its own small IT team, with the outside world receiving only what a named person carries out.

Chapter 9 ended on the open questions the rollout carries as named items with owners. This chapter closes the argument on where the intelligence the design produces lives, and who holds it when the phases are done.

### 10.1  What the Operator Holds When the Phases Are Done

The object model is the operator's property in the fullest sense: fifteen objects, from the control and the wayside controller to the command record and the internet-facing system, each anchored in the operator's own systems of record and joined by typed links that exist nowhere else. Because the ontology runs on the operator's dispatch-office hardware and every object's anchor is a system the operator already owns, the model cannot be repossessed, re-licensed or withdrawn; the spreadsheet register it digitized remains authoritative, and the living inventory simply is the operator's own knowledge, held in a form a query can walk. The weights are equally the operator's: gpt-oss-120b at 117 billion parameters and the embedding model at 475 million parameters both carry the Apache-2.0 license, whose terms permit holding, running and modifying the weights without a vendor relationship, and they sit on the operator's own 141 GB-class GPU node inside its own network. The design trains nothing, so there are no fine-tunes whose provenance could be disputed; what compounds instead is the decision record, the kept history of every approval, hold, alarm response and drill outcome that each run reads before it acts, which belongs to the railroad that produced it because it is made of nothing but the railroad's own decisions. The boundary is the operator's as well: no cloud, no hosted inference, no data leaving the network, one write path at the gateway hold, and evidence that cannot be changed by anyone including the platform itself. The outside world receives only what a named person carries out on approved media.

### 10.2  The Offer Behind the Design

CodeNinja designed this system on Praxis, its platform for designing physical AI systems, and the design maps directly onto what CodeNinja builds: the code line, event log and gateway feeds sensing physical behavior and the unexplained-command detection are Adaptive Operations; the ranking of unexplained commands, the attribution of each command to a source and the ranked protection plan a named person decides on are Decision Systems; the fifteen-object model at the center is Hyper Ontology; the surface on which the chief dispatcher, the signal and communications manager and the chief engineer build and tune the agents that produce the morning brief and the one-day report is Hyper Pragma; the operator's own hardware, its open-weight licenses and its fully in-boundary, no-cloud operation are Sovereign Infrastructure; and Praxis is where the whole design was reasoned and recorded.

PART IV · CONCLUSION

## The Railroad Owns the Argument Its Own Records Make

One view of the design: a passive, read-only layer that turns the railroad's own dispatch, code line, gateway, directory, maintenance and register records into a living inventory and a ten-second explanation of every command, so that securing what cannot be patched becomes a ranked, drafted plan a named person approves rather than a spreadsheet nobody trusts. It fails open to today's operation, it commands nothing, and every protective action it proposes is gated to a named approval on immutable evidence.

Running the same shape elsewhere takes the same four conditions: sources that can be read without writing, a time reference good enough to correlate events across systems, an object model that joins the physical asset to the record that explains it, and hardware the operator already owns in a room it already controls. Swap the object names for the vertical's own, and the pattern holds wherever commands reach physical equipment through systems of record that were never built to be joined.

PART IV · CHAPTER 11

## How Praxis Contextualized and Reasoned This Design

Every design in the series is produced on Praxis, and this chapter lets a reader trace each choice in the paper back to the recorded reading and the lenses that justified it.

Chapter 10 closed the ownership argument on the operator holding the inventory, the weights and the decision record inside its own boundary. This chapter opens the record of how the design itself was reasoned, so a reader can trace any choice in the paper back to what justified it. Every design in the Vertical-Driven Architectures series is produced on Praxis, and this chapter lets a reader trace any choice back to what justified it. Figure 9 shows the path from the ask to the equipment classes: the family and industry Praxis assigned, what it read, the eight lenses, the patterns and the ground the design runs on.

### 11.1  Contextualizing the Ask

The ask arrived in the operator's own words: know every controller that can move a switch or a signal on the railroad, catch any command the track and the dispatcher do not explain, and keep the trains running while securing what cannot be patched. Praxis assigned it to the physical AI family and the rail and transportation industry, with system of context as its adopted pattern, which fixed the architecture before any component was chosen: systems of record below, one governed object model in the middle, applications and agents above, with a work surface as part of the architecture and never offered as an option. The plan read the recorded ask itself with the operator's scale and constraints, the digest of the spreadsheet register, the nine named source systems with their provenance and direction, the sketches of the fifteen objects, the stack cards for every layer, the phase and risk records, and the model register entries.

![Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.](figures/figure_09.png)

Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.

### 11.2  The Eight Lenses

Each lens contributed something specific, and each contribution is traceable. Table 6 records what each lens could see, what it cited and what it gave the design.

Table 6 · The Lenses and What They Contributed

| Lens | Could see | Cited | What it contributed |
| --- | --- | --- | --- |
| First principles | no corpus shelf | 3 | The rail transport brief set the object discipline: every reading resolves to a specific serialized asset, never a type, which is why controllers, modems and switches are per unit objects carrying register identity. |
| Case studies | the case study shelf | 4 | Four public records: an Amtrak Office of Inspector General audit of operational technology asset inventory (2023), unauthenticated radio stop commands on Polish railways (2023), a spoofed general alarm on a high speed rail radio system in Taiwan (2026), and a CISA finding that valid accounts are the common entry path (fiscal 2023). They are public evidence of the problem; none of them describes this operator. |
| Tooling and recency | the tooling and recency shelf | 5 | Both committed models were checked live on 21 and 7 December 2026: gpt-oss-120b (Apache-2.0, 117B total and 5.1B active parameters, 131k context, released 5 August 2025 and still current) and nomic-embed-text-v2-moe (Apache-2.0, 475 million parameters). |
| Hardware and equipment | the hardware and equipment shelf | 4 | The compute classes come from the shelf's GPU class entries: one 141 GB HBM card holds the work surface weights at MXFP4 with room for the KV cache, with two 48 GB PCIe cards weighed as the runner up; the time reference and the power class came from the same shelf. |
| Rules and regulations | the rules and regulations shelf | 1 | TSA Security Directive 1580/82-2022-01, rail cybersecurity mitigation actions and testing. |
| Approach | the approach shelf | 4 | Listen mode before enforcing, a risk documentation pack, a list of anti patterns, and what the TSA rail directive requires an operator to enforce. |
| History | the history shelf | 2 | A 2021 intrusion into a New York transit agency through a remote access VPN appliance, and the 2022 standstill of Danish passenger trains after an attack on a driver app supplier. |
| Domain fusion | no corpus shelf | 2 | CodeNinja's system of context reference architecture, fused with the rail transport domain brief. |

### 11.3  Patterns Adopted and Set Aside

Four patterns were adopted, each for a reason the record holds. Every source enters through an adapter and never directly, because the operator's systems of record stay untouched and the read-only posture is enforceable at one tier. The platform is passive and fails open, because stopping trains through a control to protect it inverts the requirement's own priority of keeping trains running. Evidence is immutable by construction, because the memorandum's patch-or-document outcome is only met by a record nobody can alter, including the platform. Every protective write, the gateway hold above all, is gated to a named person's approval. Patterns were set aside with equal clarity: edge compute at the wayside and cameras were rejected under the constraint that adds no new sensors and no software on the controllers; cloud hosting was rejected by the operator's own words; fine-tuning and retraining were rejected because the requirement buys no training run and the agents improve through memory instead; and a managed security operations center was rejected because the operator will hire no security staff and the design must be run by the people it has.

### 11.4  Where the Reasoning Lands

The reasoning lands on four equipment classes: the 141 GB HBM GPU class, one card on one node, sized from the larger filed model at INT4; the 48 GB PCIe inference GPU class for the embedding tier; the PTP grandmaster open time card with holdover, so the ten-second correlation never rests on internet time; and the rugged enclosure, mounting, power and UPS class, with Network UPS Tools, that carries the dispatch-office node through power events. Every figure in this paper, from the parameter counts and memory arithmetic to the license terms and the sixteen rollout items, came from the recorded reading listed in section 11.1 and the lenses in Table 6. Everything shown was recorded reading, and nothing is inferred.

Appendix A

## What the Railroad's Own Inference Cards Cost Over Three Years

The paper is written for a regional freight railroad in the United States, with every model running on hardware the operator owns in its dispatch office server room, no cloud, and nothing about its weak points leaving its network (chapter 3, section 3.1; chapter 7). This appendix therefore prices for the United States, with the national average commercial and industrial electricity prices for power and the AWS US East (N. Virginia) region, us-east-1, as the rental reference. The design has two GPU hardware lines in one server: the "141 GB HBM GPU class, one node of one card" for gpt-oss-120b and the "48 GB PCIe inference GPU class" for nomic-embed-text-v2-moe (Table 4, "Frontier-class GPU" and "Embedding GPU"; chapter 7, section 7.1). There is no edge tier and no compute at the wayside (chapter 3, section 3.2; chapter 7, section 7.1). The paper sizes the cards, not the server around them, and gives no power figure, so this appendix prices the two cards with support and their maximum power draw and leaves the host server out rather than guess one. The cards are priced two ways: owned, from published reseller prices with support and power added, and rented, from the AWS price files for us-east-1, on demand and on the two three year all upfront plans. Every input is dated and cited, and the arithmetic is shown.

### A.1 The Answer

Owning the two cards for three years costs **about 58,900 US dollars**, inside a range of 51,800 to 72,600, for the cards, their support and their power; the host server is not in that figure. Renting the smallest AWS instance that holds a 141 GB card costs **about 625,400 dollars** on the deepest three year commitment (an AWS EC2 Instance Savings Plan, all upfront, for one p5en.48xlarge in US East (N. Virginia)), **about 1.11 million dollars** on the three year Compute Savings Plan, all upfront, and **about 1.66 million dollars** on demand, so the deepest commitment costs **about three eighths** of on demand (625,446 / 1,663,419 = 0.376). No owned against rented ratio is printed, for two reasons: the owned total leaves out the host server, and AWS rents its 141 GB H200 cards only eight to an instance, so the rented figure buys six cards this design never uses. What the arithmetic does support is a margin: 625,446 minus 58,944 is 566,502, so the host server with its own support and power would have to cost more than about 566,500 dollars over three years before owning cost as much as the deepest cloud commitment. Renting is a price reference only: every rented option would carry the command records, the gateway sessions and the inventory of the railroad's weak points outside its own network, which its own requirement rules out (chapter 3, section 3.1; Table 2, "Inference"; chapter 7, section 7.3). Both models carry Apache-2.0 (chapter 8; Table 4), so there is no license line.

### A.2 What the Hardware Would Cost

| Option | Basis | Three year cost (USD) |
| --- | --- | --- |
| Owned, in the dispatch office server room | One NVIDIA H200 NVL 141 GB PCIe card and one NVIDIA L40S 48 GB PCIe card in one server, with support and power, host server excluded, broken out below | 51,800 to 72,600, typical 58,900 |
| AWS, US East (N. Virginia), on demand | One p5en.48xlarge, eight NVIDIA H200 GPUs of 141 GB each (AWS 2026c), at 63.296 dollars an hour (AWS 2026b), 26,280 hours; outside the railroad's network | 1,663,419 |
| AWS, US East (N. Virginia), three year Compute Savings Plan, all upfront | One p5en.48xlarge at 42.21683 dollars an hour (AWS 2026a), 26,280 hours; outside the railroad's network | 1,109,458 |
| AWS, US East (N. Virginia), three year EC2 Instance Savings Plan, all upfront | One p5en.48xlarge at 23.7993 dollars an hour, the deepest three year plan for this instance in the region (AWS 2026a), 26,280 hours; outside the railroad's network | 625,446 |

The purchase option priced as the rental reference is the three year EC2 Instance Savings Plan, all upfront, the lowest three year rate the us-east-1 file lists for p5en.48xlarge: the partial upfront and no upfront three year Instance plans list 25.3184 and 27.34387 dollars an hour (665,368 and 718,597 over three years) (AWS 2026a). The us-east-1 file lists no H200 instance smaller than eight cards: p5en.48xlarge and p5e.48xlarge are the only sizes, at the same rates (AWS 2026a). The embedding model would run on a second of the instance's eight cards, so no separate 48 GB instance is added. The instance is rented without a break for three years, 26,280 hours, because the ten second comparison runs on every command at every hour (chapter 7, section 7.2). Egress, storage, the network link to the region and the operating system's own support are excluded, and the all upfront plans are paid in full on day one, so every rented figure is a floor.

The owned line, item by item:

| Line | Basis | Three year cost (USD) |
| --- | --- | --- |
| Work surface card | One NVIDIA H200 NVL 141 GB HBM3e PCIe card (NVIDIA part 900-21010-0040-000), 600 W maximum (NVIDIA 2026): 29,999.99 dollars (Central Computers 2026), 32,200 dollars (Newegg 2026a) or 39,774 dollars (CloudNinjas 2026) | 30,000 to 39,774, typical 32,200 |
| Embedding card | One NVIDIA L40S 48 GB GDDR6 PCIe card (NVIDIA part 900-2G133-0080-000), 350 W: 8,695 dollars (Newegg 2026b) or 9,350 dollars (Saitech 2026) | 8,695 to 9,350, typical 8,695 |
| Support | 8 to 12 percent of hardware value a year (Introl 2026), 10 percent typical, over three years | 9,287 to 17,685, typical 12,269 |
| Power | (600 W + 350 W) x 26,280 hours = 24,966 kWh, times a power usage effectiveness of 1.6 (above the 1.54 industry average, Uptime Institute 2025) = 39,946 kWh, at the United States average industrial price of 9.64 cents per kWh or the average commercial price of 14.47 cents per kWh, August 2026 (EIA 2026) | 3,851 to 5,780, typical 5,780 |
| **Total** | Low: lowest card prices, 8 percent support, industrial price. High: highest card prices, 12 percent, commercial price. Typical: Newegg prices, 10 percent, commercial price, because a dispatch office buys power as a commercial customer, though the paper names no state and no tariff | **51,833 to 72,589, typical 58,944** |

The power line is a ceiling: it takes both cards' maximum draw around the clock, while the ten second comparison is a deterministic join that needs no GPU and the work surface model serves the morning brief, the one day report and the drafted protection plan on demand (chapter 7, section 7.2), so the cards will rarely hold full draw. It uses national average prices because the paper names no state; the railroad's own tariff will differ. The H200 NVL and L40S stores refuse scripted reads: the Central Computers and Newegg prices were read on 24 December 2026 from search index copies of the store pages, the CloudNinjas price is the one read for the wayside detector trending appendix on 22 October 2026 and was refused on 24 December, and the L40S prices are the ones read on 21 December 2026 for the ep83 appendices. A written quote will differ, and every price is before sales tax, freight and installation.

Why this hardware: the paper's sizing is explicit: "117 billion parameters ... quantized at 0.5 bytes per parameter under INT4, which is 58.4 GB of weights. A 1.2 planning factor reserves about 12 GB beside the weights for the KV cache ... so the card must hold about 70.1 GB in all. One node of one 141 GB card holds it" (chapter 7, section 7.1), and the embedding model runs "on the 48 GB PCIe inference GPU class in the same room" (chapter 7, section 7.1; Table 4). The H200 NVL at 141 GB of HBM3e is the 141 GB HBM class as a PCIe card, and the H200 in p5en.48xlarge carries the same 141 GB (AWS 2026c); the L40S is the 48 GB PCIe inference class.

### A.3 What the Price Does Not Include

- **Export control, which is not a line here.** The cards are bought and run inside the United States, and the paper makes no export claim; nothing is priced or asserted for it.
- **The host server for the two cards**, which the paper names as one operator-owned server in the dispatch office without sizing a chassis, processor, memory or storage (chapter 7; Table 4). The rented instance includes its own.
- **The PTP grandmaster on the open time card and the rugged enclosure with its UPS under Network UPS Tools**, which the paper names by class (Table 4, "Time reference" and "Enclosure, mounting and power"; chapter 11, section 11.4) but does not price.
- **The software of the rest of the stack**: Apache Kafka, InfluxDB 3 Core, vLLM, Docker Engine, Harbor, Chrony with linuxptp, Keycloak, Malcolm, Network UPS Tools, and Prometheus, Grafana and Loki are chosen but not sized (chapter 4, Tables 3 and 7).
- **Everything the paper's scope boundary keeps out**: patching or replacing wayside controllers, new wayside software, security staff, cloud services, hardware support contracts and third party license fees (chapter 3, section 3.6; Table 2, "Scope"). The dispatch, positive train control, code line, gateway, directory, maintenance and detector systems are the railroad's own and carry no line here.
- **People**: the dispatchers, the chief dispatcher, the signal and communications manager, the superintendent of operations, the chief engineer and the small IT team, whom every option carries, and the signal contractor's own work.
- **Sales tax, freight and installation** on the hardware, which a written quote settles, and residual value at the end of three years.
- **A closed model token comparison**, which is not printed because the paper states no token volume for the work surface.

### A.4 Sources for This Appendix

- AWS. 2026a. EC2 Instance and Compute Savings Plans price file, region index and us-east-1, version 20261224013759 (published 24 December 2026, 01:37 UTC), as read 24 December 2026; p5en.48xlarge, Linux, RunInstances, shared tenancy: 3 year All Upfront p5en EC2 Instance Savings Plan 23.7993, Partial Upfront 25.3184, No Upfront 27.34387; 3 year All Upfront Compute Savings Plan 42.21683 dollars an hour; p5e.48xlarge at the same Instance plan rates; no smaller p5e or p5en size listed. <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/current/region_index.json> and <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/20261224013759/us-east-1/index.json>
- AWS. 2026b. EC2 on demand price data for the AWS pricing page, Linux, shared tenancy, US East (N. Virginia), published 23 December 2026, 19:59 UTC, as read 24 December 2026; p5en.48xlarge 63.296 dollars an hour. <https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia>)/Linux/index.json
- AWS. 2026c. Amazon EC2 P5 instances, p5en.48xlarge: 8 NVIDIA H200 GPUs, 1,128 GB of HBM3e in all, as read 22 October 2026 for the wayside detector trending appendix. <https://aws.amazon.com/ec2/instance-types/p5/>
- Central Computers. 2026. Nvidia 900-21010-0040-000 H200 NVL Graphics Card, Passive Cooling, 141 GB PCIe, 29,999.99 dollars, as read 24 December 2026 from a search index copy. <https://www.centralcomputer.com/nvidia-900-21010-0040-000-h200-graphics-cardpassive-cooling-141-gb-pcie.html>
- CloudNinjas. 2026. NVIDIA H200 NVL PCIe 141GB Data Center GPU, 39,774 dollars, as read 22 October 2026 for the wayside detector trending appendix; refused a scripted read on 24 December 2026. <https://cloudninjas.com/collections/asrock-rack-4uxgm-turin2-gpu-upgrades/products/nvidia-h200-nvl-pcie-141gb-data-center-gpu>
- EIA. 2026. Electric Power Monthly, Table 5.6.A, Average Price of Electricity to Ultimate Customers by End-Use Sector, August 2026 data, U.S. Total: commercial 14.47 and industrial 9.64 cents per kWh, as read 8 November 2026 for the ep40 appendices and not re-read. <https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a>
- Introl. 2026. GPU infrastructure TCO model, "Vendor support agreements typically cost 8-12% of hardware value annually", as read 2 November 2026 for the ep34 appendices. <https://introl.com/blog/gpu-infrastructure-tco-model-5-year-enterprise-ai-deployment>
- Newegg. 2026a. NVIDIA H200 NVL 141 GB PCIe, item N82E16888892009, 32,200.00 dollars plus shipping, as read 24 December 2026 from a search index copy. <https://www.newegg.com/p/N82E16888892009>
- Newegg. 2026b. NVIDIA L40S Graphic Card, 48 GB GDDR6, PCIe 4.0 x16, part 900-2G133-0080-000, maximum power consumption 350 W, 8,695.00 dollars, as read 21 December 2026 from a search index copy for the ep83 appendices. <https://www.newegg.com/p/N82E16888892001>
- NVIDIA. 2026. H200 specifications, H200 NVL: 141 GB HBM3e, up to 600 W, as read 22 October 2026 for the wayside detector trending appendix. <https://www.nvidia.com/en-us/data-center/h200/>
- Saitech. 2026. NVIDIA L40S 900-2G133-0080-000 48GB GDDR6 PCIe GPU, 9,350.00 dollars, as read 21 December 2026 from a search index copy for the ep83 appendices. <https://esaitech.com/products/nvidia-l40s-900-2g133-0080-000-48gb-gddr6-pcie-gpu>
- Uptime Institute. 2025. Global Data Center Survey 2025, average annual PUE of 1.54, as read 2 November 2026 for the ep34 appendices. <https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025>

SOURCES

## Source Register

Control Global. 2023. Cyber-related rail incidents have killed more than 490 people. <https://www.controlglobal.com/blogs/unfettered/blog/33015054/cyber-related-rail-incidents-have-killed-more-than-490-people>

Dziennik. 2011. Informatyczni dywersanci zatrzymywali pociągi za pomocą nadajnika radiowego. Dziennik.pl. <https://wiadomosci.dziennik.pl/wydarzenia/artykuly/332095,trzej-mezczyzni-oskarzeni-o-zatrzymywanie-pociagow-za-pomoca-nadajnika-radiowego.html>

KNEWS. 2026. 男大生非法闖無線電系統害高鐵急停 鐵道局：3大改善措施已完成｜知新聞. <https://www.knews.com.tw/news/7A5478046842F2D3A1713E5ADADB6309>

Los Angeles Times. 2009. Metrolink engineer let unauthorized rail enthusiasts control train. <https://www.latimes.com/archives/la-xpm-2009-mar-04-me-metrolink-hearing4-story.html>

TSA. 2022. Security Directive 1580/82-2022-01, Rail Cybersecurity Mitigation Actions and Testing. <https://www.tsa.gov/sites/default/files/sd-1580-82-2022-01.pdf>

ECFR. 2010. 49 CFR 236.1033: Communications and security requirements. <https://www.ecfr.gov/current/title-49/section-236.1033>

Federal News Network. 2026. Trump directs agencies to take fast action on cyber gaps in response to AI threats (NSPM-19, 11 December 2026). <https://federalnewsnetwork.com/cybersecurity/2026/12/trump-directs-agencies-to-take-fast-action-on-cyber-gaps-in-response-to-ai-threats/>

---

### About CodeNinja

CodeNinja is a Middle Eastern American artificial intelligence lab and system of context company. It builds sovereign self-improving systems that organizations own, run inside their own boundary and improve with every decision they make.

[codeatoms.ai](https://codeatoms.ai)
