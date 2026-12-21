# Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States

Canonical: https://codeatoms.ai/hospital-imaging-defence-us/
PDF: https://codeatoms.ai/hospital-imaging-defence-us/paper/hospital-imaging-defence-us.pdf
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai), a fully owned subsidiary of CodeNinja

VERTICAL-DRIVEN ARCHITECTURES · HEALTH & HOSPITAL OPERATIONS · DESIGNED WITH PRAXIS · DECEMBER 2026

# Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States

Imaging Continuity Guard: for a physician owned outpatient imaging group in the United States, the design keeps about a dozen imaging centers reading scans while an intrusion is contained, and tells the named people within minutes whether a silent scanner is a fault or an attack.

Muhammad Umar, Cofounder, CodeNinja

For the medical director, the radiology operations manager, the compliance and privacy officer and the PACS administrator, and the imaging, security and platform engineers who would build and run it.

---

Vertical-Driven Architectures is a CodeNinja series of system designs. Every design in the series is driven by a real-world problem and scenario in a single industry, and every one is designed on Praxis, CodeNinja's platform for designing physical AI systems. Operations are described by class, never by name.

At a glance

## Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States

**What this is.** An open reference architecture for system design in physical AI, built for a physician owned outpatient imaging group in the United States with about a dozen centers across MRI, CT, X-ray, ultrasound and mammography, more than a thousand exams a day, a six-person IT team and no security operations staff, where owning the four inference GPUs that run it costs about 53,700 US dollars over three years. After a run of intrusions at a large imaging provider in the United States interrupted reading at some of its centers, the design answers two questions under pressure: if the interface server were reached tonight, which scanners, worklists and studies did it touch and which centers can keep scanning while it is cut off; and when a scanner stops sending images, is that a fault or an attack, within five minutes. One object model joins the nine systems the group already runs, scanner service logs and archive arrival feeds leave the scanning network one way through a hardware data diode, and every change to a scanner, a worklist, the interface server or an account is held until a named person says yes. It covers medical device cybersecurity from the provider's side: the scanners, the picture archiving and communication system (PACS), the modality worklist and the scanner makers' remote service sessions. It is written for the medical director, the radiology operations manager, the compliance and privacy officer, the PACS administrator and the engineers who would build and run it. This is an illustrative scenario: the operator is described by class, never by name.

**The answer in numbers.**

| Part | The design |
| --- | --- |
| Sources | Nine systems the group already runs, read only through one integration adapter family (HL7 orders and reports, the DICOM study flow, streamed service logs, directory events and register text): the radiology information system, the picture archiving and communication system, the modality worklist server, the interface server, each scanner's own service logs, the remote service gateway, the firewall and directory, the reading tool vendor's cloud service and the spreadsheet register; no cameras and no site sensors |
| Object model | 15 typed objects with 11 labelled typed links, from the imaging center, scanner and reading workstation through the order, study, report and worklist entry to the staff or vendor account, login event, remote service session, software version register entry, interface exchange record, door request, morning brief and one-hour intrusion report; each anchored in one system of record, published as JSON for reuse |
| Models | Two open weight models, Apache-2.0, United States origin, self hosted: gpt-oss-120b (120B parameters, 4-bit) as the work surface for the morning brief, the triage narrative, the held requests and ontology maintenance; nomic-embed-text-v2-moe (about 475M parameters) for retrieval over service logs, held requests, register text and past triage verdicts; nothing is trained, fine tuned or distilled |
| Compute | One tier, the main center machine room, on the operator's own hardware: one dual socket server with four 48 GB class GPUs (192 GB) holds the work surface model at about 72 GB with KV cache and activations, leaving about 120 GB of KV cache ceiling, and the embedder under 1 GB; no compute at the centers |
| Rollout | Three phases carrying 16 scope items (12, 2 and 2), each earned at a gate, never a date: the estate model, briefs, triage and watch-only door verdicts, whose gate is the five-minute fault-versus-attack call on live data; direct enforcement at the firewall, directory and remote service gateway, opened only on measured agreement and false-hold rates from the watch period; the cut-off drill with urgent read routing and the handover to named staff; 6 of 6 requirements covered |
| Three-year cost | About 53,700 US dollars to own the four 48 GB cards for three years (a range of 48,800 to 59,400: cards, support and power at national average prices, host server excluded), against about 103,700 to rent the same four GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs about half of it, and about 275,700 on demand, against which it costs about a fifth. Renting is a price reference only, because every rented option would put records that carry patient identifiers outside the operator's network (Appendix A) |
| Human control | The platform never sits in the image path and reads every system one way. Every request that would change a scanner, a worklist, the interface server or an account becomes a door request held until it is a known thing, an allowed move and a yes from a named person; center managers and lead technologists approve at the doors under an alert budget they set, the compliance and privacy officer owns the scoping of replicated fields, and the medical director and compliance officer receive the plain one-hour report after any disconnect; switched off, every scanner keeps scanning as it does today |

**Reuse it.** The object model, the model register and the figures are free to reuse under CC BY 4.0. Cite as <https://codeatoms.ai/hospital-imaging-defence-us/.>

**Made with.** Reasoned on [CodeNinja Praxis](<https://codeatoms.ai/praxis/>), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](<https://codeatoms.ai/hyper-ontology/>), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show hospital-imaging-defence-us`. Both are in beta; access by request.

ABSTRACT

## Sovereign AI Reference Architectures for Hospital Imaging Begin at the Doors

[Sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) for hospital imaging answer one operational question that an outpatient imaging group in the United States cannot answer today: if the interface server that exchanges orders and reports with hospitals and referring practices were reached tonight, which scanners, worklists and studies did it touch, which centers can keep scanning safely while the rest is cut off, and is a scanner that stops sending images a fault or an attack? The group runs more than a thousand exams a day across about a dozen centers with MRI, CT, X-ray, ultrasound and mammography, and a run of intrusions at a large imaging provider in the United States interrupted clinical and workflow operations at some of that provider's own centers, using the same kinds of interface servers, reading software and scanner service connections this group runs. The group has a six person IT team, no security operations staff and a stated refusal to hire any, and none of its nine existing systems can be joined quickly enough to answer the question, because each holds one slice of the estate and none holds the doors.

The design runs the imaging operation and its defense in one system: a living ontology of 15 objects covering every center, scanner, reading workstation, server, worklist, order, study, report, session, account and software version, bound to the nine systems of record the operator already owns and replacing none of them, with scanner service logs and archive arrival feeds streamed through a hardware enforced one way gateway so the scanning path is physically untouched, all of it entering through 1 integration adapter family into a stack of 6 services that produce 6 surfaces for the named people. Deterministic checks hold every request that would change a scanner, a worklist, the interface server or an account until the named person says yes, a five minute correlation answers fault versus attack, and a one hour plain report tells the medical director and the compliance officer exactly what crossed the doors. Two models, a 120 billion parameter Apache-2.0 work surface model and an about 475 million parameter Apache-2.0 embedding model, both of United States origin, serve from the operator's own dual socket server with four 48 GB class accelerators in the main center machine room, so patient information never leaves the operator's network and the weights stay open to inspection by the IT team and auditors.

The paper covers the problem and the join failure in the operator's nine systems, the constraints and scoping decisions, the layered stack from the systems of record to the surfaces, the object model and its typed links, ingestion through the adapter tier and the event backbone, inference placement and the memory arithmetic, the models and the licenses that let the operator hold its weights, the three phase rollout with its item counts, gates and failure modes, what the rollout measures, who owns what the design builds, and finally how Praxis contextualized and reasoned the design.

---

![Figure 1. Imaging Continuity Guard on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.](figures/figure_01.png)

Figure 1. Imaging Continuity Guard on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.

## Contents

Each chapter is tagged for the reader it serves most directly: Executive, Team Lead, FDE, Reference.

|  |  |  |
| --- | --- | --- |
|  | Abstract · Sovereign AI Reference Architectures for Hospital Imaging Begin at the Doors | Executive |
| PART I · THE PROBLEM | | |
| 1 | [An Intrusion Interrupts Reading Before Anyone Notices](#ch1) | Executive |
| 2 | [Nine Systems Each Hold One Slice of the Estate](#ch2) | ExecutiveTeam Lead |
| PART II · THE DESIGN | | |
| 3 | [These Constraints Keep the Scanning Path Untouched](#ch3) | Team Lead |
| 4 | [One Stack Runs the Operation and the Defense](#ch4) | Team LeadFDE |
| 5 | [Fifteen Objects Turn Imaging Records Into One Argument](#ch5) | FDE |
| 6 | [Every Source Enters Through an Adapter, Never Directly](#ch6) | FDE |
| 7 | [All Inference Serves From the Main Center Room](#ch7) | FDE |
| 8 | [Two Open-Weight Models the Operator Can Keep](#ch8) | FDEExecutive |
| PART III · THE ROLLOUT | | |
| 9 | [Watch Mode Comes Before Any Door Enforces](#ch9) | Team LeadExecutive |
| 10 | [The Intelligence Should Stay Inside the Operator's Network](#ch10) | Executive |
| PART IV · HOW IT WAS DESIGNED | | |
|  | Conclusion · One System Runs the Operation and Defends It | Executive |
| 11 | [How Praxis Contextualized and Reasoned This Design](#ch11) | Team LeadFDE |
|  | [Sources](#sources) | Reference |

PART I · CHAPTER 1

## An Intrusion Interrupts Reading Before Anyone Notices

An outpatient imaging group can lose reading continuity to an intrusion at a door nobody watches, months before any of its nine systems says so.

The abstract claimed an operation that keeps its centers reading through an intrusion and settles fault against attack in minutes. This chapter starts lower, at the doors an intruder would use, the records the answers require, and what it costs an imaging group when reading stops.

### 1.1  The Question, the Data and the Regulatory Ground

The operator needs two questions answered under pressure. The first is continuity: when a door such as the interface server is reached and cut off, which scanners, worklists and studies did it touch, and which centers can keep scanning safely while the rest is isolated. The second is triage: when a scanner stops sending images, is that a service fault or an attack, and the answer is needed within minutes rather than at the end of a shift. Both answers run on data the operation already produces: each scanner's own console state, software version and service log; worklist freshness per scanner; archive arrival feeds; the interface server's connection, account and study-touch records; the service gateway's session log; directory login events; and a register of approved versions and booked vendor sessions. The regulatory ground is fixed by the operator's own requirement: a United States operation under federal health privacy law, where every replicated order, study and report carries patient identifiers, and where the operator holds that patient information stays inside its network. That boundary shapes every layer below.

### 1.2  What Interruption Costs

The cost is documented in a peer provider's own public account. A large imaging provider in the United States reported that, like many healthcare companies, it was seeing more intrusion attempts driven by AI, and it described a run of incidents within a few months. In one, an attacker used a weakness in an older version of imaging software to reach data. In another, an attacker reached a third-party integration server used for data exchange with on-premise imaging systems; the server was isolated, its services moved to a separate server, and exposed credentials were suspended. In a third, an incident in a cloud environment forced it to isolate environments and take services offline, which interrupted clinical and workflow operations at some of its own centers. The pattern matters more than any single event: the damage arrived as interrupted reading, not only as exposed records. The operator runs the same classes of scanner, the same kind of interface server and the same kind of reading software, so the scenario transfers directly. If its interface server were reached tonight, nobody on its small IT team could say quickly which scanners, worklists and studies it had touched, whether a silent scanner is a fault or an attack, or which centers can keep scanning while the door is cut.

### 1.3  The Operation as a Scenario

The operator is a physician owned outpatient imaging group in the United States. It runs about a dozen centers carrying dozens of imaging devices across five modalities, MRI, CT, digital X-ray, ultrasound and mammography, and it completes more than a thousand exams a day. Several hundred people work in it: dozens of radiologists who read on site and from home, technologists across the five modalities, a center manager and a lead technologist at each center, a radiology operations manager, a medical director, a PACS administrator, a six-person IT team, a compliance and privacy officer, and front desk and scheduling staff; nobody in it is a security analyst, and the operator has stated it will not hire any. The physical environments are outpatient imaging rooms, home reading stations, the main center machine room, and the scanning network that carries image flow; each scanner maker services its own scanners over a remote service connection. Nine named systems of record hold the estate: a radiology information system, an archive, a modality worklist server, an interface server, the scanners' own service logs, a remote service gateway, the firewall and directory, a reading tool vendor's cloud service, and a spreadsheet register. The places number about a dozen centers plus the radiologists' homes, the named roles number more than a dozen, and every decision surface in this design maps to one of those people by name.

PART I · CHAPTER 2

## Nine Systems Each Hold One Slice of the Estate

The radiology information system, the archive, the worklist server, the interface server, the scanners, the gateway, the firewall and directory, the reading cloud and the register each see a slice, and none can say what a touched door reached.

Chapter 1 set out the question. This chapter explains why no system the operation already runs can answer it.

### 2.1  What Each System Sees

Radiology information system holds every order, schedule, patient arrival and report status for every center, the substrate of the morning brief's exams booked against capacity, the studies waiting against turnaround, and the order-touch half of the one-hour report.

Picture archiving and communication system (the archive) receives, stores and serves every image and keeps its own list of the scanners allowed to send to it; the arrival feed detects a scanner that stops sending, and the allowed-scanner list is the known-thing check's register for the archive door.

Modality worklist server tells each scanner which patients and exams are next; a worklist that stops updating is one of the three signals that distinguish a fault from an attack in the five-minute call.

Interface server exchanges orders and reports with hospitals and referring practices and is one of the doors outsiders already use; its connection, account and study-touch records, continuously replicated into the platform's own store, are what the one-hour report is built from even while the door is cut off.

Scanner service logs, each scanner's own console, software version and service log streamed automatically, are the scanner-side evidence in the fault-versus-attack call and the version check against the register.

Remote service gateway is the door the scanner makers use to reach their scanners, with its session log where an unbooked session is held, and where enforcement lands after the ninety-day watch. The firewall and directory hold logins and account changes, the reading tool vendor's cloud service holds the reading software's own accounts and data movement, and the spreadsheet register holds approved software versions and booked vendor sessions.

![Figure 2. Nine systems, each seeing one part of the answer. The question needs all of them in one place at once.](figures/figure_02.png)

Figure 2. Nine systems, each seeing one part of the answer. The question needs all of them in one place at once.

### 2.2  What None of Them See Together

Each holds one slice, and the question needs all of them in one place at once, which today is done by hand at the cadence of whoever has the time.

PART II · CHAPTER 3

## These Constraints Keep the Scanning Path Untouched

The six requirements, no replacement of systems of record, no data leaving the network, no security operations staff, decisions held for named people, minutes not hours, and inspectable weights, shape every layer below them.

Chapter 2 showed the join failure: nine slices of the estate and no whole among them. This chapter states the six constraints any answer must satisfy, why each is hard in outpatient imaging, and the decisions and rejections that follow from them before a single layer is chosen.

### 3.1  Keep the Centers Reading While a Door Is Cut Off

The first requirement is continuity, not detection: the centers must keep reading scans while an intrusion is contained. This is hard because a safe answer is a cross-system judgment, weighing which centers scan, which studies route urgent reads first and which reads move on site, and no one of the nine systems holds that judgment; the answer has to be assembled from all of them while one of them is being cut off.

### 3.2  Settle Fault Against Attack in Five Minutes

The second requirement is the triage call: when a scanner stops sending, the operator needs a fault-versus-attack verdict within minutes. This is hard because the three signals that decide it live in three different systems, the scanner service log, the worklist server and the archive arrival feed, and because the reader of the verdict is a lead technologist with no security training; the design must make the call deterministic and plain rather than probabilistic and technical.

### 3.3  Not One of the Nine Systems Is Replaced

Each of the nine is a system of record its vendor services, and the scanner makers reach their own scanners over their own remote connections. The design must therefore bind read-only, stream the estate's digital exhaust one way, and never place itself in the image path, so that a fault in the new layer cannot stop a single exam.

### 3.4  Patient Information Stays Inside the Network

Replicating interface, gateway and login records into the platform's own store widens the privacy-bearing surface to a new system run by a six-person IT team. The constraint is satisfied by minimum-necessary scoping of the replicated fields, owned by the compliance and privacy officer, and by compute on the operator's own hardware in the main center machine room; no data leaves the network at any point, which rules out colocation and any hosted model outright.

### 3.5  Named People Decide, and Nobody New Is Hired

The operator has no security operations staff and will not hire any, so every request that would change a scanner, a worklist, the interface server or an account must be held until a named person says yes. This is hard because the approvers are center managers and lead technologists with clinical jobs, which makes alert fatigue a first-class failure mode: an alert stream they learn to ignore is worse than none.

### 3.6  Weights the IT Team and Auditors Can Inspect

The last requirement is inspectable United States-origin weights under licenses that let the operator hold them. This is hard because most model supply is either hosted, which breaks the boundary, or foreign-origin, which breaks the origin rule; the work-surface model and the embedder must both pass both tests. This is the shape sovereign AI reference architectures take in hospital imaging: the operator's own hardware, weights its team and auditors can read, named approvers, and data that never crosses the boundary.

### 3.7  Scoping Decisions

Three decisions carry most of the shape, and each buys something at a stated cost, which Table 1 records.

Table 1 · Scoping Decisions

| Decision | What it buys | What it costs |
| --- | --- | --- |
| Ninety days of watch-only doors before enforcement | Recorded triage calls and door verdicts become the measured baseline every later block is trusted against | The enforcement half of the design stays dark until the agreement-rate gate is met |
| One platform for the operation and its defense | The morning brief and the door holds read one estate model, so scanning and defending share a single truth | The platform carries both workloads, and a fault in it touches both jobs |
| A hardware-enforced one-way path for scanning-network feeds | The platform physically cannot sit in the image path, so no exam can ever route through it | No write-back to the scanning network ever, so every fix there stays a human act |

### 3.8  What the Design Chose Against

Table 2 records the rejections, each with the reason, and closes with what is out of scope because the operator's own requirement refuses it rather than engineering convenience.

Table 2 · What the Design Chose Against

| Where | What was picked | Instead of, and why |
| --- | --- | --- |
| Model tier | gpt-oss-120b, Apache-2.0 weights, on the operator's own server | A hosted frontier model, because patient information would leave the network the operator has sworn to keep it inside |
| Embedding model | nomic-embed-text-v2-moe | The default multilingual embedder, whose Beijing Academy of AI origin fails the operator's origin rule |
| Monitoring | Deterministic checks over the platform's own event log and ontology | A security information and event management platform, which would build the second system the operator refused and demand staff it will not hire |
| Compute | One node of four 48 GB-class accelerator slots in the main center machine room | Colocation or a cloud environment, because the operator's answer fixes compute on its own hardware |
| Time base | Chrony NTP to a common source | A GNSS grandmaster, because no sensor fusion in this design needs sub-microsecond time |
| Out of scope | Replacing any of the nine systems of record; hiring security operations staff or a managed operations center; training or fine-tuning models on patient data | Each is refused by the operator's own stated requirement, not chosen against for convenience |

PART II · CHAPTER 4

## One Stack Runs the Operation and the Defense

Systems of record below, one object model in the middle, and the services and surfaces above give the operator one place where the estate and its doors are argued together.

Chapter 3 fixed six constraints, and four of them shape everything downstream: no system of record replaced, the scanning path physically untouched, every change approved by a named person, and all data and compute inside the operator's own boundary. This chapter lays out the one stack that satisfies all four at once.

### 4.1  The Pattern and Why It Fits

The pattern is three tiers on one spine. Below sit the nine systems of record the imaging group already runs: the radiology information system, the picture archiving and communication system, the modality worklist server, the interface server, each scanner's own service logs, the remote service gateway, the firewall and directory, the reading tool vendor's cloud service, and the spreadsheet register. None is replaced and none is written to. In the middle sits one object model of fifteen objects held in PostgreSQL 18, fed by an Apache Kafka event backbone with time series in InfluxDB 3 Core, which turns those nine partial views into one estate. Above the model sit the six services, estate model, center operations brief, fault-versus-attack triage, door defense, records and compliance, and cut-off continuity, and the six surfaces where named people work. Figure 3 shows the layered stack with these counts per layer.

The pattern fits because the operator asked to run the imaging operation and its defense in one system, not two. A monitoring tool would see doors and sessions but hold no order, worklist or report; an operations tool would hold those and no doors. One object model serves both because the same links that answer which studies are waiting to be read also answer which studies a cut door touched. Table 7 sets the same stack out layer by layer with the choice and the reason for each row.

![Figure 3. The layered stack: 9 sources, 1 adapter family, 15 objects, 6 services and 6 surfaces.](figures/figure_03.png)

Figure 3. The layered stack: 9 sources, 1 adapter family, 15 objects, 6 services and 6 surfaces.

Table 7 · Architecture, Layer by Layer

| Layer | Component | Choice | Why |
| --- | --- | --- | --- |
| Event streaming and messaging | by class, no product named | Product | Apache Kafka |
| The ontology or graph store | by class, no product named | Product | PostgreSQL 18 |
| Time series and telemetry storage | by class, no product named | Product | InfluxDB 3 Core |
| Video ingest, recording and management | by class, no product named | Not needed | No cameras anywhere in this design: the estate is watched through its own systems' messages and logs, so there is no video to ingest or record. |
| Edge model serving | by class, no product named | Not needed | No edge inference: every model serves from the main center machine room the operator already owns, and the centers carry no compute of their own. |
| On site language model serving | by class, no product named | Product | vLLM |
| Object tracking and trajectory forecasting | by class, no product named | Not needed | Nothing moves on a site plan in this design; the moving things are studies and requests through queues, which the ontology models as events. |
| Edge orchestration of containers | by class, no product named | Not needed | There is no edge fleet to orchestrate: the platform's services run on a small set of servers in one machine room, deployed from the artifact registry under version control rather than scheduled across sites. |
| An air gapped artifact and model registry | by class, no product named | Product | Harbor |
| Labelling and retraining | by class, no product named | Not needed | Nothing is trained, fine-tuned or distilled into weights under system of context: the agents improve through memory loops over recorded decisions and corrections, and no labelled dataset is produced. |
| Time synchronisation across sensors and systems | by class, no product named | Product | Chrony |
| Observability of the running system | by class, no product named | Product | Prometheus, Grafana and Loki |

### 4.2  The Stack Stage by Stage

Table 3 walks the stack from the systems of record to the surfaces, naming the components each stage is responsible for and how it carries them.

The inference arithmetic behind the central tier is the reason the whole stack fits one machine room: the 120-billion-parameter work-surface model at 4-bit precision occupies about 72 GB with its KV cache and activation overhead, which sits comfortably inside one node of four 48 GB-class accelerator slots alongside the embedder, whose 8,192-token window keeps a whole service-log session or register entry as one passage.

Table 3 · The Stack, Stage by Stage

| Stage | What it is responsible for | How |
| --- | --- | --- |
| Sources | the systems of record | Radiology information system, picture archiving and communication system (the archive), modality worklist server, interface server, scanner service logs, remote service gateway, firewall and directory, reading tool vendor's cloud service, spreadsheet register |
| Sensing | what is measured on the ground | none in this design |
| Adapters | every source enters here | One integration adapter family: HL7 orders and reports, the DICOM study flow, streamed service logs, directory events and register text |
| Object model | the join | 15 objects: Imaging Center, Scanner, Reading Workstation, Order, Study, Report, Worklist Entry, Staff or Vendor Account, Login Event, Remote Service Session, Software Version Register Entry, Interface Exchange Record, Door Request, Morning Brief, One-Hour Intrusion Report |
| Inference | the models where the data is | gpt-oss-120b, nomic-embed-text-v2-moe |
| Services | what runs over the model | Estate model, Center operations brief, Fault-versus-attack triage, Door defense, Records and compliance, Cut-off continuity |
| Surfaces | what people open | The morning brief per center, the approval queues for scanner, protocol and account changes, the one-hour plain report after a disconnect, the unbooked remote-session approval queue, the deletion and read-permission gate, the reading list with urgent studies first |

### 4.3  A Reusable Pattern

The shape a team carrying a similar brief can reuse is this: bind to the systems of record instead of replacing them, put one object model above them, put both the operations and the defense services above that, and separate the operational network from the platform with a one way hardware gateway so the platform physically cannot sit in the critical path. A team comparing sovereign AI reference architectures can test each candidate against the same question this design answers concretely: does one query walk from a door, through an account, to a study, without a second system being built? What they would swap is the object names and the anchor systems, an industrial operator would anchor an asset in its maintenance system where this design anchors a scanner in the spreadsheet register, and the protocols at the adapter tier. What they would keep is the adapter-only ingestion, the one way gateway, the deterministic checks that hold every change until a named person approves it, and the small inference footprint on their own hardware.

PART II · CHAPTER 5

## Fifteen Objects Turn Imaging Records Into One Argument

The object model binds every center, scanner, study, session and account into typed links a query can walk, so the one hour report and the five minute triage call are joins rather than searches.

Chapter 4 described the stack that carries the design from the systems of record to the surfaces. This chapter describes what its middle tier actually holds, because everything the services argue with is either an object here or a link between two of them.

### 5.1  Fifteen Objects and Their Typed Links

The object model holds fifteen objects. Places and assets come first: the imaging center, the scanner, and the reading workstation. Clinical records follow: the order, the study, the report, and the worklist entry. Actors and their events: the staff or vendor account, the login event, and the remote service session. Registers and doors: the software version register entry, the interface exchange record, and the door request. Outputs last: the morning brief and the one-hour intrusion report. Each object is anchored in the system of record that owns its truth, the study in the archive, the order in the radiology information system, the scanner in the spreadsheet register, and each carries a closed status vocabulary and typed links to the others. Figure 4 shows every object and every link, with the report in the focal position, and Table 8 gives each object with its anchor and its links in full.

What the links buy is reach. When the interface server is cut tonight, the question is which scanners, worklists and studies it touched, and in this model that question is a walk, not a search: from the flagged interface exchange record along its link to the order, from the order to its report, from the report to the study and the reading workstation it was read on, and from the same account to every other exchange record it signed. A document store holding each system's exports would leave a person matching accession numbers and account names across separate files under time pressure; the typed links make the one-hour report a set of joins, and they make the five-minute triage call the same joins run over the last hour of login events, worklist staleness and image flow.

![Figure 4. The fifteen objects of the model and the typed links that let a query reach across them.](figures/figure_04.png)

Figure 4. The fifteen objects of the model and the typed links that let a query reach across them.

Table 8 · The Object Model

| Object | Anchored in | Typed links |
| --- | --- | --- |
| Imaging Center | The radiology information system | no typed link recorded |
| Scanner | The spreadsheet register | acquires: Study |
| Reading Workstation | The spreadsheet register | no typed link recorded |
| Study | The picture archiving and communication system | no typed link recorded |
| Order | The radiology information system | reports into: Report |
| Report | The radiology information system | reads: Study; drafted on: Reading Workstation; sent through: Interface Exchange Record |
| Worklist Entry | The modality worklist server | schedules: Scanner |
| Remote Service Session | The remote service gateway | reaches: Scanner |
| Staff or Vendor Account | The directory | last logged: Login Event |
| Software Version Register Entry | The spreadsheet register | no typed link recorded |
| Login Event | The directory | no typed link recorded |
| Interface Exchange Record | The interface server | touches: Order |
| Door Request | The platform's own event log | gates: Staff or Vendor Account |
| Morning Brief | The platform's own event log | no typed link recorded |
| One-Hour Intrusion Report | The platform's own event log | recounts: Report |

### 5.2  The Human Loop and the Hosting Posture

The human loop lives in the door request. Every request that would change a scanner, a worklist, the interface server or an account becomes a door-request object carrying three verdicts, whether the thing is known, whether the move is allowed, and whether a named person has said yes, and it is held until that person answers at one of the approval surfaces. In the watch period the outcome is recorded only, so the named people, center managers and lead technologists, see every verdict they would have been asked to make before any request is actually stopped.

The hosting posture follows the operator's requirement. All data stays inside the operator's network, on its own hardware in the main center machine room, on United States-origin open weights under the Apache-2.0 license that its six-person IT team and its auditors can inspect line by line. Identity is held in Keycloak inside the boundary. The reading tool vendor's cloud connection is watched for unexpected accounts and data movement, but no patient information is routed anywhere new. The one write path back into any system of record is the direct API enforcement into the firewall, the directory and the remote service gateway, and only after the watch period's gate is passed; every other relationship to the nine systems is read only.

### 5.3  One Object in Its Recorded Form

One object shows the shape every object in the model shares: the imaging center, in its recorded form below, carries an identifier, a label, a kind, its anchor in the radiology information system, its properties, a closed status vocabulary and its links. The scanner, anchored in the register and reached by worklist entries and remote service sessions, is recorded the same way.

```
{ "id": "imaging-center", "label": "Imaging Center", "kind": "site", "anchored_in": "The radiology information system", "properties": [ "Center number", "Manager", "Lead technologist", "Modalities on site", "Daily exam capacity", "Safe-to-scan state during a cut-off" ], "status_vocabulary": [ "Open and scanning", "Open for urgent exams only", "Cut off from the archive", "Closed for the day" ], "links": [] }
```

PART II · CHAPTER 6

## Every Source Enters Through an Adapter, Never Directly

One integration adapter family carries HL7, DICOM, log and directory traffic from the nine systems into an event backbone, with the scanning network protected by a one way hardware gateway.

Chapter 5 showed what the object model holds and where its human loop lives. This chapter describes how data gets into it, which is the point where the constraint about the scanning path is either honored or broken.

### 6.1  Nine Sources, One Adapter Family

All nine sources are the operator's own systems, all provenance class operator-owned, all read direction only: the radiology information system, the picture archiving and communication system, the modality worklist server, the interface server, the scanner service logs, the remote service gateway, the firewall and directory, the reading tool vendor's cloud service, and the spreadsheet register. Every one of them enters through the same integration adapter family rather than by any direct connection, and the adapter is the one component that speaks each source's own protocol, HL7 orders and reports on the interface server, the DICOM study flow into the archive, the streamed console and service logs of each scanner, directory login events, gateway session records, and the register's text. Figure 5 maps each named system to its adapter path and its provenance class. No source is privileged and no source is tapped twice, so the integration map stays a thing the six-person IT team can hold in their heads.

![Figure 5. The 9 named systems, the adapter path each one takes, and the object model they all map into.](figures/figure_05.png)

Figure 5. The 9 named systems, the adapter path each one takes, and the object model they all map into.

### 6.2  What the Adapter Tier Guarantees

The adapter tier guarantees four things. First, the taps are read only: no source system is ever written to by ingestion, and the writes back into the estate are limited to the direct API enforcement actions into the firewall, the directory and the gateway, which are a separate path with their own approval. Second, the scanning network is protected physically: scanner service logs and archive arrival feeds cross a hardware-enforced one way gateway of the data diode class, so the platform cannot sit in the scanning path even if it is compromised, because the wire itself carries data in one direction only. Third, every event carries its provenance stamped at the adapter: which source, which protocol, which adapter instance, which time, so a claim in the one-hour report can always be traced to the system of record that produced it. Fourth, translation happens at the edge of the platform, never inside a source: the adapter maps each protocol's fields into the object model's vocabulary, which means a scanner firmware change that alters a log field is a change in one adapter, not a change in nine systems.

### 6.3  The Event Backbone

The backbone is Apache Kafka. Ordering is per source and per key: events from one scanner, one center or one account land in one partition in the order the adapter saw them, so the fault-versus-attack correlation reads a coherent hour even when other feeds arrive late. Delivery is at least once with idempotent keys, so a replayed event cannot create a phantom second study or a phantom second login. Buffering absorbs bursts and outages: when a center's feed stalls, the adapter holds its position and resumes without gaps, which matters because a scanner that stops sending images is one of the three signals in the triage call and the backbone must distinguish stopped from merely behind. The interface server, gateway and login records are continuously replicated into the platform's own store, which is what lets the one-hour report be built while the door itself is cut off. Chrony keeps every server and adapter on NTP to a common source, so event ordering across the estate is meaningful. Prometheus, Grafana and Loki watch feed lag and queue depth, so a silent source is itself an alarm rather than an absence.

PART II · CHAPTER 7

## All Inference Serves From the Main Center Room

No edge compute exists in this design: both models serve from the operator's own machine room, sized against the 48 GB accelerator class with the KV cache ceiling stated.

Chapter 6 described how each of the nine source systems enters through the adapter tier onto the event backbone, one way, with the scanning path untouched. This chapter settles where the two models sit when they consume that stream, how much memory they claim on the operator's own hardware, and what happens when the link, the power or the update path fails.

### 7.1  One Tier, and It Sits in the Machine Room

This design has exactly one inference tier, and it lives in the main center machine room: the work surface model and the embedding model both serve from a single dual-socket x86 server class with four 48 GB-class accelerator slots, on hardware the operator already owns. The centers carry no compute of their own, and none is wanted: there are no cameras, no site sensors and no environment harsher than a machine room, because the estate is watched through its own systems' messages and logs rather than through anything mounted at a center. Consolidation also serves the operating constraint, since a six-person IT team with no security operations staff has to learn one machine room, not a fleet. Figure 6 shows the tier, what runs on it and what crosses into it.

The memory arithmetic closes on that one node. Four 48 GB-class accelerators give 192 GB of memory; the work surface model's 4-bit weights take about 60 GB, and the committed footprint including KV and activation overhead is about 72 GB, which leaves roughly 120 GB as the KV cache ceiling before the node is full. The embedding model sits beside it at about 0.95 GB at fp16, with all of its about 475 million parameters resident because every expert must be reachable on every embedding, so it rounds to nothing against the ceiling. Both models serve through vLLM, and the platform's services run on a small set of servers in the same room, deployed from the artifact registry under version control rather than scheduled across sites.

![Figure 6. Where the one tier runs, what runs there, and what crosses the boundary: service logs and arrival feeds one way in, replicated records in, nothing out.](figures/figure_06.png)

Figure 6. Where the one tier runs, what runs there, and what crosses the boundary: service logs and arrival feeds one way in, replicated records in, nothing out.

### 7.2  The Latency Budget

The design carries three time constants, and the budget is stated against them rather than against milliseconds. The fault-versus-attack call must answer within five minutes: the deterministic correlation over the event stream runs first and owns most of that window, and the work surface model's share is the plain narrative it writes for the lead technologist inside the remainder. The morning brief must be produced by 07:00, which is a scheduled production over the ontology rather than a request-response path. The one-hour plain report starts at the disconnect decision and must be drafted and in front of the medical director and the compliance officer within the hour, assembled from records already replicated into the platform's own store. Held requests are the fourth path, and on it model latency never matters: a request waits for the named person, so a hold that includes a few seconds of generation is indistinguishable in practice from one that waits minutes for a human. The embedding tier serves retrieval over scanner service logs, held-request records, register text and past triage verdicts, and with about 305 million active parameters re-indexing stays light enough for the same six people to run.

### 7.3  What Crosses the Boundary, and What Fails

Two kinds of traffic cross into the platform, and both cross one way. Scanner service logs and archive arrival feeds leave the scanning network through a hardware-enforced unidirectional gateway, a data diode class, which is the separation pattern that NIST SP 800-82r3 names for keeping an observer off the control path it watches (NIST 2023). The interface server's connection, account and study-touch records, the gateway's session log and the directory's logins replicate continuously into the platform's own store, which is why the one-hour report can be assembled even while the door it describes is cut off. The reading tool vendor's cloud connection is watched from outside and never routed through the platform, so no patient information moves anywhere new.

Failure of any path degrades the platform, never the scanners. If the link to a center fails, that center is marked cut off from the archive, the cut-off continuity service routes urgent reads around it, and scanning continues, because the diode makes it physically impossible for the platform to sit in the scanning path. If power or the platform itself fails, the same one-way property applies: the scanning network never depended on it, and Prometheus, Grafana and Loki alarm feed lag and queue depth so that the platform's silence is visible rather than mistaken for quiet. If the update path fails, the Harbor artifact and model registry is air gapped and versions are pinned, so the models keep serving from local weights and a failed update means no new version lands, not that inference stops.

PART II · CHAPTER 8

## Two Open-Weight Models the Operator Can Keep

Apache-2.0 terms on a 120 billion parameter work surface model and an about 475 million parameter embedder, both of United States origin, decide what the operator may hold, inspect and keep running.

Chapter 7 placed both models in the main center machine room and closed the memory arithmetic against the 48 GB accelerator class. This chapter is about the property that placement alone cannot give: what the licenses permit the operator to hold, inspect and keep running, model by model, and every load-bearing choice around them.

![Figure 7. The two models, their placement, and the work each one does.](figures/figure_07.png)

Figure 7. The two models, their placement, and the work each one does.

### 8.1  Two Models and Their Terms

Figure 7 sets the model stack on one page: a 120 billion parameter work surface model and an about 475 million parameter embedder, both under Apache-2.0, both of United States origin, both serving from the machine-room node. The first is gpt-oss-120b (OpenAI 2025), the work surface model: 120 billion parameters, committed at 4-bit, serving through vLLM. Its role is the agentic work surface and ontology maintenance: the agents that raise an alarm on their own, reorder the reading list so urgent studies come first, hold a request at a door and keep the object model current all act through it, inside approvals that named people give. Apache-2.0 lets the operator copy, hold and serve the weights on its own hardware and let its IT team and auditors read them, with no condition that pulls the weights back off that hardware, and its United States origin meets the constraint the operator set. It was chosen because the design commits a work surface whose agents act alone within named-person approval, and an open-weight license is what makes that surface something the operator owns rather than rents. Weights held, inspectable and resident on the operator's own hardware are the property sovereign AI reference architectures are built around, and the license is what decides it.

The second is nomic-embed-text-v2-moe (Nomic AI 2025), the retrieval embedding model: about 475 million parameters in a mixture-of-experts architecture, about 305 million active, with an 8,192-token window long enough to embed a whole service-log session or register entry as one passage. It embeds scanner service logs, held-request records, register text and past triage verdicts so retrieval can reach them. It serves at fp16 at about 0.95 GB resident, about 0.5 GB at 8 bit, and the Hub publishes the weights at float32, so the download itself is about 1.9 GB; every parameter stays resident because every expert must be reachable on every embedding. It is also Apache-2.0 and United States origin, and it was chosen for exactly that pairing: it is a permissively licensed embedder of United States origin, and the BGE-M3 default, from Beijing Academy of AI, is excluded by the same rule. Nothing in the design trains, fine-tunes or distills either model: the agents improve through memory loops over recorded decisions and corrections, so the weights the operator holds stay the weights it runs.

### 8.2  The Register the Operator Can Audit

Table 4 collects the choices this part of the design stands on: the two models, the hardware classes and sizing rules that carry them, the sensing that feeds them, the patterns they serve and the ground all of it runs on. Each row is a decision the operator can check against its own machine room and its own register.

Table 4 · Model and Equipment Register

| The choice | What was picked | Why here |
| --- | --- | --- |
| Work surface model | gpt-oss-120b, 120 billion parameters, 4-bit, Apache-2.0 | The agentic work surface: agents act alone inside named-person approval, over the object model; United States origin, inspectable by the operator's IT team and auditors |
| Embedding model | nomic-embed-text-v2-moe, about 475 million parameters, fp16, Apache-2.0 | Retrieval over service logs, held-request records, register text and past triage verdicts; a permissively licensed, United States-origin option, where the BGE-M3 default fails the origin rule |
| Inference server | One dual-socket x86 server class with four 48 GB-class accelerator slots | Carries the whole model tier in the main center machine room, sized by the work-surface footprint on hardware the operator already owns |
| Sizing rule | About 60 GB of 4-bit weights, about 72 GB with KV and activation overhead | Leaves roughly 120 GB of KV cache ceiling on the 192 GB node, with the embedder under 1 GB beside it |
| One-way transfer | Hardware-enforced unidirectional gateway, data diode class | Service logs and arrival feeds leave the scanning network one way, so the platform cannot sit in the scanning path |
| Time synchronization | Chrony, NTP to a common source | Event ordering across the estate needs common time, not sub-microsecond sensor fusion |
| Sensing | The estate's own digital exhaust: service logs, arrival feeds, worklists, logins, exchange records | No cameras and no site sensors; the estate is watched through what its systems already say |
| Watch-then-enforce | Watch-only recording of triage calls and door verdicts, then direct API enforcement at firewall, directory and gateway | Recorded calls become the labelled baseline; the enforcing cutover is gated on measured agreement and false-hold rate |
| Serving and update path | vLLM serving from a Harbor air-gapped artifact registry under version control | Pinned versions: a failed update stops new versions landing, not inference |
| Ground | The operator's own machine room, on its own network | Patient information stays inside the operator's network; both models and all replicated records live on the operator's side of the boundary |

PART III · CHAPTER 9

## Watch Mode Comes Before Any Door Enforces

Three phases carrying 16 items build the ontology, the briefs and the triage call first, then switch on direct enforcement at the doors only on measured agreement from the recorded watch period.

Chapter 8 closed the design at the model tier, where the work-surface weights and the embedder run on the operator's own hardware under licenses that permit inspection. This chapter sets the order in which the sixteen items switch on, what each phase must prove before the next one begins, and what the watch period measures so that enforcement at the doors is earned by evidence rather than assumed.

### 9.1  Three Phases, Sixteen Items, Two Measured Gates

Phase 1 carries 12 items across five workstreams: the estate model, the center operations brief, fault-versus-attack triage, door defense in recorded-only mode, and records and compliance. The items include the imaging estate ontology with its normal states, the agentic memory that holds past triage verdicts and corrections, the append-only event log of the estate, the one-way feeds out of the scanning network, and the replicated record stores behind the one-hour report. Its exit gate is the five-minute fault-versus-attack triage: a lead technologist asks whether a scanner that stopped sending images is down or under attack, and the answer returns inside five minutes on live estate data. Phase 2 carries 2 items, direct API enforcement into the firewall, the directory and the remote service gateway, and the named-person approval surfaces those doors now defer to. Its entry gate is measured evidence from the watch period: an agreed agreement rate on recorded triage calls and an agreed false-hold rate on recorded door verdicts. Phase 3 carries 2 items, the cut-off drill with urgent read routing and the training and handover for the named people, and its exit gate is that handover itself, with named staff signed to each operating task. Requirement coverage across the three phases is 6 of 6, with no requirement partial and none uncovered; Figure 8 shows the phases, their item counts, their gates and that coverage in one view.

![Figure 8. The three phases and their gates, and coverage of the 6 requirements across them.](figures/figure_08.png)

Figure 8. The three phases and their gates, and coverage of the 6 requirements across them.

### 9.2  What the Rollout Measures

The watch period is the measuring instrument, not a waiting period. Every triage call a lead technologist makes is recorded as ground truth, so the agreement rate between the system's call and the human call is a number the enforcement cutover stands on, and every recorded door verdict feeds the false-hold rate the same cutover tests. The morning brief is measured on whether it is produced by 07:00 for each center, with scanners up, down or in service, exams booked against capacity, studies waiting against turnaround, and version flags against the register. Register freshness is measured nightly by reconciliation between the approved versions in the spreadsheet and the versions actually observed on scanners, workstations and servers. The alert stream is measured against an alert budget agreed per person per shift with the center managers before any threshold is derived: time to acknowledge, ignore rate and action rate from the first week, with alert classes retired when they earn no action. The platform's own health is measured too, because a silent platform is a failure mode: feed lag, queue depth and replication state alarm on the observability stack so its silence is visible.

### 9.3  Failure Modes

The design names its own ways to fail and what it does about each; Table 5 lists the six that would most plausibly take the system from useful to ignored.

Table 5 · Failure Modes

| What fails | What the design does |
| --- | --- |
| The register goes stale | Nightly reconciliation between the register and observed versions, sessions and logins, deviations flagged in the morning brief, a named owner for each stale entry; the register stays the record, the platform only measures its freshness |
| No labelled history of faults or intrusions exists | The watch-only period records every lead technologist's triage call as ground truth, and the enforcing cutover is gated on an agreed agreement rate measured on those recorded calls |
| Replicated records widen the compliance surface | Minimum-necessary scoping of replicated fields, a business associate agreement, access controls and immutable audit logging, with the compliance and privacy officer owning the scoping decision |
| A six-person IT team must run the whole stack | One machine-room footprint on components the team can all learn, a runbook per component, named staff per operating task as an exit criterion, and observability that alarms its own feed lag and queue depth |
| Alert fatigue makes the stream ignorable | The alert budget is set per person per shift with the center managers before thresholds are derived; over-budget items rank into the morning brief instead of paging; acknowledge, ignore and action rates are measured so alert classes can be retired |
| Watch mode drifts into permanent watch | The enforcing cutover is a dated phase gate tied to measured agreement and false-hold rates, and the plan states what happens if the evidence does not appear: a redirect, not an open-ended extension |

### 9.4  Lessons

**Watch mode is the training data, not a delay.** The recorded watch period is what converts an estate with no graded intrusion or fault history into one with a labelled baseline, and the enforcement decision is made against that baseline rather than against anyone's confidence in the correlator.

**A spreadsheet the checks stand on must be measured, not trusted.** All three deterministic checks read the register, so the design treats register freshness as a first-class signal, reconciled nightly and owned by name, rather than assuming the record the operator already keeps is current.

**The alert budget belongs to the people who receive the alerts.** Center managers and lead technologists with no security training decide how many interrupts per shift they can treat seriously, and the thresholds are derived under that budget instead of above it, because a stream they ignore is worse than no stream at all (Joint Commission 2013).

**Watch mode needs a stated way out.** A recording period with no enforcement date becomes pilot purgatory, so the cutover is a dated gate tied to measured evidence, and the plan commits to a redirect, not an open-ended extension, if the evidence does not appear.

### 9.5  What Is Still Open

Four questions remain open, and settling each changes something concrete. The accelerator model within the 48 GB class is chosen at purchase; the sizing in chapter 7 holds for any card of that class, and settling it fixes the price in Appendix A. The agreement-rate threshold for the enforcement cutover is agreed with the medical director and the lead technologists rather than fixed by the design; settling it defines what counts as proof that triage is trustworthy. The minimum-necessary field list for replicated interface, gateway and login records is owned by the compliance and privacy officer; settling it fixes the scoping of the business associate agreement and the width of the compliance surface. The alert budgets per person per shift are set with the center managers; settling them fixes the thresholds that separate a page from a line in the morning brief.

PART III · CHAPTER 10

## The Intelligence Should Stay Inside the Operator's Network

The object model, the weights, the decision record and the boundary all remain the operator's, on its own hardware, under its own compliance officer's scoping.

Chapter 9 set the gates the design must pass, which makes the last question a simple one: once those gates are passed, who owns what was built. The answer is the operator, all of it, and this chapter states that ownership object by object and then names the offer behind the design.

### 10.1  What the Operator Owns When the Design Runs

The object model is the operator's. Its 15 objects are anchored in the operator's nine systems of record, from the radiology information system that anchors every order to the spreadsheet register that anchors every scanner, and the ontology's value lives in the typed links that join them into one estate; because every object is anchored in a system the operator already owns, the model is portable in a way a proprietary graph of the same facts would not be. The weights are the operator's. Both models carry the Apache-2.0 license, both are United States origin as the operator's constraint requires, and both run on the operator's own hardware in the main center's machine room, where the six-person IT team and its auditors can inspect them; nothing is trained, fine-tuned or distilled anywhere in this design, so there are no fine-tunes to own, and improvement accumulates as recorded decisions the next run reads rather than as changes to weights. The decision record is the operator's: the append-only event log of the estate, every door request with its known-thing, allowed-move and named-person verdicts, and every one-hour report after a disconnect, kept as evidence the compliance officer can produce on demand. The boundary is the operator's. The one-way transfer out of the scanning network, the machine room, the network the platform sits on and the minimum-necessary scoping of replicated fields are all held inside the operator's own compliance regime, which is what separates this shape from the general run of sovereign AI reference architectures: the sovereignty is not a posture claimed in a diagram but a set of physical and contractual facts the operator already controls.

### 10.2  The Offer Behind the Design

CodeNinja designed this system on Praxis, its platform for designing physical AI systems, and the design maps directly onto what CodeNinja builds. The object model of 15 objects and their typed links is Hyper Ontology, the governed model of the estate. The work surface on which the operator's people build and run the agents, the morning briefs, the approval queues and the held requests, is Hyper Pragma, agent execution inside the operator's boundary on models it can change without losing what was built. The kept record of decisions and outcomes that each triage call and each door verdict reads before it acts is Hyper Engram, decision memory that does not update model weights. The five-minute fault-versus-attack ranking, the one-hour attribution of what crossed a cut door and the reorder of the reading list so urgent studies come first are Decision Systems, recommendations a named person decides on. The whole footprint, own hardware, Apache-2.0 weights of United States origin and every record inside the operator's network, is Sovereign Infrastructure, and Praxis is the platform that produced the design.

PART IV · CONCLUSION

## One System Runs the Operation and Defends It

The design is one system, not two: a living ontology of 15 objects over nine untouched systems of record, fed one way through a hardware enforced gateway, holding every door changing request for a named person, answering fault versus attack in five minutes, and reporting what crossed the doors within the hour, all on the operator's own hardware in the main center machine room, on two Apache-2.0 models of United States origin that a six person IT team and its auditors can inspect.

Running the same shape elsewhere takes four things: an estate whose systems of record each stay the record, a register the operator already keeps, however imperfectly, that can be reconciled nightly rather than replaced, named people who will approve at the doors instead of a security operations center nobody will hire, and a watch only period whose recorded calls become the ground truth that gates the switch to enforcement.

PART IV · CHAPTER 11

## How Praxis Contextualized and Reasoned This Design

Every choice in this paper traces to recorded reading on the Praxis platform, from the ask and its family to the eight lenses and the patterns they returned.

Chapter 10 settled who owns the intelligence once it runs. This chapter steps back to the beginning and shows how Praxis worked the design out, so that any choice in the preceding chapters can be traced to the recorded reading that justified it. Every design in this series is produced on Praxis, the design team platform for designing physical AI systems, and this chapter lets a reader trace any choice in this paper back to what justified it; Figure 9 shows the path from the ask to the patterns in one view.

### 11.1  Contextualizing the Ask

The ask, in the operator's own words, was to keep the centers reading scans when an intrusion hits and to know within minutes whether a scanner fault is a fault or an attack, stated by a physician owned outpatient imaging group running about a dozen centers across five modalities, more than a thousand exams a day, with several hundred people and no security operations staff. Praxis assigned the ask to the system of context family in the Health and Hospital Operations industry, in the United States per the operator's stated requirement. The reading drew on the full requirement record: the operator's description of its estate and its people, the nine named source systems with their provenance and direction, the object drafts with their properties and status vocabularies, the stack rows for every layer including the ones marked not needed, the model entries with their licenses and footprints, the phases with their item counts and gates, and the failure modes with their mitigations.

![Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.](figures/figure_09.png)

Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.

### 11.2  The Lenses

Praxis read the record through eight lenses, and Table 6 records what each could see, what it cited and what it contributed to the design; a lens that returned nothing would be shown here as a gap, and none did.

Table 6 · The Lenses and What They Contributed

| Lens | Could see | Cited | What it contributed |
| --- | --- | --- | --- |
| First principles | the first principles brief | 3 | The hospital operations brief gave the ontology its shape: events are first-class objects with timestamps, never status fields on a parent, and no system of record is replaced. |
| Case studies | the case study shelf | 1 | IBM's yearly Cost of a Data Breach study gave the industry clock for finding and containing a breach, which this design's five minute and one hour clocks are set against (IBM 2026). |
| Tooling and recency | the tooling and recency shelf | 6 | The stack came from current release entries: Kafka 4.4, PostgreSQL 18, vLLM 0.32, Keycloak 26.8, Harbor 2.15.2, InfluxDB 3 Core 3.11.4, and Prometheus, Grafana and Loki for observability. |
| Hardware and equipment | the hardware and equipment shelf | 2 | The data diode entry gave the one way transfer layer its shape: hardware enforced unidirectional fibre with Lidi or Eurydice on each side, the separation NIST SP 800-82r3 describes (NIST 2023). |
| Rules and regulations | the rules and regulations shelf | 1 | HIPAA makes the platform a business associate by function once it reads order, schedule and study records, so the business associate agreement, audit logging, access controls and minimum-necessary scoping are in scope (HHS n.d.). |
| Approach | the approach shelf | 1 | Shadow mode before control became the ninety day watch-only period: the doors run beside live traffic and record every request's verdict while nothing is blocked. |
| History | the history shelf | 1 | The clinical alarm fatigue record, where 85 to 99 percent of alarm signals need no clinical intervention, set the discipline for held requests and flags: an alert budget per person per shift (Joint Commission 2013). |
| Domain fusion | no corpus shelf | 2 | The brief's events-as-objects pattern fused with the system of context's three layers: every door request, remote session, login and study touch lands as a timestamped event object bound to its source. |

### 11.3  Patterns Adopted and Set Aside

Four patterns were adopted from the recorded reading. The unidirectional transfer of service logs and arrival feeds out of the scanning network came from the separation pattern, and it is what makes the scanning path physically untouched. The three deterministic checks, known thing, allowed move and named person, came from the approach lens, and they are what let a staff of six enforce doors without a security operations team. The watch-before-enforce sequence came from the same lens, and it is what turns the absence of graded history into a measured baseline. The single-system decision came from first principles, and it is what kept the design from buying a security stack that would have needed one. Four shapes were set aside with reasons: a network security monitoring row was rejected because it would build a second system the operator asked to avoid; edge inference was rejected because the centers carry no compute; labelling and retraining were rejected because nothing is trained and improvement travels through recorded decisions; cameras and positioning were rejected because the estate's own digital exhaust already carries the evidence, and no camera legality question should be opened that the design does not need.

### 11.4  Where the Reasoning Lands

The reasoning lands on two equipment classes and one footprint. The one-way transfer is a hardware-enforced data diode class, chosen so the platform cannot write into the scanning network by any path. The model tier is a site inference server class, one dual-socket x86 machine with four 48 GB-class accelerator slots in the main center's existing machine room, holding the work-surface weights at 4-bit with KV and activation headroom beside the embedder, whose roughly 0.95 GB at fp16 sits comfortably in the remaining memory; chapter 7 sizes the work surface model at about 72 GB on that node, which fixes the count at four cards. Everything in this paper, the objects, the sources, the stack rows, the models with their licenses, the phases with their item counts, the failure modes and the mitigations, was recorded reading on Praxis, and nothing was inferred beyond it.

Appendix A

## What the Imaging Group's Own Inference GPUs Cost Over Three Years

The paper is written for a physician owned outpatient imaging group in the United States, with every model running on the operator's own hardware in the main center machine room and no patient information leaving its network (chapter 3, sections 3.4 and 3.6; chapter 7). This appendix therefore prices for the United States, with the national average commercial and industrial electricity prices for power and the AWS US East (N. Virginia) region, us-east-1, as the rental reference. The design has one GPU hardware line: "one dual-socket x86 server class with four 48 GB-class accelerator slots" (Table 4, "Inference server"), serving gpt-oss-120b and nomic-embed-text-v2-moe on vLLM (chapter 7, section 7.1; chapter 8). There is no edge tier and no compute at the centers. The paper places that server on hardware the operator already owns and gives no power figure, so this appendix prices the four cards as if they were bought, with support and their maximum power draw, and leaves the host server out rather than guess one. The cards are priced two ways: owned, from published reseller prices with support and power added, and rented, from the AWS price files for us-east-1, on demand and on the two three year all upfront plans. Every input is dated and cited, and the arithmetic is shown.

### A.1 The Answer

Owning the four cards for three years costs **about 53,700 US dollars**, inside a range of 48,800 to 59,400. Renting the same four 48 GB GPUs around the clock costs **about 103,700 dollars** on the deepest three year commitment (an AWS EC2 Instance Savings Plan, all upfront, for one g6e.12xlarge in US East (N. Virginia)), **about 129,700 dollars** on the three year Compute Savings Plan, all upfront, and **about 275,700 dollars** on demand. Against the deepest commitment, ownership of the cards costs **about half** (53,732 / 103,681 = 0.52, and 0.47 to 0.57 across the range); against on demand, about a fifth (53,732 / 275,747 = 0.19). The rented instance includes its host server and the owned line does not, so these ratios favour ownership by the price of one host server, which the paper places on hardware the operator already owns. Renting is a price reference only: every rented option would put the replicated interface, gateway and login records, which carry patient identifiers, outside the operator's network, which its own requirement rules out (chapter 3, section 3.4; Table 2, "Compute"; Table 4, "Ground"). Both models carry Apache-2.0 (chapter 8; Table 4), so there is no license line.

### A.2 What the Hardware Would Cost

| Option | Basis | Three year cost (USD) |
| --- | --- | --- |
| Owned, in the main center machine room | Four NVIDIA L40S 48 GB PCIe cards in one server, with support and power, host server excluded, broken out below | 48,800 to 59,400, typical 53,700 |
| AWS, US East (N. Virginia), on demand | One g6e.12xlarge, four NVIDIA L40S GPUs with 192 GB of GPU memory in all (AWS 2026c), at 10.49264 dollars an hour (AWS 2026b), 26,280 instance hours; outside the operator's network | 275,747 |
| AWS, US East (N. Virginia), three year Compute Savings Plan, all upfront | One g6e.12xlarge at 4.93574 dollars an hour (AWS 2026a), 26,280 instance hours; outside the operator's network | 129,711 |
| AWS, US East (N. Virginia), three year EC2 Instance Savings Plan, all upfront | One g6e.12xlarge at 3.94523 dollars an hour, the deepest three year plan for this instance in the region (AWS 2026a), 26,280 instance hours; outside the operator's network | 103,681 |

The purchase option priced as the rental reference is the three year EC2 Instance Savings Plan, all upfront, the lowest three year rate the us-east-1 file lists for g6e.12xlarge: the partial upfront and no upfront three year Instance plans list 4.19705 and 4.53282 dollars an hour (110,298 and 119,123 over three years) (AWS 2026a). One four GPU instance is priced because the paper's design is one server of four cards; its 192 GB of GPU memory matches the paper's 192 GB node (chapter 7, section 7.1). Egress, storage, the network link to the region and the operating system's own support are excluded, and the all upfront plans are paid in full on day one, so every rented figure is a floor.

The owned line, item by item:

| Line | Basis | Three year cost (USD) |
| --- | --- | --- |
| Cards | Four NVIDIA L40S 48 GB GDDR6 PCIe cards (NVIDIA part 900-2G133-0080-000), 350 W each, at 8,695 dollars each from Newegg (Newegg 2026), or 9,350 dollars each from an authorized NVIDIA partner reseller (Saitech 2026) | 34,780 to 37,400, typical 34,780 |
| Support | 8 to 12 percent of hardware value a year (Introl 2026), 10 percent typical, over three years | 8,347 to 13,464, typical 10,434 |
| Power | 4 x 350 W (Newegg 2026) x 26,280 hours = 36,792 kWh, times a power usage effectiveness of 1.6 (above the 1.54 industry average, Uptime Institute 2025) = 58,867 kWh, at the United States average industrial price of 9.64 cents per kWh or the average commercial price of 14.47 cents per kWh, August 2026 (EIA 2026) | 5,675 to 8,518, typical 8,518 |
| **Total** | Low: Newegg price, 8 percent support, industrial price. High: partner price, 12 percent, commercial price. Typical: Newegg price, 10 percent, commercial price, because an outpatient imaging center buys power as a commercial customer, though the paper names no state and no tariff | **48,802 to 59,382, typical 53,732** |

The power line is a ceiling: it takes all four cards' maximum draw around the clock, while the work surface model serves a five minute triage call, a morning brief before 07:00 and held requests that wait on people (chapter 7, section 7.2), so the cards will rarely hold full draw. It uses national average prices because the paper names no state; the operator's own tariff will differ. Both card prices were read on 21 December 2026 from search index copies of the store pages, because the stores refuse scripted reads; a written quote will differ, and the price is before sales tax, freight and installation.

Why this hardware: the paper's sizing is explicit: "Four 48 GB-class accelerators give 192 GB of memory; the work surface model's 4-bit weights take about 60 GB, and the committed footprint including KV and activation overhead is about 72 GB, which leaves roughly 120 GB as the KV cache ceiling" (chapter 7, section 7.1), and Table 4 fixes "four 48 GB-class accelerator slots". The L40S at 48 GB is that card class, as a PCIe card and as g6e.12xlarge, whose four L40S GPUs carry the same 192 GB (AWS 2026c).

### A.3 What the Price Does Not Include

- **Export control, which is not a line here.** The cards are bought and run inside the United States, and the paper makes no export claim; nothing is priced or asserted for it.
- **The host server for the cards**, which the paper places on hardware the operator already owns without sizing a chassis, processor, memory or storage (chapter 7, section 7.1). The rented instance includes its own.
- **The hardware data diode** for scanner service logs and archive arrival feeds, which the paper names by class (Table 4, "One-way transfer"; chapter 11, section 11.4) but does not size.
- **The software of the rest of the stack**: Apache Kafka, PostgreSQL 18, InfluxDB 3 Core, Harbor, Keycloak, Chrony and Prometheus, Grafana and Loki are chosen by product but not sized (chapter 4, Table 3 and Table 7).
- **Everything the paper's scope boundary keeps out**: replacing any of the nine systems of record, hiring security operations staff or a managed operations center, and training or fine-tuning models on patient data (Table 2, "Out of scope"). The radiology information system, the archive and the other systems of record are the operator's own and carry no line here.
- **People**: the six-person IT team, the PACS administrator, the compliance and privacy officer, the center managers and lead technologists who approve at the doors, whom every option carries, and the business associate agreement's legal work.
- **Sales tax, freight and installation** on the hardware, which a written quote settles, and residual value at the end of three years.
- **A closed model token comparison**, which is not printed because the paper states no token volume for the work surface.

### A.4 Sources for This Appendix

- AWS. 2026a. EC2 Instance and Compute Savings Plans price file, region index and us-east-1, version 20261218201744 (published 18 December 2026, 20:17 UTC), as read 21 December 2026; g6e.12xlarge, Linux, RunInstances, shared tenancy: 3 year All Upfront g6e EC2 Instance Savings Plan 3.94523, Partial Upfront 4.19705, No Upfront 4.53282; 3 year All Upfront Compute Savings Plan 4.93574 dollars an hour. <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/current/region_index.json> and <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/20261218201744/us-east-1/index.json>
- AWS. 2026b. EC2 on demand price data for the AWS pricing page, Linux, shared tenancy, US East (N. Virginia), published 19 December 2026, 00:55 UTC, as read 21 December 2026; g6e.12xlarge 10.49264 dollars an hour, 48 vCPU, 384 GiB of memory. <https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia>)/Linux/index.json
- AWS. 2026c. Amazon EC2 G6e instances, g6e.12xlarge: 4 NVIDIA L40S GPUs, 192 GB of GPU memory, 48 vCPU, 384 GiB of memory, as read 21 December 2026. <https://aws.amazon.com/ec2/instance-types/g6e/>
- EIA. 2026. Electric Power Monthly, Table 5.6.A, Average Price of Electricity to Ultimate Customers by End-Use Sector, August 2026 data, U.S. Total: commercial 14.47 and industrial 9.64 cents per kWh, as read 8 November 2026 for the ep40 appendices and not re-read. <https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a>
- Introl. 2026. GPU infrastructure TCO model, "Vendor support agreements typically cost 8-12% of hardware value annually", as read 2 November 2026 for the ep34 appendices. <https://introl.com/blog/gpu-infrastructure-tco-model-5-year-enterprise-ai-deployment>
- Newegg. 2026. NVIDIA L40S Graphic Card, 48 GB GDDR6, PCIe 4.0 x16, part 900-2G133-0080-000, maximum power consumption 350 W, 8,695.00 dollars, sold and shipped by Newegg, as read 21 December 2026 from a search index copy. <https://www.newegg.com/p/N82E16888892001>
- Saitech. 2026. NVIDIA L40S 900-2G133-0080-000 48GB GDDR6 PCIe GPU, 9,350.00 dollars, special order, authorized NVIDIA partner reseller, as read 21 December 2026 from a search index copy. <https://esaitech.com/products/nvidia-l40s-900-2g133-0080-000-48gb-gddr6-pcie-gpu>
- Uptime Institute. 2025. Global Data Center Survey 2025, average annual PUE of 1.54, as read 2 November 2026 for the ep34 appendices. <https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025>

SOURCES

## Source Register

HHS. n.d. Business Associates (HIPAA guidance), U.S. Department of Health and Human Services. <https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/business-associates/index.html>

IBM. 2026. Cost of a Data Breach Report. <https://www.ibm.com/reports/data-breach>

Joint Commission. 2013. Sentinel Event Alert 50: Medical device alarm safety in hospitals. <https://www.jointcommission.org/en-us/knowledge-library/newsletters/sentinel-event-alert/issue-50>

NIST. 2023. SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security. <https://csrc.nist.gov/pubs/sp/800/82/r3/final>

Nomic AI. 2025. nomic-embed-text-v2-moe model card. <https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe>

OpenAI. 2025. gpt-oss-120b model card. <https://huggingface.co/openai/gpt-oss-120b>

---

### About CodeNinja

CodeNinja is a Middle Eastern American artificial intelligence lab and system of context company. It builds sovereign self-improving systems that organizations own, run inside their own boundary and improve with every decision they make.

[codeatoms.ai](https://codeatoms.ai)
