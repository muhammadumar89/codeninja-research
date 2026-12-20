# Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States

Canonical: https://codeatoms.ai/water-gas-control-defence-us/
PDF: https://codeatoms.ai/water-gas-control-defence-us/paper/water-gas-control-defence-us.pdf
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai), a fully owned subsidiary of CodeNinja

VERTICAL-DRIVEN ARCHITECTURES · ENERGY & UTILITIES · DESIGNED WITH PRAXIS · DECEMBER 2026

# Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States

One Living Picture of the Operation: one plant-side system on hardware the utility owns at the water plant reads the existing systems of all three services, gives every shift a brief, watches levels, residuals, run times and pressures against their bands, and holds every command at the three doors until it passes three checks.

Muhammad Umar, Cofounder, CodeNinja

For the leaders accountable for water, wastewater and gas utility operations, their supervisors, and the data and platform engineers who would build and run it.

---

Vertical-Driven Architectures is a CodeNinja series of system designs. Every design in the series is driven by a real-world problem and scenario in a single industry, and every one is designed on Praxis, CodeNinja's platform for designing physical AI systems. Operations are described by class, never by name.

At a glance

## Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States

**What this is.** An open reference architecture for system design in physical AI, built for a municipal utility in the United States that runs drinking water, wastewater and natural gas distribution from one office, with a water treatment plant, a wastewater plant with remote stations over cellular modems, city gate and district gas regulator stations, about sixty people on three shifts and no security staff, where owning the two inference GPUs that run it costs about 73,800 US dollars over three years. After a combined water, wastewater and gas utility elsewhere in the United States lost its office systems to a cybersecurity incident and could not quickly show that nobody reached a controller, the design answers, within one hour of an office outage, whether the three services kept running, whether anyone reached a pump, a chlorine feed or a gas regulator, and which office-side problems could still spread toward the plant: one plant-side object model joins the existing systems, every command at the three doors is held until it passes three checks, and every crossing and command is kept on a record that lives at the plant. The models run entirely on hardware the utility owns at the water plant, with no internet and no cloud. It is written for the leaders accountable for water, wastewater and gas utility operations, their superintendents, and the instrument, data and platform engineers who would build and run it. This is an illustrative scenario: the operator is described by class, never by name.

**The answer in numbers.**

| Part | The design |
| --- | --- |
| Sources | Twelve sources through two adapter families (an integration adapter taking scheduled reads of the work order system, the register, the logs and the doors; a telemetry adapter bringing minute data off the control systems, the gas pressure monitoring system and the historian): the water plant control system, the wastewater plant control system, the gas pressure monitoring system, the data historian, the work order system, the asset and account register spreadsheet, the firewall and remote access logs, the operator shift logs and the three doors (the integrator's remote access connection, the engineering workstation and the cellular modems), all read only, plus passive taps at the watched office-to-plant line; no camera and no new field hardware |
| Object model | 16 typed objects with 12 labelled typed links, from the water plant, wastewater plant, finished water storage tank, booster pump station, wastewater station, plant controller, city gate regulator station and district regulator station to the operator on duty, remote session, command at the door, approval, work order, shift log, asset and account register and board report; each anchored in one system of record, published as JSON for reuse |
| Models | Two open weight models, Apache-2.0, United States origin, self hosted: gpt-oss-120b (117B parameters, MXFP4) as the work surface for the morning briefs, approval chains, deviation rules and held-command review; Nomic Embed Text v2 MoE (475M parameters) for retrieval over the register, shift logs, manuals and work order history; nothing is trained, fine tuned or distilled |
| Compute | One tier, the plant-side server at the water plant, on the utility's own hardware with no internet and no cloud: one 80 GB HBM class GPU holds gpt-oss-120b's 58.4 GB of INT4 weights (70.1 GB with the 1.2 planning factor), and a second server with the same card is the warm spare; evidence leaves one way through a hardware data diode, time from a GNSS-disciplined grandmaster; no edge tier |
| Rollout | Four phases carrying 21 scope items (8, 9, 3 and 1), each earned at a gate, never a date: watching on the water service, whose gate is the plant-side platform at the water plant; the plant-side identity and approval store; enforcing and the drill, whose cutover opens only when the office-down drill produces the board report within the measured hour; steady operation with an annual review as scheduled work; 4 of 4 requirements covered |
| Three-year cost | About 73,800 US dollars to own the two 80 GB cards for three years (a range of 70,500 to 78,500: cards, support and power at national average prices, host servers excluded), against about 136,000 to rent the same two GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs a little over half of it, and about 361,600 on demand, against which it costs about a fifth; renting only the live GPU would cost about 68,000, about what the two owned cards cost. Renting is a price reference only, because every rented option would put the historian, the access logs and the record of every command outside the plant (Appendix A) |
| Human control | The platform never sits in the control loop and never writes to a controller or a system of record; it writes only shift log entries and work orders. Every command at the three doors is held until it is a known thing, an allowed move and a yes from a named person; operators on duty keep control of setpoints inside the band, the three superintendents and the general manager build and approve the approval chains, the two instrument technicians own the platform, and the board receives the plain report on every crossing and command within one hour of an office outage; switched off, every plant runs as it does today |

**Reuse it.** The object model, the model register and the figures are free to reuse under CC BY 4.0. Cite as <https://codeatoms.ai/water-gas-control-defence-us/.>

**Made with.** Reasoned on [CodeNinja Praxis](<https://codeatoms.ai/praxis/>), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](<https://codeatoms.ai/hyper-ontology/>), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show water-gas-control-defence-us`. Both are in beta; access by request.

ABSTRACT

## The Answer Already Exists in the Systems the Operation Runs

These sovereign AI reference architectures answer one question for a municipal utility in the United States running water, wastewater and gas: if its office systems went down tonight, its operators could keep the plants running by hand, but could anyone prove that no command reached a controller?

The design reads 12 source systems through 2 adapter families into one object model of 16 objects, runs 7 services over it and opens 8 surfaces to the people who decide, with 2 models placed where the data is. This design puts one plant-side system on hardware the utility owns at the water plant that reads all three services' existing systems, gives every shift a brief, watches levels, residuals, run times and pressures against their bands, and interposes the three checks at the remote access connection, the engineering workstation and the cellular modems so no command reaches a controller without being a known thing, an allowed move, and a yes from the named person. When the office network goes down the plant side keeps watching, keeps its own immutable record, and produces the board's plain report on every crossing and every command within one hour; everything runs on US-origin open weights the integrator and state regulators can inspect, and switching the whole system off changes nothing at the plants.

The paper covers the operation and the problem its systems cannot answer, the constraints, the stack, the object model, ingestion, inference placement, the models and their licenses, the rollout and its proof, ownership, and finally how Praxis contextualized and reasoned the design.

---

![Figure 1. The design on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.](figures/figure_01.png)

Figure 1. The design on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.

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

The abstract claimed that this operation's question can be answered, in the pattern sovereign AI reference architectures follow, from data it already holds, on hardware it already owns, without replacing a single system of record. This chapter grounds that claim in the scenario: what the question is, what a late answer costs, and what the operation actually runs day to day.

### 1.1  The Question, the Data It Requires and the Regimes It Must Satisfy

The question is one sentence: when the office systems go down, are water, wastewater and gas still running, did anyone reach a pump, a chlorine feed or a gas regulator while the office was impaired, and which office-side problems could still spread toward the plant? The answer must exist within one hour, in plain language, for a board, the ratepayers and a state regulator to read.

The data it requires is already held. Firewall and integrator remote access logs record every crossing of the office-to-plant boundary. The remote access connection, the engineering workstation and the cellular modems are the three doors any command must pass, and the asset and account register holds the firmware and program versions, the backups and the list of who may connect. The water and wastewater control systems and the gas pressure monitoring system hold live state, the data historian holds the minute-by-minute baseline, and the operator shift logs hold the human context.

The answer must satisfy several regimes at once: a state utility regulator and an elected board oversee the utility, drinking water quality rules govern the water side, discharge permits govern the wastewater side, gas pipeline safety rules govern the regulator stations, and national cybersecurity and communications controls apply to critical infrastructure of this class.

### 1.2  The Documented Cost of the Problem

A combined water, wastewater and gas utility elsewhere in the United States found its office computer systems down in what its governing board later called a cybersecurity incident, and brought in outside specialists to investigate, contain and recover. Water production, treatment and distribution, wastewater collection and gas service kept operating, but administrative work was critically impaired, card payments stopped, and the utility faced exactly the proof problem this design targets: plants running by hand, and no quick way to show nobody reached a controller.

The cost of unheeded watching is old and well recorded. The public report into the Buncefield fuel storage terminal explosion found process safety management failures and complacency among its findings, the standing lesson that instrumentation nobody reads in normal times is indistinguishable from none at all (Ohsonline 2005). Regulators also act directly on supervision of safety systems, as when a petroleum safety regulator issued an order and a coercive fine after auditing an operator's electrical facilities and safety instrumented systems (Havtil 2021). For this operation, the cost of a late answer is a week of people reading logs nobody reads in normal times, while the board, the ratepayers and the state wait.

### 1.3  The Operation as a Scenario

The operation is a municipal utility in the United States running drinking water, wastewater and natural gas distribution from one office. The water side is a treatment plant of a few million gallons a day with finished water storage tanks and booster pump stations. The wastewater side is a smaller plant with remote stations reached over cellular modems. The gas side is fed from city gate regulator stations, with district regulators reporting pressure every minute.

About sixty people run the operation across three shifts: licensed water plant operators and wastewater operators around the clock, a water plant superintendent, a wastewater superintendent, a gas superintendent with a small crew, a distribution and collection crew, two instrument technicians, a general manager, and office staff covering billing, customer service and payments. A controls integrator programs the plant controllers and reaches them over a remote access connection, and an outside IT company looks after the office network, the billing system and the payment terminals. The utility has no security staff and has stated it will not hire any.

The physical environments are a control room at the water plant, a separate wastewater plant, unattended stations across the service area, two city gate stations and one office network joined to the plants by a single watched line. The design counts a dozen named source systems, more than a dozen named roles and several distinct operating places, and it places its compute on one 80 GB GPU-class card per server at the water plant with a warm spare, rolled out in four phases whose exit gates are drills rather than dates.

PART I · CHAPTER 2

## Every System Sees One Slice of the Operation

Each system of record sees its own part of the answer and none sees the whole.

Chapter 1 set out the question and the scenario that must answer it. This chapter walks the existing systems one by one, because the design's first obligation is to read them as they are, and shows what each sees and what each misses; Figure 2 sets six of them side by side.

### 2.1  What Each System Sees and Misses

The water plant control system sees the water side's telemetry and state, and it is the register of what the doors protect; it has no view of the wastewater or gas sides, and no view of who crossed into it from outside. The wastewater plant control system sees the same class of truth for wastewater, including its remote stations over their cellular modems, and it misses the water and gas sides and the crossing record in exactly the same way. The gas pressure monitoring system sees inlet and outlet pressure, flow and setpoint bands at every city gate station and district regulator, every minute, but it never sees a command, a setpoint write or the person behind one.

The data historian holds minute data for water and wastewater, which is the baseline and the lookback, but it holds no gas series, no sessions and no approvals. The work order system sees the work crews raised and closed, and misses the precursor deviations that never became work. The asset and account register, a spreadsheet, holds firmware versions, backups and every account that may connect, and it drifts from live plant state because nothing reconciles it. The three doors, the remote access connection, the engineering workstation and the cellular modems, are the paths commands travel, and today nothing at any of them records a command against the live equipment state it claimed to change. The firewall and remote access logs are the one existing record of who crossed in, and they say a session happened, not what it did or whether it matched the plant. The operator shift logs, on paper and spreadsheet, carry the human context no telemetry holds, unlinked to any of it.

### 2.2  What None of Them See Together

No system holds a command, its target controller, its register version, the live state of the equipment, the named approver and the outcome in one place, which is precisely the join the question needs, and Figure 2 shows their views converging on that absence. The cost in practice is what the scenario stated: when the office goes down the plants run by hand, and the proof becomes a week of people reading logs nobody reads in normal times, assembled by hand into an answer the board, the ratepayers and the state cannot check against the equipment's own record.

![Figure 2. Six of the systems, each seeing one part of the answer. The question needs all of them in one place at once.](figures/figure_02.png)

Figure 2. Six of the systems, each seeing one part of the answer. The question needs all of them in one place at once.

PART II · CHAPTER 3

## Four Constraints Shape Everything Downstream

The goals, the scoping decisions and the exclusions were fixed before any component was chosen.

Chapter 2 showed that each system holds a slice and none holds the join. Before a single component was chosen, four constraints were fixed, and every choice later in this design is downstream of them.

### 3.1  Constraint One: the Proof Must Be Produced by the Side That Survives

When the office network is down, the plants run by hand and the report must still come out within one hour, which means the immutable record, the report pipeline and the plain-language summary must all live plant-side and must survive the very outage that prompted them. This is hard in this industry because reporting normally lives in the office layer, because the record must be tamper-evident enough to stand before a board and a state regulator, and because an answer reconstructed after the fact from restored office backups is not an answer at all.

### 3.2  Constraint Two: Nothing Leaves the Boundary

Everything runs on utility-owned hardware at the water plant, with no dependence on an internet connection and no cloud, which is the discipline [sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) exist for: inference, memory and record all sit inside the utility's own boundary. This is hard in this industry because most AI tooling assumes connectivity, because the weights must be US-origin open weights that the integrator and state regulators can inspect, and because updates and evidence must arrive by one-way transfer into the plant rather than being pulled from outside.

### 3.3  Constraint Three: No Security Staff Will Be Hired

The utility employs about sixty people and has stated it will hire no security staff, so the design must be kept alive by the people it already has, with the two instrument technicians as named owners of the platform. This is hard in this industry because security tooling assumes a staffed operations center that watches it; the design substitutes automated watching that alarms on its own silent stop, scheduled drills, plain-language reporting and an annual review that is scheduled work rather than a hired function.

### 3.4  Constraint Four: Switching It Off Changes Nothing

The system reads the control systems and the historian and never sits in the control loop: if it is switched off, every plant and station runs exactly as it does today, and the gates hold commands without ever issuing them. This is hard in this industry because interposition at a door must fail toward today's operation rather than toward a new failure mode, and because a held command has to degrade to a phone call and a shift log entry, never to a lockout of plant equipment.

### 3.5  Scoping Decisions

Three scoping decisions buy the most in this design and cost the most, and Table 1 records them together so the trade is visible in one place.

Table 1 · Scoping Decisions

| Decision | What it buys | What it costs |
| --- | --- | --- |
| Plant-side placement on utility-owned hardware at the water plant | The watching, the record and the one-hour report survive an office outage, and no data leaves the boundary | The utility owns two servers and their care, with no capacity beyond the warm spare |
| Read-only posture toward the systems of record | No system is migrated or shadowed, and switching the design off changes nothing at the plants | The design writes only through existing doors, so briefs and work orders ride the paths crews already use |
| Watch-only operation before any gate enforces | Trust is earned against a stated per-shift false-alarm budget before a command can ever be held | The gates hold nothing during the watch period, which is accepted deliberately |

### 3.6  What the Design Chose Against

Table 2 records what the design picked, what each pick was made instead of and why, ending with what is out of scope, because the exclusions follow the utility's own stated requirements as much as the inclusions do.

Table 2 · What the Design Chose Against

| Where | What was picked | Instead of, and why |
| --- | --- | --- |
| Model licensing | US-origin open weights under Apache-2.0, gpt-oss-120b and Nomic Embed Text v2 MoE | Hosted frontier models, whose terms and origin would not let the integrator and state regulators inspect the weights |
| Compute | One 80 GB GPU-class card per server, two servers, live and warm spare | A frontier cluster or cloud capacity, both of which add the internet-dependent links the requirement forbids |
| Security posture | Automated watching, recorded doors, drills and an annual review | A staffed security operations center, because the utility will not hire security staff |
| Inference placement | A plant-side server in the control room environment | Edge compute at stations, tanks and regulators, because nothing new is mounted in hazardous or outdoor locations |
| Improvement | Plant-side memory loops the next run reads | Fine-tuning into weights, because unchanged weights stay inspectable for regulators |
| Out of scope | Replacing any system of record, sitting in the control loop, hiring or supplying security staff, cloud or internet-dependent services | Each exclusion follows the utility's own requirement, so the design reads systems rather than migrating them and holds commands rather than issuing them |

PART II · CHAPTER 4

## One Stack Runs From the Systems of Record to the Surfaces

Systems of record below, one object model in the middle, services and surfaces above.

Chapter 3 fixed the constraints that shape everything downstream: the platform never sits in the control loop, it must prove within an hour of an office outage that no command reached a controller unexplained, its weights must be inspectable by the integrator and by state regulators, and two instrument technicians must be able to keep it alive. This chapter turns those constraints into a stack, one that runs from the systems of record to the surfaces without replacing anything.

### 4.1  The Pattern and Why It Fits

The pattern has three tiers. Below sit the sources of record: twelve systems, from the water plant control system through the data historian to the operator shift logs, each remaining the utility's system of record for its own facts, read and never replaced. In the middle sits one object model: sixteen objects with typed links, held in the object model, with minute-resolution telemetry in InfluxDB 3 Core and every event moving on Apache Kafka. Above the model sit the services and surfaces: seven services do the platform's work, eight surfaces put that work in front of named people, and the general manager, the three superintendents and the board build their own agents and approval chains on the work surface.

The pattern fits because it joins rather than replaces: switched off, the control systems issue exactly the commands they issue today, so the plants degrade to present operation and nothing else. It also fits the supervisory eye, because a regulator reading electrical facilities and safety instrumented systems can work from the object model's record, and comparable supervision has ended in an order and a coercive fine where such systems fell short (Havtil 2021). Figure 3 shows the layered stack with the count at each layer, and Table 7 sets the layer-by-layer choices in the same terms: layer, component, choice and why.

![Figure 3. The layered stack: 12 sources, 2 adapter families, 16 objects, 7 services and 8 surfaces.](figures/figure_03.png)

Figure 3. The layered stack: 12 sources, 2 adapter families, 16 objects, 7 services and 8 surfaces.

Table 7 · Architecture, Layer by Layer

| Layer | Component | Choice | Why |
| --- | --- | --- | --- |
| Event streaming and messaging | by class, no product named | Product | Apache Kafka (KRaft, self managed) |
| The ontology or graph store | by class, no product named | Product | the ontology and graph store |
| Time series and telemetry storage | by class, no product named | Product | InfluxDB 3 Core |
| Video ingest, recording and management | by class, no product named | Not needed | The design adds no cameras: the plants and stations are watched through their existing control systems, the gas pressure monitoring system and the historian, per the requirement's own inventory. |
| Edge model serving | by class, no product named | Not needed | No inference runs at the tanks, boosters, the stations or regulators: every model runs on the plant-side server at the water plant, and station telemetry arrives over the existing radio and cellular paths. |
| On site language model serving | by class, no product named | Product | vLLM |
| Object tracking and trajectory forecasting | by class, no product named | Not needed | No cameras and no tracking duties exist in this design; the watched objects are telemetry series and command streams, not moving boxes. |
| Edge orchestration of containers | by class, no product named | Product | K3s |
| An air gapped artifact and model registry | by class, no product named | Product | Harbor |
| Labelling and retraining | by class, no product named | Not needed | Under system of context nothing is fine tuned, trained or distilled into weights for this utility: the models are pretrained US-origin open weights and improvement runs through the plant-side memory loops, which is also what keeps the weights inspectable for the integrator and state regulators. |
| Time synchronisation across sensors and systems | by class, no product named | Product | Chrony |
| Observability of the running system | by class, no product named | Product | Prometheus, Grafana and Loki |

### 4.2  The Stack Stage by Stage

Table 3 walks the stack stage by stage, naming what each stage is responsible for and the components that carry it; the stages are also the maintenance boundaries the two instrument technicians will own, and the adapter stage is the one path by which anything enters.

Table 3 · The Stack, Stage by Stage

| Stage | What it is responsible for | How |
| --- | --- | --- |
| Sources | Holding the facts of record for water, wastewater, gas, assets, work and people | Twelve named systems, from the water plant control system to the operator shift logs, each its own system of record |
| Sensing | Turning physical state into signals worth watching | Existing telemetry: gas pressure every minute at the city gate stations and district regulators, station controllers over cellular, tank and clearwell levels, the chlorine residual analyzer, plus Malcolm with Hedgehog passive taps and door proxies at the three doors |
| Adapters | Owning each source's read contract | Two adapter families, integration and telemetry, one mapping layer built per source system |
| Object model | Joining the sources into one argument | Sixteen objects with typed links in the object model, minute data in InfluxDB 3 Core, events on Apache Kafka in KRaft mode |
| Inference | Running every model plant-side | gpt-oss-120b and Nomic Embed Text v2 MoE served by vLLM on one 80 GB card per server, two servers, live and warm spare |
| Services | Doing the platform's work | Seven services: the plant, one system for three services, drills and compliance, shift briefs and watching, the doors, who may do what, and the line between office and plant |
| Surfaces | Putting the work in front of named people | Eight surfaces: two morning briefs, two approval queues, gas pressure trends, the one-hour board report page, platform health and the brokered session view |

### 4.3  A Reusable Pattern

A team carrying a similar brief can reuse the shape and swap the contents. The shape is this: sources of record below, one adapter per source owning its read contract, one object model joining them, services and surfaces above, and every model running on hardware the utility owns inside its own boundary. A reader comparing this design against other sovereign AI reference architectures will recognize the same commitment in all of them, intelligence that stays where its data was produced. What each team swaps is the object inventory, the source list, the bands and the doors; what each keeps is the adapter contract, the immutable plant-side record, and the rule that no command reaches a controller without a named person's yes. Swap those three away and the shape stops being reusable, because the proof and the human loop are the parts the outage question actually turns on.

PART II · CHAPTER 5

## Sixteen Objects Turn Operational Data Into One Argument

The object model is the join the systems never made.

The stack in Chapter 4 places one object model between the sources and the surfaces. This chapter defines what that model holds, and why sixteen objects with typed links can answer in one traversal what a week of people reading logs answers today.

### 5.1  Every Object and the Typed Links Between Them

The model holds sixteen objects. Two are sites: the water plant and the wastewater plant. Four are the watched water and wastewater assets: the finished water storage tank, the booster pump station, the wastewater station and the plant controller that runs them. Two are gas assets: the city gate regulator station and the district regulator station, telemetered every minute. One is a person, the operator on duty. Four are events and records: the remote session, the command at the door, the approval and the work order. Two are records the crews already keep: the shift log and the asset and account register. One is a document: the board report. Table 8 records each object, the system it is anchored in and its typed links, and Figure 4 draws all sixteen with the links between them.

Typed links are what make the model an argument rather than an archive. Asked who touched a chlorine feed while the office was down, a document store returns documents whose words match the question; the object model walks the command at the door to the approval and its named approver, to the remote session and the door it crossed, to the plant controller and the register's program version, and to the shift log entry written that shift, one traversal with the answer and its evidence attached. The design keeps a person in that chain for a documented reason: in an electric sector with high fatality rates, devices that act without a named person's check have played a role in fatal accidents (Scielo n.d.). Here, every command is a record that names who said yes.

![Figure 4. The sixteen objects of the model and the typed links that let a query reach across them.](figures/figure_04.png)

Figure 4. The sixteen objects of the model and the typed links that let a query reach across them.

Table 8 · The Object Model

| Object | Anchored in | Typed links |
| --- | --- | --- |
| Water Plant | Water plant control system | keeps: Shift Log |
| Wastewater Plant | Wastewater plant control system | keeps: Shift Log |
| Finished Water Storage Tank | Water plant control system | no typed link recorded |
| Booster Pump Station | Water plant control system | no typed link recorded |
| Wastewater Station | Wastewater plant control system | no typed link recorded |
| City Gate Regulator Station | Gas pressure monitoring system | no typed link recorded |
| District Regulator Station | Gas pressure monitoring system | no typed link recorded |
| Plant Controller | Asset and account register | no typed link recorded |
| Operator on Duty | Operator shift logs | controls: Plant Controller; writes: Shift Log; grants: Approval |
| Remote Session | Remote access logs | produces: Command at the Door |
| Command at the Door | record | needs: Approval |
| Approval | record | no typed link recorded |
| Work Order | Work order system | cites: Asset and Account Register |
| Shift Log | Operator shift logs | names: Operator on Duty; covers: Plant Controller |
| Asset and Account Register | Asset and account register | gates: Remote Session |
| Board Report | record | itemizes: Command at the Door |

### 5.2  The Human Loop and the Hosting Posture

The human loop lives in the record objects, not in the telemetry. An approval moves from requested to approved or declined by a named person whose identity proof is checked against the plant-side store; a command at the door is held, refused or executed on a three-check verdict that ends with that approval; a shift log entry an agent writes is flagged for review until an operator accepts it; a work order is assigned to a crew and closed with a note. Operators on duty keep control of setpoints inside the band, and the board keeps the report. The hosting posture keeps that loop inside the boundary: the whole model runs on hardware the utility owns at the water plant, with no cloud and no dependence on an internet connection; identity is issued plant-side through Keycloak; the one path outward is one-way, Lidi over a hardware data diode; and the platform's writes are limited to entries in the operator shift log and work orders raised where the crews already live, never a write to a controller or to any system of record's own data.

### 5.3  One Object in Its Recorded Form

One object shows the shape every object shares: the water plant, in its recorded form below, carries an identifier, a label, a kind, properties, a status vocabulary and links. The command at the door, the object the whole design turns on, is recorded the same way.

```
{ "id": "water-plant", "label": "Water Plant", "kind": "site", "anchored_in": "Water plant control system", "properties": [ "Design flow", "Intake pumps", "Filters", "Chemical feed trains", "Clearwell", "High service pumps", "SCADA server and operator screens", "Licensed operators per shift" ], "status_vocabulary": [ "Running normal", "Running by hand", "Watch item raised" ], "links": [ { "to": "shift-log", "label": "keeps" } ] }
```

PART II · CHAPTER 6

## Every Source Enters Through an Adapter, Never Directly

Nothing reaches the object model except through an adapter that owns its contract.

Chapter 5 defined the sixteen objects the model holds. This chapter defines how anything reaches them: through an adapter that owns its read contract, never directly, so that no source system is ever coupled to the platform's shape.

### 6.1  Every Named Source and Its Provenance Class

Twelve sources feed the platform, and every one carries the operator provenance class: a system the utility already owns and runs, read only, never written and never replaced. The integration reads the water plant control system, the wastewater plant control system, the gas pressure monitoring system, the data historian, the work order system, the asset and account register, the firewall and remote access logs, and the operator shift logs; it also watches the three doors, the integrator's remote access connection, the engineering workstation and the cellular modems, which are sources of crossings and commands rather than of telemetry. The twelfth read path is the design's own: the Malcolm with Hedgehog passive taps placed at the watched office-to-plant line, which see the traffic the existing logs were never asked to keep. Figure 5 maps each named source to its provenance class and its adapter path, and the map is the contract register the instrument technicians maintain.

![Figure 5. The named systems, the adapter path each one takes, and the object model they all map into.](figures/figure_05.png)

Figure 5. The named systems, the adapter path each one takes, and the object model they all map into.

### 6.2  What the Adapter Tier Guarantees

Two adapter families own all twelve contracts. The telemetry adapter brings minute data off the control systems, the gas pressure monitoring system and the historian; the integration adapter takes scheduled reads of the work order system, the register, the logs and the doors. The tier guarantees four things. It is read-only: no adapter holds credentials that can write to a source. It pins each contract to a schema and a version, and quarantines rather than ingests when a source changes shape, so a mapping drift can never silently corrupt the object model. It fails loudly: the public report on the Buncefield incident found process safety management failures and complacency among its findings (Ohsonline 2005), and a quiet gap in the data is the same class of failure, so a missed scheduled read alarms on the platform health surface rather than passing unnoticed. And the mapping layer built per source is the work itself, because nothing on the shelf speaks these twelve systems; that layer, labelled and versioned, is what the design hands the utility.

### 6.3  The Event Backbone

Behind the adapters, Apache Kafka in KRaft mode, self managed on the two plant-side servers, moves every reading and every command event. Events are keyed by station, door and controller, so each watched thing sees its own events in order, and order is what the three checks consume: the verdict on a command must follow the telemetry that command was matched against, or the verdict is not evidence. Delivery is at least once with idempotent consumers, so a retry can never double-raise a work order. Buffering is on local disk with retention, so a silent cellular modem or a lost radio path backfills when the link returns, and the station's modem-silent status is itself a watched signal rather than an invisible hole. Replication runs between the live server and the warm spare, so a single hardware failure loses no event, and chrony fed by the grandmaster keeps one clock behind every timestamp the immutable record relies on.

PART II · CHAPTER 7

## Inference Belongs Where the Data Is

Each tier runs what its data and its link can carry.

Chapter 6 ended at the event backbone, where every adapter's messages arrive in order on the plant side. This chapter places the reasoning that consumes them: what computes where, on what hardware, against which clocks, and what happens when a path breaks.

### 7.1  One Tier, Where the Data Already Is

The design runs all inference on a single tier, the plant-side server at the water plant, and places none anywhere else. No model runs at the finished water tanks, the booster pump stations, the wastewater lift stations or the district regulators: the stack card records that decision explicitly, because the inference hardware sits in a server room in a controlled indoor environment, and nothing new is mounted in any hazardous or outdoor location. Station telemetry arrives over the existing radio and cellular paths and is reasoned over centrally. Figure 6 shows the tier, what runs on it, and what crosses the boundary to reach it. Two models share that tier. The work surface model files 117B parameters, and the sizing rule prices it in memory: at 0.5 bytes per parameter under the frontier footprint rule, the weights are 58.4 GB, and multiplying by 1.2 for KV cache and activations gives 70.1 GB the GPUs must hold. One 80 GB HBM-class card on the live server holds the 70.1 GB, and a second server with the same card stands as a warm spare, so a hardware failure degrades nothing at the plants. The model card adds its own figures: the checkpoint is 60.8 GiB with the mixture-of-experts weights in MXFP4 at 4.25 bits and the rest at 16 bit, about 234 GB if expanded to full precision, with about 4.8 GiB of KV cache headroom. The embedding model is a 475M-parameter mixture of experts at about 0.95 GB in fp16, and all of its parameters stay resident because the index over the register, the shift logs, the manuals and the work order history is queried on the same server.

![Figure 6. Where each tier runs, what runs there, and what crosses the boundary: telemetry and sessions inward, evidence outward one way.](figures/figure_06.png)

Figure 6. Where each tier runs, what runs there, and what crosses the boundary: telemetry and sessions inward, evidence outward one way.

### 7.2  The Latency Budget

The design runs on three clocks, none of them sub-second. Gas pressure telemetry arrives every minute from every city gate station and district regulator, which bounds the deviation watch. The morning brief rides once per shift, assembled from the overnight record. The board report is due within one hour of an office-down event, which is the one hard deadline the requirement states. The doors are the one interactive path, and their budget is measured in sequence rather than in seconds: a command holds at the door until the three checks and a named approval complete, and a command that gathers neither expires unacknowledged rather than passing late. Slow means held, never executed and hoped for, which turns the latency budget itself into a safety property.

### 7.3  What Crosses the Boundary, and What Fails

Three things cross the boundary, and none of them touches the internet. Telemetry crosses inward over the existing radio and cellular paths. Integrator sessions cross inward through one brokered, recorded remote access door. Evidence crosses outward over a one-way transfer, Lidi over a hardware data diode, so the record can leave the plant side with no return path, and time reaches every component from a GNSS-disciplined PTP grandmaster. When the link fails, the plant side keeps watching, keeps its own immutable record and produces the report from local state. When power fails, the UPS and clean shutdown protect the record that must survive an office outage. When the update path fails, the air-gapped Harbor registry holds the next version while the running one keeps serving, and the weights remain inspectable for the integrator and state regulators throughout. The failure that matters most is the watch layer silently stopping, because a supervisor that confirms nothing tells nobody anything: a Norwegian regulator issued an order and a coercive fine over the state of safety instrumented systems that had gone unverified in just that way (Havtil 2021). The platform therefore monitors its own health locally and alarms on silent stop, and every drill checks that the report exists, not just that the plants ran. Switched off entirely, every plant and station runs exactly as it does today, which is the boundary the whole placement defends.

PART II · CHAPTER 8

## The License Decides What the Operator Can Own

Every model was chosen against its license before its accuracy.

Chapter 7 fixed where the models run and what each tier can carry. This chapter fixes which models they are, and shows that the license, not the benchmark, decided each one.

![Figure 7. The two models, their placement, and the work each one does.](figures/figure_07.png)

Figure 7. The two models, their placement, and the work each one does.

### 8.1  Two Apache-2.0 Models, Both of United States Origin

Figure 7 sets the model stack, and it is short by design: one work surface model, one embedding model, nothing else. The work surface model is gpt-oss-120b, 117B parameters in the sizing record, a mixture-of-experts architecture with its expert weights in MXFP4, served under vLLM on the plant-side server at the water plant. Its role is the agentic work surface and ontology maintenance: the morning briefs, the approval chains, the deviation rules and the held-command review, all built and tuned by the general manager, the three superintendents and the board on the surface itself. Its license is Apache-2.0, whose terms let the holder keep, inspect, run and modify its own copy with no usage-based trigger, and that permissiveness is the stated reason for the choice: it is a permissively licensed United States-origin model of its class, so the integrator and the state regulators can inspect the weights directly, and under the system of context nothing is fine tuned, trained or distilled into them, which keeps them inspectable for good. Improvement runs through the plant-side memory loops instead. The embedding model is Nomic Embed Text v2 MoE, 475M parameters, a mixture of experts with Matryoshka truncation for the plant-side index, about 0.95 GB at fp16 and about 0.5 GB at 8 bit, with the float32 download at about 1.9 GB. It builds the retrieval index over the asset and account register, the shift logs, the manuals and the work order history that the briefs cite. It was chosen over BGE-M3, which is not of United States origin and so fails the origin rule for this critical-infrastructure buyer. License first, accuracy second is the working order, and it is the same order sovereign AI reference architectures follow when the utility must be able to own what it depends on.

### 8.2  The Model and Equipment Register

Table 4 collects the choices this chapter and Chapter 7 made, one row per choice, each with the reason it holds its place: the two models, the hardware classes and sizing rules they run under, the sensing that feeds them, the patterns the design stands on, and the ground the whole stack runs on. Read together, the rows are the answer to the chapter's claim: every one of them can be held, inspected or swapped by the utility without a vendor's permission.

Table 4 · Model and Equipment Register

| The choice | What was picked | Why here |
| --- | --- | --- |
| Work surface model | gpt-oss-120b, 117B parameters, mixture of experts, MXFP4 | Permissively licensed United States-origin model; Apache-2.0 lets the integrator and state regulators inspect the weights |
| Embedding model | Nomic Embed Text v2 MoE, 475M parameters, fp16 | United States developer, Apache-2.0; chosen over BGE-M3, which fails the origin rule |
| Inference hardware | 80 GB HBM GPU class, one card per server, live plus warm spare | 70.1 GB to hold after the sizing rule; a failure degrades nothing at the plants |
| Sizing rule | Frontier model GPU footprint rule (vLLM, SGLang) | 0.5 bytes per parameter at INT4, times 1.2 for KV cache and activations |
| Time | GNSS-disciplined PTP/NTP grandmaster, OCP Time Card class | Crossings and commands share one clock that survives the office |
| One-way transfer | Lidi (ANSSI) over a hardware data diode | Evidence leaves the plant side with no return path |
| Sensing | Minute-scale gas telemetry, passive taps at the watched line, door proxies | Watching without cameras or new field hardware |
| Network monitoring | Malcolm with Hedgehog sensors | Sees the office-to-plant line the report is built from |
| Serving and registry | vLLM on k3s, Harbor as the air-gapped registry | Updates carried in; the running version keeps serving when the path is down |
| Ground | The utility's own servers at the water plant | No internet, no cloud; switched off, every plant runs as it does today |

PART III · CHAPTER 9

## Shadow Mode Comes Before Any Flag Is Trusted

The rollout earns each phase at a gate the utility can read.

Chapter 8 fixed the licenses and the hardware the models run on. This chapter sequences the work so that every capability is earned at a gate the utility can read, and nothing enforces until the drill proves it.

### 9.1  Phases, Gates and Requirement Coverage

The rollout carries 21 items in four phases, and each phase ends at a gate the utility can inspect rather than a promise it must take on trust. Figure 8 lays the four phases side by side with their item counts, their workstreams and the gate each one must pass. Phase 1, watching on the water service, carries 8 items across three workstreams: Drills and compliance, One system for three services, and The plant. Its gate is the plant-side platform running at the water plant on the utility's own hardware, with the ontology foundation layer and the plant-side memory in place and the first read paths live against the water plant control system and the data historian. Phase 2 carries 9 items across six workstreams: Drills and compliance, Shift briefs and watching, The doors, The line between office and plant, The plant, and Who may do what. Its gate is the plant-side identity and approval store, and its items include the morning brief across the three services, deviation watching against the bands, and work orders raised where the crews already live. Phase 3, enforcing and the drill, carries 3 items in the Drills and compliance, Shift briefs and watching, and The doors workstreams. Its gate is the enforcing cutover, which opens only when the office-down drill passes with the report clock measured, and the drill itself is a gated exit criterion before any gate at any door holds a real command. Phase 4 carries 1 item: steady operation and the annual review as scheduled work. Requirement coverage closes the loop against the utility's stated requirements: 4 covered, none partial, none in gap. The four requirements, in the utility's own framing, are that the plants keep running when the office systems go down, that the design prove no pump, chlorine feed or gas regulator was reached, that it know which office problems could spread to the plant, and that everything run on hardware the utility owns with no internet and no cloud.

![Figure 8. The four phases and their gates, and coverage of the 4 requirements across them.](figures/figure_08.png)

Figure 8. The four phases and their gates, and coverage of the 4 requirements across them.

### 9.2  What the Rollout Measures

The rollout measures five things, and each one is a number a shift can read. First, the report clock: the office-down drill measures whether the board report, every office-to-plant crossing and every command that reached a controller, is ready within one hour. Second, the false-alarm budget: watch-only operation runs with a stated per-shift budget, and every would-be hold and every alarm that fired without a finding is reviewed weekly, with thresholds lowered only while detection still improves. Third, the platform's own health: the system alarms on its own silent stop, because a watcher that stops silently confirms nothing, and every drill checks that the report exists, not merely that the plants run. Fourth, register currency: conflicts between the asset and account register's working copy and live plant state are counted and flagged to a named owner rather than silently resolved. Fifth, the closure loop: work orders raised from precursor deviations are tracked to closure by the crews that received them, which is the measure of whether the loop actually closes.

### 9.3  Failure Modes

Table 5 states what fails and what the design does about it, and each row is a failure mode the design reasoning recorded.

Table 5 · Failure Modes

| What fails | What the design does |
| --- | --- |
| The watch layer is attacked or silently stops, and nobody notices until the office goes down and the report is empty | The platform monitors its own health locally and alarms on silent stop; every drill checks the report exists, not just that the plants are running |
| False alarms train operators to ignore the gates and the brief | Watch-only operation with a stated per-shift false-alarm budget, weekly review of every would-be hold and every alarm without a finding, thresholds lowered only while detection still improves |
| A utility of about sixty people with no IT or security staff cannot keep the platform alive after the builders leave | The two instrument technicians are named owners with their own surfaces, the stack is two servers with a warm spare, everything degrades to exactly today's operation when switched off, and the annual review is scheduled work |
| The integrator's remote access path stays the standing open door | The inline gate brokers and records every session, vendor accounts are reconciled against the register on a schedule, and no session reaches a controller without the three checks |
| The register spreadsheet drifts from live plant state, so version checks refuse good work or pass bad work | Scheduled read with conflicts flagged to a named owner, and the logic-download refusal itself forces register currency through change control |
| The office-down drill reveals the one-hour report cannot be produced in an hour | The report is a standing pipeline over the immutable record, not an ad hoc query, and the drill is a gated exit criterion with the clock measured before enforcing begins |

### 9.4  Lessons

**Watch the watcher before anything else.** A sensing layer that runs unconfirmed proves nothing, and a silent stop is indistinguishable from an all-clear until the day the report is empty. The design treats its own health as a signal of the same rank as tank level or regulator pressure, and every drill checks the report exists before it checks anything else. Alarm discipline is a budget, not a hope. Alarms that fire without findings train operators to look away, the same drift from routine vigilance that the Buncefield findings named as complacency in a safety-managed plant (Ohsonline 2005). The false-alarm budget makes that drift a measured number the superintendents review weekly, and thresholds move only while detection is still improving. Make the drill the gate. Regulators act after incidents, by investigation and fine, as an Australian arc flash fatality prosecution shows (VIC 2023), but an operator of this size cannot wait for that instruction. The office-down drill is the exit criterion, with the report clock measured, before a single gate at a single door holds a real command.

### 9.5  What Is Still Open

Three questions remain open, and settling each would change a real decision. The continuous sensing offer at the critical tier is undecided: accepting it would extend the watched line to more of the office-to-plant crossings and raise the false-alarm budget the shifts must absorb. The integrator's contract language for brokered, recorded sessions is unsettled: without it, the inline gate at the remote access door depends on a commercial agreement rather than a technical control, and settling it would close the remote desktop door of the 2021 water plant intrusion by contract as well as by gate. The board's sign-off on the report's plain-language format is pending: settling it fixes the one-hour pipeline's final form, and leaving it open leaves the report's most-read page unconfirmed by the people it is written for.

PART III · CHAPTER 10

## The Intelligence Should Stay with the Operation That Produced It

What the design builds belongs to the utility.

Chapter 9 sequenced the build and its gates. This chapter settles the question the gates protect: who owns what the design builds once the last phase closes.

### 10.1  What the Operator Holds

The object model is the utility's from the first read path onward: 16 objects, from the two plants to the board report, anchored in the utility's own named systems, with every typed link and every status vocabulary held on plant-side hardware the utility owns. Nobody else holds a copy, because no path exists for one to leave. The weights are the utility's in the strongest available sense: both models are Apache-2.0 licensed, US-origin open weights, so the license imposes no field-of-use restriction and no termination trigger on a public utility holding them, and the integrator and state regulators can inspect the weights directly. There are no fine-tunes to own, because nothing is trained or distilled into weights for this operator: improvement runs through the plant-side memory loops, which keeps the weights exactly what the license published. The decision record is the utility's as evidence, not just as data: the immutable plant-side record of every crossing, every command at the doors, every approval by a named person and every three-check verdict is the substance of the board report, and it survives an office outage because it was never written to the office. The boundary is the utility's to administer: the watched line between office and plant, the one-way transfer out of the plant-side trust zone, and the register of who may connect are all controlled by the utility's named people, the two instrument technicians as owners, with vendor accounts reconciled on a schedule.

### 10.2  The Offer Behind the Design

CodeNinja designed this system on Praxis, its platform for designing physical AI systems, and each element of it maps to a part of what CodeNinja builds: the deviation watching over levels, residuals, run times and pressures is Adaptive Operations, sensing and forecasting physical behavior; the approval queues, holds and refused downloads, where a recommendation is surfaced and a named person decides, are Decision Systems; the 16-object model at the center is Hyper Ontology; the plant-side surface on which the general manager, the three superintendents and the board build and tune their own agents, approval chains and briefs is Hyper Pragma; and the whole posture, weights the utility holds on hardware the utility owns inside its own boundary, is Sovereign Infrastructure.

PART IV · CONCLUSION

## The Pattern Repeats Wherever Systems of Record Do Not Meet

Seen whole, the design is one object model over the systems a municipal water, wastewater and gas utility in the United States already runs, with inference placed where the data is and every decision left to a named person.

Running the same shape elsewhere takes the same four things: the named systems, an object model anchored in them, a first gate that can stop the work cheaply, and the license posture that lets the utility own what it learns.

PART IV · CHAPTER 11

## How Praxis Contextualized and Reasoned This Design

Every choice above traces back to something Praxis recorded reading.

Chapter 10 settled who owns what the design builds. This chapter shows how the design itself was produced, so any choice in it can be traced back to what justified it (Figure 9). Every design in this series is produced on Praxis, and this chapter lets a reader follow the chain from the utility's ask to the equipment the reasoning landed on. Figure 9 shows that chain: the ask, the family and industry assigned, what Praxis read, the eight lenses, the patterns and the equipment classes.

### 11.1  Contextualizing the Ask

The ask reached Praxis in the utility's own words: keep water, wastewater and gas running when the office systems go down, and prove the plant was never touched. Praxis assigned it to the energy and utilities family in the United States. Praxis read the requirement record itself: the utility's account of what it runs and at what flows, the count of about sixty people and their roles across three shifts, the inventory of its named systems including the three doors, the statement that it has no security staff and will hire none, and the stack, model and hardware cards the design is built from.

![Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.](figures/figure_09.png)

Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.

### 11.2  The Lenses

Table 6 states what each of the eight lenses could see, what it cited, and what it contributed to the design.

Table 6 · The Lenses and What They Contributed

| Lens | Could see | Cited | What it contributed |
| --- | --- | --- | --- |
| First principles | no corpus shelf | 2 | The utility and industrial control briefs grounded the asset-to-alert-to-work-order loop as the ontology's core pattern: a deviation is a first-class object linked to the exact asset and resolved by a work order, never a status edit. |
| Case studies | the case study shelf | 3 | A public CISA advisory (AA20-049A) on ransomware at a natural gas compression facility, where an IT-to-OT crossing caused a loss of view that stopped the plant though its controllers were untouched, is this requirement's why now and set the watch-only period before enforcing. |
| Tooling and recency | the tooling and recency shelf | 6 | The tooling notes gave the watch-and-record layer: Malcolm v26.12.0 for passive OT visibility (eleven security fixes that demand a named patch owner), ICSNPP Zeek parsers, and Apache Guacamole as the brokered session door. |
| Hardware and equipment | the hardware and equipment shelf | 4 | The 80 GB HBM GPU class note sized the plant-side inference server (117B MXFP4 weights fit one card; a 48 GB card cannot hold them); the ANSSI Lidi note gave the one-way transfer path out of the plant over a hardware diode. |
| Rules and regulations | the rules and regulations shelf | 2 | SDWA section 1433 (AWIA section 2013) obliges the utility to cover electronic and automated systems in its risk and resilience assessment and review it every five years, so the design ships a security and resilience annex. |
| Approach | the approach shelf | 2 | The OT/IT zones-and-conduits rule made the zone diagram a phase one deliverable signed by the control engineer, not IT, with the first conduit defaulting to one direction out of the control zone. |
| History | the history shelf | 1 | A 2021 US water treatment plant intrusion through a remote desktop on an operator screen handed the plant to whoever held the session, and what saved the day was a person watching the screen, not a control; so the doors here are brokered, logged and gated. |
| Domain fusion | no corpus shelf | 2 | Fused, not bolted: the system of context pattern (systems of record below, one object model in the middle) is fused with the utility's own rule that the three services run and are defended in one system, not two. |

### 11.3  Patterns Adopted and Set Aside

Three patterns were adopted, each traced to a lens. The watch-only period before enforcing came from the case-studies lens, because every cited investigation began after the harm. The self-health alarm came from first principles, because a watcher that stops silently is worse than no watcher. The one-way transfer out of the plant-side zone came from the hardware lens, because the report must leave without opening a return path. Set aside with reasons: cameras, tracking and edge inference at the stations, tanks and regulators, because the utility's own systems already hold the telemetry the requirement names; a frontier-class GPU cluster, because the committed work-surface model at 117 billion parameters sits under the 300-billion threshold and fits one 80 GB card; and any labelling and retraining layer, because untrained, inspectable weights are exactly what the integrator and state regulators can examine.

### 11.4  Where the Reasoning Lands

The reasoning lands on four equipment classes: the 80 GB HBM GPU class, with the frontier sizing rule applied to the filed parameter count; the data diode carrying one-way transfer; the PTP grandmaster in the Open Time Card class; and the protocol-aware OT firewall class at the watched line. Everything above those classes, the 16 objects, the 12 sources, the two adapter families, the three checks, the phases and their 21 items, is design recorded on Praxis from the utility's own requirement. Everything shown in this paper was recorded reading, and nothing is inferred.

Appendix A

## What the Utility's Own Inference GPUs Cost Over Three Years

The paper is written for a municipal utility in the United States running water, wastewater and gas, with every model running on hardware the utility owns at the water plant, with no cloud and no dependence on an internet connection (chapter 3, section 3.2; chapter 7). This appendix therefore prices for the United States, with the national average industrial and commercial electricity prices for power and the AWS US East (N. Virginia) region, us-east-1, as the rental reference. The design has one GPU hardware line: "80 GB HBM GPU class, one card per server, live plus warm spare" (Table 4, "Inference hardware"), serving gpt-oss-120b and Nomic Embed Text v2 MoE on vLLM (chapter 7, section 7.1; chapter 8). There is no edge tier and no compute at the stations, tanks or regulators. The paper sizes the cards, not the two servers around them, and gives no power figure, so this appendix prices the two cards with support and their maximum power draw and leaves the host chassis out rather than guess one. The cards are priced two ways: owned, from a published reseller price with support and power added, and rented, from the AWS price files for us-east-1, on demand and on the two three year all upfront plans. Every input is dated and cited, and the arithmetic is shown.

### A.1 The Answer

Owning the two cards for three years costs **about 73,800 US dollars**, inside a range of 70,500 to 78,500. Renting the same two 80 GB GPUs around the clock, one live and one standing by, costs **about 136,000 dollars** on the deepest three year commitment (an AWS EC2 Instance Savings Plan, all upfront, for two p5.4xlarge instances in US East (N. Virginia)), **about 241,000 dollars** on the three year Compute Savings Plan, all upfront, and **about 361,600 dollars** on demand. Against the deepest commitment, ownership of the cards costs **a little over half** (73,805 / 135,966 = 0.54, and 0.52 to 0.58 across the range); against on demand, about a fifth (73,805 / 361,613 = 0.20). The rented instances include their host servers and the owned line does not, so these ratios favour ownership by the price of two host servers, which the paper does not size. If the region's own failover stood in for the warm spare and only the live instance were rented, the deepest plan would cost 67,983 dollars, and the two owned cards would cost about the same (73,805 / 67,983 = 1.09). Renting is a price reference only: every rented option would put the historian, the remote access logs and the immutable record of every crossing and command outside the plant and onto an internet connection, which the utility's own requirement rules out (chapter 3, section 3.2; Table 2, "Compute"; Table 4, "Ground"). Both models carry Apache-2.0 (chapter 8; Table 4), so there is no license line.

### A.2 What the Hardware Would Cost

| Option | Basis | Three year cost (USD) |
| --- | --- | --- |
| Owned, at the water plant | Two H100 80 GB PCIe cards, one per server, with support and power, host servers excluded, broken out below | 70,500 to 78,500, typical 73,800 |
| AWS, US East (N. Virginia), on demand | Two p5.4xlarge, each one H100 with 80 GB of HBM3 (AWS 2026c), at 6.88 dollars an hour each (AWS 2026b), 52,560 instance hours; outside the plant | 361,613 |
| AWS, US East (N. Virginia), three year Compute Savings Plan, all upfront | Two p5.4xlarge at 4.58483 dollars an hour each (AWS 2026a), 52,560 instance hours; outside the plant | 240,979 |
| AWS, US East (N. Virginia), three year EC2 Instance Savings Plan, all upfront | Two p5.4xlarge at 2.58688 dollars an hour each, the deepest three year plan for this instance in the region (AWS 2026a), 52,560 instance hours; outside the plant | 135,966 |

The purchase option priced as the rental reference is the three year EC2 Instance Savings Plan, all upfront, the lowest three year rate the us-east-1 file lists for p5.4xlarge: the partial upfront and no upfront three year Instance plans list 2.752 and 2.97216 dollars an hour (144,645 and 156,217 for two instances over three years) (AWS 2026a). Two single GPU instances are priced because the paper's design is two servers of one card each; an eight GPU p5.48xlarge would rent six cards the design does not use. Egress, storage, the network link to the region and the operating system's own support are excluded, and the all upfront plans are paid in full on day one, so every rented figure is a floor.

The owned line, item by item:

| Line | Basis | Three year cost (USD) |
| --- | --- | --- |
| Cards | Two Supermicro GPU-NVH100-80, NVIDIA H100 80 GB HBM3 PCIe 5.0 card (NVIDIA part 900-21010-0000-000), 350 W each, listed at 27,295.40 dollars each and marked out of stock (Supermicro 2026) | 54,591 |
| Support | 8 to 12 percent of hardware value a year (Introl 2026), 10 percent typical, over three years | 13,102 to 19,653, typical 16,377 |
| Power | 2 x 350 W (Supermicro 2026) x 26,280 hours = 18,396 kWh, times a power usage effectiveness of 1.6 (above the 1.54 industry average, Uptime Institute 2025) = 29,434 kWh, at the United States average industrial price of 9.64 cents per kWh or the average commercial price of 14.47 cents per kWh, August 2026 (EIA 2026) | 2,837 to 4,259, typical 2,837 |
| **Total** | Low: 8 percent support, industrial price. High: 12 percent, commercial price. Typical: 10 percent, industrial price, because a water treatment plant with its pumps buys power as an industrial load, though the paper names no state and no tariff | **70,530 to 78,503, typical 73,805** |

The power line is a ceiling: it takes both cards' maximum draw around the clock, while one card is a warm spare, the deviation watch runs on the minute and the morning brief once per shift (chapter 7, section 7.2), so the cards will rarely hold full draw. It uses national average prices because the paper names no state; the utility's own tariff will differ. The card price is the one read on 15 December 2026, when the reseller listed the card out of stock; re-reads on 17 and 20 December 2026 were refused by the store, a written quote will differ, and the price is before sales tax, freight and installation.

Why this hardware: the paper's sizing line is explicit: 117B parameters at "0.5 bytes per parameter under the frontier footprint rule, the weights are 58.4 GB, and multiplying by 1.2 for KV cache and activations gives 70.1 GB the GPUs must hold" (chapter 7, section 7.1), and Table 4 fixes "80 GB HBM GPU class, one card per server, live plus warm spare". One H100 at 80 GB is that card class, as Supermicro's PCIe listing and as p5.4xlarge, whose one H100 carries the same 80 GB (AWS 2026c). The second card is not added capacity: the live card holds the model, and the spare is there so a hardware failure degrades nothing at the plants (chapter 7, section 7.1; Table 1).

### A.3 What the Price Does Not Include

- **Export control, which is not a line here.** The cards are bought and run inside the United States, and the paper makes no export claim; nothing is priced or asserted for it.
- **The two host servers for the cards**, which the paper calls the plant-side server and its warm spare without sizing a chassis, processor, memory or storage (chapter 7, section 7.1; Table 1). The rented instances include their own.
- **The hardware data diode, the OCP Time Card grandmaster, the protocol-aware OT firewall at the watched line, the Malcolm and Hedgehog sensors and the UPS**, which the paper names by class (Table 4; chapter 11, section 11.4; chapter 7, section 7.3) but does not size.
- **The software of the rest of the stack**: Apache Kafka, InfluxDB 3 Core, K3s, Harbor, Keycloak, Chrony and Prometheus, Grafana and Loki are chosen by product but not sized (chapter 4, Table 3 and Table 7).
- **Everything the paper's scope boundary keeps out**: replacing any system of record, sitting in the control loop, hiring or supplying security staff, and cloud or internet-dependent services (Table 2, "Out of scope"). The control systems, the historian and the other systems of record are the utility's own and carry no line here.
- **People**: the licensed operators, the three superintendents, the general manager, the two instrument technicians who own the platform and the board, whom every option carries, and the controls integrator's work at the doors.
- **Sales tax, freight and installation** on the hardware, which a written quote settles, and residual value at the end of three years.
- **A closed model token comparison**, which is not printed because the paper states no token volume for the work surface.

### A.4 Sources for This Appendix

- AWS. 2026a. EC2 Instance and Compute Savings Plans price file, region index and us-east-1, version 20261218201744 (published 18 December 2026, 20:17 UTC), as read 20 December 2026; p5.4xlarge, Linux, RunInstances, shared tenancy: 3 year All Upfront p5 EC2 Instance Savings Plan 2.58688, Partial Upfront 2.752, No Upfront 2.97216; 3 year All Upfront Compute Savings Plan 4.58483 dollars an hour. <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/current/region_index.json> and <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/20261218201744/us-east-1/index.json>
- AWS. 2026b. EC2 on demand price data for the AWS pricing page, Linux, shared tenancy, US East (N. Virginia), published 19 December 2026, 00:55 UTC, as read 20 December 2026; p5.4xlarge 6.88 dollars an hour, 16 vCPU, 256 GiB of memory. <https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia>)/Linux/index.json
- AWS. 2026c. Amazon EC2 P5 instances, p5.4xlarge, one NVIDIA H100 GPU with 80 GB of HBM3, as read 15 December 2026 for the ep78 appendices and not re-read. <https://aws.amazon.com/ec2/instance-types/p5/>
- EIA. 2026. Electric Power Monthly, Table 5.6.A, Average Price of Electricity to Ultimate Customers by End-Use Sector, August 2026 data, U.S. Total: commercial 14.47 and industrial 9.64 cents per kWh, as read 8 November 2026 for the ep40 appendices and not re-read. <https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a>
- Introl. 2026. GPU infrastructure TCO model, "Vendor support agreements typically cost 8-12% of hardware value annually", as read 2 November 2026 for the ep34 appendices. <https://introl.com/blog/gpu-infrastructure-tco-model-5-year-enterprise-ai-deployment>
- Supermicro. 2026. Supermicro NVIDIA H100 PCIe Gen 5.0 x16 Graphics Card, GPU-NVH100-80, NVIDIA part 900-21010-0000-000, 80 GB HBM3, 350 W TDP, listed at 27,295.40 dollars, out of stock, as read 15 December 2026; re-reads on 17 and 20 December 2026 were refused by the store (HTTP 403 on 20 December). <https://store.supermicro.com/us_en/supermicro-nvidia-h100-pcie-gen-5-0-x16-graphics-card-gpu-nvh100-80.html>
- Uptime Institute. 2025. Global Data Center Survey 2025, average annual PUE of 1.54, as read 2 November 2026 for the ep34 appendices. <https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025>

SOURCES

## Source Register

Ohsonline. 2005. Buncefield Report Faults PSM Failures, Complacency -- Occupational Health & Safety. <https://ohsonline.com/articles/2011/02/19/buncefield-report-faults-psm-failures.aspx>

VIC. 2023. An Australian arc flash fatality prosecution (WorkSafe Victoria). <https://www.worksafe.vic.gov.au/news/2023-02/15-million-fine-yallourn-arc-flash-fatality>

Havtil. 2021. Order and coercive fine for Gassco , electrical facilities and safety instrumented systems , the Draupner facilities. <https://www.havtil.no/en/supervision/audit-reports/2021/notification-of-order-and-coercive-fine-for-gassco--electrical-facilities-and-safety-instrumented-systems--the-draupner-facilities/>

Scielo. n.d.. SciELO Brazil , Acidentes de trabalho e os religadores automáticos no setor elétrico: para além das causas imediatas Acidentes de trabalho e os religadores auto. <https://www.scielo.br/j/csp/a/JHLTHDVV4Z6Z9SNyStBpKRb/>

---

### About CodeNinja

CodeNinja is a Middle Eastern American artificial intelligence lab and system of context company. It builds sovereign self-improving systems that organizations own, run inside their own boundary and improve with every decision they make.

[codeatoms.ai](https://codeatoms.ai)
