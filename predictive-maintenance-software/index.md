# Predictive maintenance software you own

Canonical: https://codeatoms.ai/predictive-maintenance-software/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Predictive maintenance software reads the condition of your equipment from the sensors and systems you already run, forecasts which part is heading for failure, and drafts the work order before it fails. Owning it means the data stays inside your operation, the models are open weights on hardware you control, and a named person approves every work order.

5 worked designs · 3 sectors · 3 countries · $22.5K to $625K three year compute, priced designs

## How predictive maintenance software works

1. **Read what you already run.** Sensors, wayside detectors, the historian, the maintenance system and the control system are read only. The commuter fleet design reads 64 named signals on every car; the freight design trends the 29 wayside detectors the railroad already owns; both plant designs read the control system through a one way path, and nothing writes back. ([Consist Watch](https://codeatoms.ai/rail-fleet-condition-monitoring-us/), [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Turbine Island Watch](https://codeatoms.ai/steam-turbine-condition-monitoring-pakistan/), [Industrial AI Reference Architecture for Fertilizer Plant Reliability in Pakistan](https://codeatoms.ai/fertilizer-plant-reliability-pakistan/))
2. **Compute condition features at the edge.** The module on each car executes the operator's own fault logic before anything reaches the central tier, and the yard entry portal box sends only detections, car number strings and short evidence frames over a cellular link that drops for hours. ([Consist Watch](https://codeatoms.ai/rail-fleet-condition-monitoring-us/), [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/))
3. **Forecast failure with time series models.** Open weight time series models such as Chronos-2 and MOMENT-1 trend every axle, bearing and turbine channel with no training run, so the mechanical team sees days or weeks of warning before a single reading stop alarm. ([Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Turbine Island Watch](https://codeatoms.ai/steam-turbine-condition-monitoring-pakistan/))
4. **Draft the work order.** A reasoning model on your own hardware ranks the findings into one queue and drafts the work order, diagnostic note or restart plan with its evidence attached. ([Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Turbine Island Watch](https://codeatoms.ai/steam-turbine-condition-monitoring-pakistan/), [Industrial AI Reference Architecture for Fertilizer Plant Reliability in Pakistan](https://codeatoms.ai/fertilizer-plant-reliability-pakistan/))
5. **A named planner or engineer approves.** The mechanical desk controller, the shift operator, the shift superintendent or the reliability engineer decides by name. The software advises and never acts on its own. ([Consist Watch](https://codeatoms.ai/rail-fleet-condition-monitoring-us/), [Turbine Island Watch](https://codeatoms.ai/steam-turbine-condition-monitoring-pakistan/), [Industrial AI Reference Architecture for Fertilizer Plant Reliability in Pakistan](https://codeatoms.ai/fertilizer-plant-reliability-pakistan/))
6. **Every correction becomes a lesson.** Every confirmation is kept with a name and a timestamp as memory the next decision reads, never as a weight update, so the system gets better for you and only for you. ([Industrial AI Reference Architecture for Fertilizer Plant Reliability in Pakistan](https://codeatoms.ai/fertilizer-plant-reliability-pakistan/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the data lives | In the vendor's cloud, often outside your country | Inside your perimeter or your country: both Pakistan plant designs run every tier on the operator's own hardware behind a one way read |
| Who the model learns for | The vendor's product, across every customer it serves | You: every approval stays as memory your next decision reads |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model; the object model and the memory stay |
| Cost basis | Paid for as long as you use it | Hardware, support and power over three years, priced line by line in each design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Industrial AI Reference Architecture for Fertilizer Plant Reliability in Pakistan](https://codeatoms.ai/fertilizer-plant-reliability-pakistan/) | about 572,000 (542,000 to 610,000) | about 751,000, Mumbai region | about 2.00 million | Owning costs about three quarters of the deepest commitment (0.76) and a little over a quarter of on demand (0.29) |
| [Turbine Island Watch](https://codeatoms.ai/steam-turbine-condition-monitoring-pakistan/) | about 22,500 (21,600 to 23,400) | about 22,600, UAE region | about 60,000 | About the same as the deepest commitment, and a rented card outside the plant would break the one way read |
| [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/) | about 54,000 for the card, support and power (52,000 to 57,000); host server by quotation | about 625,000, US East | about 1.66 million | No ratio is printed because the host server is quoted separately: it would have to cost more than about 571,000 before owning matched the deepest commitment |
| [Consist Watch](https://codeatoms.ai/rail-fleet-condition-monitoring-us/) | not priced: the node runs in a contractor hosted US cloud | about 625,000, US East | about 1.66 million | The deepest commitment costs about three eighths of on demand |

## Worked designs

| Design | Operation | Country | What it predicts | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Consist Watch](https://codeatoms.ai/rail-fleet-condition-monitoring-us/) | A commuter rail fleet of 225 cars | United States | Faults from 64 named signals per car, ranked by severity, with analog anomaly detection and seasonal trending | Mistral Large 3 675B for the work surface; Chronos-2 for analog anomalies; no training run | A railway grade module on each car; one eight card node of the 141 GB GPU class in a contractor hosted US cloud | About 625,000 to run the node for three years on the deepest commitment; the 225 modules by quotation | A named mechanical desk controller owns every active fault in that car's territory |
| [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/) | A freight railroad | United States | Bearing, wheel and traction motor trends per axle from 29 existing wayside detectors, days or weeks before a stop alarm | gpt-oss-120b for the ranked queue; Chronos-2 for per axle trend forecasting; D-FINE and PP-OCRv6 at the yard portal; no training run | One 141 GB GPU card in the railroad's own data center; an NPU edge box at the four camera yard portal | About 54,000 to own the central card (52,000 to 57,000), against about 625,000 to rent | A named person decides every set out and every slow order; the stop alarm to the dispatcher is unchanged |
| [Turbine Island Watch](https://codeatoms.ai/steam-turbine-condition-monitoring-pakistan/) | A 280 MW steam turbine generator at a combined cycle plant | Pakistan | Anomalies in vibration, hydrogen, winding and process telemetry, ranked into prescribed actions | MOMENT-1 for zero shot anomaly detection; Granite 4.2 8B for diagnostic notes; no training run | One 48 GB GPU card on ruggedised edge servers inside the plant, a PTP time card and a one way egress path; no cloud | About 22,500 to own (21,600 to 23,400) | A named shift operator acknowledges every alert; nothing writes to the DCS |
| [Reliability Atlas](https://codeatoms.ai/plant-reliability-assessment-saudi-arabia/) | Desalination and treatment plants | Saudi Arabia | Availability, criticality and root causes from work orders, trip history and design documents | None: the register is empty by design; availability by Monte Carlo simulation on reliability block diagrams | No hardware bought; the study runs on the operator's own in country servers | No hardware line: the cost is the assessment work itself | A named reviewer accepts each prediction and a named engineer validates each root cause report |
| [Industrial AI Reference Architecture for Fertilizer Plant Reliability in Pakistan](https://codeatoms.ai/fertilizer-plant-reliability-pakistan/) | An ammonia and urea complex cycled by gas supply suspensions | Pakistan | Equipment at risk across restarts: historian tag forecasts, thermal cycle stress and inspections brought forward | GLM 5.3 for the restart, cycle damage and turnaround agents; Chronos-2 for forecasting; BGE-M3 for cited retrieval | One eight card node of the 141 GB GPU class on the operator's own in country hardware, behind a hardware data diode | About 572,000 to own (542,000 to 610,000), against about 751,000 to rent | The shift superintendent confirms every restart step; the reliability engineer approves the cycle damage draft |

## What it costs

### [Consist Watch](https://codeatoms.ai/rail-fleet-condition-monitoring-us/)

- Eight card 141 GB GPU node, on demand in US East: 1,663,000
- Same node, three year compute plan, all upfront: 1,109,000
- Same node, three year instance plan, all upfront, the deepest in the region: 625,000
- The 225 onboard modules and their installation: by quotation

### [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/)

- One 141 GB GPU card: 39,774
- Support at 8 to 12 percent a year: 9,546 to 14,319
- Power for 26,280 hours at the US industrial average: 2,465
- Total: 51,785 to 56,558, typical 54,171
- Host server, portal edge box, four portal cameras and pilot locomotive sensing: by quotation

### [Turbine Island Watch](https://codeatoms.ai/steam-turbine-condition-monitoring-pakistan/)

- Inference host, one 48 GB card with its share of the server: 10,700
- PTP time reference: 1,500
- Two industrial switches: 800
- UPS for clean shutdown: 2,400
- Support at 8 to 12 percent a year: 3,700 to 5,500
- Power: 2,500
- Total: 21,600 to 23,400

### [Reliability Atlas](https://codeatoms.ai/plant-reliability-assessment-saudi-arabia/)

- No hardware and no model: the cost is the assessment work, on servers the operator already runs
- If a later phase adds document retrieval: a server of eight 48 GB cards is about 85,000
- If a later phase adds a generative work surface: one node of eight 141 GB GPUs, 320,000 to 420,000

### [Industrial AI Reference Architecture for Fertilizer Plant Reliability in Pakistan](https://codeatoms.ai/fertilizer-plant-reliability-pakistan/)

- Configured eight card node of the 141 GB class: 407,660
- Support at 8 to 12 percent a year: 97,838 to 146,758, typical 122,298
- Power at the B3 industrial tariff: 36,674 to 55,282, typical 41,834
- Total: 542,172 to 609,700, typical 571,792
- An export licence determination comes before any card is quoted

## Build this with us

[Build this with us](https://codeatoms.ai/co-build/rail-transport/) for rail, or build it with us for [energy and utilities](https://codeatoms.ai/co-build/energy-and-utilities/) or [heavy industry](https://codeatoms.ai/co-build/heavy-industry-and-construction/) plants. Predictive maintenance is one part of [industrial AI](https://codeatoms.ai/industrial-ai/).

## Questions

**What is predictive maintenance software?** Predictive maintenance software reads the condition of your equipment from the sensors and systems you already run, forecasts which part is heading for failure, and drafts the work order before it fails. Owning it means the data stays inside your operation, the models are open weights on hardware you control, and a named person approves every work order.

**Is it cheaper to own predictive maintenance software or rent it?** In the published designs, owning the compute for three years costs about three quarters of the deepest rented commitment for a fertilizer complex in Pakistan (about 572,000 against 751,000 US dollars), about the same for a steam turbine plant (about 22,500 against 22,600), and for a US freight railroad the owned card costs about 54,000 against about 625,000 to rent, with the host server quoted separately.

**Who approves the work orders predictive maintenance software drafts?** A named person, in every published design: the mechanical desk controller for a commuter rail fleet, the person who decides every set out on a freight railroad, the shift operator at a steam turbine plant, and the shift superintendent and reliability engineer at a fertilizer complex.

