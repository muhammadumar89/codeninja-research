"""The buyer intent pages (16j) as plain data, so every other page can link to them without importing intent_pages.py
(intent_pages imports target_pages, which imports sector_pages: importing it from those tools would be circular).
Umar, 13 Dec 2026 (ep75 chat): intent pages were orphans, reachable only from search. Each entry here is linked from
its sector pages (sector_pages.py), the /co-build/ hub (co_build.py), the footer of each source design (seo.py) and every
blog post whose design_url is one of its designs (blog.py). intent_pages.py checks this list against its INTENT specs,
so a new intent page cannot ship without an entry here.
    (slug, anchor, what it holds, sectors as sector_pages names them, source design slugs)
"""
INTENT = [
    ("predictive-maintenance-software", "Predictive maintenance software you own",
     "worked designs with models, compute, three year cost and who approves",
     ["rail and transportation", "energy and utilities", "heavy industry and construction"],
     ["rail-fleet-condition-monitoring-us", "wayside-detector-trending-rail-us", "steam-turbine-condition-monitoring-pakistan",
      "plant-reliability-assessment-saudi-arabia", "fertilizer-plant-reliability-pakistan"]),
    ("nerc-cip-compliance", "NERC CIP compliance evidence you own",
     "how utility evidence is assembled from systems already running, with two worked designs and costs",
     ["energy and utilities"], ["ot-security-cip-evidence-us", "ot-vulnerability-utility-us"]),
    ("fsma-204-compliance", "FSMA 204 compliance records you own",
     "lot tracing records within 24 hours, from one worked cold chain design with costs",
     ["supply chain and logistics"], ["cold-chain-ontology-us"]),
    ("port-digital-twin", "A port digital twin you own",
     "one governed twin of berths, channel, parcels and documents on the port's own servers, and a passing ship watch over the wharves, from two worked designs",
     ["maritime and ports"], ["port-digital-twin-us", "passing-vessel-safety-us"]),
    ("hot-box-detector", "Hot box detector readings, trended per axle",
     "days or weeks of warning before a stop alarm, from two worked freight rail designs with costs",
     ["rail and transportation"], ["wayside-detector-trending-rail-us", "wayside-bearing-watch-us"]),
    ("tailings-monitoring", "Tailings monitoring you own",
     "one story per embankment section from instruments, radar surveys and inspections, from one worked mining design with costs",
     ["mining"], ["tailings-monitoring-us"]),
    ("pipeline-cybersecurity", "Pipeline cybersecurity you own",
     "passive OT monitoring, a one way diode out of each station and security directive evidence, from one worked gas transmission design with costs",
     ["oil and gas"], ["pipeline-integrity-gas-transmission-us"]),
    ("critical-infrastructure-cybersecurity", "Critical infrastructure cybersecurity you own",
     "what an owned system checks and who approves, across water, power, pipelines, rail, ports, plants and mines, from eight worked designs with costs",
     ["energy and utilities", "oil and gas", "rail and transportation", "maritime and ports", "discrete manufacturing and automotive", "mining"],
     ["water-utility-ontology-us", "ot-vulnerability-utility-us", "pipeline-integrity-gas-transmission-us", "wayside-detector-trending-rail-us",
      "rail-switch-command-defence-us", "port-digital-twin-us", "factory-ontology-rebuild-depot-us", "tailings-monitoring-us"]),
    ("water-cybersecurity", "Water cybersecurity you own",
     "what an owned system reads through a hardware data diode, what it refuses and who approves, from two worked water utility designs with costs",
     ["energy and utilities"], ["water-utility-ontology-us", "water-gas-control-defence-us"]),
    ("scada-security", "SCADA security you own",
     "passive monitoring of utility control networks, one way out of every perimeter and patch decisions by name, from two worked designs with costs",
     ["energy and utilities"], ["ot-security-cip-evidence-us", "ot-vulnerability-utility-us"]),
    ("ot-incident-response", "OT incident response you own",
     "the device an alert implicates, the captured traffic that proves what happened, every attempt kept and a named person deciding, from two worked designs, a utility and a farm equipment maker, with costs",
     ["energy and utilities", "discrete manufacturing and automotive"], ["ot-security-cip-evidence-us", "connected-machine-defence-us"]),
    ("freight-exception-management", "Freight exception management you own",
     "late, broken down and refused loads joined to their stops, carrier, appointments and past threads, a named coordinator approving every move, from one worked design with costs",
     ["supply chain and logistics"], ["carrier-exceptions-us"]),
    ("mining-cybersecurity", "Mining cybersecurity you own",
     "every instrument, reading, command and response on one object model on the mine's own hardware, read only, updates carried in and a named person approving, from two worked designs, a tailings facility and an in situ recovery uranium mine, with costs",
     ["mining"], ["tailings-monitoring-us", "in-situ-recovery-uranium-us"]),
    ("it-ot-segmentation", "IT OT segmentation you own",
     "one way out of the control network, no credentials inside it and the record kept as it happens, so a utility can prove the plant was untouched, from three worked designs with costs",
     ["energy and utilities"], ["water-utility-ontology-us", "ot-security-cip-evidence-us", "water-gas-control-defence-us"]),
    ("critical-minerals-ai", "AI in mining for US critical minerals",
     "an underground coal mine, a tailings facility and an in situ recovery uranium mine on owned hardware, each with its sources, models, three year cost and named approver",
     ["mining"], ["roof-and-rib-control-us", "tailings-monitoring-us", "in-situ-recovery-uranium-us"]),
    ("isr-uranium-mining", "ISR uranium mining on AI you own",
     "injection and recovery wells, header houses and pumps on one owned object model, read only, the shift operator approving held commands, from one worked design with costs",
     ["mining"], ["in-situ-recovery-uranium-us"]),
    ("intermodal-dwell-time", "Intermodal dwell time at the port, on a twin you own",
     "rail dwell against truck dwell at a US port complex, and the vessel calls, terminal assignments and gate times that explain each wait on one owned object model, from one worked design",
     ["maritime and ports"], ["port-digital-twin-us"]),
    ("medical-device-cybersecurity", "Medical device cybersecurity you own",
     "scanners, the image archive, worklists and scanner makers' remote sessions on one owned model, fault or attack in five minutes and a named person approving every change, from one worked imaging group design with costs",
     ["healthcare"], ["hospital-imaging-defence-us"]),
    ("operational-intelligence-software", "Operational intelligence software you own",
     "one program watching a port, a water and gas utility and a freight railroad as they run, each with its sources, models, three year cost and named approver, from four worked designs",
     ["maritime and ports", "energy and utilities", "rail and transportation"],
     ["port-digital-twin-us", "passing-vessel-safety-us", "water-gas-control-defence-us", "wayside-bearing-watch-us"]),
    ("hospital-ransomware-recovery", "Hospital ransomware recovery you own",
     "the clean machines back first, one named manager's approval at a time, while staff work on paper downtime procedures, from one worked imaging group design with costs",
     ["healthcare"], ["hospital-imaging-defence-us"]),
]
SLUGS = [i[0] for i in INTENT]


def for_sector(sector):
    return [(s, a, w) for s, a, w, secs, _d in INTENT if sector in secs]


def for_design(slug):
    return [(s, a, w) for s, a, w, _secs, ds in INTENT if slug in ds]


# ep84 (22 Dec 2026, approved move): the free self run OT exposure check (tools/exposure_check.py), as plain data so the cyber
# intent pages (intent_pages.py), /co-build/ (co_build.py) and /partners/ (partners_page.py) link it without importing the tool.
EXPOSURE_CHECK = ("ot-exposure-check", "Run the free OT exposure check")
# the intent pages that carry one line to it near their ask
EXPOSURE_LINKED = ["critical-infrastructure-cybersecurity", "scada-security", "water-cybersecurity", "ot-incident-response",
                   "pipeline-cybersecurity", "medical-device-cybersecurity"]
assert set(EXPOSURE_LINKED) <= set(SLUGS), EXPOSURE_LINKED


# ep86 (24 Dec 2026, rd_moves 5b2d57fb, offer): Clean Return readiness, a fixed scope first engagement for one US hospital or imaging
# group, scoped from the hospital-imaging-defence-us At a glance (devices, logins, orders and vendor sessions into the object model, one
# clean return drill). Priced by computation (pricing-estimation skill, 18 Oct 2026 law, engineering rate 200 USD per 1M for a US buyer):
# 7 read only system integrations x 8M (RIS, interface server, worklist server, scanner service logs, register, firewall and directory,
# remote service gateway) + 3 cross system queries with citations x 3M (clean machine list, what an account touched, sessions per device)
# + the drill as one agent mission with gates and approvals 10M + the drill evidence harness 10M = 85M tokens x 200 = 17,000 USD;
# 85M / (2 forward deployed engineers x 70M a month) = about 18 days of build inside a 30 day window with the group's access and drill.
# US work: gpt-oss-120b, United States origin open weights. Rendered by intent_pages.py (MDC and HRR "offer") and co_build.py (healthcare).
# Revert: drop CLEAN_RETURN, the "offer" keys on MDC and HRR, and the OFFERS line in co_build.py.
CLEAN_RETURN = {
    "id": "clean-return-readiness",
    "h2": "Clean Return readiness: a fixed first engagement",
    "lead": ("Thirty days, one hospital or imaging group, one fixed price: 17,000 US dollars. CodeNinja Atoms maps your devices, logins, "
             "orders and vendor sessions into one object model on hardware inside your network, then runs one clean return drill with "
             "the people who would approve."),
    "scope": [
        ("Devices", "every scanner and networked device, from its own service logs and your register, with its software version"),
        ("Logins", "every staff and vendor account from the firewall and the directory, each tied to a named person"),
        ("Orders", "every order and interface exchange from the radiology information system and the interface server, traced to the scanner that took it"),
        ("Vendor sessions", "every scanner maker's remote service session through the gateway, tied to the device it reached"),
        ("One clean return drill", "the machines you can prove clean, brought back one named approval at a time, ending in the plain report "
         "your medical director and compliance officer would receive"),
    ],
    "price": ("Fixed price 17,000 US dollars for the thirty days (85 million engineering tokens at 200 US dollars per million, metered and "
              "shown on the invoice). The model is gpt-oss-120b, United States origin open weights, self hosted inside your network."),
    "keep": ("You keep the object model, the clean machine list and the drill record, and the full owned system in the published design "
             "builds on them."),
}
