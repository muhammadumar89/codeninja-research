"""Buyer intent pages (routine step 16j, ep64, 2 Dec 2026). One page per buyer query a Keyword Planner read shows real demand for,
answered in the query's own words and built only from published designs: their At a glance tables, model registers and cost appendices.
Each page is one entry in INTENT below, so a later week adds a query by adding one spec, never a new script.
    /predictive-maintenance-software/   "predictive maintenance software" (US, 100 to 1K a month, low competition; read 2 Dec 2026)
    /nerc-cip-compliance/               "nerc cip compliance" (US, 100 to 1K a month, medium competition; read 10 Dec 2026)
    /fsma-204-compliance/               "fsma 204 compliance" (US, 100 to 1K a month, medium competition; read 11 Dec 2026, ep74)
    /port-digital-twin/                 "port digital twin" (US, 10 to 100 a month, low competition; read 11 Dec 2026, ep74)
    /hot-box-detector/                  "hot box detector" (US, 10 to 100 a month, low competition; read 13 Dec 2026, ep75)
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
           "supply chain and logistics": ("supply-chain-and-logistics", "supply chain"), "maritime and ports": ("maritime-and-ports", "ports")}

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
PORT = {
    "slug": "port-digital-twin",
    "query": "port digital twin",
    "title": "Port Digital Twin: One Governed Twin, With a Design and Costs",
    "h1": "A port digital twin you own",
    "desc": ("A port digital twin binds a port's systems, sensor feeds and finance records into one governed model on servers it already runs. "
             "One worked US design."),
    "lead": ("A port digital twin binds the port's operational systems, live sensor feeds and finance records into one governed model of its "
             "berths, channel, vessel and truck movements, parcels and documents, so land, water and money show in one picture. An owned twin runs "
             "on the virtual machines the port already operates inside the continental United States, reads every system of record without "
             "writing back, and leaves every decision to the pilots, berth planners, engineers and finance staff in their own systems."),
    "designs": [PDT],
    "cost_stat": ("No hardware", "runs on the port's existing virtual machines"),
    "eyebrow": "Port digital twin",
    "how_h2": "How a port digital twin works",
    "how_intro": ("The published design follows six steps, from the systems the port already runs to the decision a named person makes in "
                  "their own system."),
    "ro_intro": ("A rented twin and an owned one can draw the same berth. They differ in where the port's records go, who owns the object "
                 "model, and how the bill is built."),
    "money_intro": "The design buys no hardware, so its Appendix A prints no owned against rented comparison.",
    "designs_intro": ("One published design for a landlord port authority in the United States, described by class, with its object model, "
                      "model register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it joins",
    "costs_intro": ("The design's Appendix A, in US dollars. It buys no hardware, so it prints no total; these are the lines that would change "
                    "the answer."),
    "about": ["maritime ports", "industrial data ontology"],
    "build_html": (f'<p class="ans">Bring your berths, channel and the systems behind them and we design and build the twin with you, on your servers: '
                   f'<a href="{BASE}/co-build/{COBUILD["maritime and ports"][0]}/">Build this with us</a>. '
                   f'A port twin runs on an <a href="{BASE}/ontologies/">ontology</a> of the port.</p>'),
    "build_md": (f"Bring your berths, channel and the systems behind them and we design and build the twin with you, on your servers: "
                 f"[Build this with us]({BASE}/co-build/{COBUILD['maritime and ports'][0]}/). "
                 f"A port twin runs on an [ontology]({BASE}/ontologies/) of the port."),
    "steps": [
        ("Read what you already run.", "The Port Community System, the GIS estate, finance and real estate systems, an AIS feed, terminal and "
         "gate systems, up to five environmental sensor feeds, pilot navigation software and the document store enter through three adapter "
         "families, and nothing writes back.", [PDT]),
        ("Stream live feeds on one backbone.", "An open Kafka backbone carries the live feeds into the ArcGIS services the port already "
         "operates, so the port owns the backbone instead of renting it.", [PDT]),
        ("Bind everything to one object model.", "Thirteen typed objects with the berth as the focal object: a query that starts at a berth "
         "reaches the vessel movements that touch it, the channel it adjoins and the current bathymetric surface, and so the under keel "
         "condition a pilot or berth planner needs.", [PDT]),
        ("Link documents to the map.", "One self hosted embedding model searches drawings, inspections and messages, so each drawing and "
         "inspection sits on the asset it belongs to.", [PDT]),
        ("Publish ten services and seven surfaces.", "Every required capability arrives as a service the port operates on its own, inside "
         "the continental United States.", [PDT]),
        ("People decide in their own systems.", "The twin shows; pilots, berth planners, engineers and finance staff decide in their own "
         "systems, and no system of record is replaced.", [PDT]),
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
    ],
    "cards": {  # operation, what it joins, models, compute, three year cost, who decides (from the design's own At a glance and register)
        PDT: ("A landlord port authority",
              "Berths, channel, vessel and truck movements, bathymetry, parcels, leases, capital projects, inspections and drawings, from 8 operational systems, 5 live sensor feeds and 1 finance backbone",
              "BGE-M3 (568M parameters) for document retrieval; no generative model and no token stream",
              "No equipment bought: about 1.1 GB of fp16 weights on the port's existing enterprise virtual machines",
              "No hardware line: software and integration work on servers the port already runs",
              "Pilots, berth planners, engineers and finance staff decide in their own systems; nothing writes back into a system of record"),
    },
    "costs": {  # the appendix lines (Appendix A of the paper)
        PDT: ["No hardware and no model service: the embedding weights, about 1.1 GB at fp16, fit a virtual machine the port already runs",
              "If the drawing and inspection corpus grows into millions of pages: a server of eight 48 GB class cards is about 85,000",
              "If a later phase adds a generative work surface: one node of eight 141 GB class GPUs, 320,000 to 420,000"],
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
    ],
}

HOTBOX = {
    "slug": "hot-box-detector",
    "query": "hot box detector",
    "title": "Hot Box Detector Trending: Warning Before the Alarm, With Costs",
    "h1": "Hot box detector readings, trended per axle",
    "desc": ("A hot box detector alarms on one hot reading. Trended per axle across every detector, the same readings warn days or "
             "weeks earlier. One US design."),
    "lead": ("A hot box detector reads the temperature of every bearing on a passing train and alarms when one reading crosses a threshold, so "
             "the dispatcher stops the train. Trended per axle across every hot box, hot wheel, acoustic bearing and wheel impact detector the car "
             "passes, and keyed to the serialized bearing, the same readings show a bearing heating up days or weeks before any stop alarm. An owned "
             "system does this on one card in the railroad's own data center, and a named person decides every set out."),
    "designs": [WAY],
    "cost_stat": ("About $54K", "three year cost to own the central card"),
    "eyebrow": "Hot box detector",
    "how_h2": "How hot box detector readings become an early warning",
    "how_intro": "The published design follows six steps, from the detectors already on the line to the set out a named person decides.",
    "ro_intro": ("A rented service and an owned system can draw the same bearing trend. They differ in where the detector and car record goes, "
                 "who the model gets better for, and how the bill is built."),
    "money_intro": "The design prices both sides for three years, from public prices, dated and cited in its Appendix A.",
    "designs_intro": ("One published design for a freight railroad in the United States, described by class, with its object model, model "
                      "register and cost appendix free to reuse under CC BY 4.0."),
    "cards_head": "What it trends",
    "costs_intro": ("The cost lines from the design's Appendix A, in US dollars over three years. Lines the paper prices by quotation are named "
                    "and left out of the totals."),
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
         "Umler and interchange services, the dispatcher advisory channel and contractor track reports.", [WAY]),
        ("Key every reading to the bearing.", "A detector reading names an axle position on a car; the object model keys it to the serialized "
         "axle bearing, wheelset and traction motor, so a bearing keeps its history when the car moves between trains and railroads.", [WAY]),
        ("Trend per axle across detectors.", "Chronos-2 forecasts each axle's temperature and acoustic trend zero shot across every detector the "
         "car passes, so a bearing heating up shows days or weeks before one reading crosses the stop threshold.", [WAY]),
        ("Rank one queue.", "gpt-oss-120b ranks the trend flags with open work orders, interchange records and track reports into one queue for "
         "the mechanical and track teams, on one 141 GB GPU card in the railroad's own data center.", [WAY]),
        ("Prove it in shadow.", "The trending engine runs beside the existing alarm first; it touches no signal, train control or PTC system, and "
         "the single reading stop alarm to the dispatcher is unchanged.", [WAY]),
        ("A named person decides.", "A named person decides every set out and every slow order; the system advises and never acts.", [WAY]),
    ],
    "rent_own": [
        ("Where the record lives", "In the vendor's cloud",
         "In the railroad's own data center: detector, car and work order records never leave it"),
        ("Who the model learns for", "The vendor's product, across every customer it serves",
         "You: every confirmed set out is kept as memory the next ranking reads"),
        ("When a better model ships", "You wait for the vendor to adopt it",
         "You swap the open weight model; the object model and the memory stay"),
        ("Cost basis", "Paid for as long as you use it",
         "One card, support and power over three years, priced line by line in the design"),
    ],
    "money": [
        (WAY, "about 54,000 for the card, support and power (52,000 to 57,000); host server by quotation", "about 625,000, US East", "about 1.66 million",
         "No ratio is printed because the host server is quoted separately: it would have to cost more than about 571,000 before owning matched the deepest commitment"),
    ],
    "cards": {
        WAY: ("A freight railroad", "Bearing, wheel and traction motor trends per axle from 29 existing wayside detectors, days or weeks before a stop alarm",
              "gpt-oss-120b for the ranked queue; Chronos-2 for per axle trend forecasting; D-FINE and PP-OCRv6 at the yard portal; no training run",
              "One 141 GB GPU card in the railroad's own data center; an NPU edge box at the four camera yard portal",
              "About 54,000 to own the central card (52,000 to 57,000), against about 625,000 to rent",
              "A named person decides every set out and every slow order; the stop alarm to the dispatcher is unchanged"),
    },
    "costs": {
        WAY: ["One 141 GB GPU card: 39,774", "Support at 8 to 12 percent a year: 9,546 to 14,319",
              "Power for 26,280 hours at the US industrial average: 2,465", "Total: 51,785 to 56,558, typical 54,171",
              "Host server, portal edge box, four portal cameras and pilot locomotive sensing: by quotation"],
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
         "priced by quotation."),
    ],
}

INTENT = [PMS, CIP, FSMA, PORT, HOTBOX]
SLUGS = [s["slug"] for s in INTENT]
import intent_registry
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
    build_html = g("build_html", f'<p class="ans">Bring your fleet or your plant and we design and build its predictive maintenance software with you, on your hardware: '
                   f'<a href="{BASE}/co-build/rail-transport/">Build this with us</a> for rail, or build it with us for {" or ".join(cob[1:])} plants. '
                   f'Predictive maintenance is one part of <a href="{BASE}/industrial-ai/">industrial AI</a>.</p>')
    body = (f'<p class="eyebrow">{gE("eyebrow", "Predictive maintenance")}</p><h1>{E(spec["h1"])}</h1><p class="lead">{E(lead)}</p>{stats}'
            + f'<h2 id="how">{gE("how_h2", how_h2)}</h2>'
            + f'<p class="ans">{gE("how_intro", "Every published design here follows the same six steps, from the sensor to the signed work order.")}</p>' + steps
            + '<h2 id="rent-or-own">Rent or own</h2>'
            + f'<p class="ans">{gE("ro_intro", "A rented tool and an owned system can watch the same bearing. They differ in where the readings go, who the model gets better for, and how the bill is built.")}</p>'
            + ro
            + f'<p class="ans">{gE("money_intro", "The designs price both sides for three years, from public prices, dated and cited in each paper\'s Appendix A.")}</p>' + money
            + '<h2 id="designs">Worked designs</h2>'
            + '<p class="ans">' + gE("designs_intro", f'{len(ds)} published designs across {len(secs)} sectors in {len(countries)} countries. Each is one real operation, described by class, '
              'with its object model, model register and cost appendix free to reuse under CC BY 4.0.') + '</p>' + cards
            + '<h2 id="cost">What it costs</h2>'
            + f'<p class="ans">{gE("costs_intro", "The cost lines from each design\'s Appendix A, in US dollars over three years. Lines sold only by written quotation are named and left out of the totals.")}</p>'
            + costs
            + '<h2 id="build">Build this with us</h2>'
            + build_html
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
    md += ["## Rent or own", ""] + md_table(["", "Rented SaaS tool", "Owned system"], [list(r) for r in spec["rent_own"]]) + [""]
    md += md_table(["Design", "Own, three years (USD)", "Rent, deepest three year commitment", "Rent, on demand", "What the arithmetic supports"],
                   [[f"[{short(by[f])}]({by[f]['url']})", o, r, od, w] for f, o, r, od, w in spec["money"]]) + [""]
    md += ["## Worked designs", ""] + md_table(["Design", "Operation", "Country", ch, "Models", "Compute", "Three year cost (USD)", "Who approves"],
                                                [[f"[{short(by[f])}]({by[f]['url']})", c[0], by[f]["country"], *c[1:]] for f in spec["designs"] for c in [spec["cards"][f]]]) + [""]
    md += ["## What it costs", ""]
    for f in spec["designs"]:
        md += [f"### [{short(by[f])}]({by[f]['url']})", ""] + [f"- {x}" for x in spec["costs"][f]] + [""]
    md += ["## Build this with us", "", g("build_md", f"[Build this with us]({BASE}/co-build/rail-transport/) for rail, or build it with us for "
           + " or ".join(f"[{COBUILD[s][1]}]({BASE}/co-build/{COBUILD[s][0]}/)" for s in sorted(secs) if s != "rail and transportation")
           + f" plants. Predictive maintenance is one part of [industrial AI]({BASE}/industrial-ai/)."), ""]
    md += ["## Questions", ""] + [x for q, t in faq for x in (f"**{q}** {t}", "")]
    visible = re.sub(r"<[^>]+>", " ", body)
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
