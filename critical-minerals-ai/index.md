# AI in mining for US critical minerals

Canonical: https://codeatoms.ai/critical-minerals-ai/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

AI in mining for US critical minerals means joining the records a mine already keeps, examinations, instruments, wellfield flows and access logs, into one object model on hardware the mine owns, so a named foreman, engineer or operator decides with the whole picture in front of them. Three published designs for US mines show it end to end, an underground coal mine, a tailings storage facility and an in situ recovery uranium mine, each with its sources, models, three year cost and named approver.

3 worked designs · 1 sector · 1 country · About $37K to $456K three year cost to own the GPUs

## How AI in mining runs on the mine's own hardware

1. **Read what the mine already keeps.** The coal mine reads its sources in place, the mine monitoring system, the machine data feeds from three continuous miners and three roof bolters, the examination books, the roof control plan, the weekly survey, the maintenance system and the shift reports, with no camera or new sensor underground. The tailings design reads eight systems of record, from the logger network to the regulator's correspondence, and the uranium design reads eight, from the plant and wellfield control system and the historian to the remote access logs nobody read before. Every source is read only. ([Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States](https://codeatoms.ai/roof-and-rib-control-us/), [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/), [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/))
2. **One object model per mine.** 16 typed objects at the coal mine, from the working place and examination to the roof hazard, continuous miner and roof bolter; 15 at the tailings facility, from the embankment section and instrument to the trigger and response draft; 16 at the uranium mine, from the wellfield, header house and well to the controller, remote session and command attempt. ([Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States](https://codeatoms.ai/roof-and-rib-control-us/), [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/), [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/))
3. **Models on the mine's own hardware.** gpt-oss-120b, an open weight model of United States origin, is the work surface in all three. The coal mine parses its scanned examination books with Granite Docling V2 500M, the tailings facility screens readings with Granite Tiny Time Mixers and trends them with Chronos-2, and the uranium mine forecasts flow balance and pump drift with Chronos-2. Nothing is trained into weights. ([Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States](https://codeatoms.ai/roof-and-rib-control-us/), [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/), [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/))
4. **Advise beside the path the mine trusts.** At the coal mine a hold is advisory on the foremen's screens, never in a machine's control path. At the tailings facility the existing trigger alarm path keeps firing untouched. At the uranium mine every outside command is held at the two doors the operation already uses until it passes three checks. ([Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States](https://codeatoms.ai/roof-and-rib-control-us/), [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/), [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/))
5. **Remember what the mine learned.** Every confirmed tailings pattern and its outcome is kept as memory the next trigger is read against; every uranium command attempt, passed or refused, is written to a record that survives a restore; at the coal mine a stopped model is itself an alarm. ([Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States](https://codeatoms.ai/roof-and-rib-control-us/), [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/), [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/))
6. **A named person decides.** The section foreman releases a hold with a reason, the mine foreman approves a dangered off advance, and a roof control plan provision changes only through the safety director and the district. The tailings engineer, the responsible tailings facility engineer and the engineer of record approve every pattern, response and regulator submission. The shift operator approves held uranium commands and the radiation safety officer owns the excursion watch. ([Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States](https://codeatoms.ai/roof-and-rib-control-us/), [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/), [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the mine's records live | In the vendor's cloud | On the mine's own hardware, at the mine office, in the plant equipment room or in the site server room; the records never leave it |
| How the system reaches the machines | Whatever connection the service needs | Read only toward every system of record, never in a machine's control path, never toward a controller or a setpoint |
| Who the memory belongs to | The vendor's product, across every customer it serves | The mine: every confirmation, release and attempt is kept on its own hardware |
| Cost basis | Paid for as long as you use it | GPUs, support and power over three years, priced line by line in each design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States](https://codeatoms.ai/roof-and-rib-control-us/) | about 36,900 (35,300 to 39,300) | about 68,000, US East | about 180,800 | Owning the card costs a little over half of the deepest commitment (0.54) and about a fifth of on demand (0.20); the rented instance includes a host server the owned line leaves out |
| [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/) | about 456,000 (437,000 to 496,000) | about 544,000, US East | about 1.45 million | Owning costs about five sixths of the deepest commitment (0.84) and a little under a third of on demand (0.32); renting is a price reference only, because every rented option would carry instrument, survey and inspection data off the owner's hardware |
| [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/) | about 73,800 (70,500 to 78,500) | about 136,000, US East | about 361,600 | Owning the two cards costs a little over half of the deepest commitment (0.54) and about a fifth of on demand (0.20); every rented option would put the historian, the access logs and the command record outside the plant network |

## Roof and rib control at an underground coal mine

At an underground bituminous coal mine with one portal, three continuous miner sections, about 210 people on three shifts and nine certified examiners, the question before every advance is whether each hazard an examiner found in that working place has been scaled, supported or dangered off, and by whom. The answer sits in the examination books, the machine data feeds, the roof control plan and the weekly survey.

The design joins them into one record and raises an advisory hold on the section and mine foremen's screens the moment a continuous miner begins a cut under an open hazard. The hold rule is a lookup with no model call in its path, holds run in shadow against a false hold budget before anyone trusts them, the paper examination book stays the record, and switched off, the mine runs exactly as it does today.

It answers to the federal examination rules, 30 CFR 75.360 among them, district approval of the roof control plan and state mine safety oversight. Owning the one 80 GB card that runs it costs about 36,900 US dollars over three years, a little over half of the deepest rented commitment.

## Worked designs

| Design | Operation | Country | What it answers | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States](https://codeatoms.ai/roof-and-rib-control-us/) | An underground bituminous coal mine with one portal, three continuous miner sections and about 210 people | United States | Whether every hazard a certified examiner found in a working place has been scaled, supported or dangered off, and by whom, before a machine advances, from sources read in place | gpt-oss-120b as the work surface; Granite Docling V2 500M parsing the scanned books and plan revisions; the hold rule is a lookup with no model call; nothing trained | One 80 GB HBM class GPU on one server at the mine office; a second 80 GB card is the concurrency path; nothing placed underground | About 36,900 to own (35,300 to 39,300), against about 68,000 to rent | The section foreman releases a hold with a reason; the mine foreman approves a dangered off advance; a plan provision changes only through the safety director and the district |
| [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/) | A mining company running one high consequence tailings storage facility | United States | Piezometers, inclinometers, survey prisms, seepage weirs, pond level, weather, radar surveys and inspection walks, joined into one story per embankment section from eight read only systems of record | gpt-oss-120b for the pattern, response and reporting agents; Granite Tiny Time Mixers screening readings at the edge; Chronos-2 for trend baselines; Nomic Embed Text v2 MoE for cited retrieval; nothing trained into weights | CPU class edge units at the logger network; one node of eight 80 GB GPUs (640 GB, about 10 kW) in the site server room, holding 70.1 GB by the sizing rule | About 456,000 to own (437,000 to 496,000), against about 544,000 to rent | The tailings engineer confirms every pattern, the responsible tailings facility engineer approves every response, and the engineer of record approves every regulator submission |
| [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/) | An in situ recovery uranium mine with one process plant, five header houses and 58 people | United States | What normal looked like, which door was used, which command did not fit and who was logged in, from eight systems of record read only, with every outside command held at the two doors until it passes three checks | gpt-oss-120b as the work surface; Chronos-2 forecasting flow balance and pump drift; nomic-embed-text-v2-moe for retrieval; nothing trained | One node of two 80 GB HBM class GPUs in the plant equipment room; no edge tier; updates in through a one way diode | About 73,800 to own (70,500 to 78,500), against about 136,000 to rent | The shift operator approves held commands; watch only for ninety days before enforcing; the gate fails closed with a manual override |

## What it costs

### [Sovereign AI Reference Architectures for Roof and Rib Control at an Underground Coal Mine in the United States](https://codeatoms.ai/roof-and-rib-control-us/)

- One H100 80 GB PCIe card at the published reseller price: 27,295
- Support at 8 to 12 percent a year: 6,551 to 9,826, typical 8,189
- Power, 14,717 kWh at the US average industrial or commercial price: 1,419 to 2,130
- Total: 35,265 to 39,251, typical 36,903
- Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 67,983; on demand: 180,806
- The host server, the time card grandmaster, the rugged enclosure and UPS, and the examiner entry devices and section screens: named in the paper and not sized

### [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/)

- One eight card HGX H100 server, 80 GB per card, at its configured price: 319,924
- Support at 8 to 12 percent a year: 76,782 to 115,173, typical 95,977
- Power, 420,480 kWh at the US average industrial or commercial price: 40,534 to 60,843
- Total: 437,240 to 495,940, typical 456,435
- The edge units, the site tier server, the servers for the rest of the stack, any data diode and the room survey: named by class and not sized in the paper

### [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/)

- Two H100 80 GB PCIe cards at the published reseller price: 54,591
- Support at 8 to 12 percent a year: 13,102 to 19,653, typical 16,377
- Power, 29,434 kWh at the US average industrial or commercial price: 2,837 to 4,259
- Total: 70,530 to 78,503, typical 73,805
- Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 135,966; on demand: 361,613
- The host server, the data diode, the time card grandmaster, the enclosure and UPS: named in the paper and not sized

## Build this with us

Bring your mine, the records it already keeps and the person who approves, and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/mining/). Related pages: [ISR uranium mining on AI you own](https://codeatoms.ai/isr-uranium-mining/), [mining cybersecurity you own](https://codeatoms.ai/mining-cybersecurity/) and [tailings monitoring you own](https://codeatoms.ai/tailings-monitoring/). AI in mining runs on a [physical AI](https://codeatoms.ai/physical-ai/) system you own.

## Questions

**What is AI in mining?** AI in mining for US critical minerals means joining the records a mine already keeps, examinations, instruments, wellfield flows and access logs, into one object model on hardware the mine owns, so a named foreman, engineer or operator decides with the whole picture in front of them. Three published designs for US mines show it end to end, an underground coal mine, a tailings storage facility and an in situ recovery uranium mine, each with its sources, models, three year cost and named approver.

**Does mining AI act on the machines?** Not in the published designs. At the coal mine a hold is advisory on the foremen's screens, never in a machine's control path; the tailings design never writes into a system of record and its alarm path keeps firing untouched; the uranium design never writes toward a controller or a setpoint.

**What does it cost to own?** Owning the one GPU at the coal mine costs about 36,900 US dollars over three years against about 68,000 rented on the deepest commitment; the two GPUs at the uranium mine about 73,800 against about 136,000; and the tailings reasoning node about 456,000 against about 544,000. Renting is a price reference only, because every rented option would carry the mine's records off its own hardware.

