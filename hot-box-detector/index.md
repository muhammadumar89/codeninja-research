# Hot box detector readings, trended per axle

Canonical: https://codeatoms.ai/hot-box-detector/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

A hot box detector reads the temperature of every bearing on a passing train and alarms when one reading crosses a threshold, so the dispatcher stops the train. Trended per axle across every hot box, hot wheel, acoustic bearing and wheel impact detector the car passes, and keyed to the serialized bearing, the same readings show a bearing heating up days or weeks before any stop alarm. An owned system does this on one card in the railroad's own data center, and a named person decides every set out.

2 worked designs · 1 sector · 1 country · About $54K three year cost to own the central card

## How hot box detector readings become an early warning

1. **Read the detectors you already run.** The design reads 29 existing wayside detectors read only: 22 hot box and hot wheel detectors, 4 wheel impact load detectors, 2 acoustic bearing detectors and 1 automated wheel profile system, with the maintenance system, Railinc Umler and interchange services, the dispatcher advisory channel and contractor track reports. The bearing watch design reads 47 existing detectors, 38 hot bearing and 9 hot wheel, carried one way over a hardware data diode, with the car management, dispatch and maintenance systems, the interchange consist feed, the dispatcher's log and the mechanical defect cards. ([Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/))
2. **Key every reading to the bearing.** A detector reading names an axle position on a car; the object model keys it to the serialized axle bearing, wheelset and traction motor, so a bearing keeps its history when the car moves between trains and railroads. The bearing watch design follows every individual bearing, never a bearing type, and joins each reading to the car records and the consist order. ([Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/))
3. **Trend per axle across detectors.** Chronos-2 forecasts each axle's temperature and acoustic trend zero shot across every detector the car passes, so a bearing heating up shows days or weeks before one reading crosses the stop threshold. In the bearing watch design the dispatcher sees a warming bearing two detectors before the alarm line. ([Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/))
4. **Rank one queue.** gpt-oss-120b ranks the trend flags with open work orders, interchange records and track reports into one queue for the mechanical and track teams, on one 141 GB GPU card in the railroad's own data center. In the bearing watch design a deterministic layer raises, ranks and gates every warning, and gpt-oss-120b only drafts the ranked list's wording, on one 80 GB GPU at the dispatch center. ([Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/))
5. **Prove it in shadow.** The trending engine runs beside the existing alarm first; it touches no signal, train control or PTC system, and the single reading stop alarm to the dispatcher is unchanged. The bearing watch design runs shadow watch on one corridor until the consist join is proven on live readings and the no fault budget holds. ([Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/))
6. **A named person decides.** A named person decides every set out and every slow order; the system advises and never acts. In the bearing watch design every set out and slow order passes a dispatcher's approval gate with car identity re confirmed inside it. ([Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/))

## Rent or own

|  | Rented SaaS tool | Owned system |
|---|---|---|
| Where the record lives | In the vendor's cloud | On the railroad's own hardware: detector, car and work order records never leave it |
| Who the model learns for | The vendor's product, across every customer it serves | You: every confirmed set out is kept as memory the next ranking reads |
| When a better model ships | You wait for the vendor to adopt it | You swap the open weight model; the object model and the memory stay |
| Cost basis | Paid for as long as you use it | Cards, support and power over three years, priced line by line in each design |

| Design | Own, three years (USD) | Rent, deepest three year commitment | Rent, on demand | What the arithmetic supports |
|---|---|---|---|---|
| [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/) | about 54,000 for the card, support and power (52,000 to 57,000); host server by quotation | about 625,000, US East | about 1.66 million | No ratio is printed because the host server is quoted separately: it would have to cost more than about 571,000 before owning matched the deepest commitment |
| [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/) | about 53,500 for the two cards, support and power (46,100 to 59,100); host servers excluded | about 86,400, US East | about 229,700 | Owning the cards costs about three fifths of the deepest commitment (0.62) and a little under a quarter of on demand (0.23); the rented instances include their host servers, so the ratios favour ownership by two hosts the paper does not size |

## Worked designs

| Design | Operation | Country | What it trends | Models | Compute | Three year cost (USD) | Who approves |
|---|---|---|---|---|---|---|---|
| [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/) | A freight railroad | United States | Bearing, wheel and traction motor trends per axle from 29 existing wayside detectors, days or weeks before a stop alarm | gpt-oss-120b for the ranked queue; Chronos-2 for per axle trend forecasting; D-FINE and PP-OCRv6 at the yard portal; no training run | One 141 GB GPU card in the railroad's own data center; an NPU edge box at the four camera yard portal | About 54,000 to own the central card (52,000 to 57,000), against about 625,000 to rent | A named person decides every set out and every slow order; the stop alarm to the dispatcher is unchanged |
| [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/) | A regional freight railroad of close to 900 route miles | United States | Every wheel bearing followed across 47 existing wayside detectors, so the dispatcher sees a warming bearing two detectors before the alarm line | gpt-oss-120b drafts the ranked list's wording and never decides; Chronos-2 for per bearing trend forecasting; a deterministic layer ranks and gates; no training run | One 80 GB HBM class GPU and one 48 GB PCIe card at the railroad's dispatch center; nothing installed beside the track | About 53,500 to own the two cards (46,100 to 59,100), against about 86,400 to rent | A dispatcher approves every set out and slow order with car identity re confirmed; the chief mechanical officer owns the thresholds; switched off, the detectors keep alarming |

## What it costs

### [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/)

- One 141 GB GPU card: 39,774
- Support at 8 to 12 percent a year: 9,546 to 14,319
- Power for 26,280 hours at the US industrial average: 2,465
- Total: 51,785 to 56,558, typical 54,171
- Host server, portal edge box, four portal cameras and pilot locomotive sensing: by quotation

### [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/)

- One H100 80 GB PCIe card: 27,295
- Its support at 8 to 12 percent a year: 6,551 to 9,826, typical 8,189
- Its power, 350 W for 26,280 hours at the US industrial or commercial average: 1,419 to 2,130, typical 2,130
- One L40S 48 GB PCIe card: 7,569 to 12,999, typical 10,584
- Its support at 8 to 12 percent a year: 1,817 to 4,680, typical 3,175
- Its power, 350 W at the same two prices: 1,419 to 2,130, typical 2,130
- Total: 46,069 to 59,059, typical 53,502
- Rented in US East (N. Virginia) on the three year EC2 Instance Savings Plan, all upfront: 86,372; on demand: 229,713
- Host servers for both cards, the hardware data diode and the time card: named in the paper and not sized

## Build this with us

Bring your wayside detectors and maintenance records and we design and build the trending system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/rail-transport/). Watch the problem in [AI for railroad wayside detectors](https://codeatoms.ai/blog/ai-for-railroad-wayside-detectors/). Trending runs on a [physical AI](https://codeatoms.ai/physical-ai/) system you own.

## Questions

**What does a hot box detector do?** A hot box detector reads the temperature of every bearing on a passing train and alarms when one reading crosses a threshold, so the dispatcher stops the train. Trended per axle across every hot box, hot wheel, acoustic bearing and wheel impact detector the car passes, and keyed to the serialized bearing, the same readings show a bearing heating up days or weeks before any stop alarm. An owned system does this on one card in the railroad's own data center, and a named person decides every set out.

**Can hot box detector data predict a bearing failure?** Yes, when the readings are trended per axle rather than judged one at a time. In the published design, Chronos-2 forecasts each bearing's trend across every detector the car passes, so a bearing heating up is flagged days or weeks before a single reading crosses the stop threshold.

**What does it cost to own?** About 54,000 US dollars over three years for the central card, support and power (52,000 to 57,000), against about 625,000 to rent the smallest cloud instance that holds one such card on the deepest three year commitment; the host server and portal hardware are priced by quotation. For the bearing watch design, owning the two cards costs about 53,500 (46,100 to 59,100), host servers excluded, against about 86,400 on the three year EC2 Instance Savings Plan, all upfront, in US East and about 229,700 on demand.

