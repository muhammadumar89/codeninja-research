# Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States

Canonical: https://codeatoms.ai/in-situ-recovery-uranium-us/
PDF: https://codeatoms.ai/in-situ-recovery-uranium-us/paper/in-situ-recovery-uranium-us.pdf
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai), a fully owned subsidiary of CodeNinja

VERTICAL-DRIVEN ARCHITECTURES · MINING · DESIGNED WITH PRAXIS · DECEMBER 2026

# Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States

The Living Model: one living model over the eight existing systems of record of a United States in situ recovery uranium operation gives the shift operator a morning brief, watches the flow balance and the monitoring well ring, and holds every outside command at the two doors the operation already uses until it passes three checks, all on the operator's own plant hardware.

Muhammad Umar, Cofounder, CodeNinja

For the general manager of an in situ recovery uranium operation, the radiation safety officer, plant superintendent and wellfield manager, and the instrument, data and platform engineers who would build and run it.

---

Vertical-Driven Architectures is a CodeNinja series of system designs. Every design in the series is driven by a real-world problem and scenario in a single industry, and every one is designed on Praxis, CodeNinja's platform for designing physical AI systems. Operations are described by class, never by name.

At a glance

## Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States

**What this is.** An open reference architecture for system design in physical AI, built for an in situ recovery uranium mine in the United States with one process plant, five wellfield header houses, several hundred injection and recovery wells, 58 people on two shifts and no security staff, where owning the two inference GPUs that run it costs about 73,800 US dollars over three years. After a same-shaped mine in the United States lost its plant and wellfield control software to a cyber attack on 20 November 2026 and stopped outright, the design answers what normal looked like the hour before, which door was used, which command did not fit and who was logged in, by joining eight systems of record into one living model that runs the wellfields and defends them with the same record: every outside command is held at the two doors the operation already uses until it passes three checks, and every attempt is written to a record that survives a restore. The models run entirely on the operator's own plant hardware in the plant equipment room, under the conditions of a single state uranium recovery license. It is written for the leaders accountable for mining operations, their radiation safety officer and plant and wellfield managers, and the instrument, data and platform engineers who would build and run it. This is an illustrative scenario: the operator is described by class, never by name.

**The answer in numbers.**

| Part | The design |
| --- | --- |
| Sources | Nine sources through two adapter families (an integration adapter for the databases, logs, register and shift log; a telemetry adapter reading the control system and historian over the OPC UA class at a one-minute grid): the plant and wellfield control system, the header house and plant controllers, the data historian, the wellfield records database, the remote access logs, the maintenance system, the operator shift log and the asset and account register spreadsheet, all read only, plus the new write-once record of every command attempt; no camera and no new sensor |
| Object model | 16 typed objects with 14 typed links, from the wellfield, header house, injection or recovery well, monitoring well, elution circuit, dryer, pump, controller and setpoint to the remote session, command attempt, person or vendor account, backup, work order, shift log entry and write-once record; each anchored in exactly one system of record, published as JSON for reuse |
| Models | Three open weight models, Apache-2.0, self hosted: gpt-oss-120b (117B parameters, MXFP4, United States origin) as the work surface for the morning brief, the gate queue and the refusal record; Chronos-2 forecasting flow balance, pump drift and column pressure drop zero-shot over the historian; nomic-embed-text-v2-moe for retrieval on CPU; nothing is trained, fine tuned or distilled |
| Compute | One tier in the plant equipment room, on the operator's own hardware with no internet dependence: one node of two 80 GB HBM class GPUs holding gpt-oss-120b's 58.4 GB of INT4 weights (70.1 GB with the 1.2 planning factor) inside 160 GB; updates arrive one way through a hardware data diode, time from a GNSS grandmaster with holdover; no edge tier |
| Rollout | Three phases carrying 18 scope items (10, 4 and 4), each earned at a gate, never a date: one living model, whose gate is the model reading the remote access logs nobody reads today; watch-only at the doors, whose gate is the gate holding and refusing in watch-only with every would-be block reviewed; enforcing and restore drill, with a rehearsed manual override; 4 of 4 requirements covered |
| Three-year cost | About 73,800 US dollars to own the two 80 GB cards for three years (a range of 70,500 to 78,500: cards, support and power at national average prices, host server excluded), against about 136,000 to rent the same two GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs a little over half of it, and about 361,600 on demand, against which it costs about a fifth; the rented instances include host servers the owned line leaves out. Renting is a price reference only, because every rented option would put the historian, the access logs and the command record outside the plant network (Appendix A) |
| Human control | The platform never writes toward a controller or a setpoint; it writes only shift log entries, work orders and the write-once record. The shift operator approves held commands and header house restarts, the plant superintendent and wellfield manager approve logic downloads and setpoint moves outside their bands, the radiation safety officer owns the excursion watch, and the general manager approves reopening a closed vendor account; the gate is watch-only for ninety days and fails closed with a manual override a named person performs at the plant |

**Reuse it.** The object model, the model register and the figures are free to reuse under CC BY 4.0. Cite as <https://codeatoms.ai/in-situ-recovery-uranium-us/.>

**Made with.** Reasoned on [CodeNinja Praxis](<https://codeatoms.ai/praxis/>), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](<https://codeatoms.ai/hyper-ontology/>), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show in-situ-recovery-uranium-us`. Both are in beta; access by request.

ABSTRACT

## Sovereign AI Reference Architectures Begin at the Plant Boundary

An in situ recovery uranium operator in the United States needs one question answered that none of its eight systems of record can answer together: what normal looked like the hour before an event, which door was used, which command did not fit, and who was logged in at the time. The question became urgent when a same-shaped mine in the United States found on 20 November 2026 that the operating software for its plant and wellfield control systems had been attacked, shut the whole operation down, and took ten days to restore that software from backups, with a restart of extraction inside three to five days and full operations over four to six weeks; the local logic controllers and the corporate systems were untouched, so the attack lived entirely in the one layer between the people and the controllers. [Sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) close that gap by keeping every model, every record and every decision inside the operator's boundary, on hardware the operator owns, under licenses the controls integrator and the state licensing agency can inspect.

The design joins nine sources through two adapter families into one object model of sixteen objects, served by four services (one living model, run the operation, defend the operation, evidence and license) and presented on eight surfaces, from the morning brief and gate approval queue to the refusal record that is the first screen after a restore. Three models carry the inference: a 117 billion-parameter open-weight work surface model served at MXFP4 precision, where 58.4 GB of weights with the 1.2 planning factor for KV cache and activations fits one node of two 80 GB-class GPUs on a site server in the plant equipment room; a zero-shot multivariate forecaster over the historian's minute-resolution flows and pressures; and a retrieval embedding model running on CPU beside the server. An event backbone, a time series store, an ontology store, an offline artifact registry, a GNSS time grandmaster and a one-way data diode complete the plant-local stack, and write-once command attempt records survive any restore. The gate holds commands at the two existing doors, watch-only for the first ninety days and enforcing after that, with a rehearsed manual override.

Part I sets out the industry problem and the join failure across the eight systems of record. Part II designs the stack, the sixteen-object model, ingestion through adapters, inference placement, and the three models and their licenses. Part III covers the rollout in three phases with eighteen items and exit gates, what the rollout measures, failure modes, lessons and open questions, and who owns what the design builds. Part IV closes with how Praxis contextualized and reasoned this design, tracing every choice to the recorded reading behind it.

---

![Figure 1. The Living Model on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.](figures/figure_01.png)

Figure 1. The Living Model on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.

## Contents

Each chapter is tagged for the reader it serves most directly: Executive, Team Lead, FDE, Reference.

|  |  |  |
| --- | --- | --- |
|  | Abstract · Sovereign AI Reference Architectures Begin at the Plant Boundary | Executive |
| PART I · THE PROBLEM | | |
| 1 | [One Compromised Software Layer Stopped an Entire Mine](#ch1) | Executive |
| 2 | [Eight Systems of Record See One Slice Each](#ch2) | ExecutiveTeam Lead |
| PART II · THE DESIGN | | |
| 3 | [Four Constraints Shape Everything Downstream](#ch3) | Team Lead |
| 4 | [One Stack Runs From Records to the Gate](#ch4) | Team LeadFDE |
| 5 | [Sixteen Objects Turn Plant Data Into One Argument](#ch5) | FDE |
| 6 | [Every Source Enters Through an Adapter](#ch6) | FDE |
| 7 | [All Inference Sits in the Plant Equipment Room](#ch7) | FDE |
| 8 | [Three Open-Weight Models the Operator Keeps](#ch8) | FDEExecutive |
| PART III · THE ROLLOUT | | |
| 9 | [Watch-Only Before Any Gate Enforces](#ch9) | Team LeadExecutive |
| 10 | [The Intelligence Stays with the Operation](#ch10) | Executive |
| PART IV · HOW IT WAS DESIGNED | | |
|  | Conclusion · The Model That Runs the Wellfields Is the Model That Defends Them | Executive |
| 11 | [How Praxis Contextualized and Reasoned This Design](#ch11) | Team LeadFDE |
|  | [Sources](#sources) | Reference |

PART I · CHAPTER 1

## One Compromised Software Layer Stopped an Entire Mine

An attack that touched neither the controllers nor the corporate systems still stopped a same-shaped mine outright, and a backup restores the software without restoring what should have been learned.

The abstract described one living model that runs the operation and defends it with the same record, and sovereign AI reference architectures earn that name only when the model, the hardware and the evidence all sit inside the boundary they protect. This chapter sets out the event and the operating shape that made such a design worth building, starting with the question the operation could not answer.

### 1.1  The Question, the Data and the Regimes

When something changes on this operation, the questions that decide the response are which door was used, which command did not fit the equipment it was aimed at, who was logged in when it was issued, and what normal looked like the hour before. Answering them requires no new instrumentation, because the data already exists, held apart: tags, alarms and setpoints in the plant and wellfield control system; minute-resolution flows, pressures and temperatures in the data historian; sampling findings and excursion status in the wellfield records database; remote access logs from the doors outside parties use; the asset and account register; and the maintenance and shift log records. The regimes the answer must satisfy are the conditions of the single state uranium recovery license, which governs excursion monitoring and reporting around each wellfield ring, together with the national cybersecurity and communications controls that apply to industrial control systems in the sector. Regulators in adjacent industries already audit integrity management as a documented, inspectable program rather than as a claim (BC-ER 2023), and that expectation is arriving wherever licensed hazardous operations run.

### 1.2  The Documented Cost of Not Knowing

A same-shaped in situ recovery mine in the United States found that the operating software for its plant and wellfield control systems had been attacked. Its operator shut the whole operation down and isolated the affected systems to keep its people safe, then restored that software from its backups and brought the mine back toward full operation over the weeks that followed. The local logic controllers kept their programming, and the corporate and administrative systems were untouched: the attack lived entirely in the one layer between the people and the controllers, and the whole mine stopped for it. A backup returns the software; it does not return which door was used, which command did not fit, who was logged in, or what normal looked like the hour before. The wider industry documents the same shape of cost when signals sit unread until the failure arrives: deteriorated rig pipework released 200 kg of gas and 1,550 kg of crude oil and drew a £560,000 fine over a risk the regulator called potentially catastrophic (Aberdeenlive 2025), and the US Chemical Safety Board maintains a standing body of investigations into inadequate mechanical integrity programs in which the physical evidence of drift existed before the failure (CSB 2012). In each case the record existed. Nothing joined it in time.

### 1.3  The Operation as a Scenario

The operator runs one in situ recovery uranium operation in the United States: one process plant with an elution and precipitation circuit and a dryer, five wellfield header houses, several hundred injection and recovery wells, and a ring of groundwater monitoring wells around each wellfield, together producing uranium concentrate (U3O8) for sale. The workforce is fewer than 60 people: twelve plant and wellfield operators across two shifts, a chief operator, a wellfield manager, a plant superintendent, a radiation safety officer, two instrument and controls technicians, a general manager, and the remainder in maintenance, environmental, laboratory and office roles. Two outside parties reach the estate: the controls integrator, which programs the header house and plant controllers and reaches them over a remote access connection, and the parent company's IT contractor, which looks after the office network. There is no security staff, and none will be hired. Eight existing systems of record hold the operation's data, spread across three physical environments: the wellfields, the plant, and the plant equipment room where the site server would sit. The regulatory ground is a single state uranium recovery license whose conditions the operation answers to, and the scenario's people, systems and places are the fixed facts every later chapter designs against.

PART I · CHAPTER 2

## Eight Systems of Record See One Slice Each

No existing system can join a remote session, a setpoint change, a controller version and the plant state it was issued against, which is exactly the join a defender needs.

Chapter 1 ended on the questions no one could answer after the software came back. This chapter shows why no existing system can answer them, by walking through what each of the eight systems of record sees and what it misses.

### 2.1  What Each System Sees

The plant and wellfield control system sees the live estate: every tag, alarm and setpoint for the plant circuits and all the header houses, and the equipment state any incoming command would be checked against. It does not see who issued a change from outside, or whether the controller receiving it matches the registered version. The header house and plant controllers hold the logic itself and keep running when everything above them is destroyed, which is their virtue and their blindness: they compare nothing against the register, and they record no session. The data historian sees the operation as minute-resolution history, the flows and pressures that would reveal a pump drifting or a wellfield going out of balance, but it sees no meaning on top of the numbers: no wellfield, no work order, no operator on duty. The wellfield records database owns the monitoring well schedule, the sample findings and the excursion status the environmental team keeps, together with the flow balance record per header house, but it cannot see the process context in the hour around a sample. The remote access logs hold the record of the door the recent attack shape used, and today nobody reads them, so they see nothing at all until after the fact. The maintenance system is the system of record for work orders, but it cannot see the telemetry drift that preceded the fault it is asked to fix. The operator shift log holds what the operators wrote, which is everything they noticed and nothing they did not. The asset and account register spreadsheet lists every controller, server, version, backup and account, and it drifts from reality precisely because it is maintained by hand. Figure 2 sets these eight systems side by side.

![Figure 2. Eight systems, each seeing one part of the answer. The question needs all of them in one place at once.](figures/figure_02.png)

Figure 2. Eight systems, each seeing one part of the answer. The question needs all of them in one place at once.

### 2.2  What None of Them See Together

The join a defender needs is exactly the one no system performs: a remote session, the commands it issued, the setpoint change those commands made, the controller version and logic hash they landed on, the account that was open, and the plant state in the minutes around all of it. The attack that stopped the same-shaped mine lived in this join, in the layer between the people and the controllers, where no single system held enough of the picture to say that a command did not fit. The cost in practice is paid twice: on the day, when nobody can say which door was used or what normal was, and after the restore, when the software returns but the learning does not, so the same door stays open for the same shape of attack. A backup cannot close a join; only a model that holds all eight slices at once can.

PART II · CHAPTER 3

## Four Constraints Shape Everything Downstream

The operator's own rules, that nothing is replaced, nothing sits in the control loop, no security staff is hired and no data leaves the plant boundary, set the shape of the whole design.

Chapter 2 showed that the defender's join spans eight systems that were never built to meet. This chapter sets the four constraints that shape every choice made downstream, then records the scoping decisions and the rejected alternatives those constraints force.

### 3.1  Nothing Is Replaced

The first constraint is the operator's own rule: the eight systems of record stay, and each remains the system of record for its own data. The design is therefore a projection, one living model built by reading outward, never a migration. This is hard in this industry because license evidence, excursion records and audit trails live inside those systems, and an auditor expects to find them there; a model that became the record would put the license at risk. The cost is discipline: every object in the model must be anchored in the system that owns it, and the spreadsheet register, the least governed of the eight, needs a controlled sync on every change while remaining the record.

### 3.2  Nothing Sits in the Control Loop

The second constraint is that the design reads from the control system and the historian and never writes toward a controller. Defense happens at the two doors the operation already uses, where every outside command is held until it passes three checks, and the platform itself never issues a command. This is hard because those doors belong to the controls integrator, and a shared vendor account defeats the named-person check entirely; the constraint only holds if individual named accounts and brokered, recorded sessions replace the shared door. Once the gate enforces, its availability becomes production-critical, so a fail-closed hold with a rehearsed manual override, performed at the plant by a named person, is part of the constraint rather than an afterthought.

### 3.3  No Security Staff Is Hired

The third constraint is stated plainly: there is no security staff and none will be hired. Twelve operators across two shifts, with a chief operator and a plant superintendent, are the whole audience for whatever the system says. Everything the design produces must therefore surface as a morning brief, a gate approval queue or a refusal record, and the system must hold itself to an alarm budget per operator per shift, because an unread alarm is worse than none. Signals are bundled rather than fired separately, and alarms that fired without a finding are reviewed annually and retired.

### 3.4  No Data Leaves the Plant Boundary

The fourth constraint is that nothing may depend on a connection outside the plant network. All inference runs on the operator's own plant hardware in the equipment room, on United States-origin open weights that the integrator and the licensing agency can inspect, with model updates carried in through a one-way transfer rather than pulled from the internet. This is hard because it rules out every managed service and every cloud inference path, and it forces the design to prove itself with local resources: a site server class with two 80 GB-class inference GPUs, timeseries and embedding models that fit beside them, and no external dependency at any layer.

### 3.5  Scoping Decisions

Three decisions carry most of the shape, and each buys something at a stated cost, as Table 1 records.

Table 1 · Scoping Decisions

| Decision | What it buys | What it costs |
| --- | --- | --- |
| Keep the eight systems of record and build one read-only projection | No migration, and license and audit evidence stays where auditors expect it | Every object must be anchored in its owning system, with a controlled sync on the spreadsheet register |
| Defend at the two existing doors instead of adding new paths | No new attack surface, and every outside command passes one choke point | The gate's availability becomes production-critical and needs a rehearsed manual override |
| Record every attempt in a write-once store that survives a restore | The refusal record is the first screen after recovery, not a reconstruction | The store must be sized and retained deliberately, and its loss holds the gate closed |

### 3.6  What the Design Chose Against

Table 2 records the alternatives the constraints ruled out, and closes with what is out of scope and why.

Table 2 · What the Design Chose Against

| Where | What was picked | Instead of, and why |
| --- | --- | --- |
| Inference placement | The operator's own plant hardware, with inspectable United States-origin open weights | A cloud inference API, because it would break the no-internet constraint and put the model outside the licensing agency's inspection |
| Improvement path | Memory and precedent loops over the decision record | Fine tuning into weights, which would break the inspectable-weights promise to the integrator and the agency |
| Defense mechanism | A command gate held at the two doors, checked against equipment state and register versions | Endpoint agents on the operational technology estate, which would need security staff the operator will not hire and writes toward systems the design must never touch |
| Accounts | Individual named accounts with brokered and recorded sessions | A shared vendor account at the door, because it defeats the named-person approval check entirely |
| Register governance | Controlled sync into the model on every change, spreadsheet remaining the record | A new asset database, because it would add a ninth system of record and a second source of truth |
| Scope boundary | Out of scope: replacing or hosting any of the eight systems, writing any command toward a controller, any model training or distillation, and the office network and corporate IT security, which the parent company's contractor already owns |  |

PART II · CHAPTER 4

## One Stack Runs From Records to the Gate

Systems of record below, one object model in the middle, and services and surfaces above, all on plant-local components the operator owns.

Chapter 3 turned the operator's constraints into scoping decisions: no system of record is replaced, nothing writes toward a controller, the weights must be ones the integrator and the licensing agency can inspect, and nothing depends on a link outside the plant network. This chapter shows the stack those decisions produce, from the records at the bottom to the surfaces where named people decide at the top.

### 4.1  Why This Pattern Fits This Operation

The stack is three strata with one direction of flow. Below sit the eight systems of record the operation already runs: the plant and wellfield control system, the header house and plant controllers, the data historian, the wellfield records database, the remote access logs, the maintenance system, the operator shift log and the asset and account register spreadsheet, each still owning its own data. In the middle sits one object model, sixteen objects joined by typed links, built as a projection over those records and never as a migration of them. Above sit four services and eight surfaces where the shift operator, the plant superintendent, the wellfield manager, the radiation safety officer and the general manager act and approve. Figure 3 shows the layered stack with the count at each layer. The pattern fits because the failure the operator described lived in the one layer between the people and the controllers: the gate belongs in exactly that layer, holding every outside command at the two doors the operation already uses, while the model reads everything below it and writes toward no controller. Among sovereign AI reference architectures this one is unusual in that nothing it protects leaves the plant: the object model, the weights and the record all sit on the operator's own hardware. Regulator investigations of major losses, from the Macondo well to refinery mechanical-integrity failures, reconstructed events from records scattered across systems and parties, which is precisely the joining failure the middle layer exists to remove (CSB 2012). Table 7 records the same stack layer by layer as component records, each with its choice and the reason for it.

![Figure 3. The layered stack: 9 sources, 2 adapter families, 16 objects, 4 services and 8 surfaces.](figures/figure_03.png)

Figure 3. The layered stack: 9 sources, 2 adapter families, 16 objects, 4 services and 8 surfaces.

Table 7 · Architecture, Layer by Layer

| Layer | Component | Choice | Why |
| --- | --- | --- | --- |
| Event streaming and messaging | by class, no product named | Product | NATS Server 2.15 |
| The ontology or graph store | by class, no product named | Product | PostgreSQL 18 with pgvector 0.8 |
| Time series and telemetry storage | by class, no product named | Product | InfluxDB 3 Core |
| Video ingest, recording and management | by class, no product named | Not needed | The requirement names no cameras anywhere in the estate; the world is watched through the historian, the logs and the sampling records, so no video layer exists. |
| Edge model serving | by class, no product named | Not needed | No model runs at the header houses or in the field; every inference sits on the site inference server in the plant equipment room, so there is nothing to serve at an edge. |
| On site language model serving | by class, no product named | Product | vLLM 0.32 |
| Object tracking and trajectory forecasting | by class, no product named | Not needed | No camera or positioning stream exists to track; the moving objects of record are commands and sessions, not physical targets. |
| Edge orchestration of containers | by class, no product named | Not needed | The rollout is one site server and one write-once record store on the plant network, managed directly; there is no fleet of edge nodes to orchestrate. |
| An air gapped artifact and model registry | by class, no product named | Product | Harbor (offline install) |
| Labelling and retraining | by class, no product named | Not needed | Under system of context nothing is fine tuned, trained or distilled into weights for this operator: the system improves through its memory and precedent loops, so there is no labelling and no retraining to scope. |
| Time synchronisation across sensors and systems | by class, no product named | Product | Chrony 4.9 |
| Observability of the running system | by class, no product named | Product | Prometheus, Grafana and Loki |

### 4.2  The Stack Stage by Stage

Table 3 walks the same stack as seven stages, each with a responsibility and the named components that carry it; the stages are the reading order for an engineer building from this paper.

Table 3 · The Stack, Stage by Stage

| Stage | What it is responsible for | How |
| --- | --- | --- |
| Sources | Holding the record of the plant, the wellfields and the people | Eight existing systems of record, from the plant and wellfield control system to the asset and account register spreadsheet, each remaining the record for its own data |
| Sensing | Turning physical state into numbers | Minute-resolution flows, pressures and temperatures from the historian, monitoring well sampling findings from the wellfield records, and passive traffic at the control network boundary |
| Adapters | One controlled entry path per source | Two families: the integration adapter for databases, logs, registers and the shift log, and the telemetry adapter for the control system and historian read path |
| Object model | One argument built from the records | Sixteen objects with typed links in PostgreSQL 18 with pgvector 0.8, minute-resolution telemetry in InfluxDB 3 Core, events on NATS Server 2.15 |
| Inference | Turning the argument into forecasts, retrieval and reasoning | One plant-room server with two 80 GB-class GPUs: vLLM 0.32 serves the work surface model, the forecasting model runs beside it, the embedding model runs on CPU, and a Harbor offline registry holds the artifacts |
| Services | The four jobs the model does | One living model, run the operation, defend the operation, evidence and license |
| Surfaces | Where named people decide | Eight surfaces, from the morning brief and gate approval queue to the refusal record that is the first screen after a restore |

### 4.3  A Reusable Pattern

The shape another team can carry away is this: leave every system of record in place, project all of them through adapters into one typed object model, hold every outside command at the doors the operation already uses behind three checks, and write every attempt, passed or refused, to a write-once record that survives a restore of the systems the commands target. What a team swaps for its own brief is the source list, the object set, the sensor list and the model sizes; a mine, a water utility or a gas plant would name its own objects and its own doors. What it keeps is the invariant core: adapters as the one entry path, a named person as the third check, a watch-only period before any refusal is enforced, and a record that outlives the software it watches. The layers above the object model, from services to surfaces, travel the least, because every operation already has a morning question, an approval queue and an outside integrator.

PART II · CHAPTER 5

## Sixteen Objects Turn Plant Data Into One Argument

Wellfields, header houses, wells, controllers, setpoints, sessions, command attempts and records, joined by typed links, let one query reach from a refused command back to the excursion status of the ring around it.

Chapter 4 showed the stack with the object model in its middle layer. This chapter opens that layer and lists what it holds, object by object and link by link.

### 5.1  The Sixteen Objects and Their Links

The objects come in six kinds. Sites: the wellfield, carrying its header houses, its injection and recovery wells, its bleed setpoint, its flow balance and its excursion status. Assets: the header house, the injection or recovery well, the monitoring well, the elution and precipitation circuit, the dryer, the pump and the controller. Measures: the setpoint, with its approved band, its current value and its change record. Events: the remote session and the command attempt, each carrying who, what, which door and the outcome of every check. Actors: the person or vendor account, with the systems it may connect to and who may reopen it. Records: the backup, the work order, the shift log entry and the write-once attempt record that survives a restore. Figure 4 draws all sixteen with their typed links. The links are what a document store cannot hold: a query that starts at a refused command attempt walks to the remote session it arrived in, to the account that opened the session, to the controller the command targeted, to the header house that controller lives in, to the wellfield it serves and to the monitoring wells ringing that wellfield with their excursion status, all in one traversal. The pump object carries its drift flag and its open work orders on the same spine, which is where deteriorated equipment becomes visible before it becomes a regulator's finding; penalties have followed operators precisely where that join was absent (CSB 2012; Aberdeenlive 2025). Table 8 records each object with the system it is anchored in and its typed links.

![Figure 4. The sixteen objects of the model and the typed links that let a query reach across them.](figures/figure_04.png)

Figure 4. The sixteen objects of the model and the typed links that let a query reach across them.

Table 8 · The Object Model

| Object | Anchored in | Typed links |
| --- | --- | --- |
| Wellfield | Wellfield records database (environmental team) | contains: Header House; meters: Injection or Recovery Well; feeds: Elution Circuit |
| Header House | Plant and wellfield control system | runs on: Controller; gathers: Injection or Recovery Well |
| Injection or Recovery Well | Data historian | no typed link recorded |
| Monitoring Well | Wellfield records database (environmental team) | rings: Wellfield |
| Elution Circuit | Plant and wellfield control system | no typed link recorded |
| Dryer | Plant and wellfield control system | holds: Setpoint |
| Pump | Maintenance system | serves: Header House |
| Controller | Asset and account register (spreadsheet) | snapshots to: Backup |
| Setpoint | Plant and wellfield control system | no typed link recorded |
| Remote Session | Firewall and integrator remote desktop tool logs | authenticated as: Person or Vendor Account |
| Person or Vendor Account | Asset and account register (spreadsheet) | no typed link recorded |
| Command Attempt | Write-once record (new, part of this build) | issued in: Remote Session; targets: Controller |
| Backup | Asset and account register (spreadsheet) | no typed link recorded |
| Work Order | Maintenance system | raised by: Person or Vendor Account |
| Shift Log Entry | Operator shift log | written by: Person or Vendor Account |
| Write-once Record | Write-once record (new, part of this build) | no typed link recorded |

### 5.2  Where the Human Loop Lives and How It Is Hosted

Every decision lands with a named person. The shift operator on duty approves held commands and header house restarts, the plant superintendent and the wellfield manager approve logic downloads and setpoint moves outside their bands, the radiation safety officer owns the excursion watch, and the general manager approves any closed vendor account being reopened. Identity runs on site through Keycloak 26.8, so an account at a door is a person rather than a shared login. On residency, everything sits on the operator's own plant hardware in the plant equipment room, with no dependence on any link outside the plant network; the one path outward is a one-way transfer through the diode class, so nothing reads back in. On write paths, the platform writes in exactly three places: shift log entries, work orders in the maintenance system and the write-once record; it never writes toward a controller or a setpoint, and the maintenance system and the shift log remain the systems of record for what lands in them.

### 5.3  One Object in Its Recorded Form

One object shows the shape of all sixteen: the wellfield, in its recorded form below, carries its identifier, label and kind, its anchor, its properties and its typed links to the header houses, the wells and the elution circuit. The command attempt, the object the whole defense turns on, is recorded the same way, from who asked and through which door to all three check findings and the reason it was stopped.

```
{ "id": "wellfield", "label": "Wellfield", "kind": "site", "anchored_in": "Wellfield records database (environmental team)", "properties": [ "Wellfield name", "Header houses", "Injection and recovery well count", "Bleed setpoint (gpm)", "Flow balance (recovery minus injection)", "Monitoring well ring", "Excursion status" ], "status_vocabulary": [ "In balance", "Out of balance" ], "links": [ { "to": "header-house", "label": "contains" }, { "to": "injection-or-recovery-well", "label": "meters" }, { "to": "elution-circuit", "label": "feeds" } ] }
```

PART II · CHAPTER 6

## Every Source Enters Through an Adapter

Two adapter families, integration and telemetry, bring the eight existing systems and the new write-once record into the model without the platform ever writing toward a controller.

Chapter 5 showed what the object model holds once it is filled. This chapter shows how data reaches it, and why nothing reaches it except through an adapter.

### 6.1  Every Source and Its Provenance

Nine sources feed the model, and Figure 5 maps each to its adapter path. Eight are systems the operation already runs, and their provenance class is operator system of record, read only: the plant and wellfield control system, supplying tags, alarms and setpoints for the plant circuits and all five header houses; the header house and plant controllers, the endpoints every logic download targets; the data historian, the minute-resolution process record; the wellfield records database, owning the monitoring well sampling schedule, findings and excursion status; the remote access logs, the record of the door nobody reads today; the maintenance system, the system of record for work orders; the operator shift log; and the asset and account register spreadsheet, the register of every controller, server, version, backup and account. The ninth source is new and part of this build: the write-once record, provenance class built by this design, written to by the gate and never by the read path, holding every command attempt so that it survives a restore of the systems those commands targeted.

![Figure 5. The eight named systems, the adapter path each one takes, and the object model they all map into.](figures/figure_05.png)

Figure 5. The eight named systems, the adapter path each one takes, and the object model they all map into.

### 6.2  What the Adapter Tier Guarantees

Two families cover every entry path. The integration adapter reads the databases, logs and registers, batching its queries against each system's tolerance. The telemetry adapter reads tags from the control system and the historian over a standard industrial data access class of the OPC UA family, to be confirmed with the controls integrator, and resamples them to the one-minute grid the model works on. The tier guarantees four things. First, direction: no adapter ever writes toward a controller; the read path is the one path. Second, provenance: every object carries the source it came from and the moment it was read. Third, order: the grandmaster clock and Chrony 4.9 put one time base behind every source, so a setpoint change, the session that made it and the alarm that followed compare by timestamp rather than by each system's own clock. Fourth, controlled sync: the register spreadsheet is synchronized on every change, with the spreadsheet remaining the record, so the version checks never rest on a stale copy.

### 6.3  The Event Backbone

NATS Server 2.15 is the backbone between the adapters and the model. Each source publishes to its own stream with per-stream sequence numbers, so ordering within a source survives even when delivery does not. Delivery is at least once, with idempotency keys, so a replayed message creates no duplicate object or work order. Buffering is to disk on the site server: if the object model service is down, the streams accumulate, and when it returns it resumes from its last acknowledged sequence rather than dropping the gap. There is no second site to replicate to, so durability does not come from mirrored brokers; it comes from the write-once record beside the backbone, which holds the copy that outlives a restore of the control-system software, and that is the reason it exists.

PART II · CHAPTER 7

## All Inference Sits in the Plant Equipment Room

With 117 billion parameters at INT4 weighing 58.4 GB against 160 GB of GPU memory on one node, nothing depends on a connection outside the plant network.

Chapter 6 described how every source enters through an adapter, never directly, so by the end of that chapter all eight systems of record flow onto one event backbone inside the plant network. This chapter decides where the compute that reads them lives, sizes the memory that holds it, and states what happens when the link, the power or the update path fails.

### 7.1  Two Tiers in One Room

Every inference tier in this design sits in the plant equipment room, on one site inference server the operator owns. There is no edge tier, because nothing at a header house needs to reason and a field location would demand hazardous-area-rated compute the design has no need to commit. The central tier is gpt-oss-120b, the agentic work surface on which the morning brief, the gate approval queue and the refusal record are built, and its memory arithmetic is the sizing spine of the server. The register files 117 billion parameters, and at INT4, which stores each parameter at 0.5 bytes, that is 58.4 GB of weights; the 1.2 planning factor reserves about 12 GB for the KV cache, the memory a language model holds for the tokens it has already read, and for activations, so the GPUs must hold 70.1 GB in total; one node of two 80 GB GPUs offers 160 GB, which leaves about 102 GB beside the weights for the cache to grow into. The model's own card is consistent with this: the checkpoint is 60.8 GiB, about 65.2 GB of safetensors, with the mixture-of-experts weights in MXFP4 at 4.25 bits and the rest at 16 bit, and a KV cache of about 4.8 GB, so it fits a single 80 GB GPU as published; the design holds it on two so the work surface and the telemetry store never contend for the same card. The second tier runs on CPU beside the server: Chronos-2, the forecaster, about 0.48 GB as published at 32 bit and about 0.24 GB at 16 bit, and nomic-embed-text-v2-moe, the retriever, about 0.95 GB at FP16 with all 475 million parameters resident. Figure 6 sets the two tiers side by side with what runs on each and what crosses the network boundary. Inference placement is where most sovereign AI reference architectures are quietly forfeited, because the moment any answer depends on a connection, ownership of the model becomes a contract claim rather than a physical fact; here it stays physical.

![Figure 6. Where each tier runs, what runs there, and what crosses the boundary: updates inward, nothing outward.](figures/figure_06.png)

Figure 6. Where each tier runs, what runs there, and what crosses the boundary: updates inward, nothing outward.

### 7.2  The Latency Budget

The design carries no millisecond budget, and the reason is structural: the platform never sits in the control loop and never writes toward a controller, so no inference deadline can gate a physical process. Three latencies matter instead. The gate's three checks run while a command is held at a door, and the binding deadline is a human one, because a named person reads the approval queue and answers; the ninety-day watch-only period exists to prove the checks finish well inside that attention. The anomaly watch reads the historian's minute-resolution record, so its budget is the minute, and a forecaster of Chronos-2's size sits well inside it. The morning brief must exist before the shift starts, which is a schedule rather than a latency, and the embedding retrieval that feeds it runs on CPU with no GPU contention to delay it.

### 7.3  Nothing Crosses Outward

Two things cross the network boundary inward and nothing crosses outward: updates arrive one way through a hardware diode class running Lidi 3.0.0, and time arrives from an OCP Time Card grandmaster, a GNSS-synchronized clock with a holdover oscillator that keeps time true when satellite reception is lost. If the outside link fails, nothing degrades, because nothing depends on it: the site keeps serving on current weights and the record keeps recording. If power fails, the UPS class with its clean-shutdown path takes the server and the write-once record down in order rather than corrupting the record, and the gate fails closed, so a held command stays held until a named person performs the documented manual override at the plant. If the update path fails, the offline artifact registry, an offline Harbor install, already holds the images on site, so the system runs on what it has while the backup freshness flags in the register watch the restore-test dates until the diode is mended. One rule governs all three failures: the plant may lose the intelligence, but the intelligence may never become a new way to stop the plant.

PART II · CHAPTER 8

## Three Open-Weight Models the Operator Keeps

Apache-2.0 licenses on United States-origin weights let the integrator and the licensing agency inspect every model the operator holds, and forbid nothing the operator needs to own.

Chapter 7 placed every inference tier in the plant equipment room and sized the two 80 GB GPUs that hold the work surface. This chapter names the three models that occupy those tiers, reads the one license all three carry, and binds them to the equipment they run on.

![Figure 7. The three models, their placement, and the work each one does.](figures/figure_07.png)

Figure 7. The three models, their placement, and the work each one does.

### 8.1  The Work Surface Model

Figure 7 shows the model stack as one column from the retrieval embedding at the bottom to the work surface at the top, each card carrying its size, its precision and its job. At the top sits gpt-oss-120b, the work surface model the operator holds and the one its people act through. The card files 120 billion parameters, with 117 billion counted for sizing, in a mixture-of-experts architecture in which a router activates a subset of expert layers per token; that is why the checkpoint is 60.8 GiB, about 65.2 GB of safetensors, with the expert weights in MXFP4 at 4.25 bits and the remainder at 16 bit, and about 234 GB if expanded to full 16 bit. It runs in MXFP4 on the central tier of the site inference server, on the two-GPU node Chapter 7 sized. Its license is Apache-2.0, and its terms matter more here than its standing: the license grants the rights to use, reproduce and distribute the weights, requires only that notices be retained, grants an express patent license, and forbids nothing the operator needs to do, which is hold the weights on its own hardware, let the controls integrator and the licensing agency inspect them, and copy them into the offline registry through the diode. It was chosen for exactly that combination: United States-origin open weights below the frontier threshold, inspectable by the two outside parties the license regime involves, carrying the surface on which the morning brief, the gate queue and the refusal record live.

### 8.2  Two Small Models Beside It

Chronos-2 does the forecasting the anomaly watch stands on, as zero-shot multivariate forecasting with covariates over the historian's minute-resolution flows and pressures, its residual thresholded for pump drift and column pressure drop. Zero-shot means it forecasts a series it has never seen without a training run, which the no-fine-tuning rule of this design requires: nothing is trained into weights for the operator, so a forecaster that demanded a fit would break the inspectable-weights promise. It is about 0.48 GB as published at 32 bit and about 0.24 GB at 16 bit, Apache-2.0 and Amazon origin, so it holds to the same origin and inspection terms as the work surface while running beside it on the site tier. nomic-embed-text-v2-moe turns the text the system retrieves, the shift logs, the work orders and the license records, into the vectors the retrieval index is built from. It carries 475 million parameters in a mixture-of-experts embedder, all of which must stay resident because every expert can be called to encode, about 0.95 GB at FP16 and about 0.5 GB at 8 bit, with the download itself about 1.9 GB at float32. Its Matryoshka design lets an embedding be truncated to shorten the on-plant index at some cost in precision, and it runs on CPU beside the site server, which suits a 58-person site with no GPU to spare. It is Apache-2.0 from Nomic AI with published training code and data provenance, so the integrator and the licensing agency can inspect not just the weights but where they came from.

### 8.3  The Model and Equipment Register

Table 4 binds every choice in the model stack to the equipment class and the pattern that carries it, so an engineer building from this paper sees the whole register in one place. The register is also the license evidence surface: three models, one license, one inspection path, one hardware ground.

Table 4 · Model and Equipment Register

| The choice | What was picked | Why here |
| --- | --- | --- |
| The work surface model | gpt-oss-120b, 120 billion parameters, MXFP4, Apache-2.0 | United States-origin open weights below the frontier threshold, inspectable by the integrator and the licensing agency, held on the operator's own two-GPU node |
| The forecaster | Chronos-2, about 0.48 GB at FP32, Apache-2.0 | Zero-shot multivariate forecasting over the historian with no training run, so the no-fine-tuning rule holds |
| The retriever | nomic-embed-text-v2-moe, 475 million parameters, Apache-2.0 | CPU-side embedding with Matryoshka truncation and published provenance, keeping the index small on a 58-person site |
| The inference GPU class | Two 80 GB HBM GPUs on one node | 58.4 GB of INT4 weights plus the 1.2 planning factor held inside 160 GB, leaving about 102 GB of cache headroom |
| The one-way update path | Hardware diode class with Lidi 3.0.0 | Updates cross inward and nothing crosses outward, so no answer depends on a connection |
| The site clock | OCP Time Card grandmaster, GNSS with holdover | Every session, command attempt and record shares one ordered time base even when reception is lost |
| The enclosure and power | Rack enclosure and UPS class with a clean-shutdown path | A power cut takes the server and the write-once record down in order instead of corrupting the record |
| The sensing | Historian flows, pressures, bleed, column pressure drop, eluate grade and dryer temperature; monitoring well sampling from wellfield records | The physical world is watched through the historian and the sampling record, so no camera or positioning layer is committed |
| The operating pattern | Ninety days of watch-only before the gate enforces | Every would-be refusal is reviewed by an operator before a single enforced block, which is how the gate earns trust |
| The ground it runs on | The operator's own plant hardware in the plant equipment room, no internet dependence | Ownership of the weights is a physical fact rather than a contract claim |

PART III · CHAPTER 9

## Watch-Only Before Any Gate Enforces

Three phases carrying eighteen items build the living model, shadow the two doors, and turn the gate on only with a rehearsed manual override and a restore drill behind it.

Chapter 8 settled the models and the licenses that let the operator hold their weights. This chapter turns the settled design into a sequence of work: three phases carrying eighteen items, each phase ending at a gate a named person can stop at cheaply, with nothing enforcing until a restore drill has proved the record survives.

### 9.1  Phases, Item Counts and Exit Gates

The rollout carries 18 items across 3 phases, with their workstreams, gates and requirement coverage laid out in Figure 8. Phase 1, one living model, holds 10 items across the three workstreams one living model, run the operation and defend the operation: the ontology foundation layer, agentic memory, the living model built over the eight systems of record, the morning brief, the flow balance watch, the excursion watch, the pump drift watch, and the first reading of the remote access logs. Its exit gate is that the system reads the remote access logs nobody reads today: until the model has read the door the November 2026 attack shape used, nothing else in the plan is trusted. Phase 2, watch-only at the doors, holds 4 items in the defend-the-operation workstream: the three-check gate built at the two doors, command matching against equipment state and register versions, and the doors hardened with named accounts and recorded sessions. Its exit gate is that the gate holds and refuses in watch-only, with every would-be block recorded and reviewed. Phase 3, enforcing and restore drill, holds 4 items across defend the operation and evidence and license: the gate turned on to enforcing with a rehearsed manual override, the refusal record shown first after a restore, and the OT cyber tabletop and disconnect drill run. Requirement coverage closes at 4 of 4 covered, none partial, none gap: the living model, the defense by the same model, compute on the operator's own plant hardware with no internet dependence, and the watch-only start are each carried by named items.

![Figure 8. The three phases and their gates, and coverage of the 4 requirements across them.](figures/figure_08.png)

Figure 8. The three phases and their gates, and coverage of the 4 requirements across them.

### 9.2  What the Rollout Measures

The rollout measures against stated budgets rather than open-ended watchfulness. Each operator carries an alarm budget per shift, and signals that would fire as separate alarms are bundled into the morning brief instead. During watch-only, every would-be block is reviewed by an operator before a single enforced block exists, and the false-refusal budget is the number the thresholds are tuned against. Pump drift residuals are measured against work-order outcomes, because an investigation record of deteriorated equipment failing before anyone acted is the cost of drift left unflagged (Aberdeenlive 2025), and the chemical safety board lists mechanical integrity failures among its recurring investigations (CSB 2012). Backup freshness flags, version mismatches and the share of remote sessions reviewed are counted, and each baseline acceptance is recorded against the named person who accepted it.

### 9.3  Failure Modes

Table 5 states what fails and what the design does about it, drawn from the risk register the design carries.

Table 5 · Failure Modes

| What fails | What the design does |
| --- | --- |
| The integrator's remote access connection is the standing door the cited attack shape used, and a shared vendor account defeats the named-person check | Individual named accounts per person on the plant network, brokered and recorded sessions at the door, and the model as the first reader of logs nobody reads today |
| Once the gate enforces, its availability becomes production-critical: a held command with no rehearsed override is a new way to stop the plant | Fail-closed hold with a documented manual override performed at the plant by a named person, an OT cyber tabletop before go-live and a tested disconnect drill |
| Watch-only false refusals destroy trust in the first week of enforcing | Every would-be block reviewed by an operator during watch-only, and thresholds tuned against a stated false-refusal budget |
| Baselining on a compromised or abnormal plant teaches the model that the anomaly is normal | Baselines captured on a known-good plant with the accepting person recorded, repeated after every authorized change, with the logic version comparison as an independent check the baseline cannot absorb |
| The asset and account register drifts from reality, and with it every version check and backup flag | Controlled sync into the model on every change with the spreadsheet remaining the record, and version-mismatch refusals surfacing drift fast |
| Twelve operators across two shifts with no security staff cannot absorb an unbounded alarm stream | A stated alarm budget per operator per shift, signals bundled into the morning brief, and an annual review of alarms that fired without a finding |

### 9.4  Lessons

**Shadow the gate before anyone trusts it.** An enforcing gate that blocks legitimate integrator work in its first week loses the operators who must defend it, so the watch-only record with every would-be block reviewed is not a cautiousness, it is the mechanism by which the thresholds earn the right to enforce.

**The gate's own failure mode is coupling, not compromise.** A held command with no rehearsed manual override is a new way to stop the plant, so the override is documented, rehearsed at the plant by a named person, and exercised in the disconnect drill before the gate ever enforces.

**A baseline is a decision, not a capture.** Whatever plant state the baseline is taken on becomes what the model calls normal, so baselines are taken on a known-good plant, the person who accepted them is recorded, and the register's logic version comparison stands outside the baseline as a check it cannot absorb.

**Unread alarms are worse than none.** Twelve operators across two shifts cannot absorb an unbounded stream, so the alarm budget, the bundled brief and the annual review of alarms that fired without a finding are load-bearing parts of the design, not conveniences.

### 9.5  What Is Still Open

Two questions remain open. Who buys the site server against the operator's stated own-hardware requirement decides whether the plant-room server class is a purchase by the operation or a reuse of what it already holds, and settling it fixes who holds the maintenance and the clean-shutdown path. The exact industrial data access class for the read path, to be confirmed with the controls integrator, decides the integration adapter's shape, and settling it fixes the adapter tier's work in Phase 1. The length of the watch-only record before enforcing is settled against the false-refusal record itself rather than assumed, and settling it decides when the Phase 3 gate can be trusted to enforce.

PART III · CHAPTER 10

## The Intelligence Stays with the Operation

The object model, the weights, the decision record and the boundary all belong to the operator and its 58 people, not to any vendor that served them.

Chapter 9 carried the design to an enforcing gate with a rehearsed override and a restore drill behind it. This chapter settles who holds what the design builds, because an operation that produces its own defense should not hand the intelligence that produced it to whoever served them.

### 10.1  What the Operator Holds

The object model belongs to the operator. Its 16 objects are anchored in the operator's own eight systems of record, from the control system's tags to the wellfield records the environmental team keeps, so the model is a projection the operator can export, re-host or hand to a successor integrator without asking any vendor's permission. The weights belong to the operator as artifacts it holds on its own plant hardware, published under Apache-2.0 licenses whose terms trigger nothing by inspection, use or modification; and because the design trains, fine-tunes and distills nothing into weights, there are no fine-tunes to own or lose, and the system's improvement lives in memory and precedent the operator reads and can delete. The decision record belongs to the operator: every command attempt with its three check outcomes, every approval by a named person, every refusal and every post-restore first screen sits in the write-once store that survives a restore, and that record is the operator's evidence for its license and for any investigation that follows an incident. The boundary belongs to the operator: the plant network, the two doors, the diode class beside the write-once path and the fail-closed gate are its perimeter, held on its own hardware with no path in for any party that served the build.

### 10.2  The Offer Behind the Design

CodeNinja designed this system on Praxis, its platform for designing physical AI systems, and each element of it maps to a product in that offer: the forecasting of physical behavior, from the flow balance and pump drift watch over the historian's minute-resolution record to the monitoring well excursion watch, is Adaptive Operations; the ranking and reconciliation a named person decides, above all the three-check gate's approval queue where the shift operator, the plant superintendent, the wellfield manager, the radiation safety officer and the general manager each approve, is Decision Systems; the 16-object model over the eight systems of record is Hyper Ontology; the surface on which the operator's own people act, the morning brief, the gate queue and the refusal record, is Hyper Pragma; and the whole of it running on the operator's own hardware, on United States-origin open weights the integrator and licensing agency can inspect, with no internet dependence, is Sovereign Infrastructure. The design is the shape of what CodeNinja builds; the intelligence inside it stays with the in situ recovery uranium operation in the United States that produced it.

PART IV · CONCLUSION

## The Model That Runs the Wellfields Is the Model That Defends Them

One object model of sixteen objects, joined over nine sources by two adapter families, carries both halves of the ask: it runs the operation by giving the shift operator a morning brief, watching the flow balance, the monitoring well ring and pump drift, and raising work orders in the maintenance system of record; and it defends the operation by holding every outside command at the two doors the operation already uses until it passes three checks, writing every attempt to a write-once record that survives a restore and is the first screen the operator sees. Everything runs on the operator's own plant hardware, on United States-origin open weights under licenses the integrator and the licensing agency can inspect, in watch-only mode for the first ninety days and enforcing after that, with a rehearsed manual override.

The same shape travels to any operation whose control layer sits between a small staff and local logic controllers: keep the systems of record in place and project them into one model, put every inference on the site's own hardware with the memory arithmetic done in the open, hold commands at the doors the operation already has rather than building new ones, capture the baseline on a known-good plant and repeat it after every authorized change, and let the model be the first reader of the logs nobody reads today. What changes from site to site is the object inventory, the approved bands and the alarm budget; what does not change is that the intelligence stays with the operation that produced it.

PART IV · CHAPTER 11

## How Praxis Contextualized and Reasoned This Design

Every choice in this paper traces to recorded reading through eight lenses, and this chapter lets a reader follow any of it back to what justified it.

Chapter 10 settled where the intelligence stays. This chapter opens the record of how the design was reasoned, so a reader can trace any choice in the paper back to what justified it. Every design in the Vertical-Driven Architectures series is produced on Praxis, the design team platform for designing physical AI systems, and this chapter lets a reader follow the reasoning: what was read, what each lens could see, what was adopted and what was set aside. Figure 9 shows the whole path from the ask to the equipment classes.

### 11.1  Contextualizing the Ask

The ask, as the operator stated it, was to run the wellfields and the plant on one living model and then defend them with the same model, for an in situ recovery uranium operation running one plant, five header houses and several hundred injection and recovery wells under one state uranium recovery license, with 58 people and no security staff. Praxis assigned the family to physical AI, the design is filed under mining in the United States, and Praxis held the design to the operator's own constraints: none of the eight systems of record may be replaced, nothing may depend on a connection outside the plant network, and the system never sits in the control loop. Praxis read the recorded ask and the operator's stated scenario, the stack cards for every layer from event streaming to time synchronization, the verified model register for the three models, the equipment class register for the plant-room server, the diode, the grandmaster and the enclosure, the phase and gate plan, and the risk register.

![Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.](figures/figure_09.png)

Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.

### 11.2  The Lenses

Table 6 records what each of the eight lenses could see, what it cited and what it contributed to the design. A lens that returned nothing is shown as a gap in its citation column.

Table 6 · The Lenses and What They Contributed

| Lens | Could see | Cited | What it contributed |
| --- | --- | --- | --- |
| First principles | no corpus shelf | 3 | The mining and industrial control briefs grounded the historian-first pattern (ground every model in the historian rather than raw tag names) and the ontology as write layer: a detection that raises no work order changes nothing. |
| Case studies | the case study shelf | 5 | Published advisories and studies on valid account abuse at remote access doors, behavioral anomaly detection on control networks and anomaly threshold false positives set the gate's checks and its false-refusal budget. |
| Tooling and recency | the tooling and recency shelf | 6 | NIST SP 800-82r3 Appendix E mapped every tool class in the stack to a heading and a zone: passive scanning by default, a unidirectional gateway for one-way flow, centralized logging above control zones, backup and immutable records. |
| Hardware and equipment | the hardware and equipment shelf | 4 | The one-way transfer layer stands on the diode entry (hardware-enforced direction, Lidi 3.0.0 with forward error correction); the GNSS grandmaster with holdover gives one clock; the 80 GB HBM class fixes the two-GPU node. |
| Rules and regulations | the rules and regulations shelf | 0 | No regulatory entry in the corpus covers the United States for this workload; the regulatory reasoning here is model derived, and a local counsel review is an open question. |
| Approach | the approach shelf | 3 | Shadow mode before control is the operator's own watch-only start for the first ninety days: the paired record of what the gate would have done against what happened is the evidence for promotion to enforcing. |
| History | the history shelf | 1 | A 2021 United States fuel pipeline ransomware shutdown is the lesson in coupling: the pipeline stopped although its control networks were never directly hit, because its operator could not trust the layer between the people and the process. |
| Domain fusion | no corpus shelf | 2 | Fused, not bolted: the ontology's write-layer rule from the sector brief is fused with the system of context's systems-of-record-below invariant into the operator's own constraint that none of the eight systems is replaced. |

### 11.3  Patterns Adopted and Set Aside

Four patterns were adopted. One object model as a projection over the systems of record, never a migration, because the operator's constraint that each system stays the record of its own data is what makes the model exportable. The three-check gate placed at the two doors the operation already uses, because the November 2026 shape showed that the layer between people and controllers is the attacked layer and that new perimeters do not cover it. Watch-only before enforcing, because an enforcing gate that blocks legitimate work destroys the trust it needs. A write-once record that survives a restore, because a backup returns the software but not what should have been learned. Set aside were agents writing toward the controllers, since the platform never sits in the control loop; any fine-tuning or distillation into weights, since trained weights would break the inspectable-open-weights promise to the integrator and the licensing agency; and perimeter hardening as the primary defense, since the doors already exist and the register already records them.

### 11.4  Where the Reasoning Lands

The reasoning lands on four equipment classes: the 80 GB HBM GPU class, with one node of two GPUs holding the work surface model's weights at MXFP4 with room for KV cache and activations; the one-way transfer class beside the write-once store; the PTP grandmaster with GNSS and holdover, keeping the historian, the gate and the record on one clock; and the rugged enclosure, mounting and UPS class with its clean-shutdown path in the plant equipment room. Everything shown in this chapter was recorded reading: the lenses read what they cite, and nothing in the design is inferred beyond it.

Appendix A

## What the Operation's Own Inference GPUs Cost Over Three Years

The paper is written for an in situ recovery uranium mine in the United States, with every model running on the operator's own plant hardware in the plant equipment room, inside the plant network and with no dependence on an internet connection (chapter 1, section 1.3; chapter 3, section 3.4; chapter 7). This appendix therefore prices for the United States, with the national average industrial and commercial electricity prices for power and the AWS US East (N. Virginia) region, us-east-1, as the rental reference. The design has one GPU hardware line: "Two 80 GB HBM GPUs on one node" (Table 4, "The inference GPU class"), serving gpt-oss-120b on vLLM, with Chronos-2 and nomic-embed-text-v2-moe running on CPU beside the server (chapter 7, section 7.1). There is no edge tier and no compute in the field. The paper sizes the two cards, not the server around them, and gives no power figure, so this appendix prices the two cards with support and their maximum power draw and leaves the host chassis out rather than guess one. The cards are priced two ways: owned, from a published reseller price with support and power added, and rented, from the AWS price files for us-east-1, on demand and on the two three year all upfront plans. Every input is dated and cited, and the arithmetic is shown.

### A.1 The Answer

Owning the two cards for three years costs **about 73,800 US dollars**, inside a range of 70,500 to 78,500. Renting the same two 80 GB GPUs around the clock costs **about 136,000 dollars** on the deepest three year commitment (an AWS EC2 Instance Savings Plan, all upfront, for two p5.4xlarge instances in US East (N. Virginia)), **about 241,000 dollars** on the three year Compute Savings Plan, all upfront, and **about 361,600 dollars** on demand. Against the deepest commitment, ownership of the cards costs **a little over half** (73,805 / 135,966 = 0.54, and 0.52 to 0.58 across the range); against on demand, about a fifth (73,805 / 361,613 = 0.20). The rented instances include their host servers and the owned line does not, so these ratios favour ownership by the price of one host server, which the paper does not size. Renting is a price reference only: every rented option would carry the historian, the remote access logs and the write-once record of every command attempt outside the plant network and onto an internet connection, which the operator's own rule rules out (chapter 3, section 3.4; Table 2, "Inference placement"; Table 4, "The ground it runs on"). All three models carry Apache-2.0 (chapter 8; Table 4), so there is no license line.

### A.2 What the Hardware Would Cost

| Option | Basis | Three year cost (USD) |
| --- | --- | --- |
| Owned, in the plant equipment room | Two H100 80 GB PCIe cards with support and power, host server excluded, broken out below | 70,500 to 78,500, typical 73,800 |
| AWS, US East (N. Virginia), on demand | Two p5.4xlarge, each one H100 with 80 GB of HBM3 (AWS 2026c), at 6.88 dollars an hour each (AWS 2026b), 52,560 instance hours; outside the plant network | 361,613 |
| AWS, US East (N. Virginia), three year Compute Savings Plan, all upfront | Two p5.4xlarge at 4.58483 dollars an hour each (AWS 2026a), 52,560 instance hours; outside the plant network | 240,979 |
| AWS, US East (N. Virginia), three year EC2 Instance Savings Plan, all upfront | Two p5.4xlarge at 2.58688 dollars an hour each, the deepest three year plan for this instance in the region (AWS 2026a), 52,560 instance hours; outside the plant network | 135,966 |

The purchase option priced as the rental reference is the three year EC2 Instance Savings Plan, all upfront, the lowest three year rate the us-east-1 file lists for p5.4xlarge: the partial upfront and no upfront three year Instance plans list 2.752 and 2.97216 dollars an hour (144,645 and 156,217 for two instances over three years) (AWS 2026a). Two single GPU instances are priced because the paper's node holds two cards; an eight GPU p5.48xlarge would rent six cards the design does not use. Egress, storage, the network link to the region and the operating system's own support are excluded, and the all upfront plans are paid in full on day one, so every rented figure is a floor.

The owned line, item by item:

| Line | Basis | Three year cost (USD) |
| --- | --- | --- |
| Cards | Two Supermicro GPU-NVH100-80, NVIDIA H100 80 GB HBM3 PCIe 5.0 card (NVIDIA part 900-21010-0000-000), 350 W each, listed at 27,295.40 dollars each and marked out of stock (Supermicro 2026) | 54,591 |
| Support | 8 to 12 percent of hardware value a year (Introl 2026), 10 percent typical, over three years | 13,102 to 19,653, typical 16,377 |
| Power | 2 x 350 W (Supermicro 2026) x 26,280 hours = 18,396 kWh, times a power usage effectiveness of 1.6 (above the 1.54 industry average, Uptime Institute 2025) = 29,434 kWh, at the United States average industrial price of 9.64 cents per kWh or the average commercial price of 14.47 cents per kWh, August 2026 (EIA 2026) | 2,837 to 4,259, typical 2,837 |
| **Total** | Low: 8 percent support, industrial price. High: 12 percent, commercial price. Typical: 10 percent, industrial price, because the plant equipment room sits on the operation's own supply, which a uranium processing plant buys as an industrial load, though the paper names no state and no tariff | **70,530 to 78,503, typical 73,805** |

The power line is a ceiling: it takes both cards' maximum draw around the clock, while the anomaly watch runs on the minute and the morning brief on a schedule (chapter 7, section 7.2), so the cards will rarely hold full draw. It uses national average prices because the paper names no state; the operation's own tariff will differ. The card price is the one read on 15 December 2026, when the reseller listed the card out of stock; a re-read on 17 December 2026 was refused by the store, a written quote will differ, and the price is before sales tax, freight and installation.

Why this hardware: the paper's sizing line is explicit: 117 billion parameters at INT4, "which stores each parameter at 0.5 bytes, that is 58.4 GB of weights", and with the 1.2 planning factor "the GPUs must hold 70.1 GB in total; one node of two 80 GB GPUs offers 160 GB" (chapter 7, section 7.1), and Table 4 fixes "Two 80 GB HBM GPUs on one node". One H100 at 80 GB is that card class, as Supermicro's PCIe listing and as p5.4xlarge, whose one H100 carries the same 80 GB (AWS 2026c). The paper notes the model fits one card as published and holds it on two so the work surface and the telemetry store never contend for the same card (chapter 7, section 7.1); a one card build would roughly halve the owned line, and it is not priced here because it is not the design.

### A.3 What the Price Does Not Include

- **Export control, which is not a line here.** The cards are bought and run inside the United States, and the paper makes no export claim; nothing is priced or asserted for it.
- **The host server for the cards**, which the paper calls the site inference server without sizing a chassis, processor, memory or storage (chapter 7, section 7.1; Table 4). The rented instances include their own.
- **The hardware data diode, the OCP Time Card grandmaster, the rack enclosure and the UPS**, which the paper names by class (Table 4, "The one-way update path", "The site clock", "The enclosure and power") but does not size beyond one of each.
- **The servers for the rest of the stack**: NATS Server 2.15, PostgreSQL 18 with pgvector 0.8, InfluxDB 3 Core, Harbor, Keycloak 26.8, Chrony 4.9 and Prometheus, Grafana and Loki are chosen by product but not sized (chapter 4, Table 3 and Table 7).
- **Everything the paper's scope boundary keeps out**: replacing or hosting any of the eight systems of record, writing any command toward a controller, any model training or distillation, and the office network and corporate IT security (Table 2, "Scope boundary"). The eight systems of record and the controllers are the operation's own and carry no line here.
- **People**: the shift operators, the chief operator, the plant superintendent, the wellfield manager, the radiation safety officer and the general manager who approve, override and review, whom every option carries, and the controls integrator's work at the doors.
- **Sales tax, freight and installation** on the hardware, which a written quote settles, and residual value at the end of three years.
- **A closed model token comparison**, which is not printed because the paper states no token volume for the work surface.

### A.4 Sources for This Appendix

- AWS. 2026a. EC2 Instance and Compute Savings Plans price file, region index and us-east-1, version 20261217231500 (published 17 December 2026, 23:15 UTC), as read 18 December 2026; p5.4xlarge, Linux, RunInstances, shared tenancy: 3 year All Upfront p5 EC2 Instance Savings Plan 2.58688, Partial Upfront 2.752, No Upfront 2.97216; 3 year All Upfront Compute Savings Plan 4.58483 dollars an hour. <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/current/region_index.json> and <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/20261217231500/us-east-1/index.json>
- AWS. 2026b. EC2 on demand price data for the AWS pricing page, Linux, shared tenancy, US East (N. Virginia), published 17 December 2026, 23:15 UTC, as read 18 December 2026; p5.4xlarge 6.88 dollars an hour, 16 vCPU, 256 GiB of memory. <https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia>)/Linux/index.json
- AWS. 2026c. Amazon EC2 P5 instances, p5.4xlarge, one NVIDIA H100 GPU with 80 GB of HBM3, as read 15 December 2026 for the ep78 appendices and not re-read. <https://aws.amazon.com/ec2/instance-types/p5/>
- EIA. 2026. Electric Power Monthly, Table 5.6.A, Average Price of Electricity to Ultimate Customers by End-Use Sector, August 2026 data, U.S. Total: commercial 14.47 and industrial 9.64 cents per kWh, as read 8 November 2026 for the ep40 appendices and not re-read. <https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a>
- Introl. 2026. GPU infrastructure TCO model, "Vendor support agreements typically cost 8-12% of hardware value annually", as read 2 November 2026 for the ep34 appendices. <https://introl.com/blog/gpu-infrastructure-tco-model-5-year-enterprise-ai-deployment>
- Supermicro. 2026. Supermicro NVIDIA H100 PCIe Gen 5.0 x16 Graphics Card, GPU-NVH100-80, NVIDIA part 900-21010-0000-000, 80 GB HBM3, 350 W TDP, listed at 27,295.40 dollars, out of stock, as read 15 December 2026; a re-read on 17 December 2026 was refused by the store. <https://store.supermicro.com/us_en/supermicro-nvidia-h100-pcie-gen-5-0-x16-graphics-card-gpu-nvh100-80.html>
- Uptime Institute. 2025. Global Data Center Survey 2025, average annual PUE of 1.54, as read 2 November 2026 for the ep34 appendices. <https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025>

SOURCES

## Source Register

CSB. 2012. CSB investigations involving inadequate mechanical integrity programs CSB. <https://www.csb.gov/recommendations/csb-investigations-mechanical-integrity/>

Aberdeenlive. 2025. Shell fined £560,000 after deteriorated oil rig equipment led to 'potentially catastrophic' risk Aberdeen Live. <https://www.aberdeenlive.news/news/aberdeen-news/shell-fined-560000-after-deteriorated-10675650>

BC-ER. 2023. Compliance Assurance Protocol Integrity Management Program for Pipelines. <https://www.bc-er.ca/files/operations-documentation/Integrity-Management-Program-Compliance-Assurance/Pipeline-IMPs-Documentation/Pipelines-IMP-Compliance-Assurance-Protocol.pdf>

---

### About CodeNinja

CodeNinja is a Middle Eastern American artificial intelligence lab and system of context company. It builds sovereign self-improving systems that organizations own, run inside their own boundary and improve with every decision they make.

[codeatoms.ai](https://codeatoms.ai)
