# Medical device cybersecurity you own

Canonical: https://codeatoms.ai/medical-device-cybersecurity/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Medical device cybersecurity at a provider means knowing, under pressure, which scanners, worklists and studies an intruder touched, which centers can keep scanning safely, and whether a scanner that stops sending images is a fault or an attack. In the published design for a US outpatient imaging group, an owned system joins the nine systems the group already runs into one object model on its own server, reads scanner service logs and archive arrival feeds one way through a hardware data diode, answers fault or attack within five minutes, and holds every change to a scanner, a worklist, the interface server or an account until a named person says yes.

1 worked design · 1 sector · 1 country · About $54K three year cost to own the four GPUs

## How an owned system defends the scanners

1. **Read the nine systems the group already runs.** The radiology information system, the picture archiving and communication system, the modality worklist server, the interface server, each scanner's own service logs, the remote service gateway, the firewall and directory, the reading tool vendor's cloud service and the spreadsheet register are all read through one integration adapter family; none is replaced and no camera or sensor is added. ([Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/))
2. **Keep the scanning path untouched.** Scanner service logs and archive arrival feeds leave the scanning network one way through a hardware data diode, so the platform cannot sit in the image path and a fault in it cannot stop an exam. ([Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/))
3. **One object model of the estate.** 15 typed objects, from the imaging center, scanner and reading workstation through the order, study, report and worklist entry to the account, login, remote service session, software version register entry, interface exchange record and door request, so one query walks from a door, through an account, to a study. ([Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/))
4. **Tell a fault from an attack in five minutes.** A deterministic correlation over the scanner service log, worklist freshness and image arrival answers whether a silent scanner is a fault or an attack, and gpt-oss-120b writes the plain narrative for the lead technologist. ([Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/))
5. **Hold every change at the doors.** Every request that would change a scanner, a worklist, the interface server or an account is held until it is a known thing, an allowed move and a yes from a named person; the doors run watch only first, and enforcement at the firewall, the directory and the remote service gateway opens only on measured agreement and false hold rates. ([Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/))
6. **Report what crossed within the hour.** Interface, gateway and login records replicate into the platform's own store, so the medical director and the compliance officer get a plain report of what crossed a cut door within one hour, even while that door is cut off. ([Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the records with patient identifiers live | In the vendor's cloud | On the operator's own server in its main center machine room, inside its network |
| How the system reaches the scanners | Whatever connection the service needs | Read only, with scanner logs and arrival feeds one way through a hardware data diode; never in the image path |
| Who the memory belongs to | The vendor's product, across every customer it serves | The imaging group: every triage call, held request and approval stays on its own hardware |
| Cost basis | Paid for as long as you use it | Four cards, support and power over three years, priced line by line in the design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/) | about 53,700 (48,800 to 59,400) | about 103,700, US East | about 275,700 | Owning the four cards costs about half of the deepest commitment (0.52) and about a fifth of on demand (0.19); every rented option would put records that carry patient identifiers outside the operator's network |

## Worked designs

| Design | Operation | Country | What it answers | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/) | A physician owned outpatient imaging group with about a dozen centers, more than a thousand exams a day and a six-person IT team | United States | Which scanners, worklists and studies a reached door touched, which centers can keep scanning, and whether a silent scanner is a fault or an attack within five minutes, from nine systems read only | gpt-oss-120b as the work surface; nomic-embed-text-v2-moe for retrieval; United States origin weights, nothing trained | One server with four 48 GB class GPUs (192 GB) in the main center machine room; no compute at the centers; scanner logs out one way through a hardware data diode | About 53,700 to own (48,800 to 59,400), against about 103,700 to rent | Center managers and lead technologists approve every held change; the medical director and the compliance officer get the one-hour report; watch only before enforcing |

## What it costs

### [Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/)

- Four NVIDIA L40S 48 GB PCIe cards at the published reseller price: 34,780 to 37,400
- Support at 8 to 12 percent a year: 8,347 to 13,464, typical 10,434
- Power, 58,867 kWh at the US average industrial or commercial price: 5,675 to 8,518
- Host server, the hardware data diode and the rest of the stack: named in the design, not sized, left out of the totals

## Clean Return readiness: a fixed first engagement

Thirty days, one hospital or imaging group, one fixed price: 17,000 US dollars. CodeNinja Atoms maps your devices, logins, orders and vendor sessions into one object model on hardware inside your network, then runs one clean return drill with the people who would approve.

- **Devices:** every scanner and networked device, from its own service logs and your register, with its software version.
- **Logins:** every staff and vendor account from the firewall and the directory, each tied to a named person.
- **Orders:** every order and interface exchange from the radiology information system and the interface server, traced to the scanner that took it.
- **Vendor sessions:** every scanner maker's remote service session through the gateway, tied to the device it reached.
- **One clean return drill:** the machines you can prove clean, brought back one named approval at a time, ending in the plain report your medical director and compliance officer would receive.

Fixed price 17,000 US dollars for the thirty days (85 million engineering tokens at 200 US dollars per million, metered and shown on the invoice). The model is gpt-oss-120b, United States origin open weights, self hosted inside your network.

You keep the object model, the clean machine list and the drill record, and the full owned system in the published design builds on them.

## Build this with us

Bring your scanners, your PACS and the systems behind them, and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/healthcare/). Watch the problem: [medical imaging cybersecurity when AI driven intrusions reach the imaging center](https://codeatoms.ai/blog/medical-imaging-cybersecurity-ai-driven-intrusions/). Related pages: [critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/) and [OT incident response you own](https://codeatoms.ai/ot-incident-response/). Medical device cybersecurity runs on a [physical AI](https://codeatoms.ai/physical-ai/) system you own.

Not sure where you stand? [Run the free OT exposure check](https://codeatoms.ai/ot-exposure-check/): ten yes or no questions with your plant or IT manager, two minutes, and your answers never leave your browser.

## Questions

**What is medical device cybersecurity for an imaging center?** Medical device cybersecurity at a provider means knowing, under pressure, which scanners, worklists and studies an intruder touched, which centers can keep scanning safely, and whether a scanner that stops sending images is a fault or an attack. In the published design for a US outpatient imaging group, an owned system joins the nine systems the group already runs into one object model on its own server, reads scanner service logs and archive arrival feeds one way through a hardware data diode, answers fault or attack within five minutes, and holds every change to a scanner, a worklist, the interface server or an account until a named person says yes.

**Does the system sit in the image path or write to the scanners?** No. In the published design scanner service logs and archive arrival feeds leave the scanning network one way through a hardware data diode, every source is read only, and the one write path is direct enforcement at the firewall, the directory and the remote service gateway after the watch period, for changes a named person approved.

**What does it cost to own?** About 53,700 US dollars over three years for the four 48 GB cards, support and power (48,800 to 59,400), against about 103,700 on the deepest rented commitment, about half, and about 275,700 on demand. The host server is not in the owned line.

