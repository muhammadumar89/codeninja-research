# Pipeline cybersecurity you own

Canonical: https://codeatoms.ai/pipeline-cybersecurity/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Pipeline cybersecurity starts with knowing every device on the OT network at every compressor station and gas control center, keeping the path out of each station zone one way, and showing the security directive evidence on demand. An owned system listens on passive taps without probing a single device, sends telemetry and evidence out through a hardware one way diode, writes the security directive evidence from the monitoring itself, and never writes to a field device; a named controller decides every action.

1 worked design · 1 sector · 1 country · About $465K three year cost to own the control center node

## How an owned system watches a pipeline's OT network

1. **Listen, never probe.** OT network sensors listen on network taps and switched port analyzer ports at every station and both gas control centers, decoding protocol traffic as it passes. Active scanning is ruled out because it can perturb the three generations of remote terminal units and programmable logic controllers on the line, and a per station visibility survey settles the serial segments passive decoding cannot see. ([Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/))
2. **Know every device as inventoried.** Each OT device carries its class, vendor, firmware version, address, approved logic fingerprint and last seen time, and every remote access session links to the device it reached, so the question of whether a station's network is behaving as inventoried walks one object model. ([Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/))
3. **One way out of every station zone.** Only telemetry, detections, forecast residuals and evidence records leave the station OT zone, through a hardware enforced one way diode with no return path to misconfigure, chosen over a bidirectional firewall conduit. The control engineer signs the zone and conduit design. ([Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/))
4. **One approved path in.** Model and container updates never travel the diode: they enter through a separately approved change path under management of change, pulled from an air gapped registry. When that path fails, a station keeps its last approved weights and flags the version skew. ([Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/))
5. **Evidence that writes itself.** The security directive evidence record comes from the monitoring, scoped to the operator's approved cybersecurity implementation plan, and every record in it traces to the source event that produced it. The plan owner is engaged before anything is installed. ([Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/))
6. **A named controller decides.** Every model that could influence a decision runs in shadow mode beside the incumbent alarms before any controller facing alert exists. A controller decides every action, shutdown stays with the certified control paths, and nothing writes to a field device. ([Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the OT record lives | In the vendor's cloud | On premises in the gas control centers and at the stations: no data leaves the operator's boundary |
| How the system reaches the network | Whatever connection the service needs | Passive taps in, a hardware one way diode out, and model updates only through a separately approved change path |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model through the approved change path; the object model stays |
| Cost basis | Paid for as long as you use it | Node, support and power over three years, priced line by line in the design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/) | about 465,000 (432,000 to 485,000) | about 625,000, US East | about 1.66 million | Owning costs about three quarters of the deepest commitment (0.74); the station modules, enclosures, cameras, diodes and sensors are priced by quotation |

## Worked designs

| Design | Operation | Country | What it watches | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/) | A natural gas transmission operator with compressor stations and gas control centers | United States | The OT network at every station, compressor health and leak indicators, from four read only systems through three adapter families, with security directive evidence written by the monitoring | Mistral Large 3 675B for the control room assistant and the compliance agent; Chronos-2 for telemetry forecasting; RF-DETR for station camera scene detection; BGE-M3 for retrieval | Edge modules in 7W to 60W envelopes inside hazardous area enclosures at each station; one node of eight 141 GB HBM class GPUs in the gas control center | About 465,000 to own (432,000 to 485,000), against about 625,000 to rent | A named controller confirms or clears every leak event and decides every action; nothing writes to a field device |

## What it costs

### [Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/)

- One server of eight H200 cards of 141 GB, at its published starting price: 325,000
- Support at 8 to 12 percent a year: 78,000 to 117,000, typical 98,000
- Power, 294,336 kWh at the US average industrial or commercial price: 29,000 to 43,000
- Total: 432,000 to 485,000, typical 465,000
- Station edge modules, hazardous area enclosures, cameras, data diodes, passive network taps, methane and vibration sensors and clocks: by quotation

## Build this with us

Bring your stations, control centers and security plan and we design and build the monitoring system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/oil-and-gas/). Watch the problem in [pipeline cybersecurity against AI driven cyber attacks](https://codeatoms.ai/blog/pipeline-cybersecurity-ai-driven-cyber-attacks/). Pipeline monitoring is one part of [industrial AI](https://codeatoms.ai/industrial-ai/).

Not sure where you stand? [Run the free OT exposure check](https://codeatoms.ai/ot-exposure-check/): ten yes or no questions with your plant or IT manager, two minutes, and your answers never leave your browser.

## Questions

**What does pipeline cybersecurity take?** Pipeline cybersecurity starts with knowing every device on the OT network at every compressor station and gas control center, keeping the path out of each station zone one way, and showing the security directive evidence on demand. An owned system listens on passive taps without probing a single device, sends telemetry and evidence out through a hardware one way diode, writes the security directive evidence from the monitoring itself, and never writes to a field device; a named controller decides every action.

**How does the system reach the pipeline's OT network?** In the published design it listens on passive taps and switched port analyzer ports and never probes a device. Only telemetry, detections and evidence records leave each station zone, through a hardware one way diode, and model updates come in only through a separately approved change path. Nothing writes to a field device.

**What does it cost to own?** About 465,000 US dollars over three years for the control center node, support and power (432,000 to 485,000), about three quarters of the 625,000 the deepest three year rented commitment costs; the station modules, enclosures, cameras, diodes and sensors are priced by quotation.

