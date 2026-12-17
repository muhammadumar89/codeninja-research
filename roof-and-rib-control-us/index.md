# Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States

Canonical: https://codeatoms.ai/roof-and-rib-control-us/
PDF: https://codeatoms.ai/roof-and-rib-control-us/paper/roof-and-rib-control-us.pdf
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai), a fully owned subsidiary of CodeNinja

VERTICAL-DRIVEN ARCHITECTURES · MINING · DESIGNED WITH PRAXIS · DECEMBER 2026

# Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States

Roof and Rib Control: One Living Model That Ties Every Hazard an Examiner Finds at the Face to the Place It Stands and the Machine About to Cut There

Muhammad Umar, Cofounder, CodeNinja

For the leaders accountable for mining operations, their supervisors, and the data and platform engineers who would build and run it.

---

Vertical-Driven Architectures is a CodeNinja series of system designs. Every design in the series is driven by a real-world problem and scenario in a single industry, and every one is designed on Praxis, CodeNinja's platform for designing physical AI systems. Operations are described by class, never by name.

At a glance

## Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States

**What this is.** An open reference architecture for system design in physical AI, built for an underground bituminous coal mine in the United States with one portal, three continuous miner sections, about 210 people on three shifts, nine certified examiners and no data staff, where owning the one inference GPU that runs it costs about 36,900 US dollars over three years. Before a machine advances in a working place, the design answers whether every hazard a certified examiner found there has been scaled, supported or dangered off, and by whom, by joining the examination books, the machine data feeds, the roof control plan and the weekly survey into one record, and it raises an advisory hold on the foremen's screens the moment a continuous miner begins a cut under an open hazard. The models run entirely on the mine's own hardware at the mine office, under the federal examination rules (30 CFR 75.360 among them), district approval of the roof control plan and state mine safety oversight. It is written for the leaders accountable for mining operations, their supervisors, and the data and platform engineers who would build and run it. This is an illustrative scenario: the operator is described by class, never by name.

**The answer in numbers.**

| Part | The design |
| --- | --- |
| Sources | Eight sources read in place through two adapter families (integration adapters for the live feeds, a file and document adapter for the daily scans): the mine monitoring system, the machine data feeds from the three continuous miners and three roof bolters with their proximity detection logs, the examination books, the roof control plan documents, the mine mapping system's weekly survey, the maintenance system and the shift reports, plus the safety office documents the plan change gate reads; every source is read only, and no camera or new sensor goes underground |
| Object model | 16 typed objects with 12 typed links, from the section and working place through the examination, roof hazard, shift report, work order and roof control plan provision to the certified examiner, section foreman, mine foreman, safety director and ground control engineer, and the continuous miner, roof bolter, cut cycle and bolting cycle; each anchored in exactly one system of record, published as JSON for reuse |
| Models | Two open weight models, self hosted on one card: gpt-oss-120b (117B parameters, MXFP4, Apache-2.0, United States origin) as the work surface and for ontology maintenance; Granite Docling V2 500M (IBM Granite open license with Apache-2.0 terms) parsing the scanned books and plan revisions, every parse held for a named person's verification; the hold rule is a lookup with no model call in its path; nothing is trained, fine tuned or distilled |
| Compute | One inference tier at the mine office, on the mine's own hardware with no dependence on an internet connection: one 80 GB HBM class GPU on one server holding gpt-oss-120b's 58.4 GB of INT4 weights (70.1 GB with the 1.2 planning factor) and the document parser; a second 80 GB class card is the concurrency path; nothing is placed underground |
| Rollout | Three phases carrying 19 scope items (7, 9 and 3), each earned at a gate, never a date: one section prototype, whose gate is the seven systems bound as read projections; three sections live, whose gate is the false hold budget met per section per shift and the retention period and record form settled with the district; full model and governance, whose gate is the mine's own roles running the server, its backups and its updates; 2 of 2 requirements covered |
| Three-year cost | About 36,900 US dollars to own the one 80 GB card for three years (a range of 35,300 to 39,300: card, support and power at national average prices, host server excluded), against about 68,000 to rent the same GPU on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs a little over half of it, and about 180,800 on demand, against which it costs about a fifth; the rented instance includes a host server the owned line leaves out. Renting is a price reference only, because every rented option would put the examination records and machine feeds outside the mine's network (Appendix A) |
| Human control | Holds are advisory on the section and mine foremen's screens, never in a machine's control path; a hold is released by the section foreman with a reason, a dangered off advance is approved by the mine foreman, a plan provision changes only through the safety director and the district; holds run in shadow against a false hold budget before anyone trusts them; the paper examination book stays the record; a stopped model is itself an alarm; and switched off, the mine runs exactly as it does today |

**Reuse it.** The object model, the model register and the figures are free to reuse under CC BY 4.0. Cite as <https://codeatoms.ai/roof-and-rib-control-us/.>

**Made with.** Reasoned on [CodeNinja Praxis](<https://codeatoms.ai/praxis/>), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](<https://codeatoms.ai/hyper-ontology/>), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show roof-and-rib-control-us`. Both are in beta; access by request.

ABSTRACT

## The Answer Already Exists in the Systems the Operation Runs

[Sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) start from a question an operation cannot answer, and this one belongs to an underground coal mine in the United States: before a machine advances in a working place, has every hazard a certified examiner found there been scaled, supported or dangered off, and by whom?

The design reads 8 source systems through 2 adapter families into one object model of 16 objects, runs 6 services over it and opens 6 surfaces to the people who decide, with 2 models placed where the data is. One living model over the mine's seven existing systems ties every hazard an examiner finds at the face to the place it stands and the machine about to cut there, raising an advisory hold on the section and mine foremen's screens the moment a continuous miner begins a cut under an open hazard or a mis-patterned bolting cycle, with every correction, release and dangered-off approval recorded against a named person. It runs entirely on the mine's own hardware at the mine office on United States-origin open weights, replaces nothing, adds no underground sensors, and never sits in a machine's control path: if it is switched off, the mine runs exactly as it does today.

The paper covers the operation and the problem its systems cannot answer, the constraints, the stack, the object model, ingestion, inference placement, the models and their licenses, the rollout and its proof, ownership, and finally how Praxis contextualized and reasoned the design.

---

![Figure 1. Roof and rib control on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.](figures/figure_01.png)

Figure 1. Roof and rib control on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.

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
| 5 | [Sixteen Objects Turn Operational Data Into One Argument](#ch5) | FDE |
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

The abstract described a living model that raises an advisory hold the moment a continuous miner begins a cut under an open hazard, with every correction and release recorded against a named person. This chapter states the question behind that promise, what it costs the industry when no system can answer it, and the operation that has to live with the answer on every shift.

### 1.1  The Question, the Data It Requires and the Rules It Must Satisfy

Physical AI in mining is judged at the working face, in the interval between an examination and the cut that follows it. The question that decides whether physical AI in mining belongs at this operation is narrow: before a machine advances in a working place, has every hazard a certified examiner found there been scaled, supported or dangered off, and by whom? Answering it takes five facts that live in five different records: the hazard itself, with its kind, place, examiner and time, written in the preshift and on-shift examination books; the working place it stands in, fixed by the weekly survey; the machine's position and cut cycle, logged by the machine data feeds and the proximity detection system each miner carries; the support rule that applied, set by the roof control plan; and the record of who corrected the hazard and when. The rules are fixed alongside the facts. The federal mine safety agency's examination rules, 30 CFR 75.360 among them, require certified examiners to examine working places before and during shifts and to record hazards, corrective actions and signatures; the roof control plan and every revision to it must carry district approval before its patterns bind; and state mine safety oversight applies beside the federal regime, with record retention attached to the books themselves. A system that answers the question must satisfy all three regimes while replacing none of the records they attach to.

### 1.2  The Documented Cost of the Question Going Unanswered

The industry has counted what ground that was not controlled in time costs. US government safety researchers counted 1,004 mining occupational fatalities from 2000 to 2020, and fall of ground ranks among the top accident classes alongside powered haulage and machinery (CDC 2020). Strata instability remains, in a national regulator's words, a major factor in mine collapse and a serious hazard in underground mines and tunnels (GOVT n.d.). The same duty is enforced with money as well as words: one state safety authority cited two employers $212,500 after a fatal tunnel collapse (CA 2026), under rules that require every underground working place to be kept securely supported by rock bolts or other methods (CA n.d.). None of this cost comes from missing data, because every fatality of this class was preceded by an examination regime that found and recorded hazards. The cost is paid because the record that holds the hazard and the machine that moves under it are never joined.

### 1.3  The Operation as a Scenario

The operator runs an underground bituminous coal mine in the United States with one portal, three continuous miner sections and about 210 people on three shifts. Each section runs a continuous mining machine, a roof bolting machine, two shuttle cars and a section foreman who is a certified examiner, and nine certified examiners cover the sections and the outby areas between them. Above them sit a mine foreman, a safety director, a ground control engineer shared with a sister mine, a maintenance superintendent and a general manager. The roof is sandstone and shale that changes thickness along the seam, so rock brows, cracks and loose ribs are found on most shifts, and the physical environments the system must serve are the working faces, the section houses, the outby areas, the surface control room and the mine office where its compute lives. The mine holds seven named systems of record: a mine monitoring system for methane, carbon monoxide, air velocity and section power; machine data feeds from the miners and bolters; the examination records; the roof control plan documents; a mine mapping system carrying the weekly survey; a maintenance system; and the shift reports. Seven roles are named in the loop besides the general manager, and the places are the three sections with their entries and crosscuts and the outby areas. The binding condition on all of it is stated up front: the mine has no data staff and will not be hiring any, so whatever answers the question must be run by the people already named here.

PART I · CHAPTER 2

## Every System Sees One Slice of the Operation

Each system of record sees its own part of the answer and none sees the whole.

Chapter 1 set out the question. This chapter explains why no system the operation already runs can answer it.

### 2.1  What Each System Sees

Mine monitoring system section power and atmospheric status tell the model a section is live and fed before its hazards and cut cycles are read; the requirement lists it first among the systems the model reads.

Machine data feeds cut and bolting cycles and the proximity detection logs are the trigger half of the hold rule 'When a continuous miner begins a cut cycle in a place that still carries an open hazard'.

Examination records the hazards, corrective actions and examiner signatures are the evidence half of the hold rule and the object the follow-through tracks to a named person.

Roof control plan documents the plan's bolt pattern, cut depth and support rules per condition are what a place's last bolting cycle is checked against, and only district-approved revisions may change them in the model.

Mine mapping system the weekly survey of every entry, crosscut and working place is what machine positions are placed against, and the ground control engineer's roof and rib condition notes ride with it.

Maintenance system agents 'may act alone to... Open a work order on a bolter or a miner', and the work order stays the system of record for that machine's repair.

![Figure 2. Seven systems, each seeing one part of the answer. The question needs all of them in one place at once.](figures/figure_02.png)

Figure 2. Seven systems, each seeing one part of the answer. The question needs all of them in one place at once.

### 2.2  What None of Them See Together

Each holds one slice, and the question needs all of them in one place at once, which today is done by hand at the cadence of whoever has the time.

PART II · CHAPTER 3

## Four Constraints Shape Everything Downstream

The goals, the scoping decisions and the exclusions were fixed before any component was chosen.

Chapter 2 showed the join failure: seven systems, each with one slice, none with the link from a found hazard to the machine about to cut under it. This chapter fixes the goals, the scoping decisions and the exclusions before any component is chosen, because in this industry the goals are hard enough that a component chosen first would bend them.

### 3.1  A Hazard Found Must Reach the Machine Before It Moves

The first goal is the ask in the operator's own words: no machine advances under a hazard an examiner has already found. It is hard in this industry because the hazard is written on paper at the section, the machine logs its cycles in a private feed underground, and the place both refer to is resurveyed weekly, so machine positions drift from the ground between surveys. The join has to survive all three frictions while the shift is running, and it has to resolve to a named person at every step, because the examination rules attach responsibility to signatures, not to systems.

### 3.2  Everything the Model Needs Stays Inside the Boundary

The second goal is sovereignty: the model, its weights and every record it reads stay on the mine's own hardware at the mine office, on the mine's own network, with no dependence on an internet connection. It is hard here because the mine has no other site to lean on and no data staff to hold a perimeter, and because the operator's own rule adds an origin test: the models are open weights of United States origin that the mine's people and its regulator can inspect. The shape this pushes the design toward is the one [sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) share, with systems of record below, one object model above them and applications and agents above that, all inside the boundary, and with artifacts arriving by approved media at install and update time only.

### 3.3  Nothing Is Replaced and No Control Path Is Entered

The third goal is a projection, not a replacement: each of the seven systems stays the system of record for its own data, the model reads and never owns, and the system never sits in a machine's control path, so if it is switched off the mine runs exactly as it does today. It is hard because an advisory hold must still change behavior at the face, and the one channel left is people: the hold has to arrive on the section and mine foremen's screens at the moment the cut begins, with the evidence behind it, or it is decoration.

### 3.4  The Mine's Own People Run It Without a Data Staff

The fourth goal follows from a fact stated up front: the mine has no data staff and will not hire any, so whatever is built must be run, backed up and updated by a mine foreman, a safety director, a maintenance superintendent and the examiners themselves. That rules out anything needing a standing platform team. The design answers with a single server, one database engine, Docker-level operations and a training and handover phase aimed at the named roles.

### 3.5  Scoping Decisions and Their Costs

Three decisions carry most of the shape, and each buys something at a stated cost, recorded in Table 1: binding the seven systems as read-only projections, raising advisory holds on foreman screens only, and keeping the paper examination book as the record the rules attach to.

Table 1 · Scoping Decisions

| Decision | What it buys | What it costs |
| --- | --- | --- |
| Bind the seven systems as read-only projections | Every system of record keeps its own data and its own truth, and the model reads each as it already exports it | One interface per system, built against this mine's own export surfaces, with no shelf connector for a coal mine's monitoring, machine, mapping or examination systems to lean on |
| Raise advisory holds on foreman screens only | Switching the system off leaves the mine running exactly as it does today, so safety never depends on software liveness | A hold changes nothing until a person acts on it, so foreman response and alert quality are part of the design rather than assumptions |
| Keep the paper examination book as the system of record | The rules and the regulator attach to the book they already accept, and the rugged device shortens the path from the face to the model | Every device entry is reconciled against the daily scans, and every mismatch goes to the mine foreman rather than resolving silently |

### 3.6  What the Design Chose Against

Every constraint above excluded alternatives, and Table 2 records the exclusions with their reasons, ending at the boundary of the scope itself, where nothing underground is added, nothing is trained, and the sister mine is held as a question rather than a commitment.

Table 2 · What the Design Chose Against

| Where | What was picked | Instead of, and why |
| --- | --- | --- |
| Compute | One mine-office server with one 80 GB-class inference GPU | Cloud or colocation inference, because the operator's own rule fixes compute on its own hardware with no dependence on an internet connection |
| Work surface model | gpt-oss-120b, 117B parameters, Apache-2.0, United States origin | A larger non-United States open-weight class, because the operator's rule requires open weights of United States origin that its people and its regulator can inspect |
| Document parsing | Granite Docling V2 500M running as open weights on the mine-office GPU | An external document understanding service, because the daily scans of examination books cannot leave the mine's network |
| Examination capture | Rugged examiner entry devices feeding the model, with the paper book retained | An electronic examination record replacing the book, because the book is the record the examination rules and the district already accept |
| Machine interface | Read-only adapters over the machine data feeds | An interlock in the machines' control path, because an advisory hold keeps the failure mode safe: switched off, the mine runs exactly as it does today |
| Out of scope | No new sensors underground, no cameras, no underground compute, no training on the mine's data, the sister mine a question | Camera-based hazard detection, positioning hardware and fine-tuned weights, because the roof control plan governs what goes underground and the system improves by remembering decisions and corrections, not by a training run |

PART II · CHAPTER 4

## One Stack Runs From the Systems of Record to the Surfaces

Systems of record below, one object model in the middle, services and surfaces above.

Chapter 3 fixed the constraints that shape everything downstream: replace nothing, add no sensing underground, leave every decision with a named person, and run on the mine's own hardware at the mine office. This chapter shows the stack those constraints produce, because physical AI in mining is decided less by the model than by the join between machines, records and people. The pattern is simple to state and hard to keep: the mine's systems of record sit below, one object model sits in the middle, and the services and surfaces the foremen touch sit above.

### 4.1  Why the Pattern Fits This Mine

Below the model sit the systems the mine already runs: the mine monitoring system, the machine data feeds from the three continuous miners and three roof bolters, the examination books, the roof control plan documents, the mine mapping system's weekly survey, the maintenance system and the shift reports. The middle is one object model of sixteen objects with typed links between them, the join those systems never made. Above it sit six services, including the living roof model, the holds at the face and the hazard follow-through, and six surfaces, from the section screen to the morning brief, with two models underneath doing the document parsing and the reasoning. The pattern fits because the mine has no data staff: the model is a read projection over the systems of record, so nothing is migrated and no system is replaced, and because the hold is advisory on foremen's screens only, the system never sits in a machine's control path and, switched off, leaves the mine running exactly as it does today. Figure 3 shows the layered stack with the counts per layer. Table 7, printed with this chapter, sets the same stack out layer by layer, naming the component chosen at each layer and the reason for it; its rows are not repeated here.

![Figure 3. The layered stack: 8 sources, 2 adapter families, 16 objects, 6 services and 6 surfaces.](figures/figure_03.png)

Figure 3. The layered stack: 8 sources, 2 adapter families, 16 objects, 6 services and 6 surfaces.

Table 7 · Architecture, Layer by Layer

| Layer | Component | Choice | Why |
| --- | --- | --- | --- |
| Event streaming and messaging | by class, no product named | Product | NATS Server 2.15 |
| The ontology or graph store | by class, no product named | Product | An ontology or graph store, chosen by class |
| Time series and telemetry storage | by class, no product named | Product | PostgreSQL 18 |
| Video ingest, recording and management | by class, no product named | Not needed | No cameras in this design: holds are raised on foreman screens only, and no new sensors go underground beyond what the roof control plan already approves. |
| Edge model serving | by class, no product named | Not needed | All model inference runs on the mine-office server, on the mine's own hardware at the mine office, and no compute goes underground. |
| On site language model serving | by class, no product named | Product | vLLM |
| Object tracking and trajectory forecasting | by class, no product named | Not needed | No cameras and no vision tracking; machine positions come from the proximity detection logs the miners already carry. |
| Edge orchestration of containers | by class, no product named | Product | Docker Engine 29 |
| An air gapped artifact and model registry | by class, no product named | Product | Harbor |
| Labelling and retraining | by class, no product named | Not needed | Under system of context nothing is trained, fine tuned or distilled into weights for this operator: the models are pretrained open weights, and the system improves through its kept memory of decisions and corrections. |
| Time synchronisation across sensors and systems | by class, no product named | Product | Chrony (NTP) with linuxptp |
| Observability of the running system | by class, no product named | Product | Prometheus 3.13 LTS |

### 4.2  The Stack Stage by Stage

Table 3 walks the stack stage by stage, and the platform beneath those stages is deliberately small. Docker Engine 29 hosts every component as containers, so the mine's own people operate at the level of restarting a service, not administering a cluster. Harbor is the air-gapped artifact registry through which model weights and software updates arrive on approved media at install and update time only. Prometheus 3.13 LTS watches the system's own health, Keycloak 26.8 holds identity for every named person who acts, and Chrony with linuxptp, fed by an OCP Time Card grandmaster, keeps one clock across machine feeds and document scans. Inference runs on vLLM at the mine office: gpt-oss-120b, 117 billion parameters at MXFP4, whose 60.8 GiB checkpoint fits a single 80 GB card, with the sizing rule of parameters times 0.5 bytes per parameter at INT4, times a 1.2 planning factor, taking 58.4 GB of weights to 70.1 GB the card must hold; Granite Docling V2 500M, 0.5 billion parameters, parses the scanned books and plan revisions beside it. PostgreSQL 18 holds telemetry and time series, and an ontology or graph store, chosen by class, holds the objects.

Table 3 · The Stack, Stage by Stage

| Stage | What it is responsible for | How |
| --- | --- | --- |
| Sources | Holding each domain's own record, unmodified | Seven named systems from the mine monitoring system to the shift reports, each read only and each still the system of record for its data |
| Sensing | Producing the physical signals that become events | Mine monitoring channels, machine data and proximity detection logs, rugged examiner entry devices at the sections, and the weekly survey; no cameras and no new underground sensors |
| Adapters | Owning each source's contract and its validation | Two families: integration adapters for live feeds and a file and document adapter for the daily scans |
| Object model | Making the join between place, hazard, machine and person | Sixteen objects with typed links in an ontology or graph store, with PostgreSQL 18 behind it for telemetry |
| Inference | Turning scans into objects and questions into answers | gpt-oss-120b on vLLM on one 80 GB mine office card, and Granite Docling V2 500M for document parsing |
| Services | Running the rules that raise holds and follow hazards through | Six services: the living roof model, records and compliance, hazard follow-through, the platform at the mine office, holds at the face, and the foreman surfaces |
| Surfaces | Putting the decision in front of a named person | Six surfaces: the section screen, the rugged device, the morning brief, the plan change gate, the survey reconciliation list, and the doubtful feed alarm list |

### 4.3  A Reusable Pattern

The shape a team can carry away is the tiering, not the content: a read-only adapter layer that owns one contract per existing system, one object model whose links encode the question the operation actually asks, advisory outputs on named people's screens rather than control-path interlocks, and a single-server footprint on open weights inside the operator's own boundary. A team carrying a similar brief swaps the object set and the trigger rule: the sixteen objects here encode roof and rib control, and another operation's objects would encode its own hazards and its own plan provisions, with the hold rule rewritten against its regulator's vocabulary. What they keep is everything that made this design safe to stand up: the adapters that never let a source be written around, the event backbone that keeps order where order matters, the write-path discipline that records who released what and why, and the sizing arithmetic that fits the whole reasoning tier on one card. This is the same shape that carries sovereign AI reference architectures in other regulated industries, and it travels precisely because nothing in it depends on this mine's names.

PART II · CHAPTER 5

## Sixteen Objects Turn Operational Data Into One Argument

The object model is the join the systems never made.

Chapter 4 described the stack that runs from the systems of record to the surfaces. This chapter describes what the middle of that stack holds: the object model, sixteen objects whose typed links are the join the mine's systems never made, and the place in that model where every decision carries a name.

### 5.1  Sixteen Objects and Their Typed Links

The model holds four kinds of thing. The places: Section and Working Place, the working place anchored in the mine mapping system's weekly survey and carrying the roof and rib conditions the ground control engineer notes. The records: Examination, Roof Hazard, Shift Report, Work Order and Roof Control Plan Provision, the first two anchored in the examination books scanned from the section. The people: Certified Examiner, Section Foreman, Mine Foreman, Safety Director and Ground Control Engineer, each a named person with a role the rules attach to. The machines and their cycles: Continuous Miner, Roof Bolter, Cut Cycle and Bolting Cycle, all anchored in the machine data system, with the miner's position coming from its proximity detection logs. Figure 4 shows every object and the typed links between them, with the working place in navy as the focal object, because every argument the model makes runs through it. What the links buy is reach: a query can begin at a cut cycle, walk to the working place it is cutting in, to the roof hazards that stand in that place, to the examination each hazard was found on, to the certified examiner who signed that examination, and on to the plan provision that governs support under those conditions, in one traversal. A document store holds each of those facts somewhere in its text and cannot walk the chain, so the question a section actually needs answered, whether this miner may cut here now, becomes a join the model answers instead of a search a person performs. Table 8, printed with this chapter, lists each object, the source it is anchored in and its typed links; its rows are not repeated here.

![Figure 4. The sixteen objects of the model and the typed links that let a query reach across them.](figures/figure_04.png)

Figure 4. The sixteen objects of the model and the typed links that let a query reach across them.

Table 8 · The Object Model

| Object | Anchored in | Typed links |
| --- | --- | --- |
| Section | Mine mapping system | worked by: Section Foreman; runs: Continuous Miner; runs: Roof Bolter |
| Working Place | Mine mapping system (weekly survey) | belongs to: Section; noted by: Ground Control Engineer; governed by: Roof Control Plan Provision |
| Roof Hazard | Examination books (paper at the section, scanned daily) | stands in: Working Place; found on: Examination |
| Examination | Examination books (paper at the section, scanned daily) | signed by: Certified Examiner; covers: Section |
| Certified Examiner | Examination books | no typed link recorded |
| Section Foreman | Shift reports | no typed link recorded |
| Mine Foreman | Shift reports (the mine foreman's daily log) | no typed link recorded |
| Safety Director | Safety office documents | no typed link recorded |
| Ground Control Engineer | Mine mapping system | no typed link recorded |
| Continuous Miner | Machine data system | no typed link recorded |
| Roof Bolter | Machine data system | no typed link recorded |
| Cut Cycle | Machine data system | cuts in: Working Place |
| Bolting Cycle | Machine data system | bolts in: Working Place |
| Shift Report | Shift reports | no typed link recorded |
| Work Order | Maintenance system | no typed link recorded |
| Roof Control Plan Provision | Roof control plan documents | no typed link recorded |

### 5.2  The Human Loop and the Hosting Posture

Every state change in the model carries a name, which is where the human loop lives. A hold is released by the section foreman with a reason recorded against him; a dangered-off advance is approved by the mine foreman; a plan provision changes only through the safety director's approval and the district approval behind it; and a working place whose position has drifted from the survey is marked unverified and held conservative until the ground control engineer re-maps it. The hosting posture follows the operator's own rule: everything runs on the mine's own hardware at the mine office, inside the mine's own network, with no dependence on an internet connection, so no data leaves the boundary and no external link exists to secure. Identity is Keycloak 26.8, and every record of a release, correction or approval carries who acted and when. The single write path out of the model is narrow and deliberate: agents may act alone to open a work order in the maintenance system or write the shift's holds and releases to the shift report, both through the adapter tier, and the paper examination book remains the system of record the rules attach to, with the model's examination objects a projection of the daily scans reconciled against it.

### 5.3  One Object in Its Recorded Form

One object shows the shape of all sixteen: the section, in its recorded form below, carries its identifier, label and kind, its anchor, its properties and its typed links to the section foreman, the continuous miner and the roof bolter. The roof hazard is recorded the same way, with its properties from the hazard kind found at the face to the examiner who found it, the status vocabulary Open, Scaled, Supported and Dangered off, and links to the working place it stands in and the examination it was found on.

```
{ "id": "section", "label": "Section", "kind": "site", "anchored_in": "Mine mapping system", "properties": [ "Section number", "Continuous mining machine", "Roof bolting machine", "Shuttle cars", "Section foreman who is a certified examiner", "Shift assignment" ], "status_vocabulary": [], "links": [ { "to": "section-foreman", "label": "worked by" }, { "to": "continuous-miner", "label": "runs" }, { "to": "roof-bolter", "label": "runs" } ] }
```

PART II · CHAPTER 6

## Every Source Enters Through an Adapter, Never Directly

Nothing reaches the object model except through an adapter that owns its contract.

Chapter 5 described what the object model holds and where the human loop lives inside it. This chapter describes how data gets into it: every source enters through an adapter that owns its contract, and nothing reaches the model directly.

### 6.1  Every Source and Its Provenance Class

The design binds eight read sources, each of provenance class operator-held, meaning the mine already owns the record and the model only reads it. Seven are the named operational systems: the mine monitoring system, carrying methane, carbon monoxide, air velocity, belt and fan status and power to each section; the machine data feeds from the three continuous miners and three roof bolters, including the proximity detection logs each miner carries and every cut and bolting cycle logged; the examination records, the preshift and on-shift books kept on paper at the section with their hazards, corrective actions and examiner signatures; the roof control plan documents with the bolt pattern, cut depth and support rules per condition; the mine mapping system's weekly survey of every entry, crosscut and working place, with the ground control engineer's roof and rib notes; the maintenance system, which stays the system of record for every machine repair; and the shift reports, which stay the system of record for the shift's story. The eighth is the safety office document set the plan change gate reads, the district-approved revisions and approval records held with the plan. Figure 5 maps each source to its adapter path: the live feeds cross integration adapters, and the paper books and plan pages, scanned daily, cross the file and document adapter, the two adapter families the design uses.

![Figure 5. The seven named systems, the adapter path each one takes, and the object model they all map into.](figures/figure_05.png)

Figure 5. The seven named systems, the adapter path each one takes, and the object model they all map into.

### 6.2  What the Adapter Tier Guarantees

Each adapter owns one contract and alone knows its source's shape: field mapping, validation against the expected vocabulary, unit and timestamp normalization, and a provenance stamp recording which system, which record and which scan each object came from. The tier is read-only against every system, so no adapter can alter a record the mine already holds, with the single exception of the two permitted agent writes, work orders into the maintenance system and entries into the shift report, both of which pass through the same contract discipline. Every record the document adapter parses is held for a named person's verification rather than trusted: a scanned examination page becomes examination and roof hazard objects marked for the examiner's confirmation, and a parse that fails validation is quarantined with its page image rather than silently dropped, so the follow-through service can show the mine foreman exactly what could not be read. Contracts carry versions, so a source system changing its export shape becomes a contract revision against a known baseline instead of a silent break in the model.

### 6.3  The Event Backbone

NATS Server 2.15 carries everything between the adapters and the services. Ordering is kept where order matters by subject: each working place and each machine gets its own subject, so a cut cycle and the hazard events in the same place arrive in the order they happened and a release recorded before a cut is never read after it. Delivery is at-least-once with deduplication on event identifiers at each consumer, so a retried hazard event never becomes two open hazards. Buffering is persistent: the streams survive a service restart and a service that falls behind replays from its own position rather than losing the interval, which is what makes the shadow record of every hold and release complete. Replication keeps the stream set on the mine office storage, so a disk loss costs a bounded replay and never the shift's record, and no replication leaves the mine's network. Under all of it, Chrony with linuxptp fed by an OCP Time Card grandmaster gives machine events and scanned records one time base, which the join between a hazard found at the start of a shift and a cut begun later in it depends on absolutely.

PART II · CHAPTER 7

## Inference Belongs Where the Data Is

Each tier runs what its data and its link can carry.

Chapter 6 closed the ingestion path: every one of the seven source systems enters through an adapter, never directly, and lands as ordered events on the backbone. This chapter places the compute that consumes those events, and the placement is short because the operator fixed it in the ask: all inference runs on the mine's own hardware at the mine office, and nothing goes underground.

### 7.1  One Server at the Office Holds Every Weight

The design has a single inference tier, the mine-office server. It runs Docker Engine 29 for orchestration and vLLM for model serving, on one 80 GB-class inference GPU; there is no edge serving layer, no underground compute and no frontier cluster, because the requirement forbids new equipment underground beyond what the roof control plan already approves and places the compute at the mine office. The sections are reached over the mine's own network by screens and rugged devices that render but do not reason. Figure 6 shows the placement: every tier, what runs there, and what crosses the boundary, which is nothing. The memory arithmetic sits on the filed parameters. The work surface model, gpt-oss-120b, is 117 billion parameters at INT4 precision, which at 0.5 bytes per parameter is 58.4 GB of weights; the 1.2 planning factor that reserves room for KV cache and activations brings the demand to 70.1 GB, and one 80 GB card holds it, leaving about 22 GB beside the weights against the roughly 12 GB the factor reserves. The model card corroborates the shape: a checkpoint of 60.8 GiB, 65.2 GB of root safetensors, with the mixture-of-experts weights in MXFP4 at 4.25 bits and the rest at 16 bit, and about 234 GB if expanded to 16 bit, which is why 16-bit expansion is a second card, not this one. A second 80 GB-class card is the concurrency expansion path, sized by memory class and never by part number. The document parser, Granite Docling V2 500M, runs on the same card. Half a billion parameters is negligible beside the work surface model, and it is scheduled against the daily scan batches rather than the hold path, so the two models never contend for the same moment.

![Figure 6. Where each tier runs, what runs there, and the narrow set of outputs that cross the boundary.](figures/figure_06.png)

Figure 6. Where each tier runs, what runs there, and the narrow set of outputs that cross the boundary.

### 7.2  The Hold Path Carries No Model Call

The latency that matters is the hold: the span from a continuous miner logging the start of a cut cycle to the advisory hold appearing on the section and mine foremen's screens. That path is an event on the NATS backbone, a rule lookup over working places, hazards and bolting cycles already resolved in the object store, and a screen update. No model inference sits on it, so the budget is event delivery plus a lookup, and the language model is free to serve the surfaces where people interrogate and correct the record while holds continue to fire. Time is part of the budget. Chrony with linuxptp, against an open PTP grandmaster time card, orders cut cycle starts, examination entries, corrections and hold records on one clock, because a hold that cannot be ordered against the cut cycle it interrupted is not evidence of anything.

### 7.3  Nothing Leaves, and Failure Is Loud

What crosses the network boundary: nothing. All data stays on the mine's own network with no dependence on an internet connection, and the imports are model weights and container images alone, which enter by approved physical media at install and update time into the Harbor registry. Each failure mode has a stated answer. When the link to a section fails, that machine's feed status turns doubtful, its working places turn unverified, and holds run conservative there until the next survey reconciles the ground. When power fails, Network UPS Tools carries the server through a clean shutdown; when it restarts, the model-offline state is itself an alarm on the foremen's screens and in Prometheus, and the paper process the mine already runs remains the fallback. When the update path fails, the registry still holds the pinned digest of the last image that ran, and rollback is redeploying that digest, so no update can leave the mine running half a version.

PART II · CHAPTER 8

## The License Decides What the Operator Can Own

Every model was chosen against its license before its accuracy.

Chapter 7 established that one 80 GB-class card at the mine office holds every weight the design runs. This chapter says which weights those are, and in what order the choice was made: license first, because the license decides what the operator can inspect, keep and show its regulator, and only then capability. Fall of ground ranks among the top accident classes in two decades of counted mining fatalities (CDC 2020), so the stack exists to carry one argument well: the hazard, the place, the machine and the named person. Figure 7 shows the model stack.

![Figure 7. The two models, their placement, and the work each one does.](figures/figure_07.png)

Figure 7. The two models, their placement, and the work each one does.

### 8.1  Two Models, One License Test

The work surface model is gpt-oss-120b: 117 billion parameters in a mixture-of-experts architecture, with the expert weights in MXFP4 at 4.25 bits and the remainder at 16 bit, a checkpoint of 60.8 GiB, and about 234 GB if expanded to full 16-bit precision. Its license is Apache-2.0, whose terms impose no usage-based triggers and permit the holder to copy, serve, inspect and modify the weights without a vendor's leave. Its role is the agentic work surface and ontology maintenance: the surface the section foreman, examiner, mine foreman and safety director act on, and the maintenance of the object model underneath it. It runs on the mine-office GPU under vLLM. It was chosen because the operator set the rule itself, open weights of United States origin that its people and its regulator can inspect, which this choice passes and which rules out the GLM 5.3 class the shelf would otherwise serve. Nothing is trained into it: the stack carries no labelling or retraining tier, and the system improves through its kept memory of decisions and corrections, never through a change to the weights. The document parser is Granite Docling V2 500M: half a billion parameters, a document understanding model released under the IBM Granite open license on 30 November 2026, with Apache-2.0 terms. Its role is to turn the scanned examination books, shift reports and roof control plan revisions into structured model objects, and it runs on the same mine-office GPU. It was chosen because the daily scans cannot leave the mine's network, so document understanding must run as open weights on site, and because it supersedes the weaker 258M member of the family. Every object it parses is held for a named person's verification rather than trusted, so the parser's accuracy is a convenience and its license is the guarantee.

### 8.2  The Register Behind the Stack

Table 4 records the model and equipment register: each choice, what was picked, and why here. Read together, the rows are what sovereign AI reference architectures are made of: choices an operator can keep, inspect and defend without asking anyone's permission, from the weights to the ground they run on.

Table 4 · Model and Equipment Register

| The choice | What was picked | Why here |
| --- | --- | --- |
| Work surface model | gpt-oss-120b, 117B, Apache-2.0 | An inspectable United States-origin open-weight choice the operator's own rule permits, ruling out the non-US-origin class |
| Document parser | Granite Docling V2 500M, Apache-2.0 | The daily scans cannot leave the mine, so document understanding runs as open weights on the same GPU, each parse held for verification |
| Site inference server | One 80 GB-class GPU on the mine-office server | 58.4 GB of INT4 weights at the 1.2 planning factor fits one card; a second card is the concurrency path |
| Sizing rule | Frontier footprint sizing for vLLM serving | Sized by memory class, never by part number |
| Time base | Chrony with linuxptp on an open PTP grandmaster time card | Holds, cut cycles and examinations must order against one clock |
| Registry | Harbor, the air-gapped artifact and model registry | Weights and images enter by approved media at install and update time only |
| Identity | Keycloak | Every release, correction and approval binds to a named person |
| Observability | Prometheus | The model-offline state is itself an alarm |
| Power and mounting | Network UPS Tools in a rugged enclosure | The office server survives mine power behavior and shuts down cleanly |
| Sensing | Mine monitoring, machine data feeds, proximity detection, rugged examiner devices, weekly survey | Reads what the mine already has; no new sensors underground |
| Pattern | The system of context over read projections, with advisory holds outside any control path | Switched off, the mine runs exactly as it does today |
| Ground | The operator's own hardware and network at the mine office | No data leaves the boundary and no internet is depended on |

PART III · CHAPTER 9

## Shadow Mode Comes Before Any Flag Is Trusted

The rollout earns each phase at a gate the operator can read.

Chapter 8 closed the model register with two open-weight models and the licenses that let the operator hold them. This chapter turns the design into an order of work the mine can stop at any gate: three phases, 19 items, and at the end of each phase a test a person can read, with no advisory hold trusted anywhere in the plan before it has run in shadow.

### 9.1  The Phases and Their Gates

Figure 8 shows the whole rollout: three phases, 19 items, and requirement coverage of 2 requirements, both covered, none partial, none open. Phase 1, One Section Prototype, carries 7 items across five workstreams: Living roof model, Hazard follow-through, Holds at the face, Platform at the mine office, and Records and compliance. Its items include the working place ontology of the sections, the agentic memory of decisions and corrections, and the binding itself, and its exit gate is one line the mine can test: the seven source systems are bound as read projections, so that every object in the model traces to a record in a system the mine already keeps. Phase 2, Three Sections Live, carries 9 items across four workstreams, Foreman surfaces joining Holds at the face, Living roof model, and Records and compliance; its items include the cut cycle hold against open hazards, bolting cycles checked against the plan pattern, and working places resolved from proximity logs. Two conditions close its gate: the false-hold budget is met per section per shift, set from the shadow-running record, and the retention period and record form are settled with the district. Phase 3, Full Model and Governance, carries 3 items: plan provision change control in the model, work orders and shift report writes by agents, and training and handover; its gate is that the examiner, foreman, safety director and maintenance superintendent roles run the single server, its backups and its updates themselves, the mine having no data staff to inherit the work. No phase carries a duration, because every boundary is a gate rather than a date.

![Figure 8. The three phases and their gates, and coverage of the 2 requirements across them.](figures/figure_08.png)

Figure 8. The three phases and their gates, and coverage of the 2 requirements across them.

### 9.2  What the Rollout Measures

Fall of ground ranks among the top accident classes in the industry's own fatality count, alongside powered haulage and machinery, in 1,004 occupational mining fatalities recorded across 2000 to 2020 (CDC 2020), so the measurements track the join rather than production. The shadow record counts holds raised with no finding, against the false-hold budget per section per shift. The follow-through measures the time from a hazard found to the hazard scaled, supported or dangered off, and records who did it. Reconciliation counts mismatches between rugged device entries and the daily scans of the paper books, each one surfaced to the mine foreman rather than resolved silently, and counts the places marked unverified at each survey landing until the ground control engineer re-maps them. Machine feeds count feed-doubtful events per miner and bolter, and the platform counts model-offline alarms, which are themselves alarms on the foremen's screens and in Prometheus.

### 9.3  Failure Modes and Their Answers

Six failure modes govern the design, each answered by something already in the architecture rather than promised for later; Table 5 states each pair in one line.

Table 5 · Failure Modes

| What fails | What the design does |
| --- | --- |
| Divergent records, paper against device | The paper book stays the system of record; device entries reconcile against the daily scans; every mismatch surfaces to the mine foreman |
| Position drift from the ground | Reconciliation at every survey landing; mismatched places marked unverified; cutting held conservative there until the ground control engineer re-maps them |
| Hold alert fatigue | A false-hold budget per section per shift from the shadow-running record; holds with no finding measured; the rule tuned before the second section goes live |
| A silent model that foremen believe is watching | The model-offline state is itself an alarm on the foremen's screens and in Prometheus; the paper process is the stated fallback the mine already runs |
| Retention and the regulator's acceptance of a digital entry | Retention period and record form set with the district; every examination record append-only with no deletion path |
| No data staff to run it | One server, one database engine, Docker-level operations, and a training and handover phase aimed at the mine's own roles |

### 9.4  Lessons

**Shadow the holds before anyone trusts them.** An advisory hold is a claim about a hazard, a place and a machine at one moment, and a foreman who has seen stale, duplicate or trivial holds stops looking. Shadow running exists so the first hold a foreman acts on is one the record already justified, and the false-hold budget exists so that discipline is a number, not a hope.

**The paper book stays the record.** The temptation in any digitization is to let the faster path become the authoritative one, and the examination books are what the rules attach to. The rugged device shortens the path from the face to the model; it does not become the record, and every disagreement between the two is shown to the mine foreman as a finding, never settled by the quieter side.

**A stopped model must be loud.** The worst state is not a wrong hold but an absent one that foremen believe is being raised, which is why the model-offline state is itself an alarm on their screens and in Prometheus, and why the paper process is stated as the fallback the mine already runs.

### 9.5  What Is Still Open

Four questions are open, and settling each changes something specific. The interface form of the seven source systems is the first open question, and settling it fixes the shape of both adapter families and the effort of the binding gate. Network coverage at the working places is asked back, because the rugged device is only as good as the mine's own network where the examiner stands; settling it either confirms the device or moves entry to the section screen. The retention period and record form for a digital entry beside the paper book are unsettled for 30 CFR 75.360 and the state rules, and settling them with the district before the second phase is itself a Phase 2 gate condition; until then every examination record stays append-only. The sister mine is a question rather than a commitment, and settling it would extend the ground control engineer's reconciliation work across both properties without changing the object model.

PART III · CHAPTER 10

## The Intelligence Should Stay with the Operation That Produced It

What the design builds belongs to the operator.

Chapter 9 ended the rollout at a gate the mine's own people hold. This chapter states what they hold when they hold it: the model, the weights, the record of decisions, and the boundary everything runs inside.

### 10.1  What the Mine Holds

The operator, an underground coal mine in the United States, owns every layer the design builds. The object model, 16 objects with their typed links, is built over the mine's seven systems and belongs to the mine: it is a projection of the mine's own places, hazards, examinations, machines and people, exportable as data and as the ontology itself. The weights are the simpler case, because both models are Apache-2.0 open weights that the license permits the operator to hold, copy and serve on its own hardware, and because nothing is trained or fine-tuned on the mine's data: there are no derived weights to argue over. The improvement the system makes is a decision record, not a checkpoint: every hold, release, correction and dangered-off approval recorded against a named person, append-only with no deletion path, so the next decision reads what the last one did. The boundary is the mine's: all compute runs on its own hardware at the mine office, inside its own network with no dependence on an internet connection, and artifacts enter by approved media at install and update time only. Switched off, the mine runs exactly as it does today. The shape this adds up to, own hardware, inspectable open weights of United States origin, in-country operation, is the shape sovereign AI reference architectures argue for, and here it is earned with the mine's own equipment rather than asserted.

### 10.2  The Offer Behind the Design

CodeNinja builds each of the elements this design contains. Sensing, detection and the reading of physical behavior, the rock brows, cracks, loose ribs, cut cycles and bolting cycles the model tracks, is Adaptive Operations. The ranking, attribution and reconciliation a named person decides on, the holds and releases a section foreman records with reasons, the survey reconciliation list the ground control engineer works, the plan changes the safety director gates, is Decision Systems. The object model itself, the 16 objects and their typed links, is held in Hyper Ontology. The surfaces on which the examiner, the foremen and the safety director act, and on which the mine's own people build agents that open work orders and write shift entries, are built on Hyper Pragma. The mine's own hardware, the open-weight licenses and the in-country, network-bounded operation are Sovereign Infrastructure, and the design itself was produced on Praxis, CodeNinja's platform for designing physical AI systems.

PART IV · CONCLUSION

## The Pattern Repeats Wherever Systems of Record Do Not Meet

Seen whole, the design is one object model over the systems an underground coal mine in the United States already runs, with inference placed where the data is and every decision left to a named person.

Running the same shape elsewhere takes the same four things: the named systems, an object model anchored in them, a first gate that can stop the work cheaply, and the license posture that lets the operator own what it learns.

PART IV · CHAPTER 11

## How Praxis Contextualized and Reasoned This Design

Every choice above traces back to something Praxis recorded reading.

Chapter 10 closed the argument with ownership, everything the design builds staying with the mine. This chapter opens the record of how the design was reasoned, so any choice above can be traced to the reading that justified it, as Figure 9 shows. Every design in the Vertical-Driven Architectures series is produced on Praxis, and this chapter lets a reader trace any choice back to what justified it: the ask as it was received, the records Praxis read, the eight lenses and what each returned, and the patterns adopted and set aside.

### 11.1  Contextualizing the Ask

The ask, in the operator's words, was to run roof and rib control at the working faces on one living model, so that no machine advances under a hazard an examiner has already found. It came from an underground bituminous coal mine with one portal, three continuous miner sections and about 210 people on three shifts, no data staff and no intention to hire any. Praxis assigned it to the physical AI in mining family under the system-of-context approach: one object model over the systems the mine already keeps, read by people and agents, with nothing trained into weights. Praxis read the ask itself; the seven named source systems with their provenance classes; the roof control plan documents and the district approval rule for revisions; the stack card for every layer; the model register entry for each of the two models; and the 16-object list with its typed links.

![Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.](figures/figure_09.png)

Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.

### 11.2  The Lenses

Table 6 states what each of the eight lenses could see, what it cited, and what it contributed to the design; every lens returned at least one citation, so none is shown as a gap.

Table 6 · The Lenses and What They Contributed

| Lens | Could see | Cited | What it contributed |
| --- | --- | --- | --- |
| First principles | no corpus shelf | 4 | The mining domain brief and the physical AI, agentic orchestration and governance notes set the frame: one object model over the systems of record, every decision bound to a named person, and the hold kept outside any machine's control path. |
| Case studies | the case study shelf | 2 | A published open pit slope monitoring case gave the trigger before instrument discipline: write the hold rule and its release path before anything goes live, because the value of monitoring is realised in the decision it prompts. |
| Tooling and recency | the tooling and recency shelf | 4 | Both committed models were checked live on 16 December 2026: gpt-oss-120b verified current at 117B parameters, 5.1B active, Apache-2.0, MXFP4, documented to fit a single 80 GB GPU; Granite Docling V2 500M supersedes the shelf's 258M entry. |
| Hardware and equipment | the hardware and equipment shelf | 4 | The GPU class sizing rule and the 80 GB HBM class entry fix the mine-office server: gpt-oss-120b's published MXFP4 weights (about 61 GB) sit inside one 80 GB card's usable memory, and the open PTP grandmaster entry supplies the one clock. |
| Rules and regulations | the rules and regulations shelf | 2 | The corpus holds no entry for the three rules the operator names (30 CFR 75.202, 75.220 and 75.360), so their exact duties on this design are asked back as open questions. |
| Approach | the approach shelf | 2 | Ontology first set phase one: a written object model for one section, each object's system of record, primary key and cadence recorded, and the joins proven on a week of real examination books and machine data before the next phase. |
| History | the history shelf | 2 | A past United States underground coal mine disaster is the case for tamper evidence: two sets of examination books and conditions dressed up for inspection mean a regulated mine's records must be append-only with no deletion path. |
| Domain fusion | no corpus shelf | 2 | The system of context reference architecture and the mining domain brief fused into the design: read projections under one object model, advisory holds on named people's screens, and a memory of decisions in place of training. |

### 11.3  Patterns Adopted and Set Aside

Four patterns were adopted. The mine's seven systems are bound as read projections, never replaced, so each stays the system of record for its own data. Holds are advisory on foreman screens only, never in a machine's control path, so the system switched off leaves the mine exactly as it runs today. The paper examination book stays the record, with the rugged device shortening the path from the face to the model and every mismatch surfaced rather than settled. Improvement runs as a memory of decisions and corrections, never as a training run. Set aside, with reasons: cameras and vision tracking, because the requirement forbids new sensors underground beyond what the roof control plan approves; edge serving underground, because all inference runs at the mine office; one-way transfer, because nothing crosses a diode and everything runs inside the mine's own network; and any fine-tuning of the open weights, which the approach rules out.

### 11.4  Where the Reasoning Lands

The reasoning lands on three equipment classes and one arithmetic. The 80 GB HBM GPU class holds the work surface: 117B parameters at INT4, 0.5 bytes per parameter, gives 58.4 GB of weights, and the 1.2 planning factor for KV cache and activations raises the requirement to 70.1 GB, which one card of 80 GB holds. The open PTP grandmaster with linuxptp keeps machine data, scans and holds on one clock, and the rugged enclosure, mounting and power class keeps the examiner's device alive at the face. The document model that parses the scanned books is the smaller of the two register entries, and every parsed object waits for a named person's verification rather than being trusted. Everything shown in this chapter was recorded reading: the ask, the records read, the lenses and their citations, and the patterns with their reasons. Nothing is inferred.

Appendix A

## What the Mine's Own Inference GPU Costs Over Three Years

The paper is written for an underground coal mine in the United States, with every model running on the mine's own hardware at the mine office, inside the mine's own network and with no dependence on an internet connection (chapter 1, section 1.3; chapter 3, section 3.2; chapter 7). This appendix therefore prices for the United States, with the national average industrial and commercial electricity prices for power and the AWS US East (N. Virginia) region, us-east-1, as the rental reference. The design has one hardware line: "One mine-office server with one 80 GB-class inference GPU" (Table 2, "Compute"), serving gpt-oss-120b and Granite Docling V2 500M on vLLM, with "a second 80 GB-class card" named only as the concurrency expansion path (chapter 7, section 7.1; Table 4, "Site inference server"). There is no edge tier and no compute underground. The paper sizes the card, not the server around it, and gives no power figure, so this appendix prices the one card with support and its maximum power draw and leaves the host chassis out rather than guess one. The card is priced two ways: owned, from a published reseller price with support and power added, and rented, from the AWS price files for us-east-1, on demand and on the two three year all upfront plans. Every input is dated and cited, and the arithmetic is shown.

### A.1 The Answer

Owning the card for three years costs **about 36,900 US dollars**, inside a range of 35,300 to 39,300. Renting the same 80 GB GPU around the clock costs **about 68,000 dollars** on the deepest three year commitment (an AWS EC2 Instance Savings Plan, all upfront, for p5.4xlarge in US East (N. Virginia)), **about 120,500 dollars** on the three year Compute Savings Plan, all upfront, and **about 180,800 dollars** on demand. Against the deepest commitment, ownership of the card costs **a little over half** (36,903 / 67,983 = 0.54, and 0.52 to 0.58 across the range); against on demand, about a fifth (36,903 / 180,806 = 0.20). The rented instance includes its host server and the owned line does not, so these ratios favour ownership by the price of one host server, which the paper does not size. Renting is a price reference only: every rented option would carry the examination records, the machine feeds and the hold and release record outside the mine's network and onto an internet connection, which the operator's own rule rules out (chapter 3, section 3.2; Table 2, "Compute"; Table 4, "Ground"). gpt-oss-120b carries Apache-2.0 and Granite Docling V2 500M carries the IBM Granite open license with Apache-2.0 terms (chapter 8, section 8.1; Table 4), so there is no license line.

### A.2 What the Hardware Would Cost

| Option | Basis | Three year cost (USD) |
| --- | --- | --- |
| Owned, at the mine office | One H100 80 GB PCIe card with support and power, host server excluded, broken out below | 35,300 to 39,300, typical 36,900 |
| AWS, US East (N. Virginia), on demand | p5.4xlarge, one H100 with 80 GB of HBM3 (AWS 2026c), at 6.88 dollars an hour (AWS 2026b), 26,280 hours; outside the mine's network | 180,806 |
| AWS, US East (N. Virginia), three year Compute Savings Plan, all upfront | p5.4xlarge at 4.58483 dollars an hour (AWS 2026a), 26,280 hours; outside the mine's network | 120,489 |
| AWS, US East (N. Virginia), three year EC2 Instance Savings Plan, all upfront | p5.4xlarge at 2.58688 dollars an hour, the deepest three year plan for this instance in the region (AWS 2026a), 26,280 hours; outside the mine's network | 67,983 |

The purchase option priced as the rental reference is the three year EC2 Instance Savings Plan, all upfront, the lowest three year rate the us-east-1 file lists for p5.4xlarge: the partial upfront and no upfront three year Instance plans list 2.752 and 2.97216 dollars an hour (72,323 and 78,108 over three years) (AWS 2026a). Egress, storage, the network link to the region and the operating system's own support are excluded, and the all upfront plans are paid in full on day one, so every rented figure is a floor.

The owned line, item by item:

| Line | Basis | Three year cost (USD) |
| --- | --- | --- |
| Card | Supermicro GPU-NVH100-80, NVIDIA H100 80 GB HBM3 PCIe 5.0 card (NVIDIA part 900-21010-0000-000), 350 W, listed at 27,295.40 dollars and marked out of stock (Supermicro 2026) | 27,295 |
| Support | 8 to 12 percent of hardware value a year (Introl 2026), 10 percent typical, over three years | 6,551 to 9,826, typical 8,189 |
| Power | 350 W (Supermicro 2026) x 26,280 hours = 9,198 kWh, times a power usage effectiveness of 1.6 (above the 1.54 industry average, Uptime Institute 2025) = 14,717 kWh, at the United States average industrial price of 9.64 cents per kWh or the average commercial price of 14.47 cents per kWh, August 2026 (EIA 2026) | 1,419 to 2,130, typical 1,419 |
| **Total** | Low: 8 percent support, industrial price. High: 12 percent, commercial price. Typical: 10 percent, industrial price, because the mine office sits on the mine's own supply, which a coal mine buys as an industrial load, though the paper names no state and no tariff | **35,265 to 39,251, typical 36,903** |

The power line is a ceiling: it takes the card's maximum draw around the clock, while the hold path carries no model call (chapter 7, section 7.2) and the document parser runs against the daily scan batches (chapter 7, section 7.1), so the card will rarely hold full draw. It uses national average prices because the paper names no state; the mine's own tariff will differ. The reseller page for the card could not be re-read on 17 December 2026 (the store refused the request), so the price is the one read on 15 December 2026, when it listed the card out of stock; a written quote will differ, and the price is before sales tax, freight and installation.

Why this hardware: the paper's sizing line is explicit, "gpt-oss-120b, is 117 billion parameters at INT4 precision, which at 0.5 bytes per parameter is 58.4 GB of weights; the 1.2 planning factor that reserves room for KV cache and activations brings the demand to 70.1 GB, and one 80 GB card holds it" (chapter 7, section 7.1), and Table 4 fixes "One 80 GB-class GPU on the mine-office server" (Table 4, "Site inference server"). One H100 at 80 GB is that card, as Supermicro's PCIe listing and as p5.4xlarge, whose one H100 carries the same 80 GB (AWS 2026c). Granite Docling V2 500M, half a billion parameters, runs on the same card (chapter 7, section 7.1), so it adds no hardware line.

### A.3 What the Price Does Not Include

- **Export control, which is not a line here.** The card is bought and run inside the United States, and the paper makes no export claim; nothing is priced or asserted for it.
- **The host server for the card**, which the paper calls the mine-office server without sizing a chassis, processor, memory or storage (chapter 7, section 7.1; Table 4). The rented instance includes its own.
- **The second 80 GB class card**, which the paper names as the concurrency expansion path, not as part of the design (chapter 7, section 7.1; Table 4).
- **The OCP Time Card grandmaster, the rugged enclosure and the UPS** monitored through Network UPS Tools, which the paper names (Table 4, "Time base" and "Power and mounting") but does not size or count beyond one clock and one server.
- **The rugged examiner entry devices and the section screens**, which the paper names but does not count or specify (chapter 4, Table 3; chapter 7, section 7.1).
- **The servers for the rest of the stack**: NATS Server 2.15, PostgreSQL 18, the ontology or graph store, Docker Engine 29, Harbor, Keycloak 26.8 and Prometheus 3.13 LTS are chosen by product or class but not sized beyond "a single server" (chapter 3, section 3.4; chapter 4, Table 7).
- **Everything the paper's scope boundary keeps out**: new sensors underground, cameras, underground compute, training on the mine's data and the sister mine (Table 2, "Out of scope"). The seven systems of record and the machines are the mine's own and carry no line here.
- **People**: the examiners, foremen, safety director, ground control engineer and maintenance superintendent who run, release and approve, whom every option carries.
- **Sales tax, freight and installation** on the hardware, which a written quote settles, and residual value at the end of three years.
- **A closed model token comparison**, which is not printed because the paper states no token volume for the work surface.

### A.4 Sources for This Appendix

- AWS. 2026a. EC2 Instance and Compute Savings Plans price file, region index and us-east-1, version 20261217002643 (published 17 December 2026), as read 17 December 2026; p5.4xlarge, Linux, RunInstances, shared tenancy: 3 year All Upfront p5 EC2 Instance Savings Plan 2.58688, Partial Upfront 2.752, No Upfront 2.97216; 3 year All Upfront Compute Savings Plan 4.58483 dollars an hour. <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/current/region_index.json> and <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/20261217002643/us-east-1/index.json>
- AWS. 2026b. EC2 on demand price data for the AWS pricing page, Linux, shared tenancy, US East (N. Virginia), published 17 December 2026, as read 17 December 2026; p5.4xlarge 6.88 dollars an hour, 16 vCPU, 256 GiB of memory. <https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia>)/Linux/index.json
- AWS. 2026c. Amazon EC2 P5 instances, p5.4xlarge, one NVIDIA H100 GPU with 80 GB of HBM3, as read 15 December 2026 for the ep78 appendices and not re-read. <https://aws.amazon.com/ec2/instance-types/p5/>
- EIA. 2026. Electric Power Monthly, Table 5.6.A, Average Price of Electricity to Ultimate Customers by End-Use Sector, August 2026 data, U.S. Total: commercial 14.47 and industrial 9.64 cents per kWh, as read 8 November 2026 for the ep40 appendices and not re-read. <https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a>
- Introl. 2026. GPU infrastructure TCO model, "Vendor support agreements typically cost 8-12% of hardware value annually", as read 2 November 2026 for the ep34 appendices. <https://introl.com/blog/gpu-infrastructure-tco-model-5-year-enterprise-ai-deployment>
- Supermicro. 2026. Supermicro NVIDIA H100 PCIe Gen 5.0 x16 Graphics Card, GPU-NVH100-80, NVIDIA part 900-21010-0000-000, 80 GB HBM3, 350 W TDP, listed at 27,295.40 dollars, out of stock, as read 15 December 2026; a re-read on 17 December 2026 was refused by the store. <https://store.supermicro.com/us_en/supermicro-nvidia-h100-pcie-gen-5-0-x16-graphics-card-gpu-nvh100-80.html>
- Uptime Institute. 2025. Global Data Center Survey 2025, average annual PUE of 1.54, as read 2 November 2026 for the ep34 appendices. <https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025>

SOURCES

## Source Register

CDC. 2020. Number and percentage of occupational fatalities by accident class, 2000 to 2020 (N=1004) NIOSH CDC. <https://wwwn.cdc.gov/NIOSH-Mining/MMWC/Fatality/Count?EndYear=2020&SelectedMineType=&StartYear=2000>

CA. 2026. Cal/OSHA cites two employers $212,500 following fatal tunnel collapse California Department of Industrial Relations. <https://www.dir.ca.gov/DIRNews/2026/2026-83.html>

CA. n.d. California Code of Regulations, Title 8, Section 8441. Tunnel and Shaft Support. <https://www.dir.ca.gov/title8/8441.html>

GOVT. n.d. Ground or strata instability in underground mines and tunnels WorkSafe. <https://www.worksafe.govt.nz/topic-and-industry/extractives/guidance-position-statements/ground-or-strata-instability-in-underground-mines-and-tunnels/>

---

### About CodeNinja

CodeNinja is a Middle Eastern American artificial intelligence lab and system of context company. It builds sovereign self-improving systems that organizations own, run inside their own boundary and improve with every decision they make.

[codeatoms.ai](https://codeatoms.ai)
