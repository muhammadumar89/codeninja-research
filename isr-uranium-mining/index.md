# ISR uranium mining on AI you own

Canonical: https://codeatoms.ai/isr-uranium-mining/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

ISR uranium mining runs wellfields of injection and recovery wells through header houses and pumps, with a ring of groundwater monitoring wells around each wellfield, and the record of how they run is split across the control system, the historian, the wellfield records database and the shift log. In the published design for a US mine of this kind, an owned system joins eight systems of record into one object model on two GPUs in the plant equipment room, watches flow balance, pump drift and the monitoring well ring, holds every outside command at the two doors until it passes three checks, and the shift operator approves.

1 worked design · 1 sector · 1 country · About $74K three year cost to own the two GPUs

## How the wellfields are watched, on one owned model

1. **Read the eight systems the mine already runs.** The plant and wellfield control system, the header house and plant controllers, the data historian, the wellfield records database, the remote access logs, the maintenance system, the operator shift log and the asset and account register spreadsheet are all read only; no camera and no new sensor is added. ([Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/))
2. **One object model of the wellfield.** 16 typed objects with 14 typed links, from the wellfield, header house, injection or recovery well, monitoring well, pump, controller and setpoint to the remote session and command attempt, so one query reaches from a refused command back to the excursion status of the monitoring well ring around its wellfield. ([Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/))
3. **Watch flow balance, pump drift and the ring.** Chronos-2 forecasts flow balance, pump drift and column pressure drop over the historian's minute record with no training run, the shift operator gets a morning brief, and the radiation safety officer owns the excursion watch. ([Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/))
4. **Hold every outside command at the two doors.** Every outside command is held at the two doors the operation already uses until it passes three checks; the gate runs watch only for ninety days before enforcing and fails closed with a manual override a named person performs at the plant. ([Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/))
5. **Keep every attempt through a restore.** Every command attempt, passed or refused, is written to a write once record that survives a restore and is the first screen after one. The platform writes only shift log entries, work orders and that record, never toward a controller or a setpoint. ([Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/))
6. **Named people approve.** The shift operator approves held commands and header house restarts, the plant superintendent and the wellfield manager approve logic downloads and setpoint moves outside their bands, and the general manager approves reopening a closed vendor account. ([Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the wellfield record lives | In the vendor's cloud | On two GPUs in the plant equipment room, inside the plant network, with no internet dependence |
| How the system reaches the controllers | Whatever connection the service needs | Read only, never toward a controller or a setpoint; updates arrive one way through a hardware data diode |
| Who the memory belongs to | The vendor's product, across every customer it serves | The mine: every attempt and every approval stays on its own hardware |
| Cost basis | Paid for as long as you use it | Two cards, support and power over three years, priced line by line in the design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/) | about 73,800 (70,500 to 78,500) | about 136,000, US East | about 361,600 | Owning the two cards costs a little over half of the deepest commitment (0.54) and about a fifth of on demand (0.20); every rented option would put the historian, the access logs and the command record outside the plant network |

## Worked designs

| Design | Operation | Country | What it watches | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/) | An in situ recovery uranium mine with one process plant, five header houses and 58 people | United States | What normal looked like, which door was used, which command did not fit and who was logged in, from eight systems of record read only, with every outside command held at the two doors until it passes three checks | gpt-oss-120b as the work surface; Chronos-2 forecasting flow balance and pump drift; nomic-embed-text-v2-moe for retrieval; nothing trained | One node of two 80 GB HBM class GPUs in the plant equipment room; no edge tier; updates in through a one way diode | About 73,800 to own (70,500 to 78,500), against about 136,000 to rent | The shift operator approves held commands; watch only for ninety days before enforcing; the gate fails closed with a manual override |

## What it costs

### [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/)

- Two H100 80 GB PCIe cards at the published reseller price: 54,591
- Support at 8 to 12 percent a year: 13,102 to 19,653, typical 16,377
- Power, 29,434 kWh at the US average industrial or commercial price: 2,837 to 4,259
- Total: 70,530 to 78,503, typical 73,805
- Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 135,966; on demand: 361,613
- The host server, the data diode, the time card grandmaster, the enclosure and UPS: named in the paper and not sized

## Build this with us

Bring your wellfields, the systems behind them and the people who approve, and we design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/mining/). Watch the problem: [uranium mine cyberattack, why backups are not enough](https://codeatoms.ai/blog/uranium-mine-cyberattack-backups-not-enough/). Related pages: [mining cybersecurity you own](https://codeatoms.ai/mining-cybersecurity/) and [AI in mining for US critical minerals](https://codeatoms.ai/critical-minerals-ai/). ISR uranium mining runs on a [physical AI](https://codeatoms.ai/physical-ai/) system you own.

## Questions

**How is an ISR uranium wellfield watched?** ISR uranium mining runs wellfields of injection and recovery wells through header houses and pumps, with a ring of groundwater monitoring wells around each wellfield, and the record of how they run is split across the control system, the historian, the wellfield records database and the shift log. In the published design for a US mine of this kind, an owned system joins eight systems of record into one object model on two GPUs in the plant equipment room, watches flow balance, pump drift and the monitoring well ring, holds every outside command at the two doors until it passes three checks, and the shift operator approves.

**Does the system write to the wellfield controllers?** No. In the published design the platform never writes toward a controller or a setpoint; it writes only shift log entries, work orders in the maintenance system and the write once record, and every outside command waits at the two doors for three checks.

**What does it cost to own?** About 73,800 US dollars over three years for the two 80 GB cards, support and power (70,500 to 78,500), against about 136,000 on the deepest rented commitment, a little over half, and about 361,600 on demand. The host server is not in the owned line.

