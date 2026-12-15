# Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States

Canonical: https://codeatoms.ai/wayside-bearing-watch-us/
PDF: https://codeatoms.ai/wayside-bearing-watch-us/paper/wayside-bearing-watch-us.pdf
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai), a fully owned subsidiary of CodeNinja

VERTICAL-DRIVEN ARCHITECTURES · RAIL & TRANSPORTATION · DESIGNED WITH PRAXIS · DECEMBER 2026

# Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States

Bearing Watch: Sovereign AI Reference Architectures That Catch a Bearing Two Detectors Early

Muhammad Umar, Cofounder, CodeNinja

For the chief mechanical officer, the chief dispatcher and the general manager, and the platform, data and reliability engineers who would build and run it.

---

Vertical-Driven Architectures is a CodeNinja series of system designs. Every design in the series is driven by a real-world problem and scenario in a single industry, and every one is designed on Praxis, CodeNinja's platform for designing physical AI systems. Operations are described by class, never by name.

At a glance

## Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States

**What this is.** An open reference architecture for system design in physical AI, built for a regional freight railroad in the United States running close to 900 route miles through dozens of small towns, with 47 wayside detectors, two dispatchers on duty and no data science staff, where owning the two inference cards that run it costs about 53,500 US dollars over three years before host servers. When a bearing warms from one detector to the next, the design joins the detector readings, the car records, the consist order and the open defects into one argument about that bearing on that car, so the dispatcher sees it two detectors before the alarm line and approves a set out at a siding with a mechanic waiting, not in a town at night. The models run entirely on the railroad's own hardware at its dispatch center, on United States origin open weights, under national rail safety, hazardous materials and transportation security rules. It is written for the chief mechanical officer, the chief dispatcher and the general manager, and the platform, data and reliability engineers who would build and run it. The operator is described by class, never by name. A sibling of the [wayside detector trending design](<https://codeatoms.ai/wayside-detector-trending-rail-us/>), which works the same problem for a railroad in the United States.

**The answer in numbers.**

| Part | The design |
| --- | --- |
| Sources | Seven sources read in place through one integration adapter family: the wayside detector system (the one live feed, 47 detectors, readings held 90 days), the car management system, the dispatch system, the maintenance system, the interchange consist feed, the dispatcher's log and the mechanical defect cards; the detector path is carried one way over a hardware data diode, and the platform writes back only through the maintenance system and the dispatcher's log after a named person approves |
| Object model | 14 typed objects with 14 typed links, from the wayside detector, train, car, axle and the individual bearing through the reading, alarm, set out, work order, set out siding, hazardous materials load and interchange consist feed to the warning and the decision record the design itself keeps; a projection over the railroad's systems of record, never a copy, published as JSON for reuse |
| Models | Two Apache-2.0 models on United States origin open weights, self hosted: gpt-oss-120b (117B parameters, MXFP4) drafts the morning brief and the ranked list's wording and never decides; Chronos-2 forecasts each bearing's temperature trend zero shot; a deterministic layer raises, ranks and gates every warning; nothing is trained, fine tuned or distilled; no third party model service |
| Compute | Two tiers in one room, the dispatch center, on the railroad's own hardware with no internet path: one GPU of the 80 GB HBM class for the work surface model (58.4 GB of weights, 70.1 GB with the 1.2 planning factor) and one 48 GB PCIe card for the forecaster; nothing is installed beside the track |
| Rollout | Three phases carrying 18 scope items (6, 9 and 3), each earned at a gate, never a date: shadow watch on one corridor, whose exit gate is the consist join proven on live readings and the trend rule passing a held out evaluation on the railroad's own ninety days of records; then the ranked list, approval gates and set out loop; then the morning brief, measures and training; 4 of 4 requirements covered |
| Three-year cost | About 53,500 US dollars to own the two cards for three years (a range of 46,100 to 59,100: cards, support and power at national average prices, host servers excluded), against about 86,400 to rent the same two GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership of the cards costs about three fifths of it, and about 229,700 on demand, against which it costs a little under a quarter. The rented instances include their host servers, so the ratios favour ownership by two hosts the paper does not size; renting is a price reference only, because every rented option would put the readings and consists on an internet path (Appendix A) |
| Human control | The model may only propose: every set out and slow order passes a dispatcher's approval gate with car identity re confirmed inside it, the chief mechanical officer owns the thresholds, rule versions and change control, no list reaches a dispatcher until shadow mode has proven the consist join and the no fault budget, and if the platform is switched off the detectors keep alarming and the dispatchers keep working exactly as they do today |

**Reuse it.** The object model, the model register and the figures are free to reuse under CC BY 4.0. Cite as <https://codeatoms.ai/wayside-bearing-watch-us/.>

**Made with.** Reasoned on [CodeNinja Praxis](<https://codeatoms.ai/praxis/>), the CodeNinja Atoms platform for designing physical AI systems. The object model imports into [Hyper Ontology](<https://codeatoms.ai/hyper-ontology/>), which turns it into a living system. Load it with the [hyper-ontology loader](../hyper-ontology-py/): `hyper-ontology show wayside-bearing-watch-us`. Both are in beta; access by request.

ABSTRACT

## Sovereign AI Reference Architectures Catch the Bearing Before the Town

[Sovereign AI reference architectures](https://codeatoms.ai/sovereign-ai-reference-architectures/) exist to answer the question this regional freight railroad in the United States cannot answer today: which bearing is warming, on which car, and how many detectors remain before it crosses the alarm line. Each of the 47 wayside detectors judges every reading alone against a fixed alarm line, while the readings, the car records, the consist order and the open defects sit in separate systems of record that no one system joins, so a bearing warming from one detector to the next raises nothing until a single reading crosses the line, and the crew learns of it with no margin left. The railroad wants two to three detectors of warning and the right car set out at a siding with a mechanic waiting, not in a town at night.

The design is one living model over the records the railroad already holds: seven named source systems read through one adapter family into an object model of fourteen objects with typed links, serving eight services onto four surfaces, with two models doing the reasoning, all of it on the railroad's own hardware at one dispatch center with no internet path and no data leaving the boundary. A time series forecaster on a 48 GB PCIe inference card projects each bearing's temperature trajectory against its detector's alarm line, a deterministic layer raises, ranks and gates every warning, and a 117 billion parameter work surface model on one 80 GB HBM class GPU drafts the briefs and maintains the model, never deciding who gets pulled. No model is trained for this railroad, every set out passes a dispatcher's approval gate, and if the system is switched off the detectors keep alarming and the dispatchers keep working exactly as they do today.

The paper covers the industry problem and the join failure, the four constraints and the scoping decisions, the layered stack and the fourteen-object model, ingestion through the adapter tier, inference placement with its memory arithmetic, the two models and their licenses, the three phases with their item counts, gates, failure modes and open questions, ownership of the intelligence, and last how Praxis contextualized and reasoned this design.

---

![Figure 1. Bearing Watch on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.](figures/figure_01.png)

Figure 1. Bearing Watch on one page: the sources the operation already runs, one object model, what it computes, and the person who decides.

## Contents

Each chapter is tagged for the reader it serves most directly: Executive, Team Lead, FDE, Reference.

|  |  |  |
| --- | --- | --- |
|  | Abstract · Sovereign AI Reference Architectures Catch the Bearing Before the Town | Executive |
| PART I · THE PROBLEM | | |
| 1 | [A Bearing Warms for Miles Before the Alarm Sounds](#ch1) | Executive |
| 2 | [Every System Sees One Slice of the Car](#ch2) | ExecutiveTeam Lead |
| PART II · THE DESIGN | | |
| 3 | [Four Constraints Shape Everything Downstream](#ch3) | Team Lead |
| 4 | [One Stack Runs From the Detectors to the Dispatch Desk](#ch4) | Team LeadFDE |
| 5 | [Fourteen Objects Turn Detector Data Into One Bearing Argument](#ch5) | FDE |
| 6 | [Every Reading Enters Through an Adapter](#ch6) | FDE |
| 7 | [Both Models Stay Inside the Dispatch Center](#ch7) | FDE |
| 8 | [The License Decides What the Railroad Can Own](#ch8) | FDEExecutive |
| PART III · THE ROLLOUT | | |
| 9 | [Shadow Mode Comes Before Any List Is Trusted](#ch9) | Team LeadExecutive |
| 10 | [The Intelligence Stays with the Railroad](#ch10) | Executive |
| PART IV · HOW IT WAS DESIGNED | | |
|  | Conclusion · The Railroad Keeps the Model That Watches Its Own Bearings | Executive |
| 11 | [How Praxis Contextualized and Reasoned This Design](#ch11) | Team LeadFDE |
|  | [Sources](#sources) | Reference |

PART I · CHAPTER 1

## A Bearing Warms for Miles Before the Alarm Sounds

A wheel bearing can warm across detector after detector while every system that could see it judges each reading alone, and the documented failure mode ends in a town at night.

The abstract promised a living model, in the shape sovereign AI reference architectures share, that follows every wheel bearing across every wayside detector and warns two detectors before the alarm line. This chapter states the problem that promise has to answer: the question the operation cannot answer today, the documented cost of not answering it, and the shape of the operation that would have to live with the answer.

### 1.1  The Question and the Data It Requires

The question is narrow and physical: which bearing, on which car, on which train, will cross a detector's alarm line within the next two or three detector passes, and at which siding should that car be pulled so a mechanic is waiting rather than a town at night. Every element of that question is a join. The temperature readings live in the wayside detector system, held there for 90 days and judged one reading at a time against a fixed alarm line per detector. The identity of the car, its owner, its load, its hazardous materials class and its bearing type live in the car management system. The train's location, consist in car order, crew and authority live in the dispatch system, and cars arriving from other railroads resolve through an interchange consist feed. Open defects, work orders and set out records live in the maintenance system and in the mechanical department's defect cards, and the dispatcher's log holds what was decided and by whom. The regulatory ground the answer must satisfy is that of a United States freight railroad: national rail safety rules on equipment and inspection, hazardous materials transport rules governing loads of chlorine, propane, ethanol and sulphuric acid, national transportation security directives over rail operations, and the findings of the national investigation board on detector spacing and the way readings are judged.

### 1.2  The Documented Cost of the Problem

The failure mode is documented in public investigation records. A freight train derailment investigated by the national safety board ended in a bridge strike and a fatality (NTSB 2023), and in a railcar fire the board found that inadequate maintenance, outdated monitoring systems and ineffective safety management contributed to the outcome (NTSB 2025), which is the same class of gap in another form: monitoring that exists but cannot warn in time. The financial face of the gap is documented too, with a rail operator fined S$3 million after investigations found operational and maintenance lapses led to a line-wide disruption (Channelnewsasia 2025). The operator's own requirement quotes an investigation-board finding that the spacing between detectors and the way readings are judged left one crew without adequate warning until the bearing was about to fail, and its physics are unforgiving: a bearing can read 38, then 103, then 253 degrees above ambient across three detectors in thirty miles, which is a trend a model can see and three isolated readings cannot, because each detector judges each pass alone against its own line.

### 1.3  The Operation as a Scenario

The operator is a regional freight railroad in the United States running close to 900 route miles through dozens of small towns, with about 50 locomotives, nearly 2,000 cars in interchange on any day and six to eight trains a day; roughly a fifth of its loads are hazardous materials for the chemical and farm operators along the line. More than 40 wayside detectors watch those trains, most of them hot bearing detectors reading every axle's temperature with a smaller set of hot wheel detectors beside them, and each holds its readings for 90 days. The people in the loop are few and named by role: two dispatchers on duty around the clock in one dispatch center, a mechanical department of about 30 people across three shops, a chief mechanical officer, a chief dispatcher and a general manager, and no data science staff, which the operator states as a permanent condition rather than a hiring plan. The physical environments are a main line through towns, the sidings where a bad car can be set out, the three shops where it is inspected and repaired, and the one dispatch center where all of the data can meet. The design counts seven named source systems, six acting roles and three kinds of place, and every one of the systems stays as the system of record for its own data.

PART I · CHAPTER 2

## Every System Sees One Slice of the Car

The detector system, the car records, the dispatch consist and the maintenance records each hold one slice of the same car, and no one of them holds the bearing.

Chapter 1 set out the question. This chapter explains why no system the operation already runs can answer it.

### 2.1  What Each System Sees

The wayside detector system holds every axle's bearing and wheel temperature, the sensing this whole design stands on, and it is the one system that feeds live.

The car management system holds the car owner, load, hazardous materials class and bearing type, which make a temperature trend into a decision about a specific car, and the owner must be told through it when a car is set out.

The dispatch system holds train location and consist order, which are what turn a bearing trend into a ranked decision about where to pull the car.

The maintenance system holds work orders and set out records, which are both the write-back path and the ground truth labels the trend model is measured against.

Through the interchange consist feed, cars arriving from other railroads must resolve to their car records before their first detector pass on the line.

The dispatcher's log is where the platform records warnings and decisions with who decided and why.

![Figure 2. Seven systems, each seeing one part of the answer. The question needs all of them in one place at once.](figures/figure_02.png)

Figure 2. Seven systems, each seeing one part of the answer. The question needs all of them in one place at once.

### 2.2  What None of Them See Together

Each holds one slice, and the question needs all of them in one place at once, which today is done by hand at the cadence of whoever has the time.

PART II · CHAPTER 3

## Four Constraints Shape Everything Downstream

Sovereignty over the data, safety over the signalling path, no data science staff to own a trained model, and a clean switch-off condition shape every choice from the adapter tier to the approval gates.

Chapter 2 showed that no existing system holds the bearing, only slices of the car around it. Any design that closes that join must first accept the constraints the operator set, because they decide everything from where inference runs to who approves a set out, and they are the same constraints sovereign AI reference architectures meet in heavy industry: data that cannot leave, decisions that cannot be automated away, and an operation that must keep running if the system stops.

### 3.1  Sovereignty Over the Data

The operator's requirement fixes both the country and the boundary: everything runs on the railroad's own hardware at the dispatch center, on United States-origin open weights, with no dependence on an internet path. This is hard in rail specifically because the data is not ordinary telemetry; it is hazardous materials routing and consists, which sit under national transportation security directives, and readings that would identify the movement of tank cars through dozens of towns. Cloud and colocation inference are therefore unavailable, the weights must sit inside the perimeter, and every feed crosses no external boundary on its way into the model.

### 3.2  Safety Over the Signalling Path

Nothing the platform does may enter the signalling or train control path: it reads the dispatch system and never issues, modifies or releases a movement authority, a track permit or a blocking device, and nothing and nobody may silence a detector alarm, delete a reading or change a hazardous materials record without a person in the dispatch center. This is hard because the entire value of a bearing warning is measured by its effect on train movement, so the design must deliver that value while staying advisory. The alarm path from detector to dispatcher stays exactly as it is today, structurally protected by a one-way read of the detector feed and by approval gates that only named people pass.

### 3.3  No Data Science Staff to Own a Trained Model

The operator has no data science staff and will not hire any, which rules out the supervised model that most predictive maintenance designs assume someone will own, monitor and retrain. The trend work therefore runs on an open-weights time series foundation model used zero-shot, and everything that could drift is deterministic: warning thresholds, ranking arithmetic and alarm-line calibration are versioned and approved by the chief mechanical officer under change control rather than learned silently from data. This is hard in an industry where an analytics team is the exception, and it trades statistical elegance for a system the mechanical department can audit.

### 3.4  A Clean Switch-Off Condition

If the system is switched off, the detectors keep alarming and the dispatchers keep working exactly as they do today. This is hard because advisory systems drift into being load-bearing: a dispatcher who trusts a ranked list stops checking the raw alarms, and the switch-off condition quietly stops being true. The design holds it by keeping the detector alarm path independent of the platform, by making the platform's single write path run through approvals in the owning systems, and by measuring from the first week in shadow mode whether the list earns the trust it is asking for.

### 3.5  Scoping Decisions

Three scoping decisions carry most of the shape, and each buys something at a stated cost, which Table 1 records side by side.

Table 1 · Scoping Decisions

| Decision | What it buys | What it costs |
| --- | --- | --- |
| Run all compute on the railroad's own hardware at the dispatch center | No data, reading or record leaves the boundary, and no inference depends on an internet path | The railroad buys and owns the servers, the GPUs and their support, and carries the capacity |
| Bind the seven source systems in place and write back only through the owning system | Every record stays authoritative where it lives today | Closures travel at the owning system's pace, so the set out loop needs approval gates rather than direct writes |
| Raise, rank and gate every warning in deterministic code, with the language model drafting wording only | The dispatcher's list is reproducible from the readings and auditable by a regulator | Model fluency is spent on briefs and list wording, never on a safety decision |

### 3.6  What the Design Chose Against

Each rejected alternative was rejected for a reason the constraints imply, and Table 2 records them together with what is out of scope and why.

Table 2 · What the Design Chose Against

| Where | What was picked | Instead of, and why |
| --- | --- | --- |
| Bearing trend | An open-weights, United States-origin time series foundation model run zero-shot on per-axle history | A supervised model trained on this railroad's alarm history: no staff would own it, and a fitted model is unproven on these detectors until measured |
| Warning decisions | Deterministic thresholds, ranking arithmetic and approval gates the language model cannot reach | A language model deciding which warnings rise: a proposal must never become a commitment |
| Inference placement | The dispatch center, on the railroad's own hardware | Cloud inference, which the boundary forbids, or trackside compute, which would add powered equipment at the detectors |
| Model ground | Apache-2.0 open weights the railroad holds and inspects | A proprietary inference service, whose license terms and network dependence the switch-off condition rules out |
| Scope boundary | No new trackside sensors or cameras, no replacement of the systems of record, nothing in the signalling path, no model trained for this operator, no change to inspection frequencies or staffing | Acoustic detectors, onboard monitors, cameras, system replacement and staffing changes are all out of scope: the operator's own constraint is to work with the detectors it has, and any duty change would be a labour and rules matter, not this build's to promise |

PART II · CHAPTER 4

## One Stack Runs From the Detectors to the Dispatch Desk

Systems of record below, one object model in the middle, and eight services and four surfaces above, with every layer inside the railroad's own perimeter.

Chapter 3 fixed the four constraints that shape everything downstream: the six systems of record stay unreplaced, no model is trained for this operator, every decision rests with a named person, and the platform must be advisory, so that switching it off leaves the detectors alarming and the dispatchers working exactly as they do today. This chapter turns those constraints into the concrete stack that satisfies them.

### 4.1  Why the Layered Pattern Fits

The pattern is three tiers with one direction of dependence. Below sit the seven sources, the railroad's own systems of record, each unchanged and each still owning its data. In the middle sits one object model of fourteen objects, where readings, cars, trains and defects become one connected argument. Above sit eight services and four surfaces, where that argument becomes a ranked pull list, a morning brief, a set out task and an inspection entry. Nothing in the upper tiers reaches down into a source except through that source's own write path, and nothing in the model tier replaces a record: the maintenance system remains the system of record for work orders however the platform reasons about them.

The pattern fits for three reasons. First, the fixed alarm line is the failure the operator described: each detector judges each reading alone, and a bearing warming from one detector to the next raises nothing until a single reading crosses the line. The safety board that investigated a passenger train fire in the country found that inadequate maintenance, outdated monitoring systems and ineffective safety management contributed to it, which is the same class of gap (NTSB 2025). Second, the railroad has no data science staff, so the intelligence has to live in the stack rather than in a team. Third, Figure 3 shows every layer inside the railroad's own perimeter at the dispatch center, which is what makes the switch-off property structural rather than procedural.

![Figure 3. The layered stack: 7 sources, 1 adapter family, 14 objects, 8 services and 4 surfaces.](figures/figure_03.png)

Figure 3. The layered stack: 7 sources, 1 adapter family, 14 objects, 8 services and 4 surfaces.

### 4.2  The Stack Stage by Stage

Table 3 walks the stack in the order data flows, and two stages deserve a word of explanation. Sensing is deliberately unchanged: the 38 hot bearing detectors and 9 hot wheel detectors stay exactly as they are, and the platform adds only health flags and its own forecast to what it ingests. Inference splits in two by design: the trend forecaster Chronos-2 runs on a 48 GB PCIe inference card beside the platform, and the language model gpt-oss-120b runs on one 80 GB GPU, both at the dispatch center, both under an Apache-2.0 license the railroad can hold. Table 7, printed from the plan, records the same stack layer by layer with the concrete choice made for each layer and the reason it was made.

Table 3 · The Stack, Stage by Stage

| Stage | What it is responsible for | How |
| --- | --- | --- |
| Sources | Owning every record without change | Seven systems of record: the wayside detector system, the car management system, the dispatch system, the maintenance system, the interchange consist feed, the dispatcher's log and the mechanical defect cards |
| Sensing | Measuring every axle at speed | The 38 hot bearing detectors and 9 hot wheel detectors in place, with out-of-range health flags and the platform's forecast of crossings added at ingest |
| Adapters | Carrying each source in, never writing back | One integration adapter family, with the detector path carried one way over a hardware data diode |
| Object model | Joining fourteen objects into one argument | The governed ontology store holding the graph, with time series readings held in InfluxDB 3 Core |
| Inference | Forecasting trends and drafting wording | Chronos-2 forecasting bearing temperature on a 48 GB PCIe card; gpt-oss-120b drafting the brief and list wording on one 80 GB GPU, served on vLLM at the dispatch center |
| Services | Raising, ranking and closing warnings | Eight services: the living model, bearing trend watch, platform and hardening, dispatcher's ranked list, records and approvals, set out and work order loop, morning brief, and people and measures |
| Surfaces | Putting the argument in front of the decider | Four surfaces: the ranked pull list with set out and slow actions, the morning brief of warming bearings, the mechanic's set out and work order list, and the inspection findings entry |

Table 7 · Architecture, Layer by Layer

| Layer | Component | Choice | Why |
| --- | --- | --- | --- |
| Event streaming and messaging | by class, no product named | Product | Apache Kafka |
| The ontology or graph store | by class, no product named | Product | Hyper Ontology (Semantics and Kinetics) |
| Time series and telemetry storage | by class, no product named | Product | InfluxDB 3 Core |
| Video ingest, recording and management | by class, no product named | Not needed | No new sensors go on the track and the design works with the 47 detectors the railroad has, so no camera exists anywhere in this design and there is no video to ingest or record. |
| Edge model serving | by class, no product named | Not needed | All inference runs at the dispatch center on the railroad's own hardware; no model runs beside the track and the 47 detectors stay exactly as they are. |
| On site language model serving | by class, no product named | Product | vLLM |
| Object tracking and trajectory forecasting | by class, no product named | Not needed | Train position and consist order come from the dispatch system and the interchange consist feed; there is no video stream to track and no trajectory model to run. |
| Edge orchestration of containers | by class, no product named | Not needed | There are no edge nodes to orchestrate: the platform runs in one dispatch center on the railroad's own hardware. |
| An air gapped artifact and model registry | by class, no product named | Product | Harbor |
| Labelling and retraining | by class, no product named | Not needed | Under the pinned system of context nothing is fine tuned, trained or distilled into weights; the trend rule and alarm lines are calibrated, versioned and approved by the chief mechanical officer, never learned silently. |
| Time synchronisation across sensors and systems | by class, no product named | Product | linuxptp |
| Observability of the running system | by class, no product named | Product | Prometheus, Grafana and Loki |

### 4.3  A Reusable Pattern

The reusable shape is this: an advisory tier over unchanged systems of record, one adapter family carrying every source in, one object model joining them, a deterministic rule layer that commits every warning, and open weights on the operator's own hardware with the language model confined to drafting. A team carrying a similar brief into another operation where failure has physical consequences can keep the whole shape and swap the middle: the sources become whatever the operation already runs, the fourteen objects become the assets that fail there, the forecaster becomes whatever series that operation measures, and the thresholds become the ones its own history and rules support.

What must be kept rather than swapped is the discipline. The one-way paths, the approval gates with a named person, the decision record the next decision reads, and the switch-off test that leaves the operation working as it did before are the parts that make the stack safe to stand next to a system of record rather than inside it. This is the shape sovereign AI reference architectures converge on when the binding constraint is that intelligence must compound inside the operator's perimeter, and it is the reason this design reads as one argument rather than a pile of integrations.

PART II · CHAPTER 5

## Fourteen Objects Turn Detector Data Into One Bearing Argument

Fourteen objects and their typed links turn scattered records into one argument about a specific bearing on a specific car, reachable by a query no document store can answer.

Chapter 4 described the stack that runs from the detectors to the dispatch desk. This chapter opens the object model at the middle of that stack, where fourteen objects and their typed links turn scattered records into one argument about a specific bearing on a specific car.

### 5.1  Fourteen Objects and Their Typed Links

The model holds five kinds of thing. The assets are the wayside detector, the train, the car, the axle and the bearing. The measure is the reading: one bearing temperature above ambient, one wheel temperature, one milepost, one timestamp. The events are the alarm and the set out. The records are the warning, the work order and the decision record, and the remaining objects are the set out siding as a site, the hazardous materials load as a material, and the interchange consist feed as a system. The links between them are typed and directional: a reading measures a bearing, a bearing rides on an axle, an axle positions on a car, a car carries a hazardous materials load, a warning weighs that load, a set out removes a car, and a decision record references the warning it answered. Figure 4 draws all fourteen objects and their links, with the warning in focus as the object the dispatcher argues from.

What the links buy is reach. Asked which warming bearing is furthest from a reachable siding on a train carrying chlorine, a document store can only return documents that mention bearings, because it matches text. The model answers the question itself: from the bearing's current trend it walks to the car, from the car to its hazardous materials class and its neighbours in the consist, from the car's position to the train's location and speed, from there to the detectors ahead and the time to each, and from those to the set out sidings a mechanic can reach, ranking the answer as it goes. Table 8, printed from the plan, lists every object with the source it is anchored in and the typed links it carries.

![Figure 4. The fourteen objects of the model and the typed links that let a query reach across them.](figures/figure_04.png)

Figure 4. The fourteen objects of the model and the typed links that let a query reach across them.

Table 8 · The Object Model

| Object | Anchored in | Typed links |
| --- | --- | --- |
| Wayside detector | Wayside detector system | sets: Alarm |
| Train | Dispatch system | includes: Car |
| Car | Car management system | carries: Bearing; carries: Hazardous materials load |
| Axle | Detector readings joined to the consist in the dispatch system | positions on: Car |
| Bearing | Car management system owns the type; the platform follows the individual bearing | rides on: Axle |
| Reading | Wayside detector system | measures: Bearing |
| Alarm | Wayside detector system | reports: Reading |
| Warning | The living model (platform-owned) | follows: Bearing; weighs: Hazardous materials load; recommends: Set out siding |
| Set out | Maintenance system | removes: Car; answers: Warning |
| Work order | Maintenance system | no typed link recorded |
| Set out siding | Dispatch system owns the location | no typed link recorded |
| Hazardous materials load | Car management system | no typed link recorded |
| Decision record | The living model (platform-owned), written to the dispatcher's log | references: Warning |
| Interchange consist feed | Interchange consist feed | no typed link recorded |

### 5.2  The Human Loop and the Hosting Posture

The human loop lives in the status vocabularies. A warning is Raised, moves onto the ranked list, becomes Acted on, and ends as either Cleared at inspection or No fault found; a bearing is Normal, Warming, on the warning list, crossed the alarm line, or condemned at inspection. Every transition of consequence belongs to a person: the dispatcher approves every set out and slow order before anything is written back, and the chief mechanical officer owns the thresholds, the rule versions and the change control through which they move. The hosting posture follows the same line: every object lives inside the railroad's perimeter on its own hardware at the dispatch center, identity is handled by an on-site identity service, there is no internet path and no external link, and the write path runs back only through the owning systems, with set outs and work orders through the maintenance system and decisions and warnings to the dispatcher's log. The detector path into the model is one way, so nothing the platform does can silence an alarm or delete a reading.

### 5.3  One Object in Its Recorded Form

The wayside detector record below shows the identifier, label, kind, anchor, properties, status vocabulary and typed link the platform prints for every object. The warning, the object the whole design exists to produce, is recorded the same way, with the fields the dispatcher and the chief mechanical officer actually argue from, including the detectors remaining to the alarm line, the trend basis, the rank, the hazardous materials weight, the recommended siding and the rule version that raised it.

```
{ "id": "wayside-detector", "label": "Wayside detector", "kind": "asset", "anchored_in": "Wayside detector system", "properties": [ "Detector type (hot bearing or hot wheel)", "Milepost", "Alarm line in degrees above ambient", "Readings held 90 days", "Last calibration", "Out of range flag" ], "status_vocabulary": [ "Reading normally", "Reporting out of range", "Silent" ], "links": [ { "to": "alarm", "label": "sets" } ] }
```

PART II · CHAPTER 6

## Every Reading Enters Through an Adapter

Seven named sources enter through one adapter family, so no source system is written to directly and the detector path into the platform is one way.

Chapter 5 described what the object model holds and who is allowed to change it. This chapter describes how data gets into it: seven named sources, one adapter family, and an event backbone that keeps every reading ordered and recoverable.

### 6.1  Seven Sources and One Provenance Class

All seven sources are the operator's own systems and every one enters as a read. The wayside detector system is the live one: every axle's bearing and wheel temperature from 47 detectors, with the alarm line per detector, held for 90 days. The car management system contributes the car's owner, load, hazardous materials class, last inspection and bearing type. The dispatch system contributes every train, its consist in car order, its crew, its location and its authority. The maintenance system contributes work orders and set out records, which serve as both the write-back path and the ground truth the trend watch is measured against. The interchange consist feed resolves cars arriving from other railroads to their car records before their first detector pass on the line. The dispatcher's log carries warnings and decisions with who decided and why, and the mechanical defect cards carry the open defects that label what a real finding looked like on this railroad. Figure 5 maps each source, its provenance class and its adapter path, and the table below sets what each system sees against what it misses.

![Figure 5. The 7 named systems, the adapter path each one takes, and the object model they all map into.](figures/figure_05.png)

Figure 5. The 7 named systems, the adapter path each one takes, and the object model they all map into.

### 6.2  What the Adapter Tier Guarantees

The single adapter family guarantees five things. No source system is ever written to directly: the platform writes back only through the maintenance system and the dispatcher's log, on their own paths. The detector path is one way, carried over a hardware data diode so no packet can travel from the platform toward a detector. Every source is translated into the shared object model at the adapter, so no service ever parses a source's native format. Car identity is resolved at the adapter for cars arriving in interchange before their first reading is attached, because a reading attached to the wrong car is this design's most dangerous failure, and identity is re-confirmed inside the set out approval gate downstream. And every ingest carries health: the out-of-range flag on each detector and the platform's own ingest health at the dispatch center both surface as status on the wayside detector object.

### 6.3  The Event Backbone

Readings and record updates travel on an event streaming backbone, Kafka, with ordering guaranteed per detector by timestamp and milepost, so a bearing's sequence of passes is never reordered in transport. Delivery is at-least-once with idempotent de-duplication at the consumer, which trades a little work for the certainty that no reading is lost. Buffering rides out interruptions: the detector system itself holds 90 days of readings, so a paused ingest resynchronizes from upstream rather than losing history, and topics are replicated so a broker failure does not stop the ranked list. Time across sensors and systems is disciplined by a PTP grandmaster time card with linuxptp, because a trend across detectors is only meaningful if the timestamps are comparable. Artifacts are versioned in an air-gapped registry, the running system is observed with Prometheus, Grafana and Loki, and power is watched with network UPS tools, so the backbone's health is itself a monitored object rather than an assumption.

PART II · CHAPTER 7

## Both Models Stay Inside the Dispatch Center

The forecaster and the work surface model run on the railroad's own hardware at the dispatch center, sized by memory arithmetic the reader can check, with nothing crossing the network boundary.

Chapter 6 described how every reading, car record and consist line enters through one adapter family into the object model. This chapter describes where the two models sit, how their memory was counted, how much time each part of the warning path is allowed, and what happens when the power, the network or the update path fails.

### 7.1  Two Tiers, One Room

The design has two inference tiers and both of them live in one room: the dispatch center, on the railroad's own hardware. Nothing is installed beside the track, because the 47 detectors stay exactly as they are and the requirement forbids new trackside sensing of any kind. Figure 6 shows the two tiers side by side with what runs on each.

The central tier carries the work surface model, gpt-oss-120b, on the central inference server class: one node of one GPU. The memory arithmetic is checkable. The model files 117 billion parameters, the larger of the two counts in the register, and the plan states 4-bit quantization at 0.5 bytes per parameter, which gives 58.4 GB of weights. Multiplying by the 1.2 planning factor that reserves room for the KV cache and activations gives 70.1 GB the GPU must hold, and one 80 GB card holds it with headroom to spare. The published checkpoint makes the same point from the other direction: 60.8 GiB with the mixture-of-experts weights in MXFP4 at 4.25 bits, which is why the card fits a single device rather than a sharded pair. The KV cache ceiling implied by the 12 GB left beside the weights is generous for this workload, since the model drafts briefs and list wording for two dispatchers and a chief mechanical officer, never a crowd of concurrent users.

The site tier carries the forecaster, Chronos-2, on the 48 GB PCIe inference class card. Its published footprint is about 0.48 GB at 32 bit and about 0.24 GB at 16 bit, so the card holds it with room for a second model, which is exactly how the hardware class was sized. The reason for the split is not performance but separation of duties: the forecaster runs continuously over every axle pass and is served beside the platform services, while the work surface model runs on demand when a person opens a surface. Keeping them on separate cards keeps a long drafting session from ever competing with the trend watch for memory.

![Figure 6. Where each tier runs, what runs there, and the narrow set of outputs that cross the boundary.](figures/figure_06.png)

Figure 6. Where each tier runs, what runs there, and the narrow set of outputs that cross the boundary.

### 7.2  The Latency Budget

This design has no millisecond budget, and inventing one would misstate the problem. The real budget is measured in detector spacing. The warning must arrive two detectors before a bearing crosses the alarm line, so the time available is the running time between detectors on the line, and the ranked list must be ready before the train passes the next one. With six to eight trains a day over 47 detectors, the forecast and ranking path sees a small, bursty stream: one train's worth of axle passes at a time, then quiet.

Within that budget the work divides cleanly. The trend forecast on each bearing's reading history is the time-critical path, and it runs on the small card with the whole history already in the platform's own time series store, so no network hop sits between the reading and the forecast. The deterministic layer that raises, ranks and gates warnings runs in plain code, faster than either model. The work surface model carries the loosest budget in the system: the morning brief is drafted once per day and the list's wording when a dispatcher opens it, where seconds are invisible and reproducibility matters more than speed.

### 7.3  The Boundary and the Failures

Nothing crosses the network boundary outward. The requirement forbids any dependence on an internet connection, so no inference, no reading and no car record leaves the railroad's perimeter, and model weights enter only through the update path described below. Detector readings arrive on a one-way path through a hardware data diode, so the platform can read the detectors but cannot reach back into them, which is the structural guarantee that nothing silences an alarm or deletes a reading. Time across the sensors and systems comes from a PTP grandmaster on the open time card class under linuxptp, so readings, consists and warnings share one clock.

Each failure path has a defined behavior. If the link from a detector drops, the event backbone buffers and the detector's own alarm line keeps working exactly as it does today, because the platform is advisory and the detectors never depended on it. If power fails, the enclosure's UPS, monitored through Network UPS Tools, carries the platform long enough to drain, and on restart the backfill is drawn from the 90 days of readings the detector system already holds, so the trend history closes rather than gaps. If the update path fails, the running rule version keeps warning, every warning carries the rule version that raised it, and no model or threshold changes silently. The design's fallback position is stated plainly: switch the platform off and the detectors keep alarming and the dispatchers keep working exactly as they do today.

PART II · CHAPTER 8

## The License Decides What the Railroad Can Own

Two Apache-2.0 models on United States-origin open weights let the railroad hold, inspect and replace what it runs, which is the whole basis of the sovereignty claim.

Chapter 7 placed the two models on the railroad's own hardware and counted their memory. This chapter states what each model is, on what license, and why the license is what lets the railroad hold, inspect and replace what it runs; Figure 7 shows the stack. The license is not an afterthought in this design; it is the whole basis of the sovereignty claim. Both models are Apache-2.0, both are United States-origin open weights per the operator's own constraint, and no model is trained or fine tuned for this railroad, so what the railroad holds is inspectable, versioned and replaceable without negotiation with a vendor. That posture is what the design shares with sovereign AI reference architectures across industries: the intelligence sits inside the perimeter, on weights the operator can read.

![Figure 7. The two models, their placement, and the work each one does.](figures/figure_07.png)

Figure 7. The two models, their placement, and the work each one does.

### 8.1  The Work Surface Model: GPT-OSS-120B

GPT-OSS-120B is the work surface and ontology maintenance model. It files 117 billion parameters, with the mixture-of-experts weights shipped in MXFP4 at 4.25 bits and the remainder at 16 bit, for a checkpoint of 60.8 GiB; expanded to 16 bit it would occupy about 234 GB, which is why it is served in its shipped precision on one 80 GB GPU at the dispatch center. Its role is bounded by the pinned system of context: it drafts the morning brief, words the ranked list, and assists the ontology maintenance the platform's own surfaces need. It never decides which warnings to raise or how they rank, because a deterministic layer commits every warning and the ranking arithmetic runs in code the model cannot reach. It was chosen for three stated reasons: Apache-2.0 terms the railroad can hold; United States origin; and a size below the frontier threshold, so one card serves it without a cluster.

### 8.2  The Forecaster: Chronos-2

Chronos-2 is a multivariate time series foundation model from a United States publisher, published at about 0.48 GB in 32 bit and about 0.24 GB in 16 bit, served zero-shot on the 48 GB PCIe inference class card beside the platform at the dispatch center. Its job is the bearing temperature trend: given each bearing's history of readings across detector passes, it forecasts the trajectory toward the alarm line, and the warning rule converts that forecast into detectors-to-line. Zero-shot matters here for a stated reason: the railroad has no data science staff and will not hire any, and a supervised model fitted on another railroad's equipment would be unproven on these 47 detectors until measured against local history anyway. Apache-2.0 lets the railroad inspect the weights, pin the version in the artifact registry, and replace the model without re-contracting, which is the operational meaning of ownership.

### 8.3  The Model and Equipment Register

Table 4 gathers the choices this chapter and the hardware chapter stand on: each model, each hardware class and sizing rule, the sensing, each pattern the design rests on, and the ground it runs on. The register is the one place a reader can check that every element traces to a reason, and it is the list the chief mechanical officer signs at change control.

Table 4 · Model and Equipment Register

| The choice | What was picked | Why here |
| --- | --- | --- |
| Work surface model | GPT-OSS-120B, 117B parameters, MXFP4, on one 80 GB GPU | Apache-2.0, United States origin, drafts briefs and list wording only; the deterministic layer commits |
| Trend forecaster | Chronos-2, about 0.48 GB at 32 bit, on one 48 GB PCIe card | Zero-shot open weights on per-axle temperature history; no data science staff needed, no training run |
| Central inference server class | One node of one GPU for the work surface model | 58.4 GB of weights at 4 bit, 70.1 GB with the 1.2 planning factor, held with KV headroom |
| Site inference card class | One card for the forecaster | Holds the sub-gigabyte model with room for a second, separating trend watch from drafting |
| One-way transfer | Hardware data diode with Lidi | Readings enter; the platform can never write back toward the detectors |
| Time synchronization | OCP Time Card grandmaster under linuxptp | One clock across detectors, dispatch and warnings |
| Sensing | 38 hot bearing detectors, 9 hot wheel detectors, out-of-range health flags, the forecast of crossings, ingest health | The 47 detectors the railroad already runs; no new trackside sensing |
| Serialized instance rule | Follow every individual bearing, never a bearing type | A bearing warming car by car is the event; a type cannot warm |
| Deterministic warning layer | Thresholds, ranking and approval gates in code | Reproducible from the readings and auditable; the model may only propose |
| Update path | Harbor artifact registry, versions pinned and approved | Weights and rule versions enter through an approved path, never silently |
| Ground | The railroad's own hardware at the dispatch center, no internet path | The requirement forbids dependence on any connection outside the perimeter |

PART III · CHAPTER 9

## Shadow Mode Comes Before Any List Is Trusted

Three phases with item counts and gates prove the consist join and the no-fault budget in shadow mode before a dispatcher is ever shown a ranked list.

Chapter 8 fixed the model stack and the licenses that let the railroad hold its own weights. This chapter lays out how that stack is proven in three phases, each with its item count and exit gate, and what must hold before a dispatcher is ever shown a ranked list.

### 9.1  Three Phases, Eighteen Items, Four Requirements

The rollout is sequenced so that every irreversible step sits behind a gate the railroad can stop at. Phase 1, shadow watch on one corridor, carries 6 items across the Bearing trend watch, Living model and Platform and hardening workstreams: the wayside bearing ontology over the six systems, live detector feed ingestion at the dispatch center, the ninety day backfill and bearing identity resolution, and the hardening of the platform that carries them. Its exit gate is the hardest in the program: the consist join must resolve axle sequences to the right cars in live readings, and the trend rule must pass a held-out evaluation on the railroad's own ninety days of records, or the work redirects. No list is shown to a dispatcher in this phase. Phase 2 carries 9 items, adding the Dispatcher's ranked list, Records and approvals, and Set out and work order loop workstreams: the ranked pull list by siding distance and hazardous materials weight, the dispatcher approval gates for set outs and slow orders, and the set out to work order to owner notice loop. Its gate is the approval structure itself: no set out, slow order or owner notice is committed without a named dispatcher or the chief mechanical officer acting through it. Phase 3 carries 3 items across the Morning brief and People and measures workstreams: the chief mechanical officer's morning brief, the measures of bearings caught before the line, planned set outs and no-fault warnings, and dispatcher and mechanical training on the ranked list. Requirement coverage closes at 4 of 4 requirements covered, with no partial and no gap, as Figure 8 sets out phase by phase.

![Figure 8. The three phases and their gates, and coverage of the 4 requirements across them.](figures/figure_08.png)

Figure 8. The three phases and their gates, and coverage of the 4 requirements across them.

### 9.2  What the Rollout Measures

The measures are chosen to answer the question the operator asked: is a bearing heating up two or three detectors before it crosses the alarm line, and is the right car set out at a siding with a mechanic waiting. The primary measures are bearings warned before the alarm line, counted in detectors of lead time; planned set outs at sidings against set outs on the main line; and no-fault warnings against a budget set before the trend thresholds. The evaluation reports counts, not only rates, because alarm-line crossings on a railroad of this size are rare and a rate over a handful of events would say nothing. The anchor for taking monitoring seriously rather than as a satisfaction exercise is external: investigations of rail fires and derailments have repeatedly found outdated monitoring and ineffective safety management contributing to the event (NTSB 2025), and a freight derailment traced to a failed wheel bearing with warning arriving too late (NTSB 2023). The measures are therefore anchored to what an investigator would ask, not to what the platform would like to report.

### 9.3  Failure Modes and What the Design Does

Each failure mode below is drawn from the recorded risk register, and each has a structural answer rather than a procedural one, as Table 5 sets out.

Table 5 · Failure Modes

| What fails | What the design does |
| --- | --- |
| Axle sequences mis-resolve to the wrong car in the consist, so the wrong car is set out at night | Phase one proves the consist join on live readings before any list is shown, and car identity is re-confirmed inside the set out approval gate |
| Only ninety days of detector history exists and crossings are rare, so the evaluation may rest on a handful of events | The evaluation reports counts, not only rates, the backfill uses every crossing plus the defect cards and set out records, and the gates are reset to what the count can honestly support |
| No-fault warnings erode dispatcher trust until the ranked list is ignored, the failure mode that sank a prior alerting effort | The no-fault alert budget is set before the trend thresholds, measured from the start of shadow mode, and tuned only through the chief mechanical officer's change control |
| The trend model's warning lead time is unproven on these 47 detectors | No external accuracy figure is used as a target; phase one exits on the held-out evaluation on this railroad's own records or redirects |
| The set out workflow is read as surveillance or job cuts by the 31 mechanical people | No inspection frequency or duty changes in any phase, the value case is written in bearings caught earlier and planned set outs, and the morning brief is shared with the shops |
| Detector calibration and maintenance records are assumed rather than stated, and unassured detector data driving maintenance is a governance gap | An assurance status is carried on every detector object, and readings from unassured detectors are labelled advisory in the trend |

### 9.4  Lessons

**Prove the join before the list.** The single most dangerous failure in this design is not a missed bearing; it is a correct warning attached to the wrong car, acted on at night at a siding. The phase structure exists so that the consist join is proven on live readings in shadow mode before any dispatcher sees a ranked list, and the join is re-confirmed inside the approval gate so that the last check before commitment is identity, not urgency.

**Set the no-fault budget before the thresholds.** Trust in a warning list is spent by false alarms faster than it is earned by catches, which is the failure that ended earlier alerting efforts in this industry. The design therefore fixes the acceptable no-fault count before the trend thresholds are tuned, measures it from the start of shadow mode, and routes every change through the chief mechanical officer's change control so the budget cannot be traded away quietly.

**Report counts, not only rates.** A precision figure computed over a handful of crossings would give the appearance of rigor without the substance. Publishing the raw counts of crossings, warnings and no-fault findings, alongside the gates they support, lets the chief mechanical officer judge the evaluation honestly and lets an auditor reproduce it.

### 9.5  What Is Still Open

Three questions remain open after the recorded design. First, whether calibration and maintenance records exist for every one of the 47 detectors, since the assurance status on the detector object is currently an assumption; settling it would move readings from advisory to governing in the trend, and unsettle it would keep a documented fraction advisory permanently. Second, what warning lead time these detectors can honestly support, given the sparse crossing history; settling it by the phase one evaluation would fix the warning threshold placement, and a lead time of one detector rather than two would change the ranked list's timing and the siding choice. Third, how the interchange consist feed behaves when it is interrupted, since arriving cars must resolve to their records before their first detector pass; settling it would determine whether the platform holds those cars out of the trend or labels their first readings doubtful.

PART III · CHAPTER 10

## The Intelligence Stays with the Railroad

The object model, the rule versions and the decision record belong to the railroad, so the intelligence compounds inside the boundary that produced it.

Chapter 9 showed how the phases prove the design before anyone acts on it. This chapter settles the question those phases raise at the end: when the work is done, who owns what was built, and where does the intelligence live.

### 10.1  What the Railroad Owns

The railroad owns the object model. The 14 objects, their typed links and the status vocabularies are the living model of its own bearings, cars, detectors and set outs, anchored in its six systems of record and exported with the data they describe. Two of those objects, the warning and the decision record, are platform-owned by design, which means the railroad owns them outright rather than renting them from a vendor's tenant.

The railroad also owns the weights, in the sense that matters: both models run under the Apache-2.0 license on the railroad's own hardware at the dispatch center, with no metered path to an outside provider. Nothing is fine tuned, trained or distilled into weights for this railroad, so there is no fine-tune whose provenance could be disputed; what compounds instead is the calibrated rule versions, the alarm-line settings and the change control that the chief mechanical officer signs. The decision record is the third asset: every set out, slow order or continuation, with who decided, why and the warning it rested on, kept so the next decision reads it. That record is memory the railroad keeps, never a training signal for anyone's weights.

The boundary is the fourth thing the railroad owns. Compute sits inside the dispatch center on its own hardware, the detector path is one-way through a hardware data diode, there is no internet path, and every write lands through the system of record that owns the data. The test of the boundary is the off switch: if the platform is switched off, the detectors keep alarming and the dispatchers keep working exactly as they do today.

### 10.2  The Offer Behind the Design

CodeNinja designed this system on Praxis, its platform for designing physical AI systems, and the elements of the design map to what CodeNinja builds. The 47 wayside detectors and the trend forecast of crossings to the alarm line are Adaptive Operations, sensing and forecasting of physical behavior. The ranked pull list that a named dispatcher approves, and the reconciliation of warnings against work order findings, are Decision Systems. The 14-object living model is Hyper Ontology. The work surface where the dispatchers read the list, the chief mechanical officer reads the morning brief and the mechanical people build their own agents is Hyper Pragma. The decision record each run reads before it acts is Hyper Engram. The railroad's own hardware, the Apache-2.0 open weights and the in-country, no-internet operation at the dispatch center are Sovereign Infrastructure. The design itself was produced on Praxis.

PART IV · CONCLUSION

## The Railroad Keeps the Model That Watches Its Own Bearings

One object model joins what seven systems of record already hold, a forecaster and a deterministic rule layer turn the join into warnings two detectors before the alarm line, and every warning ends in a dispatcher's decision and a work order in the systems that own them: the whole intelligence runs on the railroad's own hardware, on open weights it can inspect and switch, and can be turned off without changing a single alarm the crews rely on today.

Running the same shape elsewhere takes three things the records must supply: an identity chain that resolves a sensor reading to a physical part on a specific vehicle, a system of record that owns each write so the loop closes where the work already lives, and enough history to measure the warning lead time honestly before anyone trusts the list; swap the objects for the industry's own parts, keep the deterministic layer between the model and the decision, and the shape holds.

PART IV · CHAPTER 11

## How Praxis Contextualized and Reasoned This Design

Every choice in this design traces back to recorded reading, and this chapter shows what Praxis read, what each lens contributed, and what was set aside.

Chapter 10 fixed where the intelligence lives and who owns it. This chapter turns the lens on the design process itself, so a reader can trace any choice in the preceding chapters back to the recorded reading that justified it, as Figure 9 lays out. Every design in the Vertical-Driven Architectures series is produced on Praxis, and this chapter is the audit trail: what was read, what each of the eight lenses could see, what was adopted and what was set aside. Nothing in this chapter is reconstructed after the fact; each entry below corresponds to recorded reading during the design.

### 11.1  Contextualizing the Ask

The ask arrived in the operator's own words: follow every wheel bearing across every wayside detector on one living model, and rank the cars to pull before a bearing fails. Praxis assigned it to the physical AI family in the rail and transportation industry, in the United States per the operator's requirement. What Praxis read: the ask itself, with its counts of route miles, locomotives, cars in interchange, detectors and people; the intake answers fixing compute on the railroad's own hardware at the dispatch center and forbidding any internet dependence; the stack cards for every layer from event streaming through time synchronization to one-way transfer; the model register with the cards for both models; the typed links and object records; and the source register of rail accident investigations and infrastructure reporting, cited below where each lens used it.

![Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.](figures/figure_09.png)

Figure 9. From the ask to the design: the family and industry Praxis assigned, the eight lenses and what each cited, the patterns adopted and set aside, and the equipment the design lands on.

### 11.2  What Each Lens Contributed

The eight lenses ran in order, and Table 6 records what each could see, what it cited and what it contributed to the design.

Table 6 · The Lenses and What They Contributed

| Lens | Could see | Cited | What it contributed |
| --- | --- | --- | --- |
| First principles | no corpus shelf | 3 | The rail transport brief gave the serialized instance rule (follow every bearing, never a bearing type), the telemetry volume pitfall, and the physics of the failure: a bearing can read 38, then 103, then 253 degrees above ambient across three detectors. |
| Case studies | the case study shelf | 3 | The NTSB report on the 2023 East Palestine derailment led the escalation design: a correct rate alert routed to a desk with no obligation attached changed nothing, so every route here names who acts, within what time, and what happens if nobody does. |
| Tooling and recency | the tooling and recency shelf | 6 | The operator's own text demands open weights of United States origin, so the house GLM default was set aside for origin, not capability: gpt-oss-120b (Apache-2.0, verified live on 12 December 2026) is the work surface model, with Chronos-2 as the forecaster. |
| Hardware and equipment | the hardware and equipment shelf | 5 | The GPU memory classes and the one way transfer entry came from the hardware shelf: one 80 GB HBM class card holds gpt-oss-120b's ~61 GB of MXFP4 weights with KV headroom at 0.92 utilization, a 48 GB PCIe inference class card holds the forecaster, and a hardware data diode carries the detector path. |
| Rules and regulations | the rules and regulations shelf | 3 | The federal rule on defective roller bearings (49 CFR 215.115), the federal regulator's 2023 safety advisory on hot bearing detectors, and the path from a hot bearing detector alert to a Part 215 inspection. |
| Approach | the approach shelf | 5 | Ontology first (model the railroad before any model runs), work order history as the failure label source, and published accuracy figures treated as single operator evidence, with the evaluation run on this railroad's own records. |
| History | the history shelf | 0 | No history note was opened for this plan; the sector's historical lesson, that detection without a decision attached changes nothing, is carried by the NTSB report on the 2023 East Palestine derailment on the case studies lens instead. |
| Domain fusion | no corpus shelf | 2 | System of context fused with the rail brief: the six systems of record stay bound in place as the projection's named sources and each keeps its own data; the bearing is a serialized instance the platform follows across every detector. |

### 11.3  Patterns Adopted and Set Aside

Three patterns were adopted. The serialized-instance rule: the model follows the individual bearing across detector passes, never a bearing type, because the failure is per-instance and a type average would hide it. The deterministic commit: the language model drafts wording and the morning brief, but warning thresholds, ranking arithmetic and approval gates run in code the model cannot reach, so the dispatcher's list is reproducible from the readings and auditable. The shadow-first gate: nothing reaches a dispatcher until the consist join and the no-fault budget are proven in shadow mode. Two patterns were set aside. A supervised model trained on the railroad's own alarm and set out history was rejected because the railroad has no data science staff to own it and a fitted model is unproven on these 47 detectors until measured locally. A language model deciding which warnings to raise and rank was rejected for the same reason the deterministic commit was adopted: an unexplainable list cannot be audited.

### 11.4  Where the Reasoning Lands

The reasoning lands on four equipment classes. One 80 GB HBM class GPU holds the work surface model, 117B parameters at INT4 giving 58.4 GB of weights and 70.1 GB with the 1.2 factor for KV cache and activations, inside one card. One 48 GB PCIe inference class card holds the trend forecaster beside the platform. A hardware data diode carries the one-way detector path, and an open PTP grandmaster time card keeps the detectors, the dispatch system and the platform on one clock. Everything shown in this chapter, and everything it traces back to, was recorded reading during the design: nothing is inferred, and nothing was added after the fact.

Appendix A

## What the Railroad's Own Inference Hardware Costs Over Three Years

The paper is written for a regional freight railroad in the United States, with every model running on the railroad's own hardware at its one dispatch center, with no internet path (chapter 1, section 1.3; chapter 3, section 3.1; chapter 7). This appendix therefore prices for the United States, with the national average commercial and industrial electricity prices for power and the AWS US East (N. Virginia) region, us-east-1, as the rental reference. The design has two hardware lines. The central tier is "one node of one GPU" of the 80 GB HBM class serving gpt-oss-120b on vLLM, sized as "58.4 GB of weights at 4 bit, 70.1 GB with the 1.2 planning factor, held with KV headroom" (chapter 7, section 7.1; Table 4). The site tier is "one card for the forecaster" of the 48 GB PCIe inference class, carrying Chronos-2 at "about 0.48 GB at 32 bit" (chapter 7, section 7.1; chapter 8, section 8.2; Table 4). The paper sizes the cards, not the servers around them, and gives no power figure, so this appendix prices the two cards with support and their maximum power draw and leaves the host chassis out rather than guess one. Each line is priced two ways: owned, from a published reseller price with support and power added, and rented, from the AWS price files for us-east-1, on demand and on the two three year all upfront plans. Every input is dated and cited, and the arithmetic is shown.

### A.1 The Answer

Owning both cards for three years costs **about 53,500 US dollars**, inside a range of 46,100 to 59,100, of which the 80 GB card is about 37,600 and the 48 GB card about 15,900. Renting the same two GPUs around the clock costs **about 86,400 dollars** on the deepest three year commitment (AWS EC2 Instance Savings Plans, all upfront, for p5.4xlarge and g6e.xlarge in US East (N. Virginia)), **about 143,500 dollars** on the three year Compute Savings Plan, all upfront, and **about 229,700 dollars** on demand. Against the deepest commitment, ownership of the cards costs **about three fifths** (53,502 / 86,372 = 0.62, and 0.53 to 0.68 across the range); against on demand, a little under a quarter (53,502 / 229,713 = 0.23). The rented instances include their host servers and the owned line does not, so these ratios favour ownership by the price of two host servers, which the paper does not size. Renting is a price reference only: every rented option would carry the readings, the consists, the hazardous materials routing and the decision record outside the railroad's perimeter and onto an internet path, which the operator's own constraint rules out (chapter 3, section 3.1; chapter 7, section 7.3; Table 4, "Ground"). gpt-oss-120b and Chronos-2 both carry Apache-2.0 (chapter 8; Table 4), so there is no license line.

### A.2 What the Hardware Would Cost

| Option | Basis | Three year cost (USD) |
| --- | --- | --- |
| Owned, at the railroad's dispatch center | One H100 80 GB PCIe card plus one L40S 48 GB card, with support and power, host servers excluded, broken out below | 46,100 to 59,100, typical 53,500 |
| AWS, US East (N. Virginia), on demand | p5.4xlarge, one H100 with 80 GB of HBM3 (AWS 2026c), at 6.88 dollars an hour, plus g6e.xlarge, one L40S with 48 GB (AWS 2026d), at 1.861 dollars an hour (AWS 2026b), 26,280 hours; outside the perimeter | 229,713 (180,806 + 48,907) |
| AWS, US East (N. Virginia), three year Compute Savings Plan, all upfront | p5.4xlarge at 4.58483 and g6e.xlarge at 0.87541 dollars an hour (AWS 2026a), 26,280 hours; outside the perimeter | 143,495 (120,489 + 23,006) |
| AWS, US East (N. Virginia), three year EC2 Instance Savings Plan, all upfront | p5.4xlarge at 2.58688 and g6e.xlarge at 0.69974 dollars an hour, the deepest three year plans for these instances in the region (AWS 2026a), 26,280 hours; outside the perimeter | 86,372 (67,983 + 18,389) |

The purchase option priced as the rental reference is the three year EC2 Instance Savings Plan, all upfront, the lowest three year rate the us-east-1 file lists for each instance: the partial upfront and no upfront three year Instance plans list 2.752 and 2.97216 dollars an hour for p5.4xlarge and 0.7444 and 0.80395 for g6e.xlarge (AWS 2026a). Egress, storage, the network link to the region and the operating system's own support are excluded, and the all upfront plans are paid in full on day one, so every rented figure is a floor.

The owned line, item by item:

| Line | Basis | Three year cost (USD) |
| --- | --- | --- |
| Central tier card | Supermicro GPU-NVH100-80, NVIDIA H100 80 GB HBM3 PCIe 5.0 card (NVIDIA part 900-21010-0000-000), 350 W, listed at 27,295.40 dollars and marked out of stock with orders still taken on contact (Supermicro 2026) | 27,295 |
| Central tier card support | 8 to 12 percent of hardware value a year (Introl 2026), 10 percent typical, over three years | 6,551 to 9,826, typical 8,189 |
| Central tier card power | 350 W (Supermicro 2026) x 26,280 hours = 9,198 kWh, times a power usage effectiveness of 1.6 (above the 1.54 industry average, Uptime Institute 2025) = 14,717 kWh, at the United States average industrial price of 9.64 cents per kWh or the average commercial price of 14.47 cents per kWh, August 2026 (EIA 2026) | 1,419 to 2,130, typical 2,130 |
| Site tier card | One NVIDIA L40S, 48 GB GDDR6, PCIe, 350 W: 10,584 dollars new and in stock at one United States reseller (Cloud Ninjas 2026), against 7,569.10 at a second (ASA 2026) and 12,999 at a third (Marigold 2026) | 7,569 to 12,999, typical 10,584 |
| Site tier card support | 8 to 12 percent a year over three years, on the matching card price | 1,817 to 4,680, typical 3,175 |
| Site tier card power | 350 W (Cloud Ninjas 2026) x 26,280 hours = 9,198 kWh, times 1.6 = 14,717 kWh, at the same two prices | 1,419 to 2,130, typical 2,130 |
| **Total** | Low: 8 percent support, industrial price, lowest L40S price. High: 12 percent, commercial price, highest L40S price. Typical: 10 percent, commercial price, the in stock L40S price, because a dispatch center buys power as a commercial customer | **46,069 to 59,059, typical 53,502** (80 GB card 35,265 to 39,251, typical 37,614; 48 GB card 10,804 to 19,808, typical 15,889) |

The power lines are ceilings: each takes the card's maximum draw around the clock, and the work surface model runs on demand when a person opens a surface while the forecaster sees six to eight trains a day (chapter 7, sections 7.1 and 7.2). Both use national average prices because the paper names no state; the railroad's own tariff will differ. Only one reseller page for the 80 GB card could be read on the day, and it lists the card out of stock; a written quote will differ, and the price is before sales tax, freight and installation.

Why this hardware: the paper's sizing line is explicit, "4-bit quantization at 0.5 bytes per parameter, which gives 58.4 GB of weights. Multiplying by the 1.2 planning factor ... gives 70.1 GB the GPU must hold, and one 80 GB card holds it with headroom to spare" (chapter 7, section 7.1), and Table 4 fixes "One node of one GPU for the work surface model". One H100 at 80 GB is that card, as Supermicro's PCIe listing and as p5.4xlarge, whose one H100 carries the same 80 GB (AWS 2026c). For the forecaster the paper fixes "the 48 GB PCIe inference class card" (chapter 7, section 7.1; Table 4); the L40S is the 48 GB PCIe data center card, and g6e.xlarge carries one of them (AWS 2026d).

### A.3 What the Price Does Not Include

- **Export control, which is not a line here.** Both cards are bought and run inside the United States, and the paper makes no export claim; nothing is priced or asserted for it.
- **The host servers for both cards**, which the paper calls the inference server class without sizing a chassis, processor, memory or storage (chapter 7, section 7.1; Table 4). The rented instances include theirs.
- **The hardware data diode and the PTP grandmaster time card**, which the paper names (Table 4, "One-way transfer" and "Time synchronization") but does not size or count beyond one path and one clock.
- **The servers for the rest of the stack**: Apache Kafka, Hyper Ontology, InfluxDB 3 Core, Harbor, Prometheus, Grafana and Loki are chosen by product but not sized in the paper (chapter 4, Table 7), and the UPS monitored through Network UPS Tools (chapter 7, section 7.3).
- **Everything the paper's scope boundary keeps out**: new trackside sensors or cameras, replacement of the systems of record, anything in the signalling path, a model trained for this railroad, and any change to inspection frequencies or staffing (Table 2, "Scope boundary"). The 47 detectors and the seven source systems are the railroad's own and carry no line here.
- **People**: the engineers who build and run the platform, and the dispatchers, chief mechanical officer and mechanics who approve and act on every warning, whom every option carries.
- **Sales tax, freight and installation** on the hardware, which a written quote settles, and residual value at the end of three years.
- **A closed model token comparison**, which is not printed because the paper states no token volume for the work surface.

### A.4 Sources for This Appendix

- ASA. 2026. ASA Computers, NVIDIA L40S 48GB graphics card, listed price 7,569.10 dollars, as read 8 November 2026 for the ep40 appendices and not re-read. <https://www.asacomputers.com/nvidia-l40s-48gb-graphics-card.html>
- AWS. 2026a. EC2 Instance and Compute Savings Plans price file, region index and us-east-1, version 20261214215943 (published 14 December 2026), as read 15 December 2026; p5.4xlarge, Linux, RunInstances: 3 year All Upfront p5 EC2 Instance Savings Plan 2.58688, Partial Upfront 2.752, No Upfront 2.97216; 3 year All Upfront Compute Savings Plan 4.58483; g6e.xlarge: 3 year All Upfront g6e EC2 Instance Savings Plan 0.69974, Partial Upfront 0.7444, No Upfront 0.80395; 3 year All Upfront Compute Savings Plan 0.87541 dollars an hour. <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/current/region_index.json> and <https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/20261214215943/us-east-1/index.json>
- AWS. 2026b. EC2 on demand price data for the AWS pricing page, Linux, shared tenancy, US East (N. Virginia), published 14 December 2026, as read 15 December 2026; p5.4xlarge 6.88 and g6e.xlarge 1.861 dollars an hour. <https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia>)/Linux/index.json
- AWS. 2026c. Amazon EC2 P5 instances, p5.4xlarge, one NVIDIA H100 GPU with 80 GB of HBM3, as read 15 December 2026. <https://aws.amazon.com/ec2/instance-types/p5/>
- AWS. 2026d. Amazon EC2 G6e instances, powered by NVIDIA L40S Tensor Core GPUs with 48 GB of memory per GPU, g6e.xlarge one GPU, as read 8 November 2026 for the ep40 appendices. <https://aws.amazon.com/ec2/instance-types/g6e/>
- Cloud Ninjas. 2026. NVIDIA L40S 48GB Data Center GPU, 10,584 dollars, in stock, specification table 350 W, as read 8 November 2026 for the ep40 appendices and not re-read. <https://cloudninjas.com/products/nvidia-l40s-48gb-data-center-gpu>
- EIA. 2026. Electric Power Monthly, Table 5.6.A, Average Price of Electricity to Ultimate Customers by End-Use Sector, August 2026 data, U.S. Total: commercial 14.47 and industrial 9.64 cents per kWh, as read 8 November 2026 for the ep40 appendices and not re-read. <https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a>
- Introl. 2026. GPU infrastructure TCO model, "Vendor support agreements typically cost 8-12% of hardware value annually", as read 2 November 2026 for the ep34 appendices. <https://introl.com/blog/gpu-infrastructure-tco-model-5-year-enterprise-ai-deployment>
- Marigold. 2026. Marigold Systems, NVIDIA L40S 48GB GDDR6 PCIe card, regular price 12,999 dollars, power draw 350 W, as read 8 November 2026 for the ep40 appendices and not re-read. <https://www.marigoldsystems.com/products/nvidia-l40s>
- Supermicro. 2026. Supermicro NVIDIA H100 PCIe Gen 5.0 x16 Graphics Card, GPU-NVH100-80, NVIDIA part 900-21010-0000-000, 80 GB HBM3, 350 W TDP, listed at 27,295.40 dollars, out of stock, as read 15 December 2026. <https://store.supermicro.com/us_en/supermicro-nvidia-h100-pcie-gen-5-0-x16-graphics-card-gpu-nvh100-80.html>
- Uptime Institute. 2025. Global Data Center Survey 2025, average annual PUE of 1.54, as read 2 November 2026 for the ep34 appendices. <https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025>

SOURCES

## Source Register

NTSB. 2025. NTSB Urges SEPTA to Accelerate Replacement of Aging Railcars. <https://www.ntsb.gov/news/press-releases/Pages/nr-20261208.aspx>

NTSB. 2023. BNSF Railway Derailment with Bridge Strike and Fatality. <https://data.ntsb.gov/Docket/Document/docBLOB?FileExtension=pdf&FileName=RIR+25-03-Rel.pdf&ID=18338101>

Channelnewsasia. 2025. SMRT to be fined S$3 million for operational, maintenance lapses which led to East-West Line disruption, CNA. <https://www.channelnewsasia.com/singapore/smrt-east-west-line-ewl-disruption-lta-3-million-fine-tsib-5163921>

---

### About CodeNinja

CodeNinja is a Middle Eastern American artificial intelligence lab and system of context company. It builds sovereign self-improving systems that organizations own, run inside their own boundary and improve with every decision they make.

[codeatoms.ai](https://codeatoms.ai)
