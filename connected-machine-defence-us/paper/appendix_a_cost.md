# Appendix A · What the Farm Equipment Maker's Own Inference Node Costs Over Three Years

The paper is written for a farm equipment maker in the United States, with every model running on the operator's own hardware in its in-country data center, with no cloud service in the path (chapter 1, section 1.3; chapter 3, section 3.4; chapter 7, section 7.1). This appendix therefore prices for the United States, with the national average commercial and industrial electricity prices for power and the AWS US East (N. Virginia) region, us-east-1, as the rental reference. The design has one hardware line: a single inference tier of "one node of eight 80 GB HBM-class GPUs ... about 10 kW to plan" carrying GLM 5.3 open weights, gpt-oss-120b and gpt-oss-20b on vLLM (chapter 7, section 7.1; Table 4, "Hardware class"). There is no edge tier and nothing is placed at the plants or on the machines. The node is priced two ways: owned, from a published builder price with support and power added, and rented, from the AWS price files for us-east-1, on demand and on the two three year all upfront plans. Every input is dated and cited, and the arithmetic is shown.

## A.1 The Answer

Owning the node for three years costs **about 477,000 US dollars**, inside a range of 437,000 to 496,000. Renting the same eight H100 80 GB cards around the clock costs **about 544,000 dollars** on the deepest three year commitment (an AWS EC2 Instance Savings Plan, all upfront, for p5.48xlarge in US East (N. Virginia)), **about 964,000 dollars** on the three year Compute Savings Plan, all upfront, and **about 1.45 million dollars** on demand. Against the deepest commitment, ownership costs **about seven eighths** (476,745 / 543,866 = 0.88, and 0.80 to 0.91 across the range); against on demand, about a third (476,745 / 1,446,451 = 0.33). Renting is a price reference only: every rented option would carry the commands, sessions, orders and the touched list outside the operator's perimeter and put a cloud service in the path, which the operator's own constraint rules out (chapter 3, section 3.4; chapter 7, section 7.3; Table 4, "Ground"). gpt-oss-120b and gpt-oss-20b carry Apache-2.0 and GLM 5.3 carries a bespoke license that permits commercial use (chapter 8, section 8.1; Table 4), so there is no license fee line.

## A.2 What the Hardware Would Cost

| Option | Basis | Three year cost (USD) |
|---|---|---|
| Owned, in the operator's in-country data center | One 8x H100 SXM5 80 GB node with support and power, broken out below | 437,000 to 496,000, typical 477,000 |
| AWS, US East (N. Virginia), on demand | p5.48xlarge, eight H100 cards, 640 GB of HBM3 (AWS 2026c), at 55.04 dollars an hour (AWS 2026b), 26,280 hours; outside the perimeter | 1,446,451 |
| AWS, US East (N. Virginia), three year Compute Savings Plan, all upfront | p5.48xlarge at 36.67866 dollars an hour (AWS 2026a), 26,280 hours; outside the perimeter | 963,915 |
| AWS, US East (N. Virginia), three year EC2 Instance Savings Plan, all upfront | p5.48xlarge at 20.69504 dollars an hour, the deepest three year plan for this instance in the region (AWS 2026a), 26,280 hours; outside the perimeter | 543,866 |

The purchase option priced as the rental reference is the three year EC2 Instance Savings Plan, all upfront, the lowest three year rate the us-east-1 file lists for p5.48xlarge: the partial upfront and no upfront three year Instance plans list 22.016 and 23.77728 dollars an hour (578,580 and 624,867 over three years) (AWS 2026a). Egress, storage, the network link to the region and the operating system's own support are excluded, and the all upfront plans are paid in full on day one, so every rented figure is a floor.

The owned line, item by item:

| Line | Basis | Three year cost (USD) |
|---|---|---|
| Node | Exxact TensorEX 8U HGX H100 server, TS4-193475697, eight NVIDIA H100 SXM5 GPUs with 80 GB of HBM3 each, two AMD EPYC 9004 series processors, six 3000 W power supplies, at its published starting price of 319,924 dollars (Exxact 2026) | 319,924 |
| Support | 8 to 12 percent of hardware value a year (Introl 2026), 10 percent typical, over three years | 76,782 to 115,173, typical 95,977 |
| Power | The paper's own figure for the node, "about 10 kW to plan" (chapter 7, section 7.1; Table 4, "Hardware class"), consistent with the 10.2 kW maximum NVIDIA gives for its own eight H100 system (NVIDIA 2026b) and eight cards of up to 700 W each (NVIDIA 2026a): 10 kW x 26,280 hours = 262,800 kWh, times a power usage effectiveness of 1.6 (above the 1.54 industry average, Uptime Institute 2025) = 420,480 kWh, at the United States average industrial price of 9.64 cents per kWh or the average commercial price of 14.47 cents per kWh, August 2026 (EIA 2026) | 40,534 to 60,843, typical 60,843 |
| **Total** | Low: 8 percent support, industrial price. High: 12 percent, commercial price. Typical: 10 percent, commercial price, because the paper names no state and an in-country data center on the operator's own site is billed with the plants and offices as a commercial load unless the plants' industrial tariff is extended to it | **437,240 to 495,940, typical 476,745** |

The power line is a ceiling: it takes the paper's 10 kW around the clock, while the frontier model answers people rather than doors (chapter 7, section 7.2) and the triage model runs within 16 GB, so the node will rarely hold eight cards at full draw. It uses the national average price because the paper names no state; the operator's own tariff will differ. The builder's starting price is before sales tax, freight and installation, and a written quote will differ.

Why this hardware: the paper's sizing line is explicit, "GLM 5.3 open weights ... at 753 billion parameters filed, runs at INT4 ... so the weights alone occupy 376 GB. The sizing rule applies a 1.2 planning factor ... the GPUs must therefore hold 452 GB in total. One node of eight 80 GB GPUs provides 640 GB" (chapter 7, section 7.1), and Table 4 fixes the class as "80 GB HBM GPU class, one node of eight, about 10 kW to plan". Eight H100 cards at 80 GB are 640 GB, and that is the node priced, as Exxact's HGX H100 server and as p5.48xlarge, whose eight H100 cards carry the same 640 GB (AWS 2026c).

## A.3 What the Price Does Not Include

- **Export control, which is not a line here.** The node is bought and run inside the United States, and the paper makes no export claim; nothing is priced or asserted for it.
- **The OCP Time Card grandmaster and the read-only SPAN capture at the two doors**, which the paper names (Table 4, "Time hardware" and "Sensing") but does not size or count beyond one clock and two doors.
- **The servers for the rest of the stack**: Apache Kafka 4.4, Hyper Ontology, InfluxDB 3 Core, Kubernetes, Harbor, Keycloak, Chrony and Prometheus are chosen by product but not sized in the paper (chapter 4, Table 7; chapter 5, section 5.2).
- **Facilities work** for the node's load and cooling in the operator's data center, which the paper does not discuss beyond "about 10 kW to plan" (chapter 7, section 7.1).
- **Everything the paper's scope boundary keeps out**: replacing, rehosting or consolidating any system of record, and any seat in a line controller's loop or a machine's safety systems (Table 2, "Scope boundary"). The ten source systems and the more than 40,000 connected machines are the operator's own and carry no line here.
- **People**: the eleven person IT team, the five named approvers, the plant IT managers and the general counsel who run, approve and read the record, whom every option carries.
- **Sales tax, freight and installation** on the hardware, which a written quote settles, and residual value at the end of three years.
- **Warranty cover.** The builder's page states no warranty term for this system, so the support line is priced in full and no cover is netted against it.
- **A closed model token comparison**, which is not printed because the paper states no token volume for the work surface.

## A.4 Sources for This Appendix

- AWS. 2026a. EC2 Instance and Compute Savings Plans price file, region index and us-east-1, version 20261214215943 (published 14 December 2026), as read 16 December 2026; p5.48xlarge, Linux, RunInstances: 3 year All Upfront p5 EC2 Instance Savings Plan 20.69504, Partial Upfront 22.016, No Upfront 23.77728; 3 year All Upfront Compute Savings Plan 36.67866 dollars an hour. https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/current/region_index.json and https://pricing.us-east-1.amazonaws.com/savingsPlan/v1.0/aws/AWSComputeSavingsPlan/20261214215943/us-east-1/index.json
- AWS. 2026b. EC2 on demand price data for the AWS pricing page, Linux, shared tenancy, US East (N. Virginia), published 14 December 2026, as read 16 December 2026; p5.48xlarge 55.04 dollars an hour. https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia)/Linux/index.json
- AWS. 2026c. Amazon EC2 P5 instances, p5.48xlarge, eight NVIDIA H100 GPUs, 640 GB HBM3, as read 8 November 2026 for the ep40 appendices and not re-read. https://aws.amazon.com/ec2/instance-types/p5/
- EIA. 2026. Electric Power Monthly, Table 5.6.A, Average Price of Electricity to Ultimate Customers by End-Use Sector, August 2026 data, U.S. Total: commercial 14.47 and industrial 9.64 cents per kWh, as read 8 November 2026 for the ep40 appendices and not re-read. https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a
- Exxact. 2026. Exxact TensorEX 8U HGX H100 Server, TS4-193475697, eight NVIDIA H100 SXM5 80 GB HBM3 GPUs, two AMD EPYC 9004 series processors, six 3000 W power supplies, starting at 319,924.00 dollars, as read 8 November 2026 for the ep40 appendices and not re-read. https://www.exxactcorp.com/Exxact-TS4-193475697-E193475697
- Introl. 2026. GPU infrastructure TCO model, "Vendor support agreements typically cost 8-12% of hardware value annually", as read 2 November 2026 for the ep34 appendices. https://introl.com/blog/gpu-infrastructure-tco-model-5-year-enterprise-ai-deployment
- NVIDIA. 2026a. H100 specifications, H100 SXM, 80 GB, maximum thermal design power up to 700 W (configurable), as read 8 November 2026. https://www.nvidia.com/en-us/data-center/h100/
- NVIDIA. 2026b. DGX H100/H200 User Guide, Introduction, Table 3 Power Specifications, "10.2 kW max", and 8 x NVIDIA H100 GPUs with 640 GB total GPU memory, as read 8 November 2026. https://docs.nvidia.com/dgx/dgxh100-user-guide/introduction-to-dgxh100.html
- Uptime Institute. 2025. Global Data Center Survey 2025, average annual PUE of 1.54, as read 2 November 2026 for the ep34 appendices. https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025
