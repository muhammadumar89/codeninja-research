# Hospital ransomware recovery: downtime procedures and a clean return

Canonical: https://codeatoms.ai/hospital-ransomware-recovery/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Recovering from hospital ransomware means bringing the clean machines back first, one named manager's approval at a time, while staff keep working on paper downtime procedures. CodeNinja Atoms builds the owned system that shows which machines are clean: in the published design for a US outpatient imaging group, one object model on the group's own server names the scanners, worklists and studies an intruder touched, so the untouched ones come back first.

1 worked design · 1 sector · 1 country · About $54K three year cost to own the four GPUs

## How the clean machines come back first

1. **Read the nine systems the group already runs.** The radiology information system, the picture archiving and communication system, the modality worklist server, the interface server, each scanner's own service logs, the remote service gateway, the firewall and directory, the reading tool vendor's cloud service and the spreadsheet register are all read through one integration adapter family; none is replaced and no camera or sensor is added. ([Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/))
2. **Keep the scanning path untouched.** Scanner service logs and archive arrival feeds leave the scanning network one way through a hardware data diode, so the platform cannot sit in the image path and a fault in it cannot stop an exam. ([Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/))
3. **Name what the intruder touched.** 15 typed objects, from the imaging center and scanner through the order, study and worklist entry to the account, login, remote service session and interface exchange record, so one query walks from the reached door, through an account, to every scanner, worklist and study it touched. What it did not touch is the list that can come back first. ([Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/))
4. **Mark each center's state.** Each imaging center carries one safe to scan state: open and scanning, open for urgent exams only, cut off from the archive, or closed for the day. A center cut off from the archive keeps scanning, and urgent reads are routed around it. ([Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/))
5. **Bring machines back one approval at a time.** Every request that would change a scanner, a worklist, the interface server or an account is held until it is a known thing, an allowed move and a yes from a named person; center managers and lead technologists approve at the doors, so nothing returns on its own. ([Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/))
6. **Report what crossed within the hour.** Interface, gateway and login records replicate into the platform's own store, so the medical director and the compliance officer get a plain report of what crossed a cut door within one hour, even while that door is cut off. ([Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/))

## Downtime readiness self check

Eight yes or no questions for your IT lead and a center manager, about two minutes. The answer is which machines you could prove clean today, the first ones that would come back after a ransomware hit. Your answers never leave your browser.

Run it in the browser: https://codeatoms.ai/hospital-ransomware-recovery/#downtime-readiness-check

1. Is every scanner and networked device on one current list, with its software version? If no: No current device list: a machine nobody listed cannot be shown clean.
2. Is every login tied to one named person, staff or vendor, with no shared accounts? If no: Logins are not tied to people: nobody can say who reached a machine.
3. Is every scanner maker's remote service session logged, with who opened it and which device it reached? If no: Vendor sessions are not logged per device: a vendor door could have reached any scanner.
4. Can you trace an order from the radiology information system, through the interface server, to the scanner that took it? If no: Orders cannot be traced end to end: the interface server cannot be shown untouched.
5. Is there a backup of the image archive and the order system kept offline, where an intruder on your network could not reach it? If no: No offline backup: the archive and the order system come back only as clean as the network.
6. Is one named person ready to say yes before each machine comes back after an incident? If no: No named approver: machines come back on guesswork, or not at all.
7. Are paper downtime forms printed at every center, and do staff know where they are? If no: No paper downtime forms at hand: care slows the moment the systems go off.
8. Has the team practiced bringing machines back after a cyber incident in the last twelve months? If no: No drill this year: the first return would be the real one.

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

- Four 48 GB class GPU cards at the published reseller price: 34,780 to 37,400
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

Bring your scanners, your archive and the systems behind them, and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/healthcare/). Watch the problem: [a hospital back on paper after a cyber incident](https://codeatoms.ai/blog/hospital-cybersecurity-back-on-paper-after-cyber-incident/). Related page: [medical device cybersecurity you own](https://codeatoms.ai/medical-device-cybersecurity/). Ransomware recovery runs on a [physical AI](https://codeatoms.ai/physical-ai/) system you own.

## Questions

**What is hospital ransomware recovery?** Recovering from hospital ransomware means bringing the clean machines back first, one named manager's approval at a time, while staff keep working on paper downtime procedures. CodeNinja Atoms builds the owned system that shows which machines are clean: in the published design for a US outpatient imaging group, one object model on the group's own server names the scanners, worklists and studies an intruder touched, so the untouched ones come back first.

**What are downtime procedures?** The paper forms and manual steps staff use to keep caring for patients while systems are off. In the published design the scanners keep scanning through a cut off: the platform never sits in the image path, and urgent reads are routed around a center cut off from the archive.

**Who decides when a machine comes back?** A named person. Every change to a scanner, a worklist, the interface server or an account is held until a center manager or lead technologist says yes, and the medical director and the compliance officer get the one hour report.

**What does it cost to own?** About 53,700 US dollars over three years for the four 48 GB cards, support and power (48,800 to 59,400), against about 103,700 on the deepest rented commitment, about half, and about 275,700 on demand. The host server is not in the owned line.

