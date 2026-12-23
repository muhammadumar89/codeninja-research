# Physical AI for healthcare: questions answered

Canonical: https://codeatoms.ai/sectors/healthcare/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)



[Medical device cybersecurity you own](https://codeatoms.ai/medical-device-cybersecurity/): scanners, the image archive, worklists and scanner makers' remote sessions on one owned model, fault or attack in five minutes and a named person approving every change, from one worked imaging group design with costs.
[Hospital ransomware recovery you own](https://codeatoms.ai/hospital-ransomware-recovery/): the clean machines back first, one named manager's approval at a time, while staff work on paper downtime procedures, from one worked imaging group design with costs.

## What does a physical AI system for healthcare look like?

A complete physical AI design for healthcare names what to sense, which existing systems to join, the object model that joins them, the models and hardware, the three-year cost and the person who approves every action. CodeNinja Atoms has published 1 such reference architecture for healthcare, each free to reuse under CC BY 4.0. Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States (United States): An open reference architecture for system design in physical AI, built for a physician owned outpatient imaging group in the United States with about a dozen centers across MRI, CT, X-ray, ultrasound and mammography, more than a thousand exams a day, a six-person IT team and no security operations staff, where owning the four inference GPUs that run it costs about 53,700 US dollars over three years. After a run of intrusions at a large imaging provider in the United States interrupted reading at some of its centers, the design answers two questions under pressure: if the interface server were reached tonight, which scanners, worklists and studies did it touch and which centers can keep scanning while it is cut off; and when a scanner stops sending images, is that a fault or an attack, within five minutes. One object model joins the nine systems the group already runs, scanner service logs and archive arrival feeds leave the scanning network one way through a hardware data diode, and every change to a scanner, a worklist, the interface server or an account is held until a named person says yes. It covers medical device cybersecurity from the provider's side: the scanners, the picture archiving and communication system (PACS), the modality worklist and the scanner makers' remote service sessions.

## Which AI models can a healthcare operator run on its own hardware?

Each published healthcare design names its models and why, and every model is open-weight or no model is used at all, so the operator can run it on hardware it owns. Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States: Two open weight models, Apache-2.0, United States origin, self hosted: gpt-oss-120b (120B parameters, 4-bit) as the work surface for the morning brief, the triage narrative, the held requests and ontology maintenance; nomic-embed-text-v2-moe (about 475M parameters) for retrieval over service logs, held requests, register text and past triage verdicts; nothing is trained, fine tuned or distilled.

## How much compute and hardware does AI in healthcare need?

The compute follows from the models: the published healthcare designs size it as follows, from no new hardware to a full GPU node. Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States, compute: One tier, the main center machine room, on the operator's own hardware: one dual socket server with four 48 GB class GPUs (192 GB) holds the work surface model at about 72 GB with KV cache and activations, leaving about 120 GB of KV cache ceiling, and the embedder under 1 GB; no compute at the centers.

## Is it cheaper to own AI hardware or rent cloud GPUs in healthcare?

Each healthcare design prices three years of ownership in its Appendix A, with every price cited, against renting the same capacity from a cloud region at its deepest three-year commitment where hardware is bought. Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States: three-year cost, About 53,700 US dollars to own the four 48 GB cards for three years (a range of 48,800 to 59,400: cards, support and power at national average prices, host server excluded), against about 103,700 to rent the same four GPUs on the deepest three year commitment in AWS US East (N. Virginia), so ownership costs about half of it, and about 275,700 on demand, against which it costs about a fifth. Renting is a price reference only, because every rented option would put records that carry patient identifiers outside the operator's network (Appendix A).

## What ontology or object model does a healthcare AI system need?

The object model is the part that makes the system an ontology rather than a pipeline: typed objects for the things in the healthcare operation, with properties, status values and typed links. Every published design ships its object model as hyper-ontology/1 JSON that loads into Hyper Ontology. Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States: Imaging Center, Scanner, Reading Workstation, Order, Study, Report, Worklist Entry, Staff or Vendor Account, Login Event, Remote Service Session, Software Version Register Entry, Interface Exchange Record, Door Request, Morning Brief, One-Hour Intrusion Report.

## Who approves the decisions an AI system makes in healthcare?

In every published healthcare design a named person makes the decision that changes the physical world; the system prepares it. Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States: The platform never sits in the image path and reads every system one way. Every request that would change a scanner, a worklist, the interface server or an account becomes a door request held until it is a known thing, an allowed move and a yes from a named person; center managers and lead technologists approve at the doors under an alert budget they set, the compliance and privacy officer owns the scoping of replicated fields, and the medical director and compliance officer receive the plain one-hour report after any disconnect; switched off, every scanner keeps scanning as it does today.

## Sources

- [Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/) (United States)
