"""Buyer intent pages (routine step 16j, ep64, 2 Dec 2026). One page per buyer query a Keyword Planner read shows real demand for,
answered in the query's own words and built only from published designs: their At a glance tables, model registers and cost appendices.
Each page is one entry in INTENT below, so a later week adds a query by adding one spec, never a new script.
    /predictive-maintenance-software/   "predictive maintenance software" (US, 100 to 1K a month, low competition; read 2 Dec 2026)
    /nerc-cip-compliance/               "nerc cip compliance" (US, 100 to 1K a month, medium competition; read 10 Dec 2026)
    /fsma-204-compliance/               "fsma 204 compliance" (US, 100 to 1K a month, medium competition; read 11 Dec 2026, ep74)
    /port-digital-twin/                 "port digital twin" (US, 10 to 100 a month, low competition; read 11 Dec 2026, ep74)
    /hot-box-detector/                  "hot box detector" (US, 10 to 100 a month, low competition; read 13 Dec 2026, ep75)
    /tailings-monitoring/               "tailings monitoring" (US, 10 to 100 a month, low competition, rising year on year; read 14 Dec 2026)
    /pipeline-cybersecurity/            "pipeline cybersecurity" (US, 10 to 100 a month, low competition, stable; read 14 Dec 2026)
    /critical-infrastructure-cybersecurity/  "critical infrastructure cybersecurity" (US, 100 to 1K a month, low competition, +900% three month;
                                        read 14 Dec 2026; hub over the US cyber Shorts' designs; rail added 15 Dec as the sixth story,
                                        mining 17 Dec as the seventh)
    /water-cybersecurity/               "water cybersecurity" (US, 10 to 100 a month, low competition, +900% three month and year on year; read 15 Dec 2026)
    /scada-security/                    "scada security" (US, 100 to 1K a month, low competition, +900% year on year; read 15 Dec 2026)
    /ot-incident-response/              "ot incident response" (US, 10 to 100 a month, medium competition, top of page bid $5.62 to $16.51; read 16 Dec 2026, ep78)
    /freight-exception-management/      "freight exception management" (US, 10 to 100 a month, low competition, rising year on year; read 17 Dec 2026, ep79)
    /mining-cybersecurity/              "mining cybersecurity" (US, too small to measure on 17 Dec 2026, ep79; built on Umar's approval for the uranium mine Shorts)
    /it-ot-segmentation/                "it ot segmentation" (US, 10 to 100 a month, medium competition; "ot network segmentation" 10 to 100, bid $5.54 to $18.75;
                                        read 19 Dec 2026, ep81; for the Kentucky water utility outage Short)
    /critical-minerals-ai/              "ai in mining" (US, 100 to 1K a month, low) and "critical minerals ai" (10 to 100, low, rising from zero year on year);
                                        read 19 Dec 2026, ep81; hub over the three US mining designs, roof and rib control told in full here
    /isr-uranium-mining/                "isr uranium mining" (US, 10 to 100 a month, low competition; read 19 Dec 2026, ep81); the design page holds "in situ recovery uranium"
    /operational-intelligence-software/ "operational intelligence software" (US, 10 to 100 a month; "operational intelligence" 100 to 1K; read 23 Dec 2026, ep85)
    /hospital-ransomware-recovery/      "hospital ransomware" (US, 100 to 1K a month; "hospital downtime procedures" 10 to 100; read 23 Dec 2026, ep85)
    /intermodal-dwell-time/             "intermodal dwell time", "rail dwell time port", "on dock rail" (US; Keyword Planner unread 21 Dec 2026, ep83, built on an
                                        auto approved move from the port Shorts; PMSA September 2026 dwell figure cited)
ep86 (24 Dec 2026): the two healthcare pages carry the Clean Return readiness offer (intent_registry.CLEAN_RETURN) above the ask, and
/hospital-ransomware-recovery/ carries the downtime readiness self check (RC_CHECK, GA4 check_complete) after How.
ep84 (22 Dec 2026): the six cyber pages in intent_registry.EXPOSURE_LINKED carry one line to /ot-exposure-check/ (exposure_check.py) under their ask.
Every number a spec writes beside a design is checked against that design's own files before the page is written (check_numbers).
Rebuilt by site_index.py after owned_pages.py; seo.py runs last (GA4, canonical, breadcrumbs, markdown alternate, llms-full).
    python tools/intent_pages.py
"""
import re, datetime
from collections import Counter
from target_pages import designs, day, write, md_head, md_table, table, E, BASE, ROOT

RAIL, WAY, STM, SAU, FRT = ("rail-fleet-condition-monitoring-us", "wayside-detector-trending-rail-us", "steam-turbine-condition-monitoring-pakistan",
                            "plant-reliability-assessment-saudi-arabia", "fertilizer-plant-reliability-pakistan")
COBUILD = {"rail and transportation": ("rail-transport", "rail"), "energy and utilities": ("energy-and-utilities", "energy and utilities"),
           "heavy industry and construction": ("heavy-industry-and-construction", "heavy industry"),
           "supply chain and logistics": ("supply-chain-and-logistics", "supply chain"), "maritime and ports": ("maritime-and-ports", "ports"),
           "mining": ("mining", "mining"), "oil and gas": ("oil-and-gas", "oil and gas"),
           "discrete manufacturing and automotive": ("discrete-manufacturing-and-automotive", "manufacturing"),
           "healthcare": ("healthcare", "healthcare")}

PMS = {
    "slug": "predictive-maintenance-software",
    "query": "predictive maintenance software",
    "title": "Predictive Maintenance Software: Own It, With Designs and Costs",
    "h1": "Predictive maintenance software you own",
    "desc": ("Predictive maintenance software forecasts failures from the sensors and records you already run. "
             "Own it: five worked designs with models, compute and cost."),
    "lead": ("Predictive maintenance software reads the condition of your equipment from the sensors and systems you already run, forecasts which "
             "part is heading for failure, and drafts the work order before it fails. Owning it means the data stays inside your operation, the "
             "models are open weights on hardware you control, and a named person approves every work order."),
    "designs": [RAIL, WAY, STM, SAU, FRT],
    "cost_stat": ("$22.5K to $625K", "three year compute, priced designs"),
    "steps": [
        ("Read what you already run.", "Sensors, wayside detectors, the historian, the maintenance system and the control system are read only. "
         "The commuter fleet design reads 64 named signals on every car; the freight design trends the 29 wayside detectors the railroad already owns; "
         "both plant designs read the control system through a one way path, and nothing writes back.", [RAIL, WAY, STM, FRT]),
        ("Compute condition features at the edge.", "The module on each car executes the operator's own fault logic before anything reaches the "
         "central tier, and the yard entry portal box sends only detections, car number strings and short evidence frames over a cellular link "
         "that drops for hours.", [RAIL, WAY]),
        ("Forecast failure with time series models.", "Open weight time series models such as Chronos-2 and MOMENT-1 trend every axle, bearing and "
         "turbine channel with no training run, so the mechanical team sees days or weeks of warning before a single reading stop alarm.", [WAY, STM]),
        ("Draft the work order.", "A reasoning model on your own hardware ranks the findings into one queue and drafts the work order, diagnostic "
         "note or restart plan with its evidence attached.", [WAY, STM, FRT]),
        ("A named planner or engineer approves.", "The mechanical desk controller, the shift operator, the shift superintendent or the reliability "
         "engineer decides by name. The software advises and never acts on its own.", [RAIL, STM, FRT]),
        ("Every correction becomes a lesson.", "Every confirmation is kept with a name and a timestamp as memory the next decision reads, never as a "
         "weight update, so the system gets better for you and only for you.", [FRT]),
    ],
    "rent_own": [
        ("Where the data lives", "In the vendor's cloud, often outside your country",
         "Inside your perimeter or your country: both Pakistan plant designs run every tier on the operator's own hardware behind a one way read"),
        ("Who the model learns for", "The vendor's product, across every customer it serves",
         "You: every approval stays as memory your next decision reads"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the memory stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Hardware, support and power over three years, priced line by line in each design"),
    ],
    "money": [  # (design, owned, rented at the deepest three year commitment, on demand, what the arithmetic supports)
        (FRT, "about 572,000 (542,000 to 610,000)", "about 751,000, Mumbai region", "about 2.00 million",
         "Owning costs about three quarters of the deepest commitment (0.76) and a little over a quarter of on demand (0.29)"),
        (STM, "about 22,500 (21,600 to 23,400)", "about 22,600, UAE region", "about 60,000",
         "About the same as the deepest commitment, and a rented card outside the plant would break the one way read"),
        (WAY, "about 54,000 for the card, support and power (52,000 to 57,000); host server by quotation", "about 625,000, US East", "about 1.66 million",
         "No ratio is printed because the host server is quoted separately: it would have to cost more than about 571,000 before owning matched the deepest commitment"),
        (RAIL, "not priced: the node runs in a contractor hosted US cloud", "about 625,000, US East", "about 1.66 million",
         "The deepest commitment costs about three eighths of on demand"),
    ],
    "cards": {  # per design: what it predicts, models, compute, three year cost, who approves (each from the design's own At a glance and register)
        RAIL: ("A commuter rail fleet of 225 cars", "Faults from 64 named signals per car, ranked by severity, with analog anomaly detection and seasonal trending",
               "Mistral Large 3 675B for the work surface; Chronos-2 for analog anomalies; no training run",
               "A railway grade module on each car; one eight card node of the 141 GB GPU class in a contractor hosted US cloud",
               "About 625,000 to run the node for three years on the deepest commitment; the 225 modules by quotation",
               "A named mechanical desk controller owns every active fault in that car's territory"),
        WAY: ("A freight railroad", "Bearing, wheel and traction motor trends per axle from 29 existing wayside detectors, days or weeks before a stop alarm",
              "gpt-oss-120b for the ranked queue; Chronos-2 for per axle trend forecasting; D-FINE and PP-OCRv6 at the yard portal; no training run",
              "One 141 GB GPU card in the railroad's own data center; an NPU edge box at the four camera yard portal",
              "About 54,000 to own the central card (52,000 to 57,000), against about 625,000 to rent",
              "A named person decides every set out and every slow order; the stop alarm to the dispatcher is unchanged"),
        STM: ("A 280 MW steam turbine generator at a combined cycle plant", "Anomalies in vibration, hydrogen, winding and process telemetry, ranked into prescribed actions",
              "MOMENT-1 for zero shot anomaly detection; Granite 4.2 8B for diagnostic notes; no training run",
              "One 48 GB GPU card on ruggedised edge servers inside the plant, a PTP time card and a one way egress path; no cloud",
              "About 22,500 to own (21,600 to 23,400)",
              "A named shift operator acknowledges every alert; nothing writes to the DCS"),
        SAU: ("Desalination and treatment plants", "Availability, criticality and root causes from work orders, trip history and design documents",
              "None: the register is empty by design; availability by Monte Carlo simulation on reliability block diagrams",
              "No hardware bought; the study runs on the operator's own in country servers",
              "No hardware line: the cost is the assessment work itself",
              "A named reviewer accepts each prediction and a named engineer validates each root cause report"),
        FRT: ("An ammonia and urea complex cycled by gas supply suspensions", "Equipment at risk across restarts: historian tag forecasts, thermal cycle stress and inspections brought forward",
              "GLM 5.3 for the restart, cycle damage and turnaround agents; Chronos-2 for forecasting; BGE-M3 for cited retrieval",
              "One eight card node of the 141 GB GPU class on the operator's own in country hardware, behind a hardware data diode",
              "About 572,000 to own (542,000 to 610,000), against about 751,000 to rent",
              "The shift superintendent confirms every restart step; the reliability engineer approves the cycle damage draft"),
    },
    "costs": {  # the appendix lines, per design (Appendix A of each paper)
        RAIL: ["Eight card 141 GB GPU node, on demand in US East: 1,663,000",
               "Same node, three year compute plan, all upfront: 1,109,000",
               "Same node, three year instance plan, all upfront, the deepest in the region: 625,000",
               "The 225 onboard modules and their installation: by quotation"],
        WAY: ["One 141 GB GPU card: 39,774", "Support at 8 to 12 percent a year: 9,546 to 14,319",
              "Power for 26,280 hours at the US industrial average: 2,465", "Total: 51,785 to 56,558, typical 54,171",
              "Host server, portal edge box, four portal cameras and pilot locomotive sensing: by quotation"],
        STM: ["Inference host, one 48 GB card with its share of the server: 10,700", "PTP time reference: 1,500", "Two industrial switches: 800",
              "UPS for clean shutdown: 2,400", "Support at 8 to 12 percent a year: 3,700 to 5,500", "Power: 2,500", "Total: 21,600 to 23,400"],
        SAU: ["No hardware and no model: the cost is the assessment work, on servers the operator already runs",
              "If a later phase adds document retrieval: a server of eight 48 GB cards is about 85,000",
              "If a later phase adds a generative work surface: one node of eight 141 GB GPUs, 320,000 to 420,000"],
        FRT: ["Configured eight card node of the 141 GB class: 407,660", "Support at 8 to 12 percent a year: 97,838 to 146,758, typical 122,298",
              "Power at the B3 industrial tariff: 36,674 to 55,282, typical 41,834", "Total: 542,172 to 609,700, typical 571,792",
              "An export licence determination comes before any card is quoted"],
    },
    "faq": [
        ("What is predictive maintenance software?", None),  # None: the lead answers it
        ("Is it cheaper to own predictive maintenance software or rent it?",
         "In the published designs, owning the compute for three years costs about three quarters of the deepest rented commitment for a fertilizer "
         "complex in Pakistan (about 572,000 against 751,000 US dollars), about the same for a steam turbine plant (about 22,500 against 22,600), and "
         "for a US freight railroad the owned card costs about 54,000 against about 625,000 to rent, with the host server quoted separately."),
        ("Who approves the work orders predictive maintenance software drafts?",
         "A named person, in every published design: the mechanical desk controller for a commuter rail fleet, the person who decides every set out "
         "on a freight railroad, the shift operator at a steam turbine plant, and the shift superintendent and reliability engineer at a fertilizer complex."),
    ],
}

GCW, OTV = "ot-security-cip-evidence-us", "ot-vulnerability-utility-us"
CIP = {
    "slug": "nerc-cip-compliance",
    "query": "nerc cip compliance",
    "title": "NERC CIP Compliance: Owned Evidence With Worked Designs and Costs",
    "h1": "NERC CIP compliance evidence you own",
    "desc": ("NERC CIP compliance evidence assembled from the systems a utility already runs, on hardware it owns. "
             "Two worked US designs with models and costs."),
    "lead": ("NERC CIP compliance takes a current inventory of every device on the control networks, change and configuration records, patch and "
             "access evidence, and security logs kept ready for the audit. An owned system assembles that evidence from the systems the utility "
             "already runs, read only and inside its own boundary, and a named compliance manager confirms every evidence package before it reaches the auditor."),
    "designs": [GCW, OTV],
    "cost_stat": ("$477K to $510K", "three year compute to own"),
    "eyebrow": "NERC CIP",
    "how_h2": "How NERC CIP compliance evidence is assembled",
    "how_intro": "Both published designs follow the same six steps, from the device on the wire to the evidence package a named person confirms.",
    "ro_intro": ("A rented tool and an owned system can print the same evidence report. They differ in where the asset and vulnerability record "
                 "goes, who the model gets better for, and how the bill is built."),
    "designs_intro": ("Two published designs for electric utilities in the United States. Each is one real operation, described by class, "
                      "with its object model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it evidences",
    "costs_intro": ("The cost lines from each design's Appendix A, in US dollars over three years. Lines every option carries the same, or the "
                    "paper does not size, are named and left out of the totals."),
    "about": ["NERC CIP", "utility cybersecurity", "industrial AI"],
    "build_html": (f'<p class="ans">Bring your substations and control networks and we design and build the evidence system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/{COBUILD["energy and utilities"][0]}/">Build this with us</a>. '
                   f'NERC CIP evidence is one part of <a href="{BASE}/industrial-ai/">industrial AI</a>.</p>'),
    "build_md": (f"Bring your substations and control networks and we design and build the evidence system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/{COBUILD['energy and utilities'][0]}/). "
                 f"NERC CIP evidence is one part of [industrial AI]({BASE}/industrial-ai/)."),
    "steps": [
        ("Know every device.", "Sensors watching a copy of the control network traffic discover every device passively, and the inventory carries "
         "address, protocol, vendor, model, firmware version and CIP categorization for each one. Sensor rollout does not scale past 95 percent "
         "inventory coverage, because an inventory that reaches the audit incomplete is the failure the build exists to prevent.", [GCW, OTV]),
        ("Read what you already run, one way.", "The SIEM, the OT detection tool, the energy management system and the substation data platform are "
         "read one way out of the control networks, and nothing writes into an electronic security perimeter. The patch cycle design reads seven "
         "systems of record through their own APIs and exports; its only writes are draft change requests and confirmed evidence items.", [GCW, OTV]),
        ("Join patch, change and configuration evidence.", "When a vendor advisory lands, the system joins it to the device inventory, the verified "
         "configuration baseline, the national vulnerability record and the decisions made the last time that vendor's advisories touched these "
         "devices, then drafts apply or mitigate with its outage window and change request.", [OTV]),
        ("Keep logs and captures to the audit clock.", "Security logs and packet captures are held against a three year retention clock, every "
         "investigation case locks its capture evidence to itself, and each evidence artefact carries the CIP standard it answers.", [GCW]),
        ("Assemble the evidence package.", "Agents on the operator's own hardware draft triage notes, retrieve playbooks and assemble the evidence "
         "package, which lands in the evidence repository where audits already look.", [GCW, OTV]),
        ("A named person approves.", "An OT security analyst decides every triage, case and risk acceptance; the asset owner approves each "
         "disposition and its change request; the compliance manager confirms each evidence package. A confirmed call becomes a precedent the "
         "next cycle retrieves.", [GCW, OTV]),
    ],
    "rent_own": [
        ("Where the evidence lives", "In the vendor's cloud",
         "Inside the utility's own data center: both designs keep the asset, vulnerability and evidence record inside the operator's network"),
        ("Who the model learns for", "The vendor's product, across every customer it serves",
         "The utility: every confirmed call becomes a precedent the next cycle retrieves"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the decision record stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Server, support and power over three years, priced line by line in each design"),
    ],
    "money": [  # (design, owned, rented at the deepest three year commitment, on demand, what the arithmetic supports)
        (GCW, "about 510,000 (426,000 to 600,000)", "about 0.63 million, US East", "about 1.66 million",
         "Owning costs about four fifths of the deepest commitment; every rented option can stay in the United States, so the case is cost, "
         "control and a reasoning tier inside the operator's own boundary"),
        (OTV, "about 477,000 (437,000 to 496,000)", "about 544,000, US East", "about 1.45 million",
         "Owning costs about seven eighths of the deepest commitment (0.88) and about a third of on demand (0.33)"),
    ],
    "cards": {  # per design: operation, what it evidences, models, compute, three year cost, who approves (each from the design's own At a glance and register)
        GCW: ("An electric utility with more than 80 substations under NERC CIP",
               "Every device on the control networks, abnormal behaviour on them, and the CIP evidence an audit asks for, from 10 source systems through 2 adapter families",
               "GLM 5.2 (MIT) for reasoning; Qwen3-Embedding-0.6B (Apache-2.0) for retrieval; detection stays in the procured sensors",
               "One node of eight 141 GB HBM class GPUs in the operator's own data center: 753 GB of FP8 weights, 904 GB with the 1.2 planning factor, against 1,128 GB",
               "About 510,000 to own (426,000 to 600,000), against about 0.63 million to rent",
               "A named OT security analyst decides every triage, case and risk acceptance; agents draft"),
        OTV: ("An electric utility's protective relays and engineering workstations under the critical infrastructure protection standards",
               "Which devices each vendor advisory touches and why, the apply or mitigate disposition, its change request and the evidence package, from seven systems of record",
               "gpt-oss-120b (Apache-2.0, United States origin) for the applicability, disposition and evidence agents; Nomic Embed Text v2 MoE for retrieval memory",
               "One node of eight 80 GB HBM cards (640 GB, about 10 kW) in the utility's own data center; no edge tier",
               "About 477,000 to own (437,000 to 496,000), against about 544,000 to rent",
               "The compliance engineer confirms each applicability decision, the asset owner approves each disposition and change request, and the compliance manager confirms each evidence package"),
    },
    "costs": {  # the appendix lines, per design (Appendix A of each paper)
        GCW: ["One server of eight 141 GB HBM class cards: 320,000 to 420,000, typical 370,000",
              "Support at 8 to 12 percent of hardware value a year: 77,000 to 151,000",
              "Power, 294,336 kWh at the US industrial average of 9.77 cents per kWh: 29,000",
              "Total: 426,000 to 600,000, typical 510,000",
              "The procured monitoring platform, collector servers, cabinets, time cards, switches and data diodes: carried the same in every option"],
        OTV: ["One eight card HGX H100 server, 80 GB per card, at its published starting price: 319,924",
              "Support at 8 to 12 percent a year: 76,782 to 115,173, typical 95,977",
              "Power, 420,480 kWh at the national average industrial or commercial price: 40,534 to 60,843",
              "Total: 437,240 to 495,940, typical 476,745",
              "The data diode, the servers for the rest of the stack and facilities work: not sized in the paper"],
    },
    "faq": [
        ("What does NERC CIP compliance take?", None),  # None: the lead answers it
        ("Is it cheaper to own NERC CIP compliance software or rent it?",
         "In the published designs, owning the reasoning node for three years costs about 510,000 US dollars against about 0.63 million on the "
         "deepest rented commitment for OT security monitoring and CIP evidence, about four fifths, and about 477,000 against about 544,000 for "
         "the OT patch cycle, about seven eighths."),
        ("Who approves NERC CIP evidence the system drafts?",
         "A named person, in both published designs: an OT security analyst decides every triage, case and risk acceptance, the asset owner "
         "approves each patch disposition and its change request, and the compliance manager confirms each evidence package."),
    ],
}

CCH = "cold-chain-ontology-us"
FSMA = {
    "slug": "fsma-204-compliance",
    "query": "fsma 204 compliance",
    "title": "FSMA 204 Compliance: Owned Lot Tracing, With a Design and Costs",
    "h1": "FSMA 204 compliance records you own",
    "desc": ("FSMA 204 compliance takes Key Data Elements at every Critical Tracking Event, produced within 24 hours. "
             "One worked US design with models and costs."),
    "lead": ("FSMA 204 compliance takes lot level records of the Key Data Elements at every Critical Tracking Event of shipping, receiving and "
             "transformation for each listed food, produced within 24 hours of a records request. An owned system joins the plant's lot, the "
             "warehouse's pallet, the carrier's reefer readings and the retailer's receipt into one traced journey on your own hardware, so a lot's "
             "whole record takes hours instead of a week, and a named regulatory lead sends every trace record."),
    "designs": [CCH],
    "cost_stat": ("$546K to $615K", "three year compute to own"),
    "eyebrow": "FSMA 204",
    "how_h2": "How FSMA 204 traceability records are produced",
    "how_intro": "The published design follows six steps, from the systems of record to the trace record a named person sends.",
    "ro_intro": ("A rented tool and an owned system can print the same trace record. They differ in where the lot, partner and temperature "
                 "record goes, who the model gets better for, and how the bill is built."),
    "money_intro": "The design prices both sides for three years, from public prices, dated and cited in its Appendix A.",
    "designs_intro": ("One published design for a refrigerated and frozen food manufacturer in the United States, described by class, "
                      "with its object model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it traces",
    "costs_intro": ("The cost lines from the design's Appendix A, in US dollars over three years. Lines the paper names by class and does "
                    "not size are named and left out of the totals."),
    "about": ["food traceability rule", "cold chain traceability", "industrial data ontology"],
    "build_html": (f'<p class="ans">Bring your plants, cold stores and retail partners and we design and build the traceability system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/{COBUILD["supply chain and logistics"][0]}/">Build this with us</a>. '
                   f'See the same join trace an outbreak in <a href="{BASE}/blog/tracing-listeria-outbreaks-with-ai/">tracing listeria outbreaks with AI</a>. '
                   f'Lot tracing runs on an <a href="{BASE}/ontologies/">ontology</a> of the whole cold chain.</p>'),
    "build_md": (f"Bring your plants, cold stores and retail partners and we design and build the traceability system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/{COBUILD['supply chain and logistics'][0]}/). "
                 f"See the same join trace an outbreak in [tracing listeria outbreaks with AI]({BASE}/blog/tracing-listeria-outbreaks-with-ai/). "
                 f"Lot tracing runs on an [ontology]({BASE}/ontologies/) of the whole cold chain."),
    "steps": [
        ("Read what you already run.", "Eight systems of record across five custodians are read only: the plant manufacturing execution system, "
         "the cold store warehouse systems, the carriers' reefer telematics, the transportation system, the retailers' receiving notices, the "
         "quality hold and release system and the recall and complaint register. Each partner feed waits on written data terms, and no adapter "
         "has a write path.", [CCH]),
        ("Join five vocabularies into one lot.", "A pallet is a lot in the plant, a license plate in the warehouse, a shipment line in transport, "
         "a receipt at the retailer and a case in a complaint. A mapping agent drafts each identifier join, runs in shadow beside the quality "
         "managers first, and a traceability analyst confirms every join.", [CCH]),
        ("Record every Critical Tracking Event.", "Shipping, receiving and transformation events carry the lot, the location, the custodian and "
         "the time, so a query walks from a case to its lot, through its tracking events to the pallets, docks and trucks it shared.", [CCH]),
        ("Join excursions to exposed lots within the hour.", "Dock and reefer readings each name their measurement point, the excursion agent "
         "names the exposed lots, and the quality manager approves every hold, because under the refrigerated storage rule a hold is a person's "
         "decision.", [CCH]),
        ("Produce the trace record within 24 hours.", "The trace agent drafts the lot's whole record, the one object the model itself produces, "
         "ahead of the rule's compliance date of July 2028. The first corridor's exit gate is that record in hours instead of a week.", [CCH]),
        ("A named person sends it.", "The regulatory affairs lead sends every trace record; no agent sends a record to a regulator or places or "
         "lifts a hold. Every confirmed join is kept as memory the next join reads.", [CCH]),
    ],
    "rent_own": [
        ("Where the record lives", "In the vendor's cloud",
         "On the operator's own hardware in the United States: product, lot and partner data never leave it"),
        ("Who the model learns for", "The vendor's product, across every customer it serves",
         "You: every confirmed join is kept as memory the next join reads"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the memory stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Node, support and power over three years, priced line by line in the design"),
    ],
    "money": [  # (design, owned, rented at the deepest three year commitment, on demand, what the arithmetic supports)
        (CCH, "about 591,000 (546,000 to 615,000)", "about 625,000, US East", "about 1.66 million",
         "Owning costs about nine tenths of the deepest commitment (0.94) and about a third of on demand (0.36); renting is a price reference "
         "only, because every rented option would carry product, lot and partner data off the operator's hardware"),
    ],
    "cards": {  # operation, what it traces, models, compute, three year cost, who approves (from the design's own At a glance and register)
        CCH: ("A refrigerated and frozen food manufacturer shipping from its plants through cold storage to retail",
              "Each lot's whole journey across five custodians: tracking events, dock time, trucks, reefer readings, holds and the trace record, from eight read only systems of record",
              "GLM 5.3 for the mapping, excursion and trace agents; document reading and embedding entries by class; nothing trained or fine tuned",
              "One node of eight 141 GB HBM cards (1,128 GB, about 10 kW) in the operator's existing server room; no compute in freezers, on docks or in trucks",
              "About 591,000 to own (546,000 to 615,000), against about 625,000 to rent",
              "The traceability analyst confirms every join, the quality manager approves every hold, and the regulatory affairs lead sends every trace record"),
    },
    "costs": {  # the appendix lines (Appendix A of the paper)
        CCH: ["One eight card H200 node, 141 GB per card, at its configured price: 407,660",
              "Support at 8 to 12 percent a year: 97,838 to 146,758, typical 122,298",
              "Power, 420,480 kWh at the US average industrial or commercial price: 40,534 to 60,843",
              "Total: 546,032 to 615,261, typical 590,801",
              "The server for document reading and embedding, the ontology and telemetry stores, the event backbone and rack power: named by class and not sized in the paper"],
    },
    "faq": [
        ("What does FSMA 204 compliance take?", None),  # None: the lead answers it
        ("Is it cheaper to own a FSMA 204 traceability system or rent it?",
         "In the published design, owning the reasoning node for three years costs about 591,000 US dollars against about 625,000 on the deepest "
         "rented commitment, about nine tenths, and about a third of on demand. Renting is a price reference only, because every rented option "
         "would carry product, lot and partner data off the operator's hardware."),
        ("Who sends a FSMA 204 trace record?",
         "A named person: the regulatory affairs lead sends every trace record the trace agent drafts, the quality manager approves every hold, "
         "and the traceability analyst confirms every identifier join. No agent sends a record to a regulator."),
    ],
}

PDT = "port-digital-twin-us"
# ep84: the passing vessel safety design joins this page (a live watch over the same kind of port systems); built only from its
# At a glance, object model, model register, cost appendix and approvers. The intermodal dwell page keeps the twin alone (PDT_ONLY).
# Revert: drop PVS from designs, lead, steps, money, cards, costs and faq, and the intro strings back to PDT_ONLY.
PVS = "passing-vessel-safety-us"
PVS_CARD = ("A public river port whose wharves berth river cruise vessels, excursion boats, barges and break bulk ships",
            "A passing ship alarm within ten seconds of the first sign, from the port's own vessel traffic receivers, the berth management system, the marine radio and the wharf cameras on 15 typed objects; the wharf public address and the evacuation text sounded on their own",
            "gpt-oss-120b as the work surface, Parakeet TDT 0.6B v3 for the radio, RF-DETR and the Roboflow trackers at the wharf edge, nomic-embed-text-v2-moe for retrieval; open weights, nothing trained",
            "Sealed edge units, one per wharf camera group, and one port server with two 80 GB HBM class GPUs in the port's own room; the close pass math is deterministic geometry",
            "About 75,200 to own (70,500 to 78,500), against about 136,000 to rent",
            "The deputy harbor master approves the outside calls, the safety and emergency manager alone moves a threshold, and the harbor master alone closes a wharf")
PVS_COSTS = ["Two H100 80 GB PCIe cards in one port server, at the published reseller price: 54,591",
             "Support at 8 to 12 percent a year: 13,102 to 19,653, typical 16,377",
             "Power, 29,434 kWh at the US average industrial or commercial price: 2,837 to 4,259",
             "Total: 70,530 to 78,503, typical 75,227",
             "Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 135,966 for two instances; on demand: 361,613",
             "The host server, the wharf edge units, cameras, thermal pairs, fibre and the PTP grandmaster: named in the paper and not sized"]
PVS_MONEY = (PVS, "about 75,200 (70,500 to 78,500)", "about 136,000, US East", "about 361,600",
             "Owning the two cards costs a little over half of the deepest three year commitment (0.55) and about a fifth of on demand (0.21); every rented option would carry positions, radio transcripts and video outside the port's network")
PDT_ONLY = {"money_intro": "The design buys no hardware, so its Appendix A prints no owned against rented comparison.",
            "designs_intro": ("One published design for a landlord port authority in the United States, described by class, with its object model, "
                              "model register and cost appendix free to reuse under CC BY 4.0.")}
PORT = {
    "slug": "port-digital-twin",
    "query": "port digital twin",
    "title": "Port Digital Twin: One Governed Twin, With a Design and Costs",
    "h1": "A port digital twin you own",
    "desc": ("A port digital twin binds a port's systems, sensor feeds and finance records into one governed model on servers it already runs. "
             "Two worked US designs."),
    "lead": ("A port digital twin binds the port's operational systems, live sensor feeds and finance records into one governed model of its "
             "berths, channel, vessel and truck movements, parcels and documents, so land, water and money show in one picture. An owned twin runs "
             "on the virtual machines the port already operates inside the continental United States, reads every system of record without "
             "writing back, and leaves every decision to the pilots, berth planners, engineers and finance staff in their own systems. In the "
             "second published design the same kind of living picture watches the river: the port's own vessel traffic receivers, berth system, "
             "marine radio and wharf cameras raise a passing ship alarm within ten seconds of the first sign, on two 80 GB cards the port owns "
             "for about 75,200 US dollars over three years."),
    "designs": [PDT, PVS],
    "cost_stat": ("No hardware to $75K", "three year cost to own"),
    "eyebrow": "Port digital twin",
    "how_h2": "How a port digital twin works",
    "how_intro": "The two published designs follow six steps, from the systems the port already runs to the decision a named person makes.",
    "ro_intro": ("A rented twin and an owned one can draw the same berth. They differ in where the port's records go, who owns the object "
                 "model, and how the bill is built."),
    "money_intro": ("The twin buys no hardware, so its Appendix A prints no owned against rented comparison; the passing ship watch prices both "
                    "sides for three years, from public prices, dated and cited in its Appendix A."),
    "designs_intro": ("Two published designs in the United States, a landlord port authority's twin and a public river port's passing ship "
                      "watch, each described by class, with its object model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it joins",
    "costs_intro": ("The design's Appendix A, in US dollars. It buys no hardware, so it prints no total; these are the lines that would change "
                    "the answer."),
    "about": ["maritime ports", "industrial data ontology"],
    # ep82 (rd_moves a7488db3): Umar's line "swap the model, keep the memory of every shift", only as far as the design
    # supports it: object model, adapters, weights and decision record transfer at closeout; events are timestamped and never
    # edited on a replayable backbone; one off the shelf embedding model is the swappable part.
    "extra": ("memory", "Swap the model, keep the memory of every shift", [
        "The object model is the port's own. The thirteen typed objects with their links, status vocabularies and provenance, the adapters, "
        "the model weights and the decision record all transfer to the port at closeout, and the port runs the twin on its own after the "
        "support period.",
        "The memory is the record. Every vessel movement, truck movement and port community system message lands as a timestamped fact that "
        "is never edited, on a backbone the port owns where any record can be replayed. Each decision carries the identity of the person who "
        "made it, so the trail of who decided what on which evidence, shift after shift, stays with the port.",
        "The model is the part that can change. The design runs one open embedding model, used off the shelf with no fine tune. When a better "
        "one ships, the port swaps it in over the same object model and the same record, so nothing the port has learned about its berths, "
        "channel and documents is lost in the change."]),
    "build_html": (f'<p class="ans">Bring your berths, channel and the systems behind them and we design and build the twin with you, on your servers: '
                   f'<a href="{BASE}/co-build/{COBUILD["maritime and ports"][0]}/">Build this with us</a>. '
                   f'How long boxes wait before rail or truck: <a href="{BASE}/intermodal-dwell-time/">intermodal dwell time at the port</a>. '
                   f'A port twin runs on an <a href="{BASE}/ontologies/">ontology</a> of the port.</p>'
                   f'<p class="ans">The same port, in the American Stack: <a href="https://americanstack.ai/american-sovereign-ai/ports/">American Stack: ports</a>.</p>'),
    "build_md": (f"Bring your berths, channel and the systems behind them and we design and build the twin with you, on your servers: "
                 f"[Build this with us]({BASE}/co-build/{COBUILD['maritime and ports'][0]}/). "
                 f"How long boxes wait before rail or truck: [intermodal dwell time at the port]({BASE}/intermodal-dwell-time/). "
                 f"A port twin runs on an [ontology]({BASE}/ontologies/) of the port."
                 f"\n\nThe same port, in the American Stack: [American Stack: ports](https://americanstack.ai/american-sovereign-ai/ports/)."),
    "steps": [
        ("Read what you already run.", "The Port Community System, the GIS estate, finance and real estate systems, an AIS feed, terminal and "
         "gate systems, up to five environmental sensor feeds, pilot navigation software and the document store enter through three adapter "
         "families, and nothing writes back. The passing ship watch reads the port's own vessel traffic receivers, the berth management system, "
         "the marine radio channels and the existing wharf cameras through one adapter family.", [PDT, PVS]),
        ("Stream live feeds on one backbone.", "An open Kafka backbone carries the live feeds into the ArcGIS services the port already "
         "operates, so the port owns the backbone instead of renting it.", [PDT]),
        ("Bind everything to one object model.", "Thirteen typed objects with the berth as the focal object: a query that starts at a berth "
         "reaches the vessel movements that touch it, the channel it adjoins and the current bathymetric surface, and so the under keel "
         "condition a pilot or berth planner needs. The passing ship watch binds 15 objects with the wharf at the center, so one query crosses "
         "a passing ship, the wharves it could reach and the supervisor who must be warned first.", [PDT, PVS]),
        ("Link documents to the map.", "One self hosted embedding model searches drawings, inspections and messages, so each drawing and "
         "inspection sits on the asset it belongs to.", [PDT]),
        ("Publish ten services and seven surfaces.", "Every required capability arrives as a service the port operates on its own, inside "
         "the continental United States.", [PDT]),
        ("People decide in their own systems.", "The twin shows; pilots, berth planners, engineers and finance staff decide in their own "
         "systems, and no system of record is replaced. In the passing ship watch the agents sound only the wharf public address and the "
         "evacuation text on their own; the deputy harbor master approves the outside calls and the harbor master alone closes a wharf.", [PDT, PVS]),
    ],
    "rent_own": [
        ("Where the twin lives", "In the vendor's cloud",
         "On virtual machines the port already operates inside the continental United States"),
        ("Who owns the object model", "The vendor's schema",
         "The port: everything the design builds transfers to it"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight embedding model; the object model stays"),
        ("Cost basis", "Paid for as long as you use it",
         "No hardware: software and integration work on servers the port already runs"),
    ],
    "money": [  # (design, owned, rented at the deepest three year commitment, on demand, what the arithmetic supports)
        (PDT, "no hardware line: the twin runs on virtual machines the port already operates", "not priced: nothing is rented", "not priced",
         "If a later phase adds a generative work surface, one node of eight 141 GB class GPUs is 320,000 to 420,000"),
        PVS_MONEY,
    ],
    "cards": {  # operation, what it joins, models, compute, three year cost, who decides (from the design's own At a glance and register)
        PDT: ("A landlord port authority",
              "Berths, channel, vessel and truck movements, bathymetry, parcels, leases, capital projects, inspections and drawings, from 8 operational systems, 5 live sensor feeds and 1 finance backbone",
              "BGE-M3 (568M parameters) for document retrieval; no generative model and no token stream",
              "No equipment bought: about 1.1 GB of fp16 weights on the port's existing enterprise virtual machines",
              "No hardware line: software and integration work on servers the port already runs",
              "Pilots, berth planners, engineers and finance staff decide in their own systems; nothing writes back into a system of record"),
        PVS: PVS_CARD,
    },
    "costs": {  # the appendix lines (Appendix A of the paper)
        PDT: ["No hardware and no model service: the embedding weights, about 1.1 GB at fp16, fit a virtual machine the port already runs",
              "If the drawing and inspection corpus grows into millions of pages: a server of eight 48 GB class cards is about 85,000",
              "If a later phase adds a generative work surface: one node of eight 141 GB class GPUs, 320,000 to 420,000"],
        PVS: PVS_COSTS,
    },
    "faq": [
        ("What is a port digital twin?", None),  # None: the lead answers it
        ("What does a port digital twin cost?",
         "In the published design no hardware is bought: the one model needs about 1.1 GB of weights at fp16 on virtual machines the port "
         "already runs, so the cost is software and integration work. A generative work surface added later would be one node of eight 141 GB "
         "class GPUs, 320,000 to 420,000 US dollars."),
        ("Who decides in a port digital twin?",
         "The people who decide today: pilots, berth planners, engineers and finance staff, in their own systems. The twin shows the picture "
         "and never writes back into a system of record."),
        ("Can a port twin warn of a ship that loses steering near the wharves?",
         "In the passing ship watch design, yes: the port's own vessel traffic receivers, the berth management system, the marine radio and the "
         "wharf cameras join on one object model, and a passing ship alarm reaches the deputy harbor master's and wharf supervisors' screens "
         "within ten seconds of the first sign. Owning its two 80 GB cards costs about 75,200 US dollars over three years against about 136,000 "
         "to rent the same two GPUs on the deepest commitment."),
    ],
}

BRG = "wayside-bearing-watch-us"
HOTBOX = {
    "slug": "hot-box-detector",
    "query": "hot box detector",
    "title": "Hot Box Detector Trending: Warning Before the Alarm, With Costs",
    "h1": "Hot box detector readings, trended per axle",
    "desc": ("A hot box detector alarms on one hot reading. Trended per axle across every detector, the same readings warn days or "
             "weeks earlier. Two US designs."),
    "lead": ("A hot box detector reads the temperature of every bearing on a passing train and alarms when one reading crosses a threshold, so "
             "the dispatcher stops the train. Trended per axle across every hot box, hot wheel, acoustic bearing and wheel impact detector the car "
             "passes, and keyed to the serialized bearing, the same readings show a bearing heating up days or weeks before any stop alarm. An owned "
             "system does this on one card in the railroad's own data center, and a named person decides every set out."),
    "designs": [WAY, BRG],
    "cost_stat": ("About $54K", "three year cost to own the central card"),
    "eyebrow": "Hot box detector",
    "how_h2": "How hot box detector readings become an early warning",
    "how_intro": "The two published designs follow the same six steps, from the detectors already on the line to the set out a named person decides.",
    "ro_intro": ("A rented service and an owned system can draw the same bearing trend. They differ in where the detector and car record goes, "
                 "who the model gets better for, and how the bill is built."),
    "money_intro": "The designs price both sides for three years, from public prices, dated and cited in each paper's Appendix A.",
    "designs_intro": ("Two published designs for freight railroads in the United States, each described by class, with its object model, model "
                      "register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it trends",
    "costs_intro": ("The cost lines from each design's Appendix A, in US dollars over three years. Lines a paper prices by quotation, or does "
                    "not size, are named and left out of the totals."),
    "about": ["hot box detector", "wayside detector", "predictive maintenance"],
    "build_html": (f'<p class="ans">Bring your wayside detectors and maintenance records and we design and build the trending system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/{COBUILD["rail and transportation"][0]}/">Build this with us</a>. '
                   f'Watch the problem in <a href="{BASE}/blog/ai-for-railroad-wayside-detectors/">AI for railroad wayside detectors</a>. '
                   f'Trending runs on a <a href="{BASE}/physical-ai/">physical AI</a> system you own.</p>'),
    "build_md": (f"Bring your wayside detectors and maintenance records and we design and build the trending system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/{COBUILD['rail and transportation'][0]}/). "
                 f"Watch the problem in [AI for railroad wayside detectors]({BASE}/blog/ai-for-railroad-wayside-detectors/). "
                 f"Trending runs on a [physical AI]({BASE}/physical-ai/) system you own."),
    "steps": [
        ("Read the detectors you already run.", "The design reads 29 existing wayside detectors read only: 22 hot box and hot wheel detectors, "
         "4 wheel impact load detectors, 2 acoustic bearing detectors and 1 automated wheel profile system, with the maintenance system, Railinc "
         "Umler and interchange services, the dispatcher advisory channel and contractor track reports. The bearing watch design reads 47 "
         "existing detectors, 38 hot bearing and 9 hot wheel, carried one way over a hardware data diode, with the car management, dispatch and "
         "maintenance systems, the interchange consist feed, the dispatcher's log and the mechanical defect cards.", [WAY, BRG]),
        ("Key every reading to the bearing.", "A detector reading names an axle position on a car; the object model keys it to the serialized "
         "axle bearing, wheelset and traction motor, so a bearing keeps its history when the car moves between trains and railroads. The "
         "bearing watch design follows every individual bearing, never a bearing type, and joins each reading to the car records and the consist "
         "order.", [WAY, BRG]),
        ("Trend per axle across detectors.", "Chronos-2 forecasts each axle's temperature and acoustic trend zero shot across every detector the "
         "car passes, so a bearing heating up shows days or weeks before one reading crosses the stop threshold. In the bearing watch design "
         "the dispatcher sees a warming bearing two detectors before the alarm line.", [WAY, BRG]),
        ("Rank one queue.", "gpt-oss-120b ranks the trend flags with open work orders, interchange records and track reports into one queue for "
         "the mechanical and track teams, on one 141 GB GPU card in the railroad's own data center. In the bearing watch design a deterministic "
         "layer raises, ranks and gates every warning, and gpt-oss-120b only drafts the ranked list's wording, on one 80 GB GPU at the dispatch "
         "center.", [WAY, BRG]),
        ("Prove it in shadow.", "The trending engine runs beside the existing alarm first; it touches no signal, train control or PTC system, and "
         "the single reading stop alarm to the dispatcher is unchanged. The bearing watch design runs shadow watch on one corridor until the "
         "consist join is proven on live readings and the no fault budget holds.", [WAY, BRG]),
        ("A named person decides.", "A named person decides every set out and every slow order; the system advises and never acts. In the "
         "bearing watch design every set out and slow order passes a dispatcher's approval gate with car identity re confirmed inside it.", [WAY, BRG]),
    ],
    "rent_own": [
        ("Where the record lives", "In the vendor's cloud",
         "On the railroad's own hardware: detector, car and work order records never leave it"),
        ("Who the model learns for", "The vendor's product, across every customer it serves",
         "You: every confirmed set out is kept as memory the next ranking reads"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the memory stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Cards, support and power over three years, priced line by line in each design"),
    ],
    "money": [
        (WAY, "about 54,000 for the card, support and power (52,000 to 57,000); host server by quotation", "about 625,000, US East", "about 1.66 million",
         "No ratio is printed because the host server is quoted separately: it would have to cost more than about 571,000 before owning matched the deepest commitment"),
        (BRG, "about 53,500 for the two cards, support and power (46,100 to 59,100); host servers excluded", "about 86,400, US East", "about 229,700",
         "Owning the cards costs about three fifths of the deepest commitment (0.62) and a little under a quarter of on demand (0.23); the rented "
         "instances include their host servers, so the ratios favour ownership by two hosts the paper does not size"),
    ],
    "cards": {
        WAY: ("A freight railroad", "Bearing, wheel and traction motor trends per axle from 29 existing wayside detectors, days or weeks before a stop alarm",
              "gpt-oss-120b for the ranked queue; Chronos-2 for per axle trend forecasting; D-FINE and PP-OCRv6 at the yard portal; no training run",
              "One 141 GB GPU card in the railroad's own data center; an NPU edge box at the four camera yard portal",
              "About 54,000 to own the central card (52,000 to 57,000), against about 625,000 to rent",
              "A named person decides every set out and every slow order; the stop alarm to the dispatcher is unchanged"),
        BRG: ("A regional freight railroad of close to 900 route miles",
              "Every wheel bearing followed across 47 existing wayside detectors, so the dispatcher sees a warming bearing two detectors before the alarm line",
              "gpt-oss-120b drafts the ranked list's wording and never decides; Chronos-2 for per bearing trend forecasting; a deterministic layer ranks and gates; no training run",
              "One 80 GB HBM class GPU and one 48 GB PCIe card at the railroad's dispatch center; nothing installed beside the track",
              "About 53,500 to own the two cards (46,100 to 59,100), against about 86,400 to rent",
              "A dispatcher approves every set out and slow order with car identity re confirmed; the chief mechanical officer owns the thresholds; switched off, the detectors keep alarming"),
    },
    "costs": {
        WAY: ["One 141 GB GPU card: 39,774", "Support at 8 to 12 percent a year: 9,546 to 14,319",
              "Power for 26,280 hours at the US industrial average: 2,465", "Total: 51,785 to 56,558, typical 54,171",
              "Host server, portal edge box, four portal cameras and pilot locomotive sensing: by quotation"],
        BRG: ["One H100 80 GB PCIe card: 27,295", "Its support at 8 to 12 percent a year: 6,551 to 9,826, typical 8,189",
              "Its power, 350 W for 26,280 hours at the US industrial or commercial average: 1,419 to 2,130, typical 2,130",
              "One L40S 48 GB PCIe card: 7,569 to 12,999, typical 10,584", "Its support at 8 to 12 percent a year: 1,817 to 4,680, typical 3,175",
              "Its power, 350 W at the same two prices: 1,419 to 2,130, typical 2,130",
              "Total: 46,069 to 59,059, typical 53,502",
              "Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 86,372; on demand: 229,713",
              "Host servers for both cards, the hardware data diode and the time card: named in the paper and not sized"],
    },
    "faq": [
        ("What does a hot box detector do?", None),
        ("Can hot box detector data predict a bearing failure?",
         "Yes, when the readings are trended per axle rather than judged one at a time. In the published design, Chronos-2 forecasts each "
         "bearing's trend across every detector the car passes, so a bearing heating up is flagged days or weeks before a single reading "
         "crosses the stop threshold."),
        ("What does it cost to own?",
         "About 54,000 US dollars over three years for the central card, support and power (52,000 to 57,000), against about 625,000 to rent "
         "the smallest cloud instance that holds one such card on the deepest three year commitment; the host server and portal hardware are "
         "priced by quotation. For the bearing watch design, owning the two cards costs about 53,500 (46,100 to 59,100), host servers excluded, "
         "against about 86,400 on the three year EC2 Instance Savings Plan, all upfront, in US East and about 229,700 on demand."),
    ],
}

TSF = "tailings-monitoring-us"
TAIL = {
    "slug": "tailings-monitoring",
    "query": "tailings monitoring",
    "title": "Tailings Monitoring: One Section Story You Own, With Costs",
    "h1": "Tailings monitoring you own",
    "desc": ("Tailings monitoring joins piezometers, inclinometers, radar surveys and inspection walks into one argument an engineer "
             "confirms. One worked US design."),
    "lead": ("Tailings monitoring reads the piezometers, inclinometers, survey prisms, seepage weirs, pond level gauges and weather stations on a "
             "tailings storage facility, with satellite radar surveys and the daily inspection walks, so the engineers see an embankment section "
             "drifting before it reaches a trigger. An owned system joins each reading to the deposition, the rain and the instruments around it "
             "into one argument for the section, on the owner's own hardware, and a named engineer confirms every pattern before anyone acts on it."),
    "designs": [TSF],
    "cost_stat": ("About $456K", "three year cost to own the node"),
    "eyebrow": "Tailings monitoring",
    "how_h2": "How tailings monitoring readings become one argument",
    "how_intro": "The published design follows six steps, from the instruments already in the embankment to the response a named engineer approves.",
    "ro_intro": ("A rented service and an owned system can draw the same piezometer trend. They differ in where the instrument, survey and "
                 "inspection record goes, who the model gets better for, and how the bill is built."),
    "money_intro": "The design prices both sides for three years, from public prices, dated and cited in its Appendix A.",
    "designs_intro": ("One published design for a mining company in the United States running one high consequence tailings storage facility, "
                      "described by class, with its object model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it watches",
    "costs_intro": ("The cost lines from the design's Appendix A, in US dollars over three years. Lines the paper names by class and does not "
                    "size are named and left out of the totals."),
    "about": ["tailings management", "dam safety monitoring", "physical AI"],
    "build_html": (f'<p class="ans">Bring your instruments, inspections and the engineer of record\'s reports and we design and build the monitoring system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/mining/">Build this with us</a>. '
                   f'Tailings monitoring runs on a <a href="{BASE}/physical-ai/">physical AI</a> system you own.</p>'),
    "build_md": (f"Bring your instruments, inspections and the engineer of record's reports and we design and build the monitoring system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/mining/). "
                 f"Tailings monitoring runs on a [physical AI]({BASE}/physical-ai/) system you own."),
    "steps": [
        ("Read what you already run.", "Eight systems of record are read only through two adapter families: the instrumentation data logger network "
         "and its historian, the satellite radar deformation reports, the daily inspection app, the trigger action response plan, the engineer of "
         "record's reports and drawings, the deposition and raise plans, the water balance model and the regulator's correspondence. Nothing writes "
         "into a system of record.", [TSF]),
        ("Screen every reading at the edge.", "Granite Tiny Time Mixers screens every reading for anomalies on CPU class edge units at the logger "
         "network, inside the reading interval, and keeps screening against the local model when the link to the server room fails.", [TSF]),
        ("Build trend baselines.", "Chronos-2 builds trend baselines zero shot with rainfall and pond level as covariates, so a piezometer rising "
         "slowly after a deposition change and a wet month shows as a residual against its own conditions.", [TSF]),
        ("Join the reading into one section story.", "The pattern agent joins the reading to the deposition that moved the beach toward it, the "
         "rain that fell, the inclinometer two hundred feet away, last quarter's radar survey and the matching past episodes, in an object model "
         "anchored on the engineer of record's section definitions.", [TSF]),
        ("Keep the alarm path you trust.", "The existing trigger action response plan alarm path keeps firing untouched. Pattern drafts sit beside "
         "it, held to an alert budget per engineer per shift and a false trigger rate gate.", [TSF]),
        ("A named engineer decides.", "The tailings engineer confirms every pattern draft, the responsible tailings facility engineer approves every "
         "response draft, and the engineer of record approves every regulator submission. Every confirmed pattern and its outcome is kept as "
         "memory the next trigger is read against.", [TSF]),
    ],
    "rent_own": [
        ("Where the record lives", "In the vendor's cloud",
         "On the owner's own hardware in the United States: instrument, survey and inspection data never leave it"),
        ("Who the model learns for", "The vendor's product, across every customer it serves",
         "You: every confirmed pattern and its outcome is kept as memory the next trigger is read against"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the memory stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Node, support and power over three years, priced line by line in the design"),
    ],
    "money": [
        (TSF, "about 456,000 (437,000 to 496,000)", "about 544,000, US East", "about 1.45 million",
         "Owning costs about five sixths of the deepest commitment (0.84) and a little under a third of on demand (0.32); renting is a price "
         "reference only, because every rented option would carry instrument, survey and inspection data off the owner's hardware"),
    ],
    "cards": {
        TSF: ("A mining company running one high consequence tailings storage facility",
              "Piezometers, inclinometers, survey prisms, seepage weirs, pond level, weather, radar surveys and inspection walks, joined into one story per embankment section from eight read only systems of record",
              "gpt-oss-120b for the pattern, response and reporting agents; Granite Tiny Time Mixers screening readings at the edge; Chronos-2 for trend baselines; Nomic Embed Text v2 MoE for cited retrieval; nothing trained into weights",
              "CPU class edge units at the logger network; one node of eight 80 GB GPUs (640 GB, about 10 kW) in the site server room, holding 70.1 GB by the sizing rule",
              "About 456,000 to own (437,000 to 496,000), against about 544,000 to rent",
              "The tailings engineer confirms every pattern, the responsible tailings facility engineer approves every response, and the engineer of record approves every regulator submission"),
    },
    "costs": {
        TSF: ["One eight card HGX H100 server, 80 GB per card, at its configured price: 319,924",
              "Support at 8 to 12 percent a year: 76,782 to 115,173, typical 95,977",
              "Power, 420,480 kWh at the US average industrial or commercial price: 40,534 to 60,843",
              "Total: 437,240 to 495,940, typical 456,435",
              "The edge units, the site tier server, the servers for the rest of the stack, any data diode and the room survey: named by class and not sized in the paper"],
    },
    "faq": [
        ("What is tailings monitoring?", None),
        ("What does it cost to own a tailings monitoring system?",
         "In the published design, owning the reasoning node for three years costs about 456,000 US dollars (437,000 to 496,000) against about "
         "544,000 on the deepest rented commitment, about five sixths, and about 1.45 million on demand. Renting is a price reference only, because "
         "every rented option would carry instrument, survey and inspection data off the owner's hardware."),
        ("Who decides on a tailings trigger?",
         "A named engineer, every time: the tailings engineer confirms every pattern the system drafts, the responsible tailings facility engineer "
         "approves every response, and the engineer of record approves every regulator submission. The existing alarm path keeps firing untouched."),
    ],
}

PIG = "pipeline-integrity-gas-transmission-us"
PIPE = {
    "slug": "pipeline-cybersecurity",
    "query": "pipeline cybersecurity",
    "title": "Pipeline Cybersecurity: Passive OT Monitoring You Own, With Costs",
    "h1": "Pipeline cybersecurity you own",
    "desc": ("Pipeline cybersecurity: passive taps on every station OT network, a one way diode out of each zone and evidence from the "
             "monitoring. One US design."),
    "lead": ("Pipeline cybersecurity starts with knowing every device on the OT network at every compressor station and gas control center, "
             "keeping the path out of each station zone one way, and showing the security directive evidence on demand. An owned system listens on "
             "passive taps without probing a single device, sends telemetry and evidence out through a hardware one way diode, writes the security "
             "directive evidence from the monitoring itself, and never writes to a field device; a named controller decides every action."),
    "designs": [PIG],
    "cost_stat": ("About $465K", "three year cost to own the control center node"),
    "eyebrow": "Pipeline cybersecurity",
    "how_h2": "How an owned system watches a pipeline's OT network",
    "how_intro": "The published design follows six steps, from the network tap at the station to the action a named controller decides.",
    "ro_intro": ("A rented service and an owned system can show the same device inventory. They differ in where the OT record goes, who the "
                 "model gets better for, and how the bill is built."),
    "money_intro": "The design prices both sides for three years, from public prices, dated and cited in its Appendix A.",
    "designs_intro": ("One published design for a natural gas transmission operator in the United States, described by class, with its object "
                      "model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it watches",
    "costs_intro": ("The cost lines from the design's Appendix A, in US dollars over three years. Lines the paper prices by quotation are named "
                    "and left out of the totals."),
    "about": ["pipeline security", "OT security", "industrial AI"],
    "build_html": (f'<p class="ans">Bring your stations, control centers and security plan and we design and build the monitoring system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/oil-and-gas/">Build this with us</a>. '
                   f'Watch the problem in <a href="{BASE}/blog/pipeline-cybersecurity-ai-driven-cyber-attacks/">pipeline cybersecurity against AI driven cyber attacks</a>. '
                   f'Pipeline monitoring is one part of <a href="{BASE}/industrial-ai/">industrial AI</a>.</p>'),
    "build_md": (f"Bring your stations, control centers and security plan and we design and build the monitoring system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/oil-and-gas/). "
                 f"Watch the problem in [pipeline cybersecurity against AI driven cyber attacks]({BASE}/blog/pipeline-cybersecurity-ai-driven-cyber-attacks/). "
                 f"Pipeline monitoring is one part of [industrial AI]({BASE}/industrial-ai/)."),
    "steps": [
        ("Listen, never probe.", "OT network sensors listen on network taps and switched port analyzer ports at every station and both gas control "
         "centers, decoding protocol traffic as it passes. Active scanning is ruled out because it can perturb the three generations of remote "
         "terminal units and programmable logic controllers on the line, and a per station visibility survey settles the serial segments passive "
         "decoding cannot see.", [PIG]),
        ("Know every device as inventoried.", "Each OT device carries its class, vendor, firmware version, address, approved logic fingerprint and "
         "last seen time, and every remote access session links to the device it reached, so the question of whether a station's network is "
         "behaving as inventoried walks one object model.", [PIG]),
        ("One way out of every station zone.", "Only telemetry, detections, forecast residuals and evidence records leave the station OT zone, "
         "through a hardware enforced one way diode with no return path to misconfigure, chosen over a bidirectional firewall conduit. The control "
         "engineer signs the zone and conduit design.", [PIG]),
        ("One approved path in.", "Model and container updates never travel the diode: they enter through a separately approved change path under "
         "management of change, pulled from an air gapped registry. When that path fails, a station keeps its last approved weights and flags the "
         "version skew.", [PIG]),
        ("Evidence that writes itself.", "The security directive evidence record comes from the monitoring, scoped to the operator's approved "
         "cybersecurity implementation plan, and every record in it traces to the source event that produced it. The plan owner is engaged before "
         "anything is installed.", [PIG]),
        ("A named controller decides.", "Every model that could influence a decision runs in shadow mode beside the incumbent alarms before any "
         "controller facing alert exists. A controller decides every action, shutdown stays with the certified control paths, and nothing writes "
         "to a field device.", [PIG]),
    ],
    "rent_own": [
        ("Where the OT record lives", "In the vendor's cloud",
         "On premises in the gas control centers and at the stations: no data leaves the operator's boundary"),
        ("How the system reaches the network", "Whatever connection the service needs",
         "Passive taps in, a hardware one way diode out, and model updates only through a separately approved change path"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model through the approved change path; the object model stays"),
        ("Cost basis", "Paid for as long as you use it",
         "Node, support and power over three years, priced line by line in the design"),
    ],
    "money": [
        (PIG, "about 465,000 (432,000 to 485,000)", "about 625,000, US East", "about 1.66 million",
         "Owning costs about three quarters of the deepest commitment (0.74); the station modules, enclosures, cameras, diodes and sensors are "
         "priced by quotation"),
    ],
    "cards": {
        PIG: ("A natural gas transmission operator with compressor stations and gas control centers",
              "The OT network at every station, compressor health and leak indicators, from four read only systems through three adapter families, with security directive evidence written by the monitoring",
              "Mistral Large 3 675B for the control room assistant and the compliance agent; Chronos-2 for telemetry forecasting; RF-DETR for station camera scene detection; BGE-M3 for retrieval",
              "Edge modules in 7W to 60W envelopes inside hazardous area enclosures at each station; one node of eight 141 GB HBM class GPUs in the gas control center",
              "About 465,000 to own (432,000 to 485,000), against about 625,000 to rent",
              "A named controller confirms or clears every leak event and decides every action; nothing writes to a field device"),
    },
    "costs": {
        PIG: ["One server of eight H200 cards of 141 GB, at its published starting price: 325,000",
              "Support at 8 to 12 percent a year: 78,000 to 117,000, typical 98,000",
              "Power, 294,336 kWh at the US average industrial or commercial price: 29,000 to 43,000",
              "Total: 432,000 to 485,000, typical 465,000",
              "Station edge modules, hazardous area enclosures, cameras, data diodes, passive network taps, methane and vibration sensors and clocks: by quotation"],
    },
    "faq": [
        ("What does pipeline cybersecurity take?", None),
        ("How does the system reach the pipeline's OT network?",
         "In the published design it listens on passive taps and switched port analyzer ports and never probes a device. Only telemetry, detections "
         "and evidence records leave each station zone, through a hardware one way diode, and model updates come in only through a separately "
         "approved change path. Nothing writes to a field device."),
        ("What does it cost to own?",
         "About 465,000 US dollars over three years for the control center node, support and power (432,000 to 485,000), about three quarters of "
         "the 625,000 the deepest three year rented commitment costs; the station modules, enclosures, cameras, diodes and sensors are priced by quotation."),
    ],
}

WAT, FAC = "water-utility-ontology-us", "factory-ontology-rebuild-depot-us"
# ep86: the rail switch command defense design (a regional freight railroad's dispatch office) joins this page as its eighth design;
# built only from its At a glance, object model, model register, cost appendix and approvers.
# Revert: drop RSC from designs, steps, money, cards, costs and faq, and the counts back to seven.
RSC = "rail-switch-command-defence-us"
RSC_CARD = ("A regional freight railroad whose wayside controllers run old firmware, some behind cellular modems a signal contractor reaches remotely",
            "Every controller that can move a switch or signal in a living inventory, and every command compared within ten seconds against the dispatch request, the nearest train and open work orders, read only from nine systems of record; the dispatcher on duty alarmed on any command the record cannot explain",
            "gpt-oss-120b as the work surface for the morning brief, the one day intrusion report and the drafted protection plan; nomic-embed-text-v2-moe for retrieval; open weights, nothing trained",
            "One operator-owned server in the dispatch office: one 141 GB HBM class card and one 48 GB PCIe class card; no compute at the wayside, and the ten second comparison is a deterministic join",
            "About 58,900 to own the two cards (51,800 to 72,600), host server excluded, against about 625,400 to rent the smallest instance that holds a 141 GB card",
            "The dispatcher acts on the alarm, the signal and communications manager approves every hold on a contractor session, the chief engineer owns the ranked protection plan, and nothing is written to the wayside")
RSC_COSTS = ["One H200 NVL 141 GB card at published reseller prices: 30,000 to 39,774, typical 32,200",
             "One L40S 48 GB card: 8,695 to 9,350, typical 8,695",
             "Support at 8 to 12 percent a year: 9,287 to 17,685, typical 12,269",
             "Power, 39,946 kWh at the US average industrial or commercial price: 3,851 to 5,780",
             "Total: 51,833 to 72,589, typical 58,944",
             "Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 625,446 for one p5en.48xlarge, eight 141 GB cards; on demand: 1,663,419",
             "The host server, the PTP grandmaster and the enclosure with its UPS: named in the paper and not sized"]
RSC_MONEY = (RSC, "about 58,900 for the two cards, support and power (51,800 to 72,600); host server excluded", "about 625,400, US East", "about 1.66 million",
             "No ratio is printed: AWS rents 141 GB cards only eight to an instance and the host server is excluded; it would have to cost more than about 566,500 before owning matched the deepest commitment")
CICS = {
    "slug": "critical-infrastructure-cybersecurity",
    "query": "critical infrastructure cybersecurity",
    "title": "Critical Infrastructure Cybersecurity: Eight Designs You Own",
    "h1": "Critical infrastructure cybersecurity you own",
    "desc": ("Critical infrastructure cybersecurity for water, power, pipelines, rail, ports, plants and mines: what owned AI checks and "
             "who approves. Eight US designs."),
    "lead": ("Critical infrastructure cybersecurity means knowing every device and every path into the networks that run water, power, pipelines, "
             "rail, ports, plants and mines, and having the evidence ready when a regulator or an auditor asks. In the eight published designs, an owned system "
             "runs on hardware or virtual machines the operator controls, reads the systems already running without writing into the process, "
             "drafts what a person should check, and a named engineer, controller or manager decides."),
    "designs": [WAT, OTV, PIG, WAY, RSC, PDT, FAC, TSF],
    "cost_stat": ("$54K to $477K", "three year compute to own, priced designs"),
    "eyebrow": "Critical infrastructure cybersecurity",
    "how_h2": "How an owned system checks critical infrastructure",
    "how_intro": "The eight published designs share the same six steps, from the systems already running to the decision a named person makes.",
    "ro_intro": ("A rented tool and an owned system can draw the same device list. They differ in where the operator's records go, how the "
                 "system reaches the network, and how the bill is built."),
    "designs_intro": ("Eight published designs in the United States: a water utility, an electric utility, a gas transmission "
                      "pipeline, two freight railroads (detector trending and dispatch command defense), a port authority, a vehicle rebuild depot and a mine. Each is described by class, with its object model, model register "
                      "and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it checks",
    "costs_intro": ("The cost lines from each design's Appendix A, in US dollars over three years. Lines sold only by written quotation, or named "
                    "by class and not sized, are named and left out of the totals."),
    "about": ["critical infrastructure", "OT security", "industrial AI"],
    "build_html": (f'<p class="ans">Bring your control networks and the systems behind them and we design and build the owned system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/{COBUILD["energy and utilities"][0]}/">Build this with us</a> for water and power, or build it with us for '
                   f'<a href="{BASE}/co-build/{COBUILD["oil and gas"][0]}/">oil and gas</a>, '
                   f'<a href="{BASE}/co-build/{COBUILD["rail and transportation"][0]}/">rail</a>, '
                   f'<a href="{BASE}/co-build/{COBUILD["maritime and ports"][0]}/">ports</a>, '
                   f'<a href="{BASE}/co-build/{COBUILD["discrete manufacturing and automotive"][0]}/">manufacturing</a> or '
                   f'<a href="{BASE}/co-build/{COBUILD["mining"][0]}/">mining</a>.</p>'
                   f'<p class="ans">Watch each problem: <a href="{BASE}/blog/water-utility-cybersecurity-ai-coded-malware/">water utility cybersecurity</a>, '
                   f'<a href="{BASE}/blog/ai-for-utility-ot-patch-management/">utility OT patch management</a>, '
                   f'<a href="{BASE}/blog/pipeline-cybersecurity-ai-driven-cyber-attacks/">pipeline cybersecurity</a>, '
                   f'<a href="{BASE}/blog/railway-cybersecurity-ot-you-cannot-patch/">railway cybersecurity</a>, '
                   f'<a href="{BASE}/blog/port-cyber-defense-ai-you-own/">port cyber defense</a>, '
                   f'<a href="{BASE}/blog/factory-cybersecurity-battery-plants-ai-cyber-attacks/">factory cybersecurity</a> and '
                   f'<a href="{BASE}/blog/uranium-mine-cyberattack-backups-not-enough/">a uranium mine cyberattack</a>. '
                   f'Related pages: <a href="{BASE}/nerc-cip-compliance/">NERC CIP compliance evidence you own</a>, '
                   f'<a href="{BASE}/pipeline-cybersecurity/">pipeline cybersecurity you own</a>, '
                   f'<a href="{BASE}/water-cybersecurity/">water cybersecurity you own</a>, '
                   f'<a href="{BASE}/scada-security/">SCADA security you own</a>, '
                   f'<a href="{BASE}/ot-incident-response/">OT incident response you own</a>, '
                   f'<a href="{BASE}/mining-cybersecurity/">mining cybersecurity you own</a> and '
                   f'<a href="{BASE}/it-ot-segmentation/">IT OT segmentation you own</a>.</p>'
                   f'<p class="ans">For imaging centers and other healthcare operators, watch the problem in '
                   f'<a href="{BASE}/blog/medical-imaging-cybersecurity-ai-driven-intrusions/">medical imaging cybersecurity</a>, read the published design for an '
                   f'outpatient imaging group, which keeps every center reading through an intrusion and tells a fault from an attack in five minutes: '
                   f'<a href="{BASE}/medical-device-cybersecurity/">medical device cybersecurity you own</a>, and '
                   f'<a href="{BASE}/co-build/healthcare/">build it with us for healthcare</a>.</p>'),
    "build_md": (f"Bring your control networks and the systems behind them and we design and build the owned system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/{COBUILD['energy and utilities'][0]}/) for water and power, or build it with us for "
                 f"[oil and gas]({BASE}/co-build/{COBUILD['oil and gas'][0]}/), "
                 f"[rail]({BASE}/co-build/{COBUILD['rail and transportation'][0]}/), "
                 f"[ports]({BASE}/co-build/{COBUILD['maritime and ports'][0]}/), "
                 f"[manufacturing]({BASE}/co-build/{COBUILD['discrete manufacturing and automotive'][0]}/) or "
                 f"[mining]({BASE}/co-build/{COBUILD['mining'][0]}/).\n\n"
                 f"Watch each problem: [water utility cybersecurity]({BASE}/blog/water-utility-cybersecurity-ai-coded-malware/), "
                 f"[utility OT patch management]({BASE}/blog/ai-for-utility-ot-patch-management/), "
                 f"[pipeline cybersecurity]({BASE}/blog/pipeline-cybersecurity-ai-driven-cyber-attacks/), "
                 f"[railway cybersecurity]({BASE}/blog/railway-cybersecurity-ot-you-cannot-patch/), "
                 f"[port cyber defense]({BASE}/blog/port-cyber-defense-ai-you-own/), "
                 f"[factory cybersecurity]({BASE}/blog/factory-cybersecurity-battery-plants-ai-cyber-attacks/) and "
                 f"[a uranium mine cyberattack]({BASE}/blog/uranium-mine-cyberattack-backups-not-enough/). "
                 f"Related pages: [NERC CIP compliance evidence you own]({BASE}/nerc-cip-compliance/), "
                 f"[pipeline cybersecurity you own]({BASE}/pipeline-cybersecurity/), "
                 f"[water cybersecurity you own]({BASE}/water-cybersecurity/), "
                 f"[SCADA security you own]({BASE}/scada-security/), "
                 f"[OT incident response you own]({BASE}/ot-incident-response/), "
                 f"[mining cybersecurity you own]({BASE}/mining-cybersecurity/) and "
                 f"[IT OT segmentation you own]({BASE}/it-ot-segmentation/).\n\n"
                 f"For imaging centers and other healthcare operators, watch the problem in "
                 f"[medical imaging cybersecurity]({BASE}/blog/medical-imaging-cybersecurity-ai-driven-intrusions/), read the published design for an "
                 f"outpatient imaging group, which keeps every center reading through an intrusion and tells a fault from an attack in five minutes: "
                 f"[medical device cybersecurity you own]({BASE}/medical-device-cybersecurity/), and "
                 f"[build it with us for healthcare]({BASE}/co-build/healthcare/)."),
    "steps": [
        ("Read what already runs, without writing into the process.", "The water utility reads its historian only through a mirror behind a hardware "
         "data diode and holds no credentials in the control network; the depot reads every machine through read only OPC UA subscriptions; the port "
         "twin is a read only projection over the systems of record; the pipeline design never addresses a field device; the rail design reads its 29 "
         "wayside detectors read only and connects to no vital circuit, no train control path and no positive train control system; the mine reads eight systems of record and never "
         "writes into one, and its existing trigger alarm path keeps firing untouched; the dispatch office design reads nine systems of record through "
         "read only connectors, adds nothing at the wayside and never sits in the path of a command.", [WAT, FAC, PDT, PIG, WAY, RSC, TSF]),
        ("Know every device.", "The pipeline design inventories every OT device passively from network taps, with its firmware version, address and "
         "approved logic fingerprint; the utility patch design joins every vendor advisory to the device inventory and its verified configuration "
         "baseline; the dispatch office design keeps a living inventory of every controller, modem, switch and signal, reconciled against the "
         "register, with firmware confirmed from the controllers' own event logs and the contractor's service reports.", [PIG, OTV, RSC]),
        ("One way out, one approved way in.", "Telemetry and evidence leave each pipeline station zone through a hardware one way diode, and model "
         "updates arrive only through a separately approved change path; the water utility's diode makes the read a physical property that cannot "
         "be misconfigured into a write; the mine takes a hardware data diode if its logger network is segregated and carries every model update "
         "in through an offline registry.", [PIG, WAT, TSF]),
        ("Run inside the operator's boundary.", "Every model runs as open weights on hardware or virtual machines the operator controls: a utility "
         "server room, a utility data center, a gas control center, the railroad's own data center, the port's own infrastructure inside the "
         "continental United States, the depot's server room inside the government boundary, and the mine's own site server room, with identity "
         "served on site; the dispatch office design runs in one conditioned room the railroad owns, with no cloud.", [WAT, OTV, PIG, WAY, RSC, PDT, FAC, TSF]),
        ("Draft the check, with its evidence.", "Agents draft the alarm context pack and the permit report, the apply or mitigate disposition and "
         "its change request, and the evidence package, each citing the records behind it; the rail design ranks trend flags into one queue held "
         "under an alert budget agreed with the supervisors; the mine's agents draft each pattern, response and regulator submission, and every "
         "confirmed pattern is kept as memory the next trigger is read against; the dispatch office design compares every command against the "
         "dispatch request, the nearest train and open work orders within ten seconds and drafts ranked protection for the controllers that "
         "cannot be patched.", [WAT, OTV, PIG, WAY, RSC, TSF]),
        ("A named person decides.", "The operator on shift confirms each alarm context pack, the asset owner approves each patch disposition, a "
         "pipeline controller decides every action, a named person on the railroad decides every set out and every slow order while dispatch "
         "keeps the stop decision, port pilots, planners and engineers decide in their own systems, the depot's test cell operator signs every "
         "release, and at the mine the tailings engineer, the responsible tailings facility engineer and the engineer of record approve every "
         "pattern, response and regulator submission; in the dispatch office the signal and communications manager approves every hold on a "
         "contractor session and the chief engineer owns the protection plan.", [WAT, OTV, PIG, WAY, RSC, PDT, FAC, TSF]),
    ],
    "rent_own": [
        ("Where the record lives", "In the vendor's cloud",
         "Inside the operator's own boundary: every design keeps its records on hardware or virtual machines the operator controls"),
        ("How the system reaches the network", "Whatever connection the service needs",
         "Read only toward the process: diodes, read only subscriptions and projections, and nothing written to a field device"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the decision record stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Server, support and power over three years, priced line by line in each design"),
    ],
    "money": [
        (WAT, "about 59,000 (57,000 to 61,000)", "about 104,000 for the same card class, US East", "about 276,000",
         "Owning costs a little under three fifths of the same card class commitment (0.57); one rented 96 GB card of a different class is "
         "about 33,000, against which owning costs about 1.8 times as much; renting would carry the utility's records outside its boundary"),
        (OTV, "about 477,000 (437,000 to 496,000)", "about 544,000, US East", "about 1.45 million",
         "Owning costs about seven eighths of the deepest commitment (0.88) and about a third of on demand (0.33)"),
        (PIG, "about 465,000 (432,000 to 485,000)", "about 625,000, US East", "about 1.66 million",
         "Owning costs about three quarters of the deepest commitment (0.74); station hardware is priced by quotation"),
        (WAY, "about 54,000 for the card, support and power (52,000 to 57,000); host server by quotation", "about 625,000, US East", "about 1.66 million",
         "No ratio is printed because the host server is quoted separately: it would have to cost more than about 571,000 before owning matched the deepest commitment"),
        RSC_MONEY,
        (PDT, "no hardware line: the twin runs on virtual machines the port already operates", "not priced: nothing is rented", "not priced",
         "If a later phase adds a generative work surface, one node of eight 141 GB class GPUs is 320,000 to 420,000"),
        (FAC, "about 67,000 (62,000 to 70,000)", "about 104,000 for the same card class, US East", "about 276,000",
         "Owning costs a little under two thirds of the same card class commitment (0.64) and about twice the cheapest rental that holds the "
         "model (2.01), so ownership is chosen for the government boundary, not the price"),
        TAIL["money"][0],
    ],
    "cards": {
        WAT: ("A municipal water utility in the middle of a control system migration",
              "Every alarm tag tied to the pump it measures, the station and pressure zone it serves, the open work and the permit limits on its zone, read through a hardware data diode; a 15 minute staleness alarm on the historian mirror",
              "gpt-oss-120b for the tag mapping, alarm context and compliance drafting agents; Nomic Embed Text v2 MoE for cited retrieval; United States origin weights",
              "One air cooled node of two 48 GB PCIe cards (96 GB) in the utility's own server room; no inference at the stations or wells",
              "About 59,000 to own (57,000 to 61,000), against about 104,000 to rent the same card class",
              "The engineer confirms each tag mapping, the operator on shift confirms each alarm context pack, and the compliance manager approves the monthly permit report draft"),
        OTV: ("An electric utility's protective relays and engineering workstations",
              "Which devices each vendor advisory touches, joined to the device inventory and its verified configuration baseline, with the apply or mitigate disposition, change request and evidence package, from seven systems of record",
              "gpt-oss-120b (United States origin) for the applicability, disposition and evidence agents; Nomic Embed Text v2 MoE for retrieval memory",
              "One node of eight 80 GB HBM cards (640 GB, about 10 kW) in the utility's own data center; no edge tier",
              "About 477,000 to own (437,000 to 496,000), against about 544,000 to rent",
              "The compliance engineer confirms each applicability decision, the asset owner approves each disposition and change request, and no agent applies a patch"),
        PIG: ("A natural gas transmission operator with compressor stations and gas control centers",
              "The OT network at every station from passive taps, with every device as inventoried, behind a hardware one way diode out of each station zone, and security directive evidence written by the monitoring",
              "Mistral Large 3 675B for the control room assistant and the compliance agent; Chronos-2 for telemetry forecasting; RF-DETR for station cameras; BGE-M3 for retrieval",
              "Edge modules in 7W to 60W envelopes at each station; one node of eight 141 GB HBM class GPUs in the gas control center",
              "About 465,000 to own (432,000 to 485,000), against about 625,000 to rent",
              "A named controller confirms or clears every leak event and decides every action; nothing writes to a field device"),
        WAY: ("A freight railroad",
              "Every reading from 29 existing wayside detectors trended per axle, read only, with advisories reaching the dispatcher through a channel that touches no signal, train control or PTC system",
              "gpt-oss-120b for the ranked queue; Chronos-2 for per axle trend forecasting; D-FINE and PP-OCRv6 at the yard portal; no training run",
              "One 141 GB GPU card in the railroad's own data center; an NPU edge box at the four camera yard portal",
              "About 54,000 to own the central card (52,000 to 57,000), against about 625,000 to rent",
              "A named person decides every set out and every slow order; dispatch keeps the stop decision, the single reading stop alarm is unchanged, and advisories change no inspection frequency and no job duty"),
        RSC: RSC_CARD,
        PDT: ("A landlord port authority",
              "One governed picture of berths, channel, vessel and truck movements, leases and documents, a read only projection over 8 operational systems, 5 live sensor feeds and 1 finance backbone",
              "BGE-M3 (568M parameters) for document retrieval; no generative model and no token stream",
              "No equipment bought: about 1.1 GB of fp16 weights on the port's existing enterprise virtual machines",
              "No hardware line: software and integration work on servers the port already runs",
              "Pilots, berth planners, engineers and finance staff decide in their own systems; nothing writes back into a system of record"),
        FAC: ("A government vehicle rebuild depot",
              "A power pack failing its scripted test run traced the same day to its part lots, the machine that cut them and that machine's condition, from five read only systems",
              "gpt-oss-120b for the work surface; Chronos-2 for machine condition forecasting; nomic-embed-text-v2-moe for retrieval; no training run",
              "Fanless DIN rail edge boxes beside each machine group; two 48 GB PCIe cards in the depot's own server room",
              "About 67,000 to own (62,000 to 70,000), against about 104,000 to rent the same card class",
              "The test cell operator signs every release or return, a planner approves every maintenance work order, and no machine, test cell or site control is ever written to"),
        TSF: ("A mining company running one high consequence tailings storage facility",
              "Every instrument, reading, trigger and response on one object model of 15 objects, read only from eight systems of record, with the existing alarm path untouched and every update carried in through an offline registry",
              TAIL["cards"][TSF][2], TAIL["cards"][TSF][3], TAIL["cards"][TSF][4], TAIL["cards"][TSF][5]),
    },
    "costs": {
        WAT: ["A 2U server that supports two GPUs, at its published starting price: 16,475",
              "Two 48 GB L40S cards: 19,764",
              "Support at 8 to 12 percent a year: 8,697 to 13,046, typical 10,872",
              "Power at the US average commercial price, taken at the 2000 W supply rating as a ceiling: 12,169",
              "Total: 57,106 to 61,454, typical 59,280",
              "The hardware data diode, the historian mirror, the time card and the condition sensing: named by class and not sized in the paper"],
        OTV: CIP["costs"][OTV],
        PIG: PIPE["costs"][PIG],
        WAY: HOTBOX["costs"][WAY],
        RSC: RSC_COSTS,
        PDT: PORT["costs"][PDT],
        FAC: ["Two card 48 GB L40S server, as configured: 47,191",
              "Support at 8 to 12 percent a year: 11,326 to 16,989, typical 14,157",
              "Power, 37,843 kWh at the US average industrial or commercial price: 3,697 to 5,499",
              "Total: 62,214 to 69,678, typical 66,847",
              "Edge boxes, sensors, observation cameras, time card, switches and UPS units: by quotation"],
        TSF: TAIL["costs"][TSF],
    },
    "faq": [
        ("What does critical infrastructure cybersecurity take?", None),
        ("Does an owned AI system write into the control network?",
         "Not in any of the eight published designs. The water utility reads its historian through a hardware data diode and holds no credentials in "
         "the control network, the pipeline design never addresses a field device, the rail design connects to no vital circuit, train control "
         "path or positive train control system, the dispatch office design never sits in the path of a command and writes nothing to the "
         "wayside, the depot reads machines through read only subscriptions, the "
         "port twin never writes back into a system of record, in the utility patch design no agent applies a patch, and the mine reads its "
         "systems of record and never writes into them."),
        ("Who approves what the system drafts?",
         "A named person, in every design: the operator on shift and the compliance manager at the water utility, the asset owner and the "
         "compliance manager at the electric utility, a pipeline controller, a named person on the railroad for every set out and slow order, the signal "
         "and communications manager for every hold on a contractor session at the dispatch office, the port's pilots, planners and engineers in their own systems, "
         "the test cell operator and planner at the depot, and the tailings engineer, the responsible tailings facility engineer and the engineer "
         "of record at the mine."),
    ],
}

# ep82 (20 Dec 2026): the water, wastewater and gas control defence design joins /water-cybersecurity/ and /it-ot-segmentation/.
WGC = "water-gas-control-defence-us"
# ep84 (rd_moves d6f51c10): the Praxis simulation video, public on @codeninjaatoms; a plain link, no embed. Revert: drop the two "Watch the simulation" lines.
YT_WATER = "https://www.youtube.com/watch?v=fCctEmeoSDM"
WGC_CARD = ("A municipal utility running water, wastewater and gas from one office, with about sixty people and no security staff",
            "Every crossing of the office to plant line and every command at the three doors, held until it is a known thing, an allowed move and a yes from a named person, from eleven systems read only plus passive taps; the board's plain report within one hour of an office outage",
            "gpt-oss-120b as the work surface for the briefs, approval chains and held command review; Nomic Embed Text v2 MoE for retrieval; United States origin weights, nothing trained",
            "One 80 GB HBM class GPU on the live server at the water plant and a second server as the warm spare; no edge tier; evidence out one way through a hardware data diode",
            "About 73,800 to own (70,500 to 78,500), against about 136,000 to rent",
            "Operators on duty approve held commands, two instrument technicians own the platform, and the board receives the report; switched off, every plant runs as it does today")
WGC_COSTS = ["Two H100 80 GB PCIe cards, one per server, at the published reseller price: 54,591",
             "Support at 8 to 12 percent a year: 13,102 to 19,653, typical 16,377",
             "Power, 29,434 kWh at the US average industrial or commercial price: 2,837 to 4,259",
             "Total: 70,530 to 78,503, typical 73,805",
             "Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 135,966 for two instances, 67,983 for the live one alone; on demand: 361,613",
             "The two host servers, the data diode, the time card grandmaster, the OT firewall, the passive sensors and the UPS: named in the paper and not sized"]
WGC_MONEY = (WGC, "about 73,800 (70,500 to 78,500)", "about 136,000, US East", "about 361,600",
             "Owning the two cards costs a little over half of the deepest commitment for two GPUs (0.54) and about a fifth of on demand (0.20); renting only the live GPU (about 68,000) costs about the same as owning both; every rented option would put the record of every crossing and command outside the plant")

WATER = {
    "slug": "water-cybersecurity",
    "query": "water cybersecurity",
    "title": "Water Cybersecurity: What an Owned System Watches, With Costs",
    "h1": "Water cybersecurity you own",
    "desc": ("Water cybersecurity: read the control network through a hardware data diode, hold no credentials in it, and a named operator "
             "decides. Two US designs."),
    "lead": ("Water cybersecurity means keeping a utility's control network segregated, so nothing reached through the enterprise side can send "
             "it a command, while every alarm still ties to the pump, station and pressure zone behind it. In the published design an owned "
             "system reads the control network only through a hardware data diode, holds no credentials in it and no write path toward any "
             "system of record, runs on two 48 GB cards in the utility's own server room for about 59,000 US dollars over three years, and a "
             "named operator, engineer or compliance manager decides. In the second, for a utility running water, wastewater and gas, every "
             "command at the three doors into the plant is held until a named person says yes, on one 80 GB class GPU with a warm spare at the "
             "water plant for about 73,800 US dollars."),
    "designs": [WAT, WGC],
    "cost_stat": ("$59K to $74K", "three year cost to own"),
    "eyebrow": "Water cybersecurity",
    "how_h2": "How an owned system watches a water utility's control network",
    "how_intro": "The two published designs follow six steps, from the one way read out of the control network to the decision a named person makes.",
    "ro_intro": ("A rented tool and an owned system can show the same alarm list. They differ in where the utility's records go, how the "
                 "system reaches the control network, and how the bill is built."),
    "money_intro": "The designs price both sides for three years, from public prices, dated and cited in each paper's Appendix A.",
    "designs_intro": ("Two published designs for municipal utilities in the United States, one water utility in the middle of a control system "
                      "migration and one running water, wastewater and gas, each described by class, with its object model, model register and "
                      "cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it watches",
    "costs_intro": ("The cost lines from the design's Appendix A, in US dollars over three years. Lines the paper names by class and does not "
                    "size are named and left out of the totals."),
    "about": ["water utility security", "OT security", "physical AI", "gas utility cybersecurity"],
    # ep83 (rd_moves 4e080c1c): "gas utility cybersecurity", "natural gas distribution cybersecurity", "gas SCADA security". Keyword Planner
    # unread this run and no public volume figure found, so per the move's rule a gas section here, not a new page. Built only from the
    # water-gas-control-defence-us At a glance, object model, model register, cost appendix and approvers. Revert: drop "extra" and the gas FAQ.
    "extra": ("gas", "Gas distribution cybersecurity, at the regulator stations", [
        "For a utility that also runs natural gas distribution, the published design watches the gas side through the gas pressure monitoring "
        "system the utility already runs: inlet and outlet pressure, flow and setpoint bands at every city gate station and district regulator, "
        "every minute, read only. The city gate regulator station and the district regulator station are two of the 16 typed objects on one "
        "plant side object model, beside the water plant, the wastewater plant and their stations.",
        "The pressure system never sees a command, a setpoint write or the person behind one, so the design watches the three doors into the "
        "plant instead: the integrator's remote access connection, the engineering workstation and the cellular modems. Every command there is "
        "held until it is a known thing, an allowed move and a yes from a named person, and every crossing and command is kept on a record that "
        "lives at the plant.",
        "Within one hour of an office outage the board receives a plain report: did the three services keep running, and did anyone reach a "
        "pump, a chlorine feed or a gas regulator. The water, wastewater and gas superintendents and the general manager build and approve the "
        "approval chains, operators on duty approve held commands, and the platform never writes to a controller; switched off, every plant "
        "runs as it does today.",
        "It runs on one 80 GB class GPU at the water plant with a warm spare, gpt-oss-120b and Nomic Embed Text v2 MoE, United States origin "
        "open weights with nothing trained, for about 73,800 US dollars over three years to own against about 136,000 to rent two GPUs on the "
        "deepest three year commitment."]),
    "build_html": (f'<p class="ans">Bring your plant, stations and the systems behind them and we design and build the owned system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/{COBUILD["energy and utilities"][0]}/">Build this with us</a>. '
                   f'Watch the problem in <a href="{BASE}/blog/water-utility-cybersecurity-ai-coded-malware/">water utility cybersecurity against AI coded malware</a>. '
                   f'The same pattern across power, pipelines, rail, ports and plants: <a href="{BASE}/critical-infrastructure-cybersecurity/">critical infrastructure cybersecurity you own</a>. '
                   f'Water cybersecurity runs on a <a href="{BASE}/physical-ai/">physical AI</a> system you own.</p>'
                   f'<p class="ans">Watch the simulation: <a href="{YT_WATER}">water utility cybersecurity, proving the plant was untouched, simulated in Praxis</a>.</p>'),
    "build_md": (f"Bring your plant, stations and the systems behind them and we design and build the owned system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/{COBUILD['energy and utilities'][0]}/). "
                 f"Watch the problem in [water utility cybersecurity against AI coded malware]({BASE}/blog/water-utility-cybersecurity-ai-coded-malware/). "
                 f"The same pattern across power, pipelines, rail, ports and plants: [critical infrastructure cybersecurity you own]({BASE}/critical-infrastructure-cybersecurity/). "
                 f"Water cybersecurity runs on a [physical AI]({BASE}/physical-ai/) system you own."
                 f"\n\nWatch the simulation: [water utility cybersecurity, proving the plant was untouched, simulated in Praxis]({YT_WATER})."),
    "steps": [
        ("Read the control network one way.", "The historian is read only through a mirror in the demilitarized zone behind a hardware data "
         "diode, which makes the read a physical property of the link that cannot be misconfigured into a write. Only telemetry crosses: tag "
         "values, alarms and event history. In the water, wastewater and gas design evidence leaves the plant one way over a hardware data diode "
         "with no return path.", [WAT, WGC]),
        ("Refuse every write.", "The platform holds no credentials in the control network and no write path toward any system of record; its "
         "single write path ends at a confirmation record in memory. A demilitarized zone feed held by firewall rules alone was set aside, and so "
         "was writing work orders back into the maintenance system: no agent sends a control command or changes a work order or a permit report "
         "without a named approval. The water, wastewater and gas design never sits in the control loop and writes only shift log entries and "
         "work orders; every command at the remote access connection, the engineering workstation and the cellular modems is held until it is "
         "a known thing, an allowed move and a yes from a named person.", [WAT, WGC]),
        ("Tie every alarm to its asset.", "Six read only sources, the historian, the maintenance system, the GIS, the laboratory system, the "
         "permit records and the condition sensing, bind into 16 typed objects and 14 typed links, so each alarm tag leads to the pump it measures, "
         "the station and pressure zone it serves, the open work on it and the permit limits on its zone.", [WAT]),
        ("Watch condition, not cameras.", "Permanent vibration on critical pump and motor frames, motor current at the starter panels, and "
         "reservoir level and discharge pressure from existing instrumentation; no cameras or video anywhere.", [WAT]),
        ("Fail in plain view.", "If the link fails, a 15 minute staleness alarm on the historian mirror fires, the command center drops into an "
         "explicit degraded mode, and the raw alarm list stands alone throughout. Updates arrive as artifacts brought inside the boundary through "
         "an offline registry, never as live pulls from outside it.", [WAT]),
        ("A named person decides.", "Agents draft and named staff decide: the engineer confirms each tag mapping, the operator on shift confirms "
         "each alarm context pack, and the compliance manager approves the monthly permit report draft before any figure leaves the room. In the "
         "water, wastewater and gas design operators on duty approve held commands, and the board receives a plain report on every crossing and "
         "command within one hour of an office outage.", [WAT, WGC]),
    ],
    "rent_own": [
        ("Where the record lives", "In the vendor's cloud",
         "In the utility's own server room: no data leaves the boundary and the inference path makes no external calls"),
        ("How the system reaches the network", "Whatever connection the service needs",
         "One way through a hardware data diode, with no credentials in the control network and no write path back"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model through the offline registry; the object model and the memory stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Servers, cards, support and power over three years, priced line by line in each design"),
    ],
    "money": [CICS["money"][0], WGC_MONEY],
    "cards": {WAT: CICS["cards"][WAT], WGC: WGC_CARD},
    "costs": {WAT: CICS["costs"][WAT], WGC: WGC_COSTS},
    "faq": [
        ("What does water cybersecurity take?", None),
        ("Can an owned AI system send a command into a water utility's control network?",
         "Not in the published designs. The historian is read through a hardware data diode, the platform holds no credentials in the control "
         "network and no write path toward any system of record, and no agent sends a control command or changes a work order or a permit "
         "report without a named approval. The water, wastewater and gas design never sits in the control loop and holds every command at the "
         "doors for a named person's yes."),
        ("Does it cover natural gas distribution?",
         "Yes, in the water, wastewater and gas design. It reads the gas pressure monitoring system at every city gate station and district "
         "regulator every minute, read only, holds every command at the three doors into the plant for a named person's yes, and the board's "
         "report within one hour of an office outage says whether anyone reached a gas regulator."),
        ("What does it cost to own?",
         "About 59,000 US dollars over three years for the server, two 48 GB cards, support and power (57,000 to 61,000), against about 104,000 "
         "to rent the same card class on the deepest three year commitment. For the water, wastewater and gas design, owning the two 80 GB cards "
         "costs about 73,800 (70,500 to 78,500) against about 136,000 to rent two on the deepest commitment. Renting is a price reference only, "
         "because every rented option would carry the utility's records outside its boundary."),
    ],
}

SCADA = {
    "slug": "scada-security",
    "query": "scada security",
    "title": "SCADA Security: Passive Monitoring You Own, With Costs",
    "h1": "SCADA security you own",
    "desc": ("SCADA security for utility control networks: passive copies of traffic, one way out of every perimeter, decisions by name. "
             "Two US designs."),
    "lead": ("SCADA security means knowing every device on the control networks and seeing abnormal behaviour on them without touching the "
             "control path, then deciding what each vendor advisory means for the devices it touches. In two published designs for US electric "
             "utilities, an owned system listens to passive copies of control network traffic, reads one way out of every electronic security "
             "perimeter, drafts the apply or mitigate call for each advisory on hardware the utility owns, and a named analyst, asset owner or "
             "compliance manager decides."),
    "designs": [GCW, OTV],
    "cost_stat": ("$477K to $510K", "three year compute to own"),
    "eyebrow": "SCADA security",
    "how_h2": "How an owned system secures a utility's control networks",
    "how_intro": "Both published designs follow the same six steps, from a passive copy of the traffic to the decision a named person makes.",
    "ro_intro": ("A rented tool and an owned system can draw the same device list. They differ in where the asset and vulnerability record "
                 "goes, how the system reaches the control networks, and how the bill is built."),
    "designs_intro": ("Two published designs for electric utilities in the United States. Each is one real operation, described by class, "
                      "with its object model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it watches",
    "costs_intro": CIP["costs_intro"],
    "about": ["SCADA security", "OT security", "industrial AI"],
    "build_html": (f'<p class="ans">Bring your substations and control networks and we design and build the owned system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/{COBUILD["energy and utilities"][0]}/">Build this with us</a>. '
                   f'Watch each problem: <a href="{BASE}/blog/ai-for-water-plant-network-visibility/">seeing every device on the network</a> and '
                   f'<a href="{BASE}/blog/ai-for-utility-ot-patch-management/">utility OT patch management</a>. '
                   f'Related pages: <a href="{BASE}/critical-infrastructure-cybersecurity/">critical infrastructure cybersecurity you own</a> and '
                   f'<a href="{BASE}/nerc-cip-compliance/">NERC CIP compliance evidence you own</a>. '
                   f'SCADA security is one part of <a href="{BASE}/industrial-ai/">industrial AI</a>.</p>'),
    "build_md": (f"Bring your substations and control networks and we design and build the owned system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/{COBUILD['energy and utilities'][0]}/). "
                 f"Watch each problem: [seeing every device on the network]({BASE}/blog/ai-for-water-plant-network-visibility/) and "
                 f"[utility OT patch management]({BASE}/blog/ai-for-utility-ot-patch-management/). "
                 f"Related pages: [critical infrastructure cybersecurity you own]({BASE}/critical-infrastructure-cybersecurity/) and "
                 f"[NERC CIP compliance evidence you own]({BASE}/nerc-cip-compliance/). "
                 f"SCADA security is one part of [industrial AI]({BASE}/industrial-ai/)."),
    "steps": [
        ("Listen to a copy, never probe.", "Procured OT monitoring sensors take passive SPAN and TAP copies of control network traffic. Active "
         "scanning inside the control networks is set aside, because an active probe writes packets into a control path, which the one way rule "
         "forbids outright.", [GCW]),
        ("Know every device.", "Every device on the control networks behind more than 80 substations is discovered passively, and sensor rollout "
         "does not scale past 95 percent measured inventory coverage, because an inventory that reaches the audit incomplete is the failure the "
         "build exists to prevent.", [GCW]),
        ("Detect in the platform, reason above it.", "Signature, heuristic and ATT&CK for ICS detection and baseline deviation alerting stay in a "
         "procured OT monitoring platform; the open weight model above it drafts triage notes, retrieves playbooks and assembles evidence, and "
         "alerts are held to a false positive rate gate per input.", [GCW]),
        ("One way out of every perimeter.", "Every flow is a read out of a source and nothing writes into an electronic security perimeter; egress "
         "from the highest impact perimeters passes hardware data diodes, with a constrained DMZ conduit elsewhere. The patch design keeps SCADA "
         "and telemetry integration out of scope, because it would pull the design across the segregation boundary.", [GCW, OTV]),
        ("Decide each advisory against the inventory.", "When a vendor advisory lands, the patch design joins it to the device inventory, the "
         "verified configuration baseline and the decisions made the last time that vendor's advisories touched these devices, drafts apply or "
         "mitigate with its outage window and change request, and refuses data older than an agreed age rather than guessing from a stale "
         "baseline.", [OTV]),
        ("A named person decides.", "An OT security analyst decides every triage, case and risk acceptance; the compliance engineer confirms each "
         "applicability decision, the asset owner approves each disposition and its change request, and the compliance manager confirms each "
         "evidence package. No agent applies a patch, changes a baseline or closes a change.", [GCW, OTV]),
    ],
    "rent_own": [
        ("Where the record lives", "In the vendor's cloud",
         "Inside the utility's own data center: both designs keep the asset, vulnerability and decision record inside the operator's network"),
        ("How the system reaches the network", "Whatever connection the service needs",
         "Passive copies of the traffic in, one way out of every perimeter, and nothing written into the control path"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the decision record stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Server, support and power over three years, priced line by line in each design"),
    ],
    "money": CIP["money"],
    "cards": {
        GCW: ("An electric utility with more than 80 substations under NERC CIP",
              "Passive copies of control network traffic: every device, abnormal behaviour and the CIP evidence an audit asks for, from 10 source systems through 2 adapter families",
              CIP["cards"][GCW][2], CIP["cards"][GCW][3], CIP["cards"][GCW][4], CIP["cards"][GCW][5]),
        OTV: CIP["cards"][OTV],
    },
    "costs": CIP["costs"],
    "faq": [
        ("What does SCADA security take?", None),
        ("Does the monitoring touch the control path?",
         "No. In the published design the sensors read passive SPAN and TAP copies of control network traffic, active scanning is ruled out "
         "because a probe writes packets into a control path, and nothing writes into an electronic security perimeter."),
        ("What does it cost to own?",
         "In the published designs, owning the reasoning node for three years costs about 510,000 US dollars against about 0.63 million on the "
         "deepest rented commitment for OT security monitoring, about four fifths, and about 477,000 against about 544,000 for the OT patch "
         "cycle, about seven eighths."),
    ],
}

CMD = "connected-machine-defence-us"
OTIR = {
    "slug": "ot-incident-response",
    "query": "ot incident response",
    "title": "OT Incident Response: What an Intruder Touched, With Costs",
    "h1": "OT incident response you own",
    "desc": ("OT incident response on hardware you own: the device an alert implicates, the captured traffic behind it, every attempt kept, "
             "a named analyst deciding."),
    "lead": ("OT incident response means answering three questions fast: which machine an intruder touched, what was sent to it on the wire, and "
             "what to do next, with the evidence kept for the audit. In the published design for a US electric utility, an owned system ties every "
             "alert to the device it implicates, the detection rule and ATT&CK for ICS technique behind it, and the packet capture that proves what "
             "happened, keeps every alert and capture against a three year retention clock, and a named OT security analyst decides every triage and case. "
             "In the published design for a US farm equipment maker, an owned system names within a day every machine, account, build, order "
             "and command an intruder touched, and holds every outside command for a named person's yes."),
    "designs": [GCW, CMD],
    "cost_stat": ("$477K to $510K", "three year compute to own"),
    "eyebrow": "OT incident response",
    "how_h2": "How an owned system answers an OT incident",
    "how_intro": "The two published designs follow the same six steps, from a passive copy of the traffic to the decision a named person makes.",
    "ro_intro": ("A rented tool and an owned system can raise the same alert. They differ in where the captures and the case record go, how "
                 "the system reaches the control networks, and how the bill is built."),
    "designs_intro": ("Two published designs in the United States, one for an electric utility and one for a farm equipment maker, each described "
                      "by class, with its object model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it shows after an alert",
    "costs_intro": CIP["costs_intro"],
    "about": ["OT incident response", "OT security", "industrial AI"],
    "build_html": (f'<p class="ans">Bring your control networks and the systems that already log them and we design and build the owned system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/{COBUILD["energy and utilities"][0]}/">Build this with us</a> for utilities, or build it with us for '
                   f'<a href="{BASE}/co-build/{COBUILD["discrete manufacturing and automotive"][0]}/">manufacturing</a>. '
                   f'Watch the problem: <a href="{BASE}/blog/farm-equipment-cybersecurity-what-an-intruder-touched/">farm equipment cybersecurity, what an intruder touched</a>. '
                   f'Related pages: <a href="{BASE}/critical-infrastructure-cybersecurity/">critical infrastructure cybersecurity you own</a>, '
                   f'<a href="{BASE}/scada-security/">SCADA security you own</a> and '
                   f'<a href="{BASE}/nerc-cip-compliance/">NERC CIP compliance evidence you own</a>. '
                   f'OT incident response is one part of <a href="{BASE}/industrial-ai/">industrial AI</a>.</p>'),
    "build_md": (f"Bring your control networks and the systems that already log them and we design and build the owned system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/{COBUILD['energy and utilities'][0]}/) for utilities, or build it with us for "
                 f"[manufacturing]({BASE}/co-build/{COBUILD['discrete manufacturing and automotive'][0]}/). "
                 f"Watch the problem: [farm equipment cybersecurity, what an intruder touched]({BASE}/blog/farm-equipment-cybersecurity-what-an-intruder-touched/). "
                 f"Related pages: [critical infrastructure cybersecurity you own]({BASE}/critical-infrastructure-cybersecurity/), "
                 f"[SCADA security you own]({BASE}/scada-security/) and "
                 f"[NERC CIP compliance evidence you own]({BASE}/nerc-cip-compliance/). "
                 f"OT incident response is one part of [industrial AI]({BASE}/industrial-ai/)."),
    "steps": [
        ("Listen to a copy, never probe.", "Passive SPAN and TAP copies inside each electronic security perimeter capture the DNP3 and TASE.2 "
         "control traffic. Active scanning is ruled out, because an active probe writes packets into a control path, and a monitoring "
         "capability that can write is also a path an adversary can write. The connected machine design reads its ten source systems read only, "
         "and its one added visibility is read only SPAN capture at the two doors every outside command already uses.", [GCW, CMD]),
        ("Name the machine it touched.", "Every device on the control networks behind more than 80 substations sits in one inventory with its "
         "address, protocol, vendor model, firmware version and last seen time, so an alert names the device it implicates, not just an address. "
         "The connected machine design keeps every connected machine, telematics modem, firmware build, account, remote session and machine "
         "command in one object model of 15 objects, each anchored in one system of record.", [GCW, CMD]),
        ("Tie the alert to its rule, technique and logs.", "Each alert carries the detection rule that raised it, its MITRE ATT&CK for ICS "
         "technique, the activity group it is associated with and its severity, beside the SIEM, the OT detection tool and the IT monitoring "
         "platform, all read one way into the same model. In the connected machine design three deterministic checks hold or pass every "
         "outside command against what the model knows, and no model call sits in the path of a command.", [GCW, CMD]),
        ("Keep every attempt.", "An alert closed as a false positive keeps its record; an investigation case groups its alerts and locks the "
         "packet capture that proves what happened to itself; captures and logs are held against a three year retention clock, and a GNSS time "
         "card keeps sensor, capture and log clocks in agreement, even through a power loss. In the connected machine design every attempt, held "
         "or not, is kept, and the touched list, every machine, account, build, order and command the intruder touched, in order, is assembled "
         "from the one record within a day.", [GCW, CMD]),
        ("Draft the next step, never take it.", "Agents on the operator's own hardware draft triage notes, retrieve the incident response playbook "
         "as one whole passage and assemble the evidence package. Recommendations stop at the case and the playbook: nothing writes to the energy "
         "management system, a protection relay or the substation data platform. In the connected machine design the touched list is written in "
         "the plant's own vocabulary, so the general counsel can read it without a security engineer in the room.", [GCW, CMD]),
        ("A named person approves each action.", "A named OT security analyst decides every triage, case and risk acceptance, a case can move to "
         "the vendor incident response retainer, and every decision is kept as the trail an auditor reads. In the connected machine design five "
         "named approval roles disposition every hold in one queue, and the gate runs watch only for ninety days before enforcing.", [GCW, CMD]),
    ],
    "rent_own": [
        ("Where the captures and cases live", "In the vendor's cloud",
         "Inside the operator's own data center: every weight, index, capture and case stays on hardware the operator owns"),
        ("How the system reaches the network", "Whatever connection the service needs",
         "Passive copies of the traffic in, one way out of every perimeter, and nothing written into the control path"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the case record stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Server, support and power over three years, priced line by line in each design"),
    ],
    "money": [m for m in CIP["money"] if m[0] == GCW] + [
        (CMD, "about 477,000 (437,000 to 496,000)", "about 544,000, US East", "about 1.45 million",
         "Owning costs about seven eighths of the deepest commitment (0.88) and about a third of on demand (0.33); every rented option would put the commands, sessions and orders outside the perimeter"),
    ],
    "cards": {
        GCW: ("An electric utility with more than 80 substations under NERC CIP",
              "The device each alert implicates, the detection rule and technique behind it, the packet capture locked to its case and the security logs, from 10 source systems through 2 adapter families",
              CIP["cards"][GCW][2], CIP["cards"][GCW][3], CIP["cards"][GCW][4], CIP["cards"][GCW][5]),
        CMD: ("A farm equipment maker with two plants and more than 40,000 connected machines in the field",
              "Every machine, account, build, order and command an intruder touched, named within a day from ten source systems read only, with every outside command held at the two doors for a named person's yes",
              "GLM 5.3 as the frontier work surface; gpt-oss-120b for ontology maintenance and the touched list narrative; gpt-oss-20b for door event triage; the hold or pass decision is deterministic; no training run",
              "One node of eight 80 GB HBM class GPUs (640 GB, about 10 kW) in the operator's in-country data center; nothing at the plants or on the machines",
              "About 477,000 to own (437,000 to 496,000), against about 544,000 to rent",
              "Five named approval roles disposition every hold; watch only for ninety days before enforcing; the doors fail to hold, never open"),
    },
    "costs": {GCW: CIP["costs"][GCW],
              CMD: ["One server of eight H100 SXM5 80 GB cards, at its published starting price: 319,924",
                    "Support at 8 to 12 percent a year: 76,782 to 115,173, typical 95,977",
                    "Power, 420,480 kWh at the US average industrial or commercial price: 40,534 to 60,843",
                    "Total: 437,240 to 495,940, typical 476,745",
                    "Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 543,866; on demand: 1,446,451",
                    "The time card grandmaster, the read only SPAN capture at the two doors and the servers for the rest of the stack: named in the paper and not sized"]},
    "faq": [
        ("What does OT incident response take?", None),
        ("Does the system act on the control network during an incident?",
         "No. In the published design the sensors read passive copies of the control traffic, nothing writes into an electronic security "
         "perimeter, and recommendations stop at the case and the playbook; a named OT security analyst decides every triage, case and risk acceptance. "
         "In the connected machine design the doors fail to hold, never open, and every held command waits for a named person's yes."),
        ("What does it cost to own?",
         "In the published design, owning the reasoning node for three years costs about 510,000 US dollars, inside a range of 426,000 to 600,000, "
         "against about 0.63 million on the deepest rented commitment, about four fifths. For the connected machine design, owning the node costs "
         "about 477,000 (437,000 to 496,000) against about 544,000, about seven eighths, and about a third of the 1.45 million on demand."),
    ],
}

CEX = "carrier-exceptions-us"
FREIGHT = {
    "slug": "freight-exception-management",
    "query": "freight exception management",
    "title": "Freight Exception Management: A Desk That Learns, With Costs",
    "h1": "Freight exception management you own",
    "desc": ("Freight exception management: every late or broken down load joined to its stops, carrier and past threads, and a named "
             "coordinator decides. One US design."),
    "lead": ("Freight exception management means catching a late, broken down or refused load, working out what it does to the next stops, "
             "and fixing it with the carrier, the appointments and the shipper before the first missed window. In the published design for a US "
             "third party logistics provider, an owned system joins the shipment, the live tracking, the appointment windows, the carrier's "
             "scorecard and contract, the claims record and the past threads where the same exception was worked into one argument, on hardware in "
             "the operator's own facility for about 606,000 US dollars over three years, and a named exception coordinator approves every carrier "
             "message, appointment change and shipper notice."),
    "designs": [CEX],
    "cost_stat": ("About $606K", "three year cost to own both tiers"),
    "eyebrow": "Freight exception management",
    "how_h2": "How an owned system works a freight exception",
    "how_intro": ("Today the exception desk works each exception by hand across the transportation management system, the tracking platform, "
                  "the scheduling tool and the email and chat threads, and what fixed the same exception last time sits in old threads and in the "
                  "heads of coordinators who move on. The published design follows six steps, from the systems already running to the decision a "
                  "named coordinator makes."),
    "ro_intro": ("A rented tool and an owned system can show the same late load. They differ in where the shippers' freight data and the threads "
                 "go, who the desk gets better for, and how the bill is built."),
    "money_intro": "The design prices both sides for three years, from public prices, dated and cited in its Appendix A.",
    "designs_intro": ("One published design for a third party logistics provider in the United States, described by class, with its object "
                      "model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it joins",
    "costs_intro": ("The cost lines from the design's Appendix A, in US dollars over three years. Lines the paper names and does not size are "
                    "named and left out of the totals."),
    "about": ["carrier exception handling", "third party logistics", "physical AI"],
    "build_html": (f'<p class="ans">Bring your exception desk, the systems it works in and its threads, and we design and build the owned system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/{COBUILD["supply chain and logistics"][0]}/">Build this with us</a>. '
                   f'Read the full design: <a href="{BASE}/{CEX}/">a self improving AI system for carrier exception handling in the United States</a>. '
                   f'Freight exception management runs on a <a href="{BASE}/physical-ai/">physical AI</a> system you own.</p>'),
    "build_md": (f"Bring your exception desk, the systems it works in and its threads, and we design and build the owned system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/{COBUILD['supply chain and logistics'][0]}/). "
                 f"Read the full design: [a self improving AI system for carrier exception handling in the United States]({BASE}/{CEX}/). "
                 f"Freight exception management runs on a [physical AI]({BASE}/physical-ai/) system you own."),
    "steps": [
        ("Read what the desk already runs.", "Seven read only systems of record and the working threads enter through one integration adapter "
         "family: the transportation management system, the carrier tracking and visibility platform, the appointment scheduling tool, the "
         "claims system, the carrier scorecards and contracts, the customer order feeds, and the email and chat threads where exceptions are "
         "worked. Every record is stamped with its provenance, its ordering and the shipper's data terms.", [CEX]),
        ("Put the freight on one object model.", "16 typed objects with 13 typed links, from the shipper, order, shipment, stop and appointment "
         "through the carrier, driver and tracking event to the exception, action, resolution, standing fix, claim and scorecard entry, each "
         "anchored in the system that owns it.", [CEX]),
        ("Read the threads no system reads.", "Qwen3.8 27B on one 48 GB card parses years of archived email and chat and the live threads, and "
         "Qwen3-Embedding 0.6B finds the past exception that matches this one, returning only what the asking coordinator could already open.", [CEX]),
        ("Draft the recovery.", "When a truck breaks down on a multi stop load at night, GLM 5.3 on the node in the operator's own facility drafts "
         "the triage, the cascade to the next stops, the carrier swap, the appointment changes and the shipper notice, each citing the records "
         "behind it.", [CEX]),
        ("Write one thing, behind an approval.", "The design writes one thing, the approved appointment change request into the scheduling tool, "
         "and nothing else anywhere. No inference call, retrieval or draft leaves the building; only approved carrier messages and shipper notices "
         "cross.", [CEX]),
        ("A named coordinator decides.", "The exception coordinator confirms the triage draft and approves the carrier message, the appointment "
         "change and the shipper notice, the operations manager approves each standing fix, and the approver is recorded on the action object. "
         "Every confirmed outcome becomes memory the next exception reads, measured against a baseline recorded before any draft reaches a "
         "coordinator.", [CEX]),
    ],
    "rent_own": [
        ("Where the freight data lives", "In the vendor's cloud",
         "In the operator's own facility: shipper and carrier data and the threads never leave its hardware"),
        ("Who the desk learns for", "The vendor's product, across every customer it serves",
         "You: every confirmed outcome becomes memory the next exception on your lanes reads"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the memory stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Node, card, support and power over three years, priced line by line in the design"),
    ],
    "money": [
        (CEX, "about 606,000 (577,000 to 665,000)", "about 644,000, US East", "about 1.71 million",
         "Owning costs about 94 percent of the deepest commitment (0.94) and about a third of on demand (0.35); renting is a price reference "
         "only, because every rented option would carry shippers' freight data and the threads out of the operator's facility"),
    ],
    "cards": {
        CEX: ("A third party logistics provider tracking tens of thousands of truckload and less than truckload shipments a month across hundreds of contracted carriers",
              "The shipment and its stops, live tracking, appointment windows, the carrier's scorecard and contract, the claims record and the past threads on the same exception, from seven read only systems of record and the working threads",
              "GLM 5.3 for triage, recovery and review drafting and the command center; Qwen3.8 27B parsing years of threads and notes; Qwen3-Embedding 0.6B for retrieval; nothing trained into weights",
              "One node of eight 141 GB HBM cards (1,128 GB) in the operator's own facility, holding 753 GB of FP8 weights; one 48 GB PCIe card for parsing and embedding; no edge tier and no cameras",
              "About 606,000 to own both tiers (577,000 to 665,000), against about 644,000 to rent",
              "The exception coordinator confirms every triage and approves every carrier message, appointment change and shipper notice; the operations manager approves each standing fix"),
    },
    "costs": {
        CEX: ["One eight card H200 node, as configured: 407,660",
              "Node support at 8 to 12 percent a year: 97,838 to 146,758, typical 122,298",
              "Node power, 630,720 kWh at the US average industrial or commercial price: 60,801 to 91,265",
              "One 48 GB L40S card: 7,569 to 12,999, typical 10,584",
              "Card support at 8 to 12 percent a year: 1,817 to 4,680, typical 3,175",
              "Card power, 14,717 kWh at the same two prices: 1,419 to 2,130",
              "Total: 577,104 to 665,491, typical 605,937",
              "Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 643,835; on demand: 1,712,326",
              "The host server for the card and the servers for the rest of the stack: named in the paper and not sized"],
    },
    "faq": [
        ("What is freight exception management?", None),
        ("Does the system change records in the transportation management system?",
         "No. In the published design the seven systems of record and the threads are read only, and the system writes one thing, the approved "
         "appointment change request into the scheduling tool. The exception coordinator approves every carrier message, appointment change and "
         "shipper notice before it leaves."),
        ("What does it cost to own?",
         "About 606,000 US dollars over three years for the node, the card, support and power (577,000 to 665,000), against about 644,000 on the "
         "deepest three year rented commitment, about 94 percent, and about 1.71 million on demand. Renting is a price reference only, because "
         "every rented option would carry shippers' freight data and the threads out of the operator's facility."),
    ],
}

ISR = "in-situ-recovery-uranium-us"
MINE = {
    "slug": "mining-cybersecurity",
    "query": "mining cybersecurity",
    "title": "Mining Cybersecurity: An Owned Mine AI That Remembers, With Costs",
    "h1": "Mining cybersecurity you own",
    "desc": ("Mining cybersecurity: one object model of the mine on its own hardware, read only, updates carried in, a named engineer "
             "approving. One US design."),
    "lead": ("Mining cybersecurity means keeping a mine's instruments, records and decisions in the mine's own hands, because after an "
             "attack a backup brings the software back, not what the mine learned. In the published design for a US mine, an owned system keeps "
             "every instrument, reading, trigger and response on one object model on the mine's own hardware, reads eight systems of record without "
             "ever writing into them, takes every update through an offline registry, keeps every confirmed pattern as memory, and a named engineer "
             "approves every response. In the published design for a US in situ recovery uranium mine, one living model over eight systems of "
             "record runs the wellfields and holds every outside command at the two doors the mine already uses until it passes three checks, "
             "with every attempt written to a record that survives a restore."),
    "designs": [TSF, ISR],
    "cost_stat": ("About $74K to $456K", "three year cost to own the GPUs"),
    "eyebrow": "Mining cybersecurity",
    "how_h2": "How an owned system keeps a mine's map inside the mine",
    "how_intro": "The two published designs follow the same six steps, from the systems the mine already runs to the change a named person approves.",
    "ro_intro": ("A rented service and an owned system can draw the same trend. They differ in where the mine's map and memory live, how "
                 "the system reaches the site, and how the bill is built."),
    "money_intro": "The design prices both sides for three years, from public prices, dated and cited in its Appendix A.",
    "designs_intro": ("Two published designs in the United States, one for a tailings storage facility and one for an in situ recovery uranium "
                      "mine, each described by class, with its object model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it keeps",
    "costs_intro": TAIL["costs_intro"],
    "about": ["mining", "OT security", "physical AI"],
    "build_html": (f'<p class="ans">Bring your instruments, control systems and the records behind them and we design and build the owned system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/mining/">Build this with us</a>. '
                   f'Watch the problem: <a href="{BASE}/blog/uranium-mine-cyberattack-backups-not-enough/">uranium mine cyberattack, why backups are not enough</a>. '
                   f'Related pages: <a href="{BASE}/isr-uranium-mining/">ISR uranium mining on AI you own</a>, '
                   f'<a href="{BASE}/critical-minerals-ai/">AI in mining for US critical minerals</a>, '
                   f'<a href="{BASE}/tailings-monitoring/">tailings monitoring you own</a>, '
                   f'<a href="{BASE}/critical-infrastructure-cybersecurity/">critical infrastructure cybersecurity you own</a> and '
                   f'<a href="{BASE}/ot-incident-response/">OT incident response you own</a>. '
                   f'Mining cybersecurity runs on a <a href="{BASE}/physical-ai/">physical AI</a> system you own.</p>'),
    "build_md": (f"Bring your instruments, control systems and the records behind them and we design and build the owned system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/mining/). "
                 f"Watch the problem: [uranium mine cyberattack, why backups are not enough]({BASE}/blog/uranium-mine-cyberattack-backups-not-enough/). "
                 f"Related pages: [ISR uranium mining on AI you own]({BASE}/isr-uranium-mining/), "
                 f"[AI in mining for US critical minerals]({BASE}/critical-minerals-ai/), "
                 f"[tailings monitoring you own]({BASE}/tailings-monitoring/), "
                 f"[critical infrastructure cybersecurity you own]({BASE}/critical-infrastructure-cybersecurity/) and "
                 f"[OT incident response you own]({BASE}/ot-incident-response/). "
                 f"Mining cybersecurity runs on a [physical AI]({BASE}/physical-ai/) system you own."),
    "steps": [
        ("Read, never write.", "Eight systems of record are read only through two adapter families that record every source's provenance "
         "class and read direction: the instrumentation data logger network and its historian, the satellite radar reports, the inspection app, "
         "the trigger action response plan, the engineer of record's reports and drawings, the deposition and raise plans, the water balance "
         "model and the regulator's correspondence. The platform never writes into a system of record. The uranium design reads its eight "
         "systems read only, from the plant and wellfield control system and the historian to the remote access logs nobody read before, and "
         "never writes toward a controller or a setpoint.", [TSF, ISR]),
        ("One map of the mine, kept inside it.", "15 typed objects with 12 typed links, from the embankment section, raise and instrument through "
         "the reading, trigger level and trigger to the pattern draft, response draft and regulator submission, so every instrument and every "
         "reading has one place on one object model. Every model runs on the owner's own hardware on site, and no third party model service is "
         "called. The uranium design keeps 16 typed objects with 14 typed links, from the wellfield, header house and well to the controller, "
         "remote session and command attempt, on two 80 GB class GPUs in the plant equipment room.", [TSF, ISR]),
        ("One way out, credentials kept on site.", "If the site segregates its logger network, a hardware data diode is the drop in that keeps "
         "it that way, and identity is served on site, so credentials never leave the operation. In the uranium design updates arrive one way "
         "through a hardware data diode and nothing crosses outward.", [TSF, ISR]),
        ("Updates carried in, never pulled.", "Every artifact and model update arrives through an air gapped registry installed offline, so the "
         "update path crosses no external boundary; when the update path fails, the running versions continue until an update can be carried in. "
         "Edge units at the logger network keep screening readings against the local model when the link to the server room fails. In the "
         "uranium design an offline registry holds every image on site, so the system runs on what it has while the update path is mended.", [TSF, ISR]),
        ("Keep the alarm path, remember every pattern.", "The existing trigger action response plan alarm path keeps firing untouched. Every "
         "confirmed pattern and its outcome is kept as memory the next trigger is read against, so what the engineers learned stays with the "
         "mine and the next reading that does not fit is read against all of it. In the uranium design every command attempt, passed or refused, "
         "is written to a write-once record that survives a restore and is the first screen after one.", [TSF, ISR]),
        ("A named engineer approves every change.", "The single write path into the systems of record is a named person approving a draft: the "
         "tailings engineer confirms every pattern draft, the responsible tailings facility engineer approves every response draft, and the "
         "engineer of record approves every regulator submission. In the uranium design every outside command is held at the two doors the "
         "mine already uses until it passes three checks, the shift operator approves held commands, and the gate runs watch only for ninety "
         "days and fails closed with a manual override.", [TSF, ISR]),
    ],
    "rent_own": [
        ("Where the mine's map lives", "In the vendor's cloud",
         "On the owner's own hardware on site: instrument, survey and inspection data never leave it, and identity is served on site"),
        ("How the system reaches the site", "Whatever connection the service needs",
         "Read only toward every system of record, a hardware data diode if the logger network is segregated, and updates carried in through an offline registry"),
        ("Who the memory belongs to", "The vendor's product, across every customer it serves",
         "The mine: every confirmed pattern and its outcome is kept on the mine's own hardware"),
        ("Cost basis", "Paid for as long as you use it",
         "Node, support and power over three years, priced line by line in the design"),
    ],
    "money": TAIL["money"] + [
        (ISR, "about 73,800 (70,500 to 78,500)", "about 136,000, US East", "about 361,600",
         "Owning the two cards costs a little over half of the deepest commitment (0.54) and about a fifth of on demand (0.20); every rented option would put the historian, the access logs and the command record outside the plant network"),
    ],
    "cards": {
        TSF: CICS["cards"][TSF],
        ISR: ("An in situ recovery uranium mine with one process plant, five header houses and 58 people",
              "What normal looked like, which door was used, which command did not fit and who was logged in, from eight systems of record read only, with every outside command held at the two doors until it passes three checks",
              "gpt-oss-120b as the work surface; Chronos-2 forecasting flow balance and pump drift; nomic-embed-text-v2-moe for retrieval; nothing trained",
              "One node of two 80 GB HBM class GPUs in the plant equipment room; no edge tier; updates in through a one-way diode",
              "About 73,800 to own (70,500 to 78,500), against about 136,000 to rent",
              "The shift operator approves held commands; watch only for ninety days before enforcing; the gate fails closed with a manual override"),
    },
    "costs": {**TAIL["costs"],
              ISR: ["Two H100 80 GB PCIe cards at the published reseller price: 54,591",
                    "Support at 8 to 12 percent a year: 13,102 to 19,653, typical 16,377",
                    "Power, 29,434 kWh at the US average industrial or commercial price: 2,837 to 4,259",
                    "Total: 70,530 to 78,503, typical 73,805",
                    "Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 135,966; on demand: 361,613",
                    "The host server, the data diode, the time card grandmaster, the enclosure and UPS: named in the paper and not sized"]},
    "faq": [
        ("What does mining cybersecurity take?", None),
        ("Does an owned AI write into the mine's systems?",
         "Not in the published design. The platform reads eight systems of record and never writes into them, the existing trigger action "
         "response plan alarm path keeps firing untouched, and the single write path is a named person approving a draft."),
        ("Why is a backup not enough?",
         "A backup brings the software back, not what the mine learned. In the published design every confirmed pattern and its outcome is kept "
         "as memory on the mine's own hardware, and the next trigger is read against it."),
        ("What does it cost to own?", TAIL["faq"][1][1] + " For the uranium design, owning the two GPUs costs about 73,800 US dollars "
         "(70,500 to 78,500) against about 136,000 on the deepest rented commitment, a little over half, and about a fifth of the 361,600 on demand."),
    ],
}

# ep81 (19 Dec 2026), three approved moves: /it-ot-segmentation/ from the water utility and OT security designs, /critical-minerals-ai/
# hub over the three US mining designs (roof and rib control gets its fuller story here), /isr-uranium-mining/ from the uranium design.
ITOT = {
    "slug": "it-ot-segmentation",
    "query": "it ot segmentation",
    "title": "IT OT Segmentation: Proving the Plant Was Untouched, With Costs",
    "h1": "IT OT segmentation you own",
    "desc": ("IT OT segmentation proving the plant was untouched: one way out of the control network, one object model, a named "
             "operator signing off. Three US designs."),
    "lead": ("IT OT segmentation keeps the office network and the plant controls apart, so an outage or an intruder on the office side cannot "
             "reach a pump, a valve or a relay, and the utility can prove afterwards that the plant was untouched. In the three published designs, "
             "two US water utilities (one also running wastewater and gas) and a US electric utility, an owned system reads the control network only one way, holds no credentials and no "
             "write path inside it, keeps every alarm, device and alert on one object model as it happens, and a named operator or analyst signs off."),
    "designs": [WAT, GCW, WGC],
    "cost_stat": ("$59K to $510K", "three year cost to own"),
    "eyebrow": "IT OT segmentation",
    "how_h2": "How an owned system keeps the proof that the plant was untouched",
    "how_intro": ("When the office network goes down, the records that would prove the plant was untouched sit in separate systems and are lined "
                  "up by hand after the fact. The three published designs keep that proof written as it happens, in six steps."),
    "ro_intro": ("A rented tool and an owned system can draw the same network map. They differ in where the proof lives, how the system "
                 "reaches the control network, and how the bill is built."),
    "money_intro": "The designs price both sides for three years, from public prices, dated and cited in each paper's Appendix A.",
    "designs_intro": ("Three published designs in the United States, a municipal water utility, a municipal utility running water, "
                      "wastewater and gas, and an electric utility with more than 80 substations, each described by class, with its object model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it keeps",
    "costs_intro": CICS["costs_intro"],
    "about": ["OT network segmentation", "OT security", "industrial AI"],
    "build_html": (f'<p class="ans">Bring your control network, the systems behind it and the person who signs off, and we design and build the owned system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/{COBUILD["energy and utilities"][0]}/">Build this with us</a>. '
                   f'Watch the problem: <a href="{BASE}/blog/water-utility-cyber-outage-proving-plant-untouched/">a utility office outage and proving the plant was untouched</a>. '
                   f'Related pages: <a href="{BASE}/water-cybersecurity/">water cybersecurity you own</a>, '
                   f'<a href="{BASE}/scada-security/">SCADA security you own</a>, '
                   f'<a href="{BASE}/ot-incident-response/">OT incident response you own</a> and '
                   f'<a href="{BASE}/critical-infrastructure-cybersecurity/">critical infrastructure cybersecurity you own</a>. '
                   f'IT OT segmentation is one part of <a href="{BASE}/industrial-ai/">industrial AI</a>.</p>'
                   f'<p class="ans">Watch the simulation: <a href="{YT_WATER}">proving the plant was untouched after an office outage, simulated in Praxis</a>.</p>'),
    "build_md": (f"Bring your control network, the systems behind it and the person who signs off, and we design and build the owned system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/{COBUILD['energy and utilities'][0]}/). "
                 f"Watch the problem: [a utility office outage and proving the plant was untouched]({BASE}/blog/water-utility-cyber-outage-proving-plant-untouched/). "
                 f"Related pages: [water cybersecurity you own]({BASE}/water-cybersecurity/), "
                 f"[SCADA security you own]({BASE}/scada-security/), "
                 f"[OT incident response you own]({BASE}/ot-incident-response/) and "
                 f"[critical infrastructure cybersecurity you own]({BASE}/critical-infrastructure-cybersecurity/). "
                 f"IT OT segmentation is one part of [industrial AI]({BASE}/industrial-ai/)."
                 f"\n\nWatch the simulation: [proving the plant was untouched after an office outage, simulated in Praxis]({YT_WATER})."),
    "steps": [
        ("Keep the control network segregated.", "The water utility keeps its control network segregated from its enterprise systems, the "
         "direction state utility regulators have formalized in published cybersecurity baselines. The electric utility writes nothing into an "
         "electronic security perimeter, and any future write back is a separate perimeter change request, so the shape of the perimeter stays "
         "the operator's decision.", [WAT, GCW]),
        ("Cross the boundary once, one way.", "The water utility's historian is read only through a mirror in the demilitarized zone behind a "
         "hardware data diode, which makes the read a physical property of the link that cannot be misconfigured into a write; a feed held by "
         "firewall rules alone was set aside. At the electric utility every flow is a read out of a source, egress from each zone is a constrained "
         "broker conduit, and hardware data diodes carry it at the highest impact perimeters.", [WAT, GCW]),
        ("Hold no credentials inside.", "The platform holds no credentials in the control network and no write path toward any system of record, "
         "so segregation is a property of the architecture rather than of a firewall rule.", [WAT]),
        ("Write the proof as it happens.", "Every alarm tag is tied to the pump it measures, the station and pressure zone it serves and the open "
         "work on it, on one object model of 16 typed objects. At the electric utility every device on the control networks sits in one inventory, "
         "an alert closed as a false positive keeps its record, and captures and logs are held against a three year retention clock. The water, "
         "wastewater and gas design keeps every crossing of the office to plant line, every command at the three doors and every approval on a "
         "record at the plant that survives an office outage, and produces the board's plain report within one hour.", [WAT, GCW, WGC]),
        ("Fail in plain view.", "If the one way link fails, a 15 minute staleness alarm on the historian mirror puts the command center into an "
         "explicit degraded mode, and the raw alarm list stands alone throughout. The water, wastewater and gas design alarms on its own silent "
         "stop, and switched off, every plant runs as it does today.", [WAT, WGC]),
        ("A named person signs off.", "The operator on shift confirms each alarm context pack and the compliance manager approves the monthly "
         "permit report before any figure leaves the room. At the electric utility a named OT security analyst decides every triage, case and "
         "risk acceptance. At the water, wastewater and gas utility operators on duty approve every held command at the doors.", [WAT, GCW, WGC]),
    ],
    "rent_own": [
        ("Where the proof lives", "In the vendor's cloud",
         "Inside the utility's own server room or data center, on hardware it owns"),
        ("How the system reaches the plant", "Whatever connection the service needs",
         "One way out of the control network, through a hardware data diode or a one way conduit, with no credentials and no write path inside"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the record stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Server, support and power over three years, priced line by line in each design"),
    ],
    "money": [CICS["money"][0]] + [m for m in CIP["money"] if m[0] == GCW] + [WGC_MONEY],
    "cards": {WAT: CICS["cards"][WAT], GCW: CIP["cards"][GCW], WGC: WGC_CARD},
    "costs": {WAT: CICS["costs"][WAT], GCW: CIP["costs"][GCW], WGC: WGC_COSTS},
    "faq": [
        ("What does IT OT segmentation take?", None),
        ("Can an office network outage reach the plant through the owned system?",
         "Not in the published designs. The water utility's platform reads the control network only through a hardware data diode and holds no "
         "credentials and no write path inside it, and the electric utility's design writes nothing into an electronic security perimeter, with "
         "any future write back a separate perimeter change request. The water, wastewater and gas design never sits in the control loop and "
         "writes only shift log entries and work orders."),
        ("What does it cost to own?",
         "About 59,000 US dollars over three years for the water utility's server, two 48 GB cards, support and power (57,000 to 61,000), against "
         "about 104,000 to rent the same card class on the deepest three year commitment, and about 510,000 for the electric utility's reasoning "
         "node (426,000 to 600,000), about four fifths of the deepest rented commitment; the water, wastewater and gas design's two 80 GB cards "
         "cost about 73,800 (70,500 to 78,500), a little over half of renting two on the deepest commitment."),
    ],
}

ROOF = "roof-and-rib-control-us"
ISR_CARD = tuple(x.replace("one-way", "one way") for x in MINE["cards"][ISR])  # house prose on the two new mining pages
CMAI = {
    "slug": "critical-minerals-ai",
    "query": "ai in mining",
    "title": "AI in Mining for US Critical Minerals: Three Designs You Own",
    "h1": "AI in mining for US critical minerals",
    "desc": ("AI in mining for US critical minerals: an underground coal mine, a tailings facility and a uranium mine on owned hardware, "
             "with costs and approvers."),
    "lead": ("AI in mining for US critical minerals means joining the records a mine already keeps, examinations, instruments, wellfield flows "
             "and access logs, into one object model on hardware the mine owns, so a named foreman, engineer or operator decides with the whole "
             "picture in front of them. Three published designs for US mines show it end to end, an underground coal mine, a tailings storage "
             "facility and an in situ recovery uranium mine, each with its sources, models, three year cost and named approver."),
    "designs": [ROOF, TSF, ISR],
    "cost_stat": ("About $37K to $456K", "three year cost to own the GPUs"),
    "eyebrow": "AI in mining",
    "how_h2": "How AI in mining runs on the mine's own hardware",
    "how_intro": "The three published designs follow the same six steps, from the records the mine already keeps to the decision a named person makes.",
    "ro_intro": ("A rented service and an owned system can draw the same trend. They differ in where the mine's records and memory live, how "
                 "the system reaches the machines, and how the bill is built."),
    "designs_intro": ("Three published designs for mines in the United States, an underground coal mine, a tailings storage facility and an "
                      "in situ recovery uranium mine, each described by class, with its object model, model register and cost appendix free "
                      "to reuse under CC BY 4.0."),
    "cards_head": "What it answers",
    "costs_intro": CICS["costs_intro"],
    "about": ["critical minerals", "mining", "physical AI"],
    "extra": ("roof-and-rib-control", "Roof and rib control at an underground coal mine", [
        "At an underground bituminous coal mine with one portal, three continuous miner sections, about 210 people on three shifts and nine "
        "certified examiners, the question before every advance is whether each hazard an examiner found in that working place has been scaled, "
        "supported or dangered off, and by whom. The answer sits in the examination books, the machine data feeds, the roof control plan and the "
        "weekly survey.",
        "The design joins them into one record and raises an advisory hold on the section and mine foremen's screens the moment a continuous "
        "miner begins a cut under an open hazard. The hold rule is a lookup with no model call in its path, holds run in shadow against a false "
        "hold budget before anyone trusts them, the paper examination book stays the record, and switched off, the mine runs exactly as it does today.",
        "It answers to the federal examination rules, 30 CFR 75.360 among them, district approval of the roof control plan and state mine safety "
        "oversight. Owning the one 80 GB card that runs it costs about 36,900 US dollars over three years, a little over half of the deepest rented "
        "commitment."]),
    "build_html": (f'<p class="ans">Bring your mine, the records it already keeps and the person who approves, and we design and build the owned system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/mining/">Build this with us</a>. '
                   f'Related pages: <a href="{BASE}/isr-uranium-mining/">ISR uranium mining on AI you own</a>, '
                   f'<a href="{BASE}/mining-cybersecurity/">mining cybersecurity you own</a> and '
                   f'<a href="{BASE}/tailings-monitoring/">tailings monitoring you own</a>. '
                   f'AI in mining runs on a <a href="{BASE}/physical-ai/">physical AI</a> system you own.</p>'),
    "build_md": (f"Bring your mine, the records it already keeps and the person who approves, and we design and build the owned system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/mining/). "
                 f"Related pages: [ISR uranium mining on AI you own]({BASE}/isr-uranium-mining/), "
                 f"[mining cybersecurity you own]({BASE}/mining-cybersecurity/) and "
                 f"[tailings monitoring you own]({BASE}/tailings-monitoring/). "
                 f"AI in mining runs on a [physical AI]({BASE}/physical-ai/) system you own."),
    "steps": [
        ("Read what the mine already keeps.", "The coal mine reads its sources in place, the mine monitoring system, the machine data feeds from "
         "three continuous miners and three roof bolters, the examination books, the roof control plan, the weekly survey, the maintenance system "
         "and the shift reports, with no camera or new sensor underground. The tailings design reads eight systems of record, from the logger "
         "network to the regulator's correspondence, and the uranium design reads eight, from the plant and wellfield control system and the "
         "historian to the remote access logs nobody read before. Every source is read only.", [ROOF, TSF, ISR]),
        ("One object model per mine.", "16 typed objects at the coal mine, from the working place and examination to the roof hazard, continuous "
         "miner and roof bolter; 15 at the tailings facility, from the embankment section and instrument to the trigger and response draft; 16 at "
         "the uranium mine, from the wellfield, header house and well to the controller, remote session and command attempt.", [ROOF, TSF, ISR]),
        ("Models on the mine's own hardware.", "gpt-oss-120b, an open weight model of United States origin, is the work surface in all three. The "
         "coal mine parses its scanned examination books with Granite Docling V2 500M, the tailings facility screens readings with Granite Tiny Time "
         "Mixers and trends them with Chronos-2, and the uranium mine forecasts flow balance and pump drift with Chronos-2. Nothing is trained into "
         "weights.", [ROOF, TSF, ISR]),
        ("Advise beside the path the mine trusts.", "At the coal mine a hold is advisory on the foremen's screens, never in a machine's control "
         "path. At the tailings facility the existing trigger alarm path keeps firing untouched. At the uranium mine every outside command is held "
         "at the two doors the operation already uses until it passes three checks.", [ROOF, TSF, ISR]),
        ("Remember what the mine learned.", "Every confirmed tailings pattern and its outcome is kept as memory the next trigger is read against; "
         "every uranium command attempt, passed or refused, is written to a record that survives a restore; at the coal mine a stopped model is "
         "itself an alarm.", [ROOF, TSF, ISR]),
        ("A named person decides.", "The section foreman releases a hold with a reason, the mine foreman approves a dangered off advance, and a "
         "roof control plan provision changes only through the safety director and the district. The tailings engineer, the responsible tailings "
         "facility engineer and the engineer of record approve every pattern, response and regulator submission. The shift operator approves held "
         "uranium commands and the radiation safety officer owns the excursion watch.", [ROOF, TSF, ISR]),
    ],
    "rent_own": [
        ("Where the mine's records live", "In the vendor's cloud",
         "On the mine's own hardware, at the mine office, in the plant equipment room or in the site server room; the records never leave it"),
        ("How the system reaches the machines", "Whatever connection the service needs",
         "Read only toward every system of record, never in a machine's control path, never toward a controller or a setpoint"),
        ("Who the memory belongs to", "The vendor's product, across every customer it serves",
         "The mine: every confirmation, release and attempt is kept on its own hardware"),
        ("Cost basis", "Paid for as long as you use it",
         "GPUs, support and power over three years, priced line by line in each design"),
    ],
    "money": [
        (ROOF, "about 36,900 (35,300 to 39,300)", "about 68,000, US East", "about 180,800",
         "Owning the card costs a little over half of the deepest commitment (0.54) and about a fifth of on demand (0.20); the rented instance includes a host server the owned line leaves out"),
    ] + TAIL["money"] + [m for m in MINE["money"] if m[0] == ISR],
    "cards": {
        ROOF: ("An underground bituminous coal mine with one portal, three continuous miner sections and about 210 people",
               "Whether every hazard a certified examiner found in a working place has been scaled, supported or dangered off, and by whom, before a machine advances, from sources read in place",
               "gpt-oss-120b as the work surface; Granite Docling V2 500M parsing the scanned books and plan revisions; the hold rule is a lookup with no model call; nothing trained",
               "One 80 GB HBM class GPU on one server at the mine office; a second 80 GB card is the concurrency path; nothing placed underground",
               "About 36,900 to own (35,300 to 39,300), against about 68,000 to rent",
               "The section foreman releases a hold with a reason; the mine foreman approves a dangered off advance; a plan provision changes only through the safety director and the district"),
        TSF: TAIL["cards"][TSF],
        ISR: ISR_CARD,
    },
    "costs": {
        ROOF: ["One H100 80 GB PCIe card at the published reseller price: 27,295",
               "Support at 8 to 12 percent a year: 6,551 to 9,826, typical 8,189",
               "Power, 14,717 kWh at the US average industrial or commercial price: 1,419 to 2,130",
               "Total: 35,265 to 39,251, typical 36,903",
               "Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 67,983; on demand: 180,806",
               "The host server, the time card grandmaster, the rugged enclosure and UPS, and the examiner entry devices and section screens: named in the paper and not sized"],
        TSF: TAIL["costs"][TSF],
        ISR: MINE["costs"][ISR],
    },
    "faq": [
        ("What is AI in mining?", None),
        ("Does mining AI act on the machines?",
         "Not in the published designs. At the coal mine a hold is advisory on the foremen's screens, never in a machine's control path; the "
         "tailings design never writes into a system of record and its alarm path keeps firing untouched; the uranium design never writes toward "
         "a controller or a setpoint."),
        ("What does it cost to own?",
         "Owning the one GPU at the coal mine costs about 36,900 US dollars over three years against about 68,000 rented on the deepest "
         "commitment; the two GPUs at the uranium mine about 73,800 against about 136,000; and the tailings reasoning node about 456,000 against "
         "about 544,000. Renting is a price reference only, because every rented option would carry the mine's records off its own hardware."),
    ],
}

ISRP = {
    "slug": "isr-uranium-mining",
    "query": "isr uranium mining",
    "title": "ISR Uranium Mining: Wellfields on One Owned Model, With Costs",
    "h1": "ISR uranium mining on AI you own",
    "desc": ("ISR uranium mining: injection and recovery wells, header houses and pumps on one owned object model, read only, a named "
             "operator approving. One US design."),
    "lead": ("ISR uranium mining runs wellfields of injection and recovery wells through header houses and pumps, with a ring of groundwater "
             "monitoring wells around each wellfield, and the record of how they run is split across the control system, the historian, the "
             "wellfield records database and the shift log. In the published design for a US mine of this kind, an owned system joins eight "
             "systems of record into one object model on two GPUs in the plant equipment room, watches flow balance, pump drift and the monitoring "
             "well ring, holds every outside command at the two doors until it passes three checks, and the shift operator approves."),
    "designs": [ISR],
    "cost_stat": ("About $74K", "three year cost to own the two GPUs"),
    "eyebrow": "ISR uranium mining",
    "how_h2": "How the wellfields are watched, on one owned model",
    "how_intro": ("Today the control system holds the tags, alarms and setpoints, the historian the minute by minute flows and pressures, the "
                  "wellfield records database the monitoring well sampling and excursion status, and the shift log what the operators noticed, "
                  "each apart. The published design puts them on one model in six steps."),
    "ro_intro": ("A rented service and an owned system can draw the same flow balance. They differ in where the wellfield record lives, how "
                 "the system reaches the controllers, and how the bill is built."),
    "money_intro": TAIL["money_intro"],
    "designs_intro": ("One published design for an in situ recovery uranium mine in the United States, described by class, with its object "
                      "model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it watches",
    "costs_intro": TAIL["costs_intro"],
    "about": ["in situ recovery", "uranium mining", "physical AI"],
    "build_html": (f'<p class="ans">Bring your wellfields, the systems behind them and the people who approve, and we design and build the owned system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/mining/">Build this with us</a>. '
                   f'Watch the problem: <a href="{BASE}/blog/uranium-mine-cyberattack-backups-not-enough/">uranium mine cyberattack, why backups are not enough</a>. '
                   f'Related pages: <a href="{BASE}/mining-cybersecurity/">mining cybersecurity you own</a> and '
                   f'<a href="{BASE}/critical-minerals-ai/">AI in mining for US critical minerals</a>. '
                   f'ISR uranium mining runs on a <a href="{BASE}/physical-ai/">physical AI</a> system you own.</p>'),
    "build_md": (f"Bring your wellfields, the systems behind them and the people who approve, and we design and build the owned system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/mining/). "
                 f"Watch the problem: [uranium mine cyberattack, why backups are not enough]({BASE}/blog/uranium-mine-cyberattack-backups-not-enough/). "
                 f"Related pages: [mining cybersecurity you own]({BASE}/mining-cybersecurity/) and "
                 f"[AI in mining for US critical minerals]({BASE}/critical-minerals-ai/). "
                 f"ISR uranium mining runs on a [physical AI]({BASE}/physical-ai/) system you own."),
    "steps": [
        ("Read the eight systems the mine already runs.", "The plant and wellfield control system, the header house and plant controllers, the "
         "data historian, the wellfield records database, the remote access logs, the maintenance system, the operator shift log and the asset "
         "and account register spreadsheet are all read only; no camera and no new sensor is added.", [ISR]),
        ("One object model of the wellfield.", "16 typed objects with 14 typed links, from the wellfield, header house, injection or recovery "
         "well, monitoring well, pump, controller and setpoint to the remote session and command attempt, so one query reaches from a refused "
         "command back to the excursion status of the monitoring well ring around its wellfield.", [ISR]),
        ("Watch flow balance, pump drift and the ring.", "Chronos-2 forecasts flow balance, pump drift and column pressure drop over the "
         "historian's minute record with no training run, the shift operator gets a morning brief, and the radiation safety officer owns the "
         "excursion watch.", [ISR]),
        ("Hold every outside command at the two doors.", "Every outside command is held at the two doors the operation already uses until it "
         "passes three checks; the gate runs watch only for ninety days before enforcing and fails closed with a manual override a named person "
         "performs at the plant.", [ISR]),
        ("Keep every attempt through a restore.", "Every command attempt, passed or refused, is written to a write once record that survives a "
         "restore and is the first screen after one. The platform writes only shift log entries, work orders and that record, never toward a "
         "controller or a setpoint.", [ISR]),
        ("Named people approve.", "The shift operator approves held commands and header house restarts, the plant superintendent and the "
         "wellfield manager approve logic downloads and setpoint moves outside their bands, and the general manager approves reopening a closed "
         "vendor account.", [ISR]),
    ],
    "rent_own": [
        ("Where the wellfield record lives", "In the vendor's cloud",
         "On two GPUs in the plant equipment room, inside the plant network, with no internet dependence"),
        ("How the system reaches the controllers", "Whatever connection the service needs",
         "Read only, never toward a controller or a setpoint; updates arrive one way through a hardware data diode"),
        ("Who the memory belongs to", "The vendor's product, across every customer it serves",
         "The mine: every attempt and every approval stays on its own hardware"),
        ("Cost basis", "Paid for as long as you use it",
         "Two cards, support and power over three years, priced line by line in the design"),
    ],
    "money": [m for m in MINE["money"] if m[0] == ISR],
    "cards": {ISR: ISR_CARD},
    "costs": {ISR: MINE["costs"][ISR]},
    "faq": [
        ("How is an ISR uranium wellfield watched?", None),
        ("Does the system write to the wellfield controllers?",
         "No. In the published design the platform never writes toward a controller or a setpoint; it writes only shift log entries, work "
         "orders in the maintenance system and the write once record, and every outside command waits at the two doors for three checks."),
        ("What does it cost to own?",
         "About 73,800 US dollars over three years for the two 80 GB cards, support and power (70,500 to 78,500), against about 136,000 on the "
         "deepest rented commitment, a little over half, and about 361,600 on demand. The host server is not in the owned line."),
    ],
}

# ep83 (rd_moves 2c3f36d3): "intermodal dwell time", "rail dwell time port", "on dock rail". Built from the port-digital-twin-us
# At a glance and object model plus one cited public figure: PMSA, San Pedro Bay Ports Container Dwell Times for September 2026,
# released 15 Oct 2026 (rail dwell 7.19 days, up from 6.75 in August; local truck dwell 3.18 days, up from 2.95). The design names no
# rail source, so the page says a rail feed would join the backbone as one more source, as build work. Revert: drop DWELL and its registry line.
PMSA_URL = "https://www.pmsaship.com/maritime-insights-blog/san-pedro-bay-ports-container-dwell-times-for-september-2026"
DWELL = {
    "slug": "intermodal-dwell-time",
    "query": "intermodal dwell time",
    "title": "Intermodal Dwell Time: Rail and Truck at the Port, on a Twin",
    "h1": "Intermodal dwell time at the port, on a twin you own",
    "desc": ("Intermodal dwell time: rail dwell ran 7.19 days against 3.18 for truck at San Pedro Bay in September 2026. Count it on a port "
             "twin you own."),
    "lead": ("Intermodal dwell time is how long a container waits at the port before it leaves by rail or by truck. At the San Pedro Bay port "
             "complex in Southern California, rail dwell averaged 7.19 days in September 2026 against 3.18 days for local truck dwell, by the "
             "Pacific Merchant Shipping Association's count. The records that explain a wait, vessel calls, terminal assignments, gate in and "
             "out times and cargo movement messages, already sit in the port's own systems, held apart. An owned port twin puts them on one "
             "object model on the virtual machines the port already runs, never writes back, and leaves every decision to the people who make "
             "it today."),
    "designs": [PDT],
    "cost_stat": ("No hardware", "runs on the port's existing virtual machines"),
    "eyebrow": "Intermodal dwell time",
    "how_h2": "How a port twin puts dwell on one record",
    "how_intro": ("The published design follows six steps, from the movement records the port already holds to the decision a named person "
                  "makes in their own system."),
    "ro_intro": PORT["ro_intro"],
    "money_intro": PDT_ONLY["money_intro"],
    "designs_intro": PDT_ONLY["designs_intro"],
    "cards_head": "What it joins",
    "costs_intro": PORT["costs_intro"],
    "about": ["rail dwell time", "on dock rail", "maritime ports", "port digital twin"],
    "extra": ("rail", "Rail dwell against truck dwell", [
        "In September 2026 rail dwell at the San Pedro Bay ports averaged 7.19 days, up from 6.75 days in August, and local truck dwell "
        "averaged 3.18 days, up from 2.95 days, in the Pacific Merchant Shipping Association's monthly count released on 15 October 2026. "
        "A container leaving by rail waited more than twice as long as one leaving by truck.",
        "A monthly average says how long boxes waited across the complex. Which berth, which vessel call and which terminal assignment each "
        "box waited behind sits in the records the port already holds: the Port Community System carries vessel calls, truck appointments, "
        "gate in and out times, terminal assignments and cargo movement messages, and the terminal and gate systems extend that movement "
        "detail.",
        "In the published design those records arrive as timestamped facts that are never edited, on a backbone the port owns where any "
        "record can be replayed, bound to one object model with the berth at its center. Whether a box leaves by on dock rail, near dock rail "
        "or truck, a rail interchange feed would join that backbone as one more source through the same adapter families; that is the build "
        "work we take on with you."]),
    "extra_src": (f'Source: Pacific Merchant Shipping Association, <a href="{PMSA_URL}">San Pedro Bay Ports Container Dwell Times for September 2026</a>, '
                  f'released 15 October 2026.',
                  f"Source: Pacific Merchant Shipping Association, [San Pedro Bay Ports Container Dwell Times for September 2026]({PMSA_URL}), "
                  f"released 15 October 2026."),
    # ep85 (rd_moves 80cd62ae): a section below the first screen, just above the ask, built only from the PMSA figures already cited
    # above and the port-digital-twin-us At a glance (sources, model, compute, who decides). The design names no rail source, so the rail
    # interchange feed stays build work. Revert: drop "pre_build" here; the key is absent on every other spec.
    "pre_build": ("ship-to-train", "From ship to train in 24 hours", [
        "A container that leaves the ship and is on a train within a day has to be seen as one record from the moment its vessel is called: "
        "which berth it lands at, which terminal it is assigned to and when it moves. In September 2026 a box leaving the San Pedro Bay ports "
        "by rail waited 7.19 days on average, against 3.18 days for one leaving by truck, in the count cited above.",
        "In the published port twin design the sources are already named: the Port Community System with vessel calls, truck appointments, "
        "gate in and out times, terminal assignments and cargo movement messages, the terminal and gate systems and an AIS "
        "feed. It runs one open weight model on virtual machines the port already operates, with no hardware to buy.",
        "What the twin adds is the join: every movement bound to its berth and vessel call as a timestamped fact that is never edited, so a "
        "late box shows what it waited behind. A rail interchange feed joins the same backbone as one more source, built with you. "
        "The twin shows; pilots, berth planners, engineers and finance staff decide in their own systems, and nothing writes back."]),
    "build_html": (f'<p class="ans">Bring your berths, terminals, gates and the rail interchange behind them and we design and build the twin with you, on your servers: '
                   f'<a href="{BASE}/co-build/{COBUILD["maritime and ports"][0]}/">Build this with us</a>. '
                   f'The full design: <a href="{BASE}/port-digital-twin/">a port digital twin you own</a>. '
                   f'A port twin runs on an <a href="{BASE}/ontologies/">ontology</a> of the port.</p>'),
    "build_md": (f"Bring your berths, terminals, gates and the rail interchange behind them and we design and build the twin with you, on your servers: "
                 f"[Build this with us]({BASE}/co-build/{COBUILD['maritime and ports'][0]}/). "
                 f"The full design: [a port digital twin you own]({BASE}/port-digital-twin/). "
                 f"A port twin runs on an [ontology]({BASE}/ontologies/) of the port."),
    "steps": [
        ("Read the movement records the port already holds.", "The Port Community System holds vessel calls, truck appointments, gate in and "
         "out times, terminal assignments and cargo movement messages; the terminal and gate systems and an AIS feed extend it, and nothing "
         "writes back.", [PDT]),
        ("Keep every movement as a fact.", "Vessel movements, truck movements and port community system messages land as timestamped facts that "
         "are never edited, on an open Kafka backbone the port owns, where any record can be replayed.", [PDT]),
        ("Bind movements to the berth.", "Thirteen typed objects with the berth as the focal object, so a query that starts at a berth reaches "
         "the vessel movements that touch it and the truck movements on the parcels around it.", [PDT]),
        ("Project over what tenants run.", "A landlord port does not own the terminal operating systems, gate systems or crane controllers its "
         "tenants run, so the twin replaces none of them and reads the movement records they share.", [PDT]),
        ("Publish services the port runs itself.", "Every required capability arrives as one of ten services and seven surfaces the port "
         "operates on its own, inside the continental United States.", [PDT]),
        ("People decide in their own systems.", "The twin shows; pilots, berth planners, engineers and finance staff decide in their own "
         "systems, and no system of record is replaced.", [PDT]),
    ],
    "rent_own": PORT["rent_own"],
    "money": [m for m in PORT["money"] if m[0] == PDT],
    "cards": {PDT: PORT["cards"][PDT]},
    "costs": {PDT: PORT["costs"][PDT]},
    "faq": [
        ("What is intermodal dwell time?", None),
        ("How long was rail dwell at the San Pedro Bay ports?",
         "7.19 days on average in September 2026, up from 6.75 days in August, against 3.18 days for local truck dwell, by the Pacific "
         "Merchant Shipping Association's count released on 15 October 2026."),
        ("What does a port twin cost?", PORT["faq"][1][1]),
    ],
}

# ep83 (rd_moves 1b756754, the US medical imaging design): "medical device cybersecurity" (Keyword Planner 100 to 1K a month, US, low
# competition). Built from hospital-imaging-defence-us only: the design covers the scanners, the picture archiving and communication
# system, the modality worklist and the scanner makers' remote service sessions from the provider's side, so the page says provider side
# and never premarket or manufacturer. Revert: drop MDC, its INTENT entry and its registry line.
HID = "hospital-imaging-defence-us"
MDC = {
    "slug": "medical-device-cybersecurity",
    "query": "medical device cybersecurity",
    "title": "Medical Device Cybersecurity: Imaging Scanners on AI You Own",
    "h1": "Medical device cybersecurity you own",
    "desc": ("Medical device cybersecurity for an imaging group: scanners, PACS and vendor sessions on one owned model, fault or attack in five "
             "minutes. One US design."),
    "lead": ("Medical device cybersecurity at a provider means knowing, under pressure, which scanners, worklists and studies an intruder touched, "
             "which centers can keep scanning safely, and whether a scanner that stops sending images is a fault or an attack. In the published design "
             "for a US outpatient imaging group, an owned system joins the nine systems the group already runs into one object model on its own server, "
             "reads scanner service logs and archive arrival feeds one way through a hardware data diode, answers fault or attack within five minutes, "
             "and holds every change to a scanner, a worklist, the interface server or an account until a named person says yes."),
    "designs": [HID],
    "cost_stat": ("About $54K", "three year cost to own the four GPUs"),
    "eyebrow": "Medical device cybersecurity",
    "how_h2": "How an owned system defends the scanners",
    "how_intro": ("Today the radiology information system holds the orders, the archive the images, the worklist server the queue for each scanner, "
                  "the interface server the doors to hospitals and referring practices, and each scanner maker its own remote service session, each apart. "
                  "The published design puts them on one model in six steps."),
    "ro_intro": ("A rented monitoring service and an owned system can raise the same alert. They differ in where the records that carry patient "
                 "identifiers go, how the system reaches the scanning network, and how the bill is built."),
    "money_intro": TAIL["money_intro"],
    "designs_intro": ("One published design for a physician owned outpatient imaging group in the United States, described by class, with its object "
                      "model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it answers",
    "costs_intro": CIP["costs_intro"],
    "about": ["medical device cybersecurity", "medical imaging", "physical AI"],
    "build_html": (f'<p class="ans">Bring your scanners, your PACS and the systems behind them, and we design and build the owned system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/healthcare/">Build this with us</a>. '
                   f'Watch the problem: <a href="{BASE}/blog/medical-imaging-cybersecurity-ai-driven-intrusions/">medical imaging cybersecurity when AI driven intrusions reach the imaging center</a>. '
                   f'Related pages: <a href="{BASE}/critical-infrastructure-cybersecurity/">critical infrastructure cybersecurity you own</a> and '
                   f'<a href="{BASE}/ot-incident-response/">OT incident response you own</a>. '
                   f'Medical device cybersecurity runs on a <a href="{BASE}/physical-ai/">physical AI</a> system you own.</p>'),
    "build_md": (f"Bring your scanners, your PACS and the systems behind them, and we design and build the owned system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/healthcare/). "
                 f"Watch the problem: [medical imaging cybersecurity when AI driven intrusions reach the imaging center]({BASE}/blog/medical-imaging-cybersecurity-ai-driven-intrusions/). "
                 f"Related pages: [critical infrastructure cybersecurity you own]({BASE}/critical-infrastructure-cybersecurity/) and "
                 f"[OT incident response you own]({BASE}/ot-incident-response/). "
                 f"Medical device cybersecurity runs on a [physical AI]({BASE}/physical-ai/) system you own."),
    "steps": [
        ("Read the nine systems the group already runs.", "The radiology information system, the picture archiving and communication system, the "
         "modality worklist server, the interface server, each scanner's own service logs, the remote service gateway, the firewall and directory, the "
         "reading tool vendor's cloud service and the spreadsheet register are all read through one integration adapter family; none is replaced and "
         "no camera or sensor is added.", [HID]),
        ("Keep the scanning path untouched.", "Scanner service logs and archive arrival feeds leave the scanning network one way through a hardware "
         "data diode, so the platform cannot sit in the image path and a fault in it cannot stop an exam.", [HID]),
        ("One object model of the estate.", "15 typed objects, from the imaging center, scanner and reading workstation through the order, study, "
         "report and worklist entry to the account, login, remote service session, software version register entry, interface exchange record and "
         "door request, so one query walks from a door, through an account, to a study.", [HID]),
        ("Tell a fault from an attack in five minutes.", "A deterministic correlation over the scanner service log, worklist freshness and image "
         "arrival answers whether a silent scanner is a fault or an attack, and gpt-oss-120b writes the plain narrative for the lead technologist.", [HID]),
        ("Hold every change at the doors.", "Every request that would change a scanner, a worklist, the interface server or an account is held "
         "until it is a known thing, an allowed move and a yes from a named person; the doors run watch only first, and enforcement at the firewall, "
         "the directory and the remote service gateway opens only on measured agreement and false hold rates.", [HID]),
        ("Report what crossed within the hour.", "Interface, gateway and login records replicate into the platform's own store, so the medical "
         "director and the compliance officer get a plain report of what crossed a cut door within one hour, even while that door is cut off.", [HID]),
    ],
    "rent_own": [
        ("Where the records with patient identifiers live", "In the vendor's cloud",
         "On the operator's own server in its main center machine room, inside its network"),
        ("How the system reaches the scanners", "Whatever connection the service needs",
         "Read only, with scanner logs and arrival feeds one way through a hardware data diode; never in the image path"),
        ("Who the memory belongs to", "The vendor's product, across every customer it serves",
         "The imaging group: every triage call, held request and approval stays on its own hardware"),
        ("Cost basis", "Paid for as long as you use it",
         "Four cards, support and power over three years, priced line by line in the design"),
    ],
    "money": [
        (HID, "about 53,700 (48,800 to 59,400)", "about 103,700, US East", "about 275,700",
         "Owning the four cards costs about half of the deepest commitment (0.52) and about a fifth of on demand (0.19); every rented option would put records that carry patient identifiers outside the operator's network"),
    ],
    "cards": {
        HID: ("A physician owned outpatient imaging group with about a dozen centers, more than a thousand exams a day and a six-person IT team",
              "Which scanners, worklists and studies a reached door touched, which centers can keep scanning, and whether a silent scanner is a fault or an attack within five minutes, from nine systems read only",
              "gpt-oss-120b as the work surface; nomic-embed-text-v2-moe for retrieval; United States origin weights, nothing trained",
              "One server with four 48 GB class GPUs (192 GB) in the main center machine room; no compute at the centers; scanner logs out one way through a hardware data diode",
              "About 53,700 to own (48,800 to 59,400), against about 103,700 to rent",
              "Center managers and lead technologists approve every held change; the medical director and the compliance officer get the one-hour report; watch only before enforcing"),
    },
    "costs": {
        HID: ["Four NVIDIA L40S 48 GB PCIe cards at the published reseller price: 34,780 to 37,400",
              "Support at 8 to 12 percent a year: 8,347 to 13,464, typical 10,434",
              "Power, 58,867 kWh at the US average industrial or commercial price: 5,675 to 8,518",
              "Host server, the hardware data diode and the rest of the stack: named in the design, not sized, left out of the totals"],
    },
    "faq": [
        ("What is medical device cybersecurity for an imaging center?", None),
        ("Does the system sit in the image path or write to the scanners?",
         "No. In the published design scanner service logs and archive arrival feeds leave the scanning network one way through a hardware data "
         "diode, every source is read only, and the one write path is direct enforcement at the firewall, the directory and the remote service "
         "gateway after the watch period, for changes a named person approved."),
        ("What does it cost to own?",
         "About 53,700 US dollars over three years for the four 48 GB cards, support and power (48,800 to 59,400), against about 103,700 on the "
         "deepest rented commitment, about half, and about 275,700 on demand. The host server is not in the owned line."),
    ],
}


# ep85 (rd_moves b108fd80): "operational intelligence software" (Keyword Planner US, read 23 Dec 2026: operational intelligence software
# 10 to 100 a month, operational intelligence platform 10 to 100, industrial operational intelligence 10 to 100, operational intelligence
# 100 to 1K). A program view across four published US designs, a port twin, a passing ship watch, a water and gas utility and a freight
# railroad's bearing watch; every card, cost line and money row is reused from the specs above (already number checked). Owned keyword
# served: industrial AI. Revert: drop OI, its INTENT entry and its registry line.
OI = {
    "slug": "operational-intelligence-software",
    "query": "operational intelligence software",
    "title": "Operational Intelligence Software for Physical Operations",
    "h1": "Operational intelligence software for physical operations",
    "desc": ("Operational intelligence software watches an operator's sites as they run, with a named person approving. Four US designs "
             "with models and costs."),
    "lead": ("Operational intelligence software is one program that watches an operator's sites as they run, joins what each system already "
             "records into one picture, and decides with a named person approving. CodeNinja Atoms builds it on hardware the "
             "operator owns, and four published US designs, a port twin, a passing ship watch, a water and gas utility and a freight "
             "railroad's bearing watch, show the sources, models, compute, three year cost and approver for each."),
    "designs": [PDT, PVS, WGC, BRG],
    "cost_stat": ("No hardware to $75K", "three year cost to own"),
    "eyebrow": "Operational intelligence",
    "how_h2": "How one operational intelligence program runs across sites",
    "how_intro": ("Today each site is watched by its own systems, each apart: the port community system, the control systems at the plants, the "
                  "detectors on the line, the radio and the cameras at the wharf. People join the picture by hand when something goes wrong. "
                  "The four published designs follow the same six steps."),
    "ro_intro": ("A rented operational intelligence service and an owned program can draw the same dashboard. They differ in where the "
                 "records of every site go, who the memory belongs to, and how the bill is built."),
    "money_intro": ("The port twin buys no hardware, so its Appendix A prints no owned against rented comparison; the other three designs price "
                    "both sides for three years, from public prices, dated and cited in each paper's Appendix A."),
    "designs_intro": ("Four published designs in the United States, a landlord port authority's twin, a public river port's passing ship watch, "
                      "a municipal water, wastewater and gas utility and a regional freight railroad, each described by class, with its object "
                      "model, model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it watches",
    "costs_intro": ("The cost lines from each design's Appendix A, in US dollars over three years. Lines a paper does not size are named and "
                    "left out of the totals."),
    "about": ["operational intelligence platform", "industrial operational intelligence", "industrial AI"],
    "build_html": (f'<p class="ans">Bring your sites and the systems behind them, and we design and build the program with you, on your hardware: '
                   f'<a href="{BASE}/co-build/">Build this with us</a>. '
                   f'The single designs: <a href="{BASE}/port-digital-twin/">a port digital twin you own</a>, '
                   f'<a href="{BASE}/water-cybersecurity/">water cybersecurity you own</a> and '
                   f'<a href="{BASE}/hot-box-detector/">hot box detector readings, trended per axle</a>. '
                   f'Operational intelligence is one part of <a href="{BASE}/industrial-ai/">industrial AI</a>.</p>'),
    "build_md": (f"Bring your sites and the systems behind them, and we design and build the program with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/). "
                 f"The single designs: [a port digital twin you own]({BASE}/port-digital-twin/), "
                 f"[water cybersecurity you own]({BASE}/water-cybersecurity/) and "
                 f"[hot box detector readings, trended per axle]({BASE}/hot-box-detector/). "
                 f"Operational intelligence is one part of [industrial AI]({BASE}/industrial-ai/)."),
    "steps": [
        ("Read what each site already runs.", "Every source is read only. The port twin reads the Port Community System, the GIS estate, an AIS "
         "feed and the terminal and gate systems; the passing ship watch reads the port's own vessel traffic receivers, the berth management "
         "system, the marine radio and the wharf cameras; the utility reads its control systems, historian and logs plus passive taps; the "
         "railroad reads 47 existing wayside detectors one way over a hardware data diode.", [PDT, PVS, WGC, BRG]),
        ("One object model per operation.", "Each design binds its records to typed objects anchored in a system of record: 13 with the berth "
         "at the center for the twin, 15 with the wharf at the center for the passing ship watch, 16 from the plants to the board report for the "
         "utility, and 14 down to the individual bearing for the railroad.", [PDT, PVS, WGC, BRG]),
        ("Watch the operation as it runs.", "A passing ship alarm within ten seconds of the first sign; a warming bearing shown two detectors "
         "before the alarm line; every command at the utility's three doors held and the board's plain report within one hour of an office "
         "outage.", [PVS, BRG, WGC]),
        ("Run open weight models on owned hardware.", "gpt-oss-120b is the work surface on the port, utility and railroad servers, beside an "
         "embedding model for retrieval and Chronos-2 for the bearing trends; the port twin runs one embedding model on virtual machines the "
         "port already operates. Nothing is trained.", [PVS, WGC, BRG, PDT]),
        ("A named person approves.", "The deputy harbor master approves the outside calls, operators on duty approve held commands, a "
         "dispatcher approves every set out and slow order, and at the port twin pilots, berth planners, engineers and finance staff decide "
         "in their own systems.", [PVS, WGC, BRG, PDT]),
        ("Switched off, the sites run as today.", "Switched off, every plant runs as it does today, "
         "the detectors keep alarming, and nothing writes back into the port's systems of record.", [WGC, BRG, PDT]),
    ],
    "rent_own": [
        ("Where the records live", "In the vendor's cloud",
         "On the operator's own servers: the port's virtual machines, the water plant, the dispatch center, the port's own room"),
        ("Who the memory belongs to", "The vendor's product, across every customer it serves",
         "The operator: every approval and decision record stays on its own hardware"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the record stay"),
        ("Cost basis", "Paid for as long as you use it",
         "Cards, support and power over three years, priced line by line in each design, or no hardware at all for the port twin"),
    ],
    "money": [PORT["money"][0], PVS_MONEY, WGC_MONEY, [m for m in HOTBOX["money"] if m[0] == BRG][0]],
    "cards": {PDT: PORT["cards"][PDT], PVS: PVS_CARD, WGC: WGC_CARD, BRG: HOTBOX["cards"][BRG]},
    "costs": {PDT: PORT["costs"][PDT], PVS: PVS_COSTS, WGC: WGC_COSTS, BRG: HOTBOX["costs"][BRG]},
    "faq": [
        ("What is operational intelligence software?", None),
        ("Who decides in an owned operational intelligence program?",
         "A named person at each site. In the published designs the deputy harbor master approves the outside calls, operators on duty "
         "approve held commands at the utility, a dispatcher approves every set out and slow order, and at the port twin pilots, berth "
         "planners, engineers and finance staff decide in their own systems."),
        ("What does it cost to own?",
         "In the four published designs, from no hardware at all for the port twin, which runs on virtual machines the port already "
         "operates, to about 75,200 US dollars over three years for the passing ship watch's two 80 GB cards; the utility is about 73,800 and "
         "the railroad about 53,500, host servers excluded."),
    ],
}


# ep85 (rd_moves a6db3ada): hospital ransomware recovery (Keyword Planner US, 23 Dec 2026: hospital ransomware 100 to 1K, cyberattack
# hospital 100 to 1K, hospital downtime procedures 10 to 100; hospital cyberattack recovery and ransomware recovery hospital no data).
# Built from hospital-imaging-defence-us only: which scanners, worklists and studies a reached door touched, each center's safe to scan
# state, held changes approved by center managers and lead technologists, the one hour report. No vendor product and no hospital is
# named (the GPU line says 48 GB class). The approved title is 68 characters, over the 65 the build allows, so the <title> reads
# "Downtime Procedures, Clean Return" and the H1 keeps the approved words. Revert: drop HRR, its INTENT entry and its registry line.
HRR = {
    "slug": "hospital-ransomware-recovery",
    "query": "hospital ransomware",
    "title": "Hospital Ransomware Recovery: Downtime Procedures, Clean Return",
    "h1": "Hospital ransomware recovery: downtime procedures and a clean return",
    "desc": ("Hospital ransomware recovery: bring the clean machines back first, one named manager's approval at a time, while staff "
             "work on paper. One US design."),
    "lead": ("Recovering from hospital ransomware means bringing the clean machines back first, one named manager's approval at a time, "
             "while staff keep working on paper downtime procedures. CodeNinja Atoms builds the owned system that shows which machines are "
             "clean: in the published design for a US outpatient imaging group, one object model on the group's own server names the "
             "scanners, worklists and studies an intruder touched, so the untouched ones come back first."),
    "designs": [HID],
    "cost_stat": ("About $54K", "three year cost to own the four GPUs"),
    "eyebrow": "Hospital ransomware recovery",
    "how_h2": "How the clean machines come back first",
    "how_intro": ("Today, when an intruder reaches the network, staff switch to paper downtime procedures and the IT team works out by hand, "
                  "system by system, which machines are safe to bring back: the orders sit in the radiology information system, the images in "
                  "the archive, each scanner's queue in the worklist server, the doors to hospitals and referring practices in the interface "
                  "server, and each scanner maker's remote service session apart. The published design puts them on one model in six steps."),
    "ro_intro": MDC["ro_intro"],
    "money_intro": MDC["money_intro"],
    "designs_intro": MDC["designs_intro"],
    "cards_head": "What it answers",
    "costs_intro": MDC["costs_intro"],
    "about": ["hospital cyberattack recovery", "hospital downtime procedures", "physical AI"],
    "build_html": (f'<p class="ans">Bring your scanners, your archive and the systems behind them, and we design and build the owned system with you, on your hardware: '
                   f'<a href="{BASE}/co-build/healthcare/">Build this with us</a>. '
                   f'Watch the problem: <a href="{BASE}/blog/hospital-cybersecurity-back-on-paper-after-cyber-incident/">a hospital back on paper after a cyber incident</a>. '
                   f'Related page: <a href="{BASE}/medical-device-cybersecurity/">medical device cybersecurity you own</a>. '
                   f'Ransomware recovery runs on a <a href="{BASE}/physical-ai/">physical AI</a> system you own.</p>'),
    "build_md": (f"Bring your scanners, your archive and the systems behind them, and we design and build the owned system with you, on your hardware: "
                 f"[Build this with us]({BASE}/co-build/healthcare/). "
                 f"Watch the problem: [a hospital back on paper after a cyber incident]({BASE}/blog/hospital-cybersecurity-back-on-paper-after-cyber-incident/). "
                 f"Related page: [medical device cybersecurity you own]({BASE}/medical-device-cybersecurity/). "
                 f"Ransomware recovery runs on a [physical AI]({BASE}/physical-ai/) system you own."),
    "steps": [
        MDC["steps"][0],
        MDC["steps"][1],
        ("Name what the intruder touched.", "15 typed objects, from the imaging center and scanner through the order, study and worklist entry to "
         "the account, login, remote service session and interface exchange record, so one query walks from the reached door, through an "
         "account, to every scanner, worklist and study it touched. What it did not touch is the list that can come back first.", [HID]),
        ("Mark each center's state.", "Each imaging center carries one safe to scan state: open and scanning, open for urgent exams only, cut off "
         "from the archive, or closed for the day. A center cut off from the archive keeps scanning, and urgent reads are routed around it.", [HID]),
        ("Bring machines back one approval at a time.", "Every request that would change a scanner, a worklist, the interface server or an "
         "account is held until it is a known thing, an allowed move and a yes from a named person; center managers and lead technologists "
         "approve at the doors, so nothing returns on its own.", [HID]),
        ("Report what crossed within the hour.", "Interface, gateway and login records replicate into the platform's own store, so the medical "
         "director and the compliance officer get a plain report of what crossed a cut door within one hour, even while that door is cut off.", [HID]),
    ],
    "rent_own": MDC["rent_own"],
    "money": MDC["money"],
    "cards": {HID: MDC["cards"][HID]},
    "costs": {HID: ["Four 48 GB class GPU cards at the published reseller price: 34,780 to 37,400"] + MDC["costs"][HID][1:]},
    "faq": [
        ("What is hospital ransomware recovery?", None),
        ("What are downtime procedures?",
         "The paper forms and manual steps staff use to keep caring for patients while systems are off. In the published design the scanners "
         "keep scanning through a cut off: the platform never sits in the image path, and urgent reads are routed around a center cut off from "
         "the archive."),
        ("Who decides when a machine comes back?",
         "A named person. Every change to a scanner, a worklist, the interface server or an account is held until a center manager or lead "
         "technologist says yes, and the medical director and the compliance officer get the one hour report."),
        MDC["faq"][2],
    ],
}


# ep86 (24 Dec 2026, rd_moves 5b2d57fb): the Clean Return readiness offer (intent_registry.CLEAN_RETURN) sits just above the ask on
# both healthcare pages. Revert: drop these two lines.
MDC["offer"] = "CLEAN_RETURN"
HRR["offer"] = "CLEAN_RETURN"

# ep86 (24 Dec 2026, rd_moves c1926313, tool): the downtime readiness self check on /hospital-ransomware-recovery/, an optional "check"
# block placed after How. Eight yes or no questions; the result names which machines of the published design's object model the
# visitor could prove clean today (a machine is provable only when every question it rests on is yes), the return readiness lines, and
# the Build this with us ask. Plain HTML plus a short inline script: nothing leaves the browser; GA4 gets one event, check_complete, with
# the count of machines provable clean, in the try/catch pattern of exposure_check.py (exposure_check_done, e16a3f3).
# Revert: drop RC_CHECK, the "check" key on HRR and the check_html lines in build().
RC_CHECK = {
    "id": "downtime-readiness-check",
    "h2": "Downtime readiness self check",
    "intro": ("Eight yes or no questions for your IT lead and a center manager, about two minutes. The answer is which machines you could "
              "prove clean today, the first ones that would come back after a ransomware hit. Your answers never leave your browser."),
    # (key, question where yes is the ready answer, the gap in plain words when the answer is no or not sure)
    "questions": [
        ("devices", "Is every scanner and networked device on one current list, with its software version?",
         "No current device list: a machine nobody listed cannot be shown clean."),
        ("logins", "Is every login tied to one named person, staff or vendor, with no shared accounts?",
         "Logins are not tied to people: nobody can say who reached a machine."),
        ("vendors", "Is every scanner maker's remote service session logged, with who opened it and which device it reached?",
         "Vendor sessions are not logged per device: a vendor door could have reached any scanner."),
        ("orders", "Can you trace an order from the radiology information system, through the interface server, to the scanner that took it?",
         "Orders cannot be traced end to end: the interface server cannot be shown untouched."),
        ("backups", "Is there a backup of the image archive and the order system kept offline, where an intruder on your network could not reach it?",
         "No offline backup: the archive and the order system come back only as clean as the network."),
        ("approver", "Is one named person ready to say yes before each machine comes back after an incident?",
         "No named approver: machines come back on guesswork, or not at all."),
        ("paper", "Are paper downtime forms printed at every center, and do staff know where they are?",
         "No paper downtime forms at hand: care slows the moment the systems go off."),
        ("drill", "Has the team practiced bringing machines back after a cyber incident in the last twelve months?",
         "No drill this year: the first return would be the real one."),
    ],
    # (machine from the published design's object model, the question keys it rests on, what makes it provable)
    "machines": [
        ("Scanners", ["devices", "logins", "vendors"], "each one listed, with every login and vendor session that reached it on record"),
        ("Reading workstations", ["devices", "logins"], "each one listed, with every login on record"),
        ("Modality worklist server", ["devices", "orders"], "every order it queued traced to its scanner"),
        ("Interface server", ["orders", "logins"], "every exchange through it traced, and every login on record"),
        ("Image archive", ["backups", "logins"], "an offline copy to compare against, and every login on record"),
        ("Radiology information system", ["backups", "orders"], "an offline copy, and every order traced"),
    ],
    "ready": ["approver", "paper", "drill"],
}
HRR["check"] = RC_CHECK

INTENT = [PMS, CIP, FSMA, PORT, HOTBOX, TAIL, PIPE, CICS, WATER, SCADA, OTIR, FREIGHT, MINE, ITOT, CMAI, ISRP, DWELL, MDC, OI, HRR]
SLUGS = [s["slug"] for s in INTENT]
import intent_registry
import json
from exposure_check import CSS as XC_CSS  # the check reuses the exposure check's form and result styles (house design, no new look)
assert SLUGS == intent_registry.SLUGS, ("add the new intent page to tools/intent_registry.py", SLUGS, intent_registry.SLUGS)


def sources(f):
    """The text of a design's own files: At a glance, Appendix A, model register, README."""
    return " ".join((ROOT / f / p).read_text(encoding="utf-8") for p in ("paper/at_a_glance.md", "paper/appendix_a_cost.md", "register/models.csv", "README.md")
                    if (ROOT / f / p).exists())


def nums(s):
    return {n.replace(",", "") for n in re.findall(r"\d[\d,]*(?:\.\d+)?", s) if len(n.replace(",", "")) > 1 or n in "0123456789"}


def check_numbers(spec):
    """Every number written beside a design must appear in that design's own files (ratios and percentages included)."""
    bad = []
    for f in spec["designs"]:
        src = {n for n in nums(sources(f))}
        texts = list(spec["cards"][f]) + spec["costs"][f] + [" ".join(m[1:]) for m in spec["money"] if m[0] == f]
        for t in texts:
            for n in nums(t):
                if len(n) > 1 and n not in src and n.rstrip("0").rstrip(".") not in src:
                    bad.append((f, n, t[:60]))
    assert not bad, bad


def visible_dash_check(*texts):
    for t in texts:
        assert not re.search(r"—|–| - ", t), t[:120]


def build(spec, by, today):
    ds = [by[f] for f in spec["designs"]]
    check_numbers(spec)
    secs = Counter(d["sector"] for d in ds)
    countries = Counter(d["country"] for d in ds)
    short = lambda d: d["short"]
    a = lambda d: f'<a href="{d["url"]}">{E(short(d))}</a>'
    cite = lambda fs: " (" + ", ".join(a(by[f]) for f in fs) + ")"
    cite_md = lambda fs: " (" + ", ".join(f"[{short(by[f])}]({by[f]['url']})" for f in fs) + ")"
    cs, cl = spec["cost_stat"]
    lead = spec["lead"]
    pl = lambda n, w: w if n != 1 else w[:-1].replace("countrie", "country")
    g = lambda k, d: spec.get(k, d)  # page copy a spec may set; the defaults are the first page's own words
    gE = lambda k, d: E(spec[k]) if k in spec else d  # the same, escaped for HTML; defaults stay exactly as the first page wrote them
    stats = (f'<div class="stats"><span><b>{len(ds)}</b>{pl(len(ds), "worked designs")}</span><span><b>{len(secs)}</b>{pl(len(secs), "sectors")}</span>'
             f'<span><b>{len(countries)}</b>{pl(len(countries), "countries")}</span><span><b>{E(cs)}</b>{E(cl)}</span></div>')
    steps = '<ol class="ans">' + "".join(f"<li><b>{E(h)}</b> {E(t)}{cite(fs)}</li>" for h, t, fs in spec["steps"]) + "</ol>"
    ro = table(["", "Rented SaaS tool", "Owned system"], [[f"<strong>{E(x)}</strong>", E(y), E(z)] for x, y, z in spec["rent_own"]])
    money = table(["Design", "Own, three years (USD)", "Rent, deepest three year commitment", "Rent, on demand", "What the arithmetic supports"],
                  [[a(by[f]), E(o), E(r), E(od), E(w)] for f, o, r, od, w in spec["money"]])
    ch = g("cards_head", "What it predicts")
    cards = table(["Design", "Operation", "Country", ch, "Models", "Compute", "Three year cost (USD)", "Who approves"],
                  [[a(by[f]), E(c[0]), E(by[f]["country"]), E(c[1]), E(c[2]), E(c[3]), E(c[4]), E(c[5])] for f in spec["designs"] for c in [spec["cards"][f]]])
    costs = "".join(f'<h3>{a(by[f])}</h3><ul class="ans">' + "".join(f"<li>{E(x)}</li>" for x in spec["costs"][f]) + "</ul>" for f in spec["designs"])
    cob = []
    for s in sorted(secs, key=lambda s: (s != "rail and transportation", s)):
        p, w = COBUILD[s]
        cob.append(f'<a href="{BASE}/co-build/{p}/">{E(w)}</a>')
    faq = [(q, ans or lead) for q, ans in spec["faq"]]
    how_h2 = g("how_h2", "How predictive maintenance software works")
    ex = spec.get("extra")  # optional (id, h2, paragraphs) section before Worked designs (ep81); absent on every earlier spec
    extra_html = (f'<h2 id="{ex[0]}">{E(ex[1])}</h2>' + "".join(f'<p class="ans">{E(x)}</p>' for x in ex[2])) if ex else ""
    extra_md = ([f"## {ex[1]}", ""] + [x for p in ex[2] for x in (p, "")]) if ex else []
    xs = spec.get("extra_src")  # optional (html, md) source line under the extra section (ep83): a cited public figure; absent on every earlier spec
    if xs:
        extra_html += f'<p class="src">{xs[0]}</p>'
        extra_md += [xs[1], ""]
    pb = spec.get("pre_build")  # optional (id, h2, paragraphs) section just above the ask (ep85); absent on every earlier spec
    pre_html = (f'<h2 id="{pb[0]}">{E(pb[1])}</h2>' + "".join(f'<p class="ans">{E(x)}</p>' for x in pb[2])) if pb else ""
    pre_md = ([f"## {pb[1]}", ""] + [x for p in pb[2] for x in (p, "")]) if pb else []
    of = getattr(intent_registry, spec["offer"]) if spec.get("offer") else None  # optional fixed first engagement just above the ask (ep86)
    offer_html = (f'<h2 id="{of["id"]}">{E(of["h2"])}</h2><p class="ans">{E(of["lead"])}</p><ul class="ans">'
                  + "".join(f"<li><b>{E(h)}:</b> {E(t)}.</li>" for h, t in of["scope"]) + "</ul>"
                  + f'<p class="ans">{E(of["price"])}</p><p class="ans">{E(of["keep"])}</p>') if of else ""
    offer_md = ([f"## {of['h2']}", "", of["lead"], ""] + [f"- **{h}:** {t}." for h, t in of["scope"]] + ["", of["price"], "", of["keep"], ""]) if of else []
    ck = spec.get("check")  # optional self check after How (ep86); absent on every other spec
    check_html, check_md = "", []
    if ck:
        qh = "".join(f'<fieldset><legend><span class="qn">{i:02d}</span>{E(q)}</legend><div class="yn">'
                     + "".join(f'<label><input type="radio" name="{k}" value="{v}"> {t}</label>' for v, t in (("yes", "Yes"), ("no", "No"), ("unsure", "Not sure")))
                     + "</div></fieldset>" for i, (k, q, _g) in enumerate(ck["questions"], 1))
        cd = {"qs": [{"k": k, "g": g} for k, _q, g in ck["questions"]], "m": [{"n": n, "r": r, "w": w} for n, r, w in ck["machines"]],
              "ready": ck["ready"], "ask": f"{BASE}/co-build/healthcare/"}
        js = ("<script>(function(){var D=__D__;var f=document.getElementById('rc-form'),r=document.getElementById('xc-result'),st=f.querySelector('.status');"
              "function esc(s){return String(s).replace(/[&<>\"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;'}[c]})}"
              "f.addEventListener('submit',function(e){e.preventDefault();var A={},miss=[];"
              "D.qs.forEach(function(q,i){var a=f.querySelector('input[name='+q.k+']:checked');if(!a){miss.push(i+1);return}A[q.k]=a.value==='yes'});"
              "if(miss.length){st.textContent='Answer every question first. Still open: '+miss.join(', ')+'.';return}st.textContent='';"
              "var ok=D.m.filter(function(m){return m.r.every(function(k){return A[k]})}),no=D.m.filter(function(m){return !m.r.every(function(k){return A[k]})});"
              "var gap=function(k){return D.qs.filter(function(q){return q.k===k})[0].g};"
              "var h='<p class=\"eyebrow\">Your result</p><p class=\"lvl\">'+ok.length+' of '+D.m.length+' machines you could prove clean today</p>';"
              "h+=ok.length?'<h3>Could come back first</h3><ul class=\"ans\">'+ok.map(function(m){return '<li><b>'+esc(m.n)+'</b>: '+esc(m.w)+'.</li>'}).join('')+'</ul>':'<p class=\"ans\">No machine could be proven clean today, so every one waits on a manual check.</p>';"
              "if(no.length)h+='<h3>Not provable yet</h3><ul class=\"ans\">'+no.map(function(m){return '<li><b>'+esc(m.n)+'</b>: '+esc(m.r.filter(function(k){return !A[k]}).map(gap).join(' '))+'</li>'}).join('')+'</ul>';"
              "var rg=D.ready.filter(function(k){return !A[k]});"
              "h+=rg.length?'<h3>How fast they come back</h3><ul class=\"ans\">'+rg.map(function(k){return '<li>'+esc(gap(k))+'</li>'}).join('')+'</ul>':'<p class=\"ans\">A named approver, paper forms and a drill this year: the return itself is ready.</p>';"
              "h+='<p class=\"ans\">Bring this result and your device list. We map the machines into one object model and run a clean return drill with you, on your hardware.</p>'"
              "+'<p><a class=\"ask\" href=\"'+D.ask+'\">Build this with us</a></p><p class=\"src\">Your answers stayed in this browser. Nothing you answered was sent.</p>';"
              "r.innerHTML=h;r.hidden=false;r.scrollIntoView({behavior:'smooth',block:'start'});"
              "try{if(window.gtag)gtag('event','check_complete',{machines_clean:ok.length})}catch(x){}});})();</script>")
        check_html = (f'<style>{XC_CSS}</style><h2 id="{ck["id"]}">{E(ck["h2"])}</h2><p class="ans">{E(ck["intro"])}</p>'
                      f'<form class="xc" id="rc-form" novalidate><p class="ans">Yes is the ready answer to each. Not sure counts as no.</p>{qh}'
                      '<p class="status" role="status" aria-live="polite"></p><button type="submit" class="go">See which machines are clean</button></form>'
                      '<div id="xc-result" hidden aria-live="polite"></div>'
                      + js.replace("__D__", json.dumps(cd, ensure_ascii=False).replace("</", "<\\/")))
        check_md = [f"## {ck['h2']}", "", ck["intro"], "", f"Run it in the browser: {BASE}/{spec['slug']}/#{ck['id']}", ""] + \
                   [f"{i}. {q} If no: {g}" for i, (_k, q, g) in enumerate(ck["questions"], 1)] + [""]
    build_html = g("build_html", f'<p class="ans">Bring your fleet or your plant and we design and build its predictive maintenance software with you, on your hardware: '
                   f'<a href="{BASE}/co-build/rail-transport/">Build this with us</a> for rail, or build it with us for {" or ".join(cob[1:])} plants. '
                   f'Predictive maintenance is one part of <a href="{BASE}/industrial-ai/">industrial AI</a>.</p>')
    xk, xa = intent_registry.EXPOSURE_CHECK  # ep84: one line to the free OT exposure check, near the ask, on the cyber pages only
    xw = ": ten yes or no questions with your plant or IT manager, two minutes, and your answers never leave your browser."
    xon = spec["slug"] in intent_registry.EXPOSURE_LINKED
    exposure_html = f'<p class="ans">Not sure where you stand? <a href="{BASE}/{xk}/">{E(xa)}</a>{E(xw)}</p>' if xon else ""
    exposure_md = [f"Not sure where you stand? [{xa}]({BASE}/{xk}/){xw}", ""] if xon else []
    body = (f'<p class="eyebrow">{gE("eyebrow", "Predictive maintenance")}</p><h1>{E(spec["h1"])}</h1><p class="lead">{E(lead)}</p>{stats}'
            + f'<h2 id="how">{gE("how_h2", how_h2)}</h2>'
            + f'<p class="ans">{gE("how_intro", "Every published design here follows the same six steps, from the sensor to the signed work order.")}</p>' + steps
            + check_html
            + '<h2 id="rent-or-own">Rent or own</h2>'
            + f'<p class="ans">{gE("ro_intro", "A rented tool and an owned system can watch the same bearing. They differ in where the readings go, who the model gets better for, and how the bill is built.")}</p>'
            + ro
            + f'<p class="ans">{gE("money_intro", "The designs price both sides for three years, from public prices, dated and cited in each paper\'s Appendix A.")}</p>' + money
            + extra_html
            + '<h2 id="designs">Worked designs</h2>'
            + '<p class="ans">' + gE("designs_intro", f'{len(ds)} published designs across {len(secs)} sectors in {len(countries)} countries. Each is one real operation, described by class, '
              'with its object model, model register and cost appendix free to reuse under CC BY 4.0.') + '</p>' + cards
            + '<h2 id="cost">What it costs</h2>'
            + f'<p class="ans">{gE("costs_intro", "The cost lines from each design\'s Appendix A, in US dollars over three years. Lines sold only by written quotation are named and left out of the totals.")}</p>'
            + costs
            + pre_html
            + offer_html
            + '<h2 id="build">Build this with us</h2>'
            + build_html
            + exposure_html
            + f'<p class="src">Built from the published designs only: each paper\'s At a glance table, model register and Appendix A. Designed on '
              f'<a href="{BASE}/praxis/">Praxis</a>; object models load into <a href="{BASE}/hyper-ontology/">Hyper Ontology</a>. Updated {day(today)}.</p>')
    url = f"{BASE}/{spec['slug']}/"
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": spec["title"], "headline": spec["h1"], "description": spec["desc"], "url": url,
           "dateModified": today, "inLanguage": "en", "license": "https://creativecommons.org/licenses/by/4.0/",
           "publisher": {"@type": "Organization", "@id": f"{BASE}/#org", "name": "CodeNinja Atoms", "url": f"{BASE}/"},
           "about": [{"@type": "Thing", "name": n} for n in [spec["query"]] + g("about", ["predictive maintenance", "industrial AI"])],
           "citation": [{"@type": "TechArticle", "name": d["title"], "url": d["url"], **({"identifier": f"https://doi.org/{d['doi']}"} if d.get("doi") else {})} for d in ds]},
          {"@context": "https://schema.org", "@type": "FAQPage", "url": url,
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in faq]}]
    md = md_head(spec["h1"], spec["slug"], lead)
    md += [f"{len(ds)} {pl(len(ds), 'worked designs')} · {len(secs)} {pl(len(secs), 'sectors')} · {len(countries)} {pl(len(countries), 'countries')} · {cs} {cl}", ""]
    md += [f"## {how_h2}", ""] + [f"{i}. **{h}** {t}{cite_md(fs)}" for i, (h, t, fs) in enumerate(spec["steps"], 1)] + [""]
    md += check_md
    md += ["## Rent or own", ""] + md_table(["", "Rented SaaS tool", "Owned system"], [list(r) for r in spec["rent_own"]]) + [""]
    md += md_table(["Design", "Own, three years (USD)", "Rent, deepest three year commitment", "Rent, on demand", "What the arithmetic supports"],
                   [[f"[{short(by[f])}]({by[f]['url']})", o, r, od, w] for f, o, r, od, w in spec["money"]]) + [""]
    md += extra_md
    md += ["## Worked designs", ""] + md_table(["Design", "Operation", "Country", ch, "Models", "Compute", "Three year cost (USD)", "Who approves"],
                                                [[f"[{short(by[f])}]({by[f]['url']})", c[0], by[f]["country"], *c[1:]] for f in spec["designs"] for c in [spec["cards"][f]]]) + [""]
    md += ["## What it costs", ""]
    for f in spec["designs"]:
        md += [f"### [{short(by[f])}]({by[f]['url']})", ""] + [f"- {x}" for x in spec["costs"][f]] + [""]
    md += pre_md
    md += offer_md
    md += ["## Build this with us", "", g("build_md", f"[Build this with us]({BASE}/co-build/rail-transport/) for rail, or build it with us for "
           + " or ".join(f"[{COBUILD[s][1]}]({BASE}/co-build/{COBUILD[s][0]}/)" for s in sorted(secs) if s != "rail and transportation")
           + f" plants. Predictive maintenance is one part of [industrial AI]({BASE}/industrial-ai/)."), ""]
    md += exposure_md
    md += ["## Questions", ""] + [x for q, t in faq for x in (f"**{q}** {t}", "")]
    own = ([of["h2"], of["lead"], of["price"], of["keep"]] + [h + " " + t for h, t in of["scope"]] if of else []) + \
          ([ck["h2"], ck["intro"]] + [q + " " + g for _k, q, g in ck["questions"]] + [n + " " + w for n, _r, w in ck["machines"]] if ck else [])
    for t in own:
        assert not re.search(r"[A-Za-z]-[A-Za-z]", t.replace("gpt-oss-120b", "")), t[:120]  # house prose: no hyphens in the words ep86 writes
    visible = re.sub(r"<(script|style)\b.*?</\1>", " ", body, flags=re.S)  # ep86: the check's inline script and style are not prose
    visible = re.sub(r"<[^>]+>", " ", visible)
    visible_dash_check(visible, "\n".join(md), spec["title"], spec["desc"])
    assert len(spec["title"]) <= 65 and len(spec["desc"]) <= 155, (len(spec["title"]), len(spec["desc"]))
    write(spec["slug"], spec["title"], spec["desc"], body, ld, md)
    return len(ds)


def main():
    by = {d["design_id"]: d for d in designs()}
    today = datetime.date.today().isoformat()
    for spec in INTENT:
        print(f"{spec['slug']}/ {build(spec, by, today)} designs")


if __name__ == "__main__":
    main()
