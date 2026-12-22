# OT exposure check for US critical infrastructure

Canonical: https://codeatoms.ai/ot-exposure-check/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

Pick your operation and answer 10 yes or no questions with your plant or IT manager. In about two minutes you get an exposure level, your top three exposures in plain words, and the nearest published design for each. It runs in your browser: your answers never leave it.

Run it in the browser: https://codeatoms.ai/ot-exposure-check/

## The questions

Yes is the safe answer to each. Not sure counts as no.

1. Is the control network cut off from the office network, so a computer on IT cannot reach a controller directly? If no: Office IT can reach the control network directly. An intruder who lands on one laptop can walk to the controllers.
2. Do vendors connect only when someone on your side opens a session for them, with no standing remote access? If no: Vendors keep standing remote access. Every always on vendor connection is a door someone else holds the key to.
3. Is there a current list of every controller, PLC, RTU and networked device, with its firmware version? If no: There is no current inventory of controllers and devices. You cannot defend or patch a device you do not know you have.
4. Does plant data leave the control network only through a one way path, such as a hardware data diode? If no: Plant data leaves on a two way path. A connection that carries data out can carry commands in.
5. Does a named person approve every change to the control systems before it is made? If no: Changes to control systems go in without a named approver. Nobody can say who allowed a change, or stop a bad one in time.
6. Could you keep operating safely on paper or by hand for 72 hours if the networks went down? If no: The operation cannot run on paper for 72 hours. A ransomware hit on IT becomes an outage.
7. Are OT logs kept somewhere an attacker who owns your IT network cannot erase? If no: OT logs can be erased from IT. After an incident there may be no record of what happened.
8. Do you know which plant systems would stop if ransomware hit your IT network? If no: Nobody has mapped what an IT ransomware hit would stop. The first time you find out is during the outage.
9. For devices with known vulnerabilities, has a named person decided to patch or accept each one? If no: Known vulnerabilities sit on devices with no decision against them. Open and unowned is how most intrusions start.
10. Has the team practiced an OT incident in the last twelve months, with the people who would make the calls? If no: The team has not practiced an OT incident this year. The first rehearsal would be the real one.

## Published answers by operation

- **Water or wastewater utility.** [Water cybersecurity you own](https://codeatoms.ai/water-cybersecurity/), [IT OT segmentation you own](https://codeatoms.ai/it-ot-segmentation/), [SCADA security you own](https://codeatoms.ai/scada-security/), [Critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/); designs: [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/), [Industrial Data Ontology for a Water Utility in the United States](https://codeatoms.ai/water-utility-ontology-us/).
- **Gas utility or pipeline.** [Pipeline cybersecurity you own](https://codeatoms.ai/pipeline-cybersecurity/), [Water cybersecurity you own](https://codeatoms.ai/water-cybersecurity/), [IT OT segmentation you own](https://codeatoms.ai/it-ot-segmentation/), [Critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/); designs: [Pipeline Integrity Watch](https://codeatoms.ai/pipeline-integrity-gas-transmission-us/), [Sovereign AI Reference Architectures for Water, Wastewater and Gas Control Defense at a Municipal Utility in the United States](https://codeatoms.ai/water-gas-control-defence-us/).
- **Hospital or imaging center.** [Medical device cybersecurity you own](https://codeatoms.ai/medical-device-cybersecurity/), [OT incident response you own](https://codeatoms.ai/ot-incident-response/), [Critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/); designs: [Sovereign AI Reference Architectures for Hospital Imaging Continuity and Defense at an Outpatient Imaging Group in the United States](https://codeatoms.ai/hospital-imaging-defence-us/).
- **Railroad.** [Critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/), [Hot box detector readings, trended per axle](https://codeatoms.ai/hot-box-detector/); designs: [Wayside Trend Watch](https://codeatoms.ai/wayside-detector-trending-rail-us/), [Sovereign AI Reference Architectures for Wayside Bearing Watch on a Freight Railroad in the United States](https://codeatoms.ai/wayside-bearing-watch-us/).
- **Port or terminal.** [Critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/), [A port digital twin you own](https://codeatoms.ai/port-digital-twin/); designs: [Port Twin](https://codeatoms.ai/port-digital-twin-us/), [Sovereign AI Reference Architectures for Passing Vessel Safety at a Public River Port in the United States](https://codeatoms.ai/passing-vessel-safety-us/).
- **Mine.** [Mining cybersecurity you own](https://codeatoms.ai/mining-cybersecurity/), [Critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/); designs: [Sovereign AI Reference Architectures for Wellfield Control and Defense at an In Situ Recovery Uranium Mine in the United States](https://codeatoms.ai/in-situ-recovery-uranium-us/), [Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States](https://codeatoms.ai/tailings-monitoring-us/).
- **Power grid or electric utility.** [SCADA security you own](https://codeatoms.ai/scada-security/), [OT incident response you own](https://codeatoms.ai/ot-incident-response/), [IT OT segmentation you own](https://codeatoms.ai/it-ot-segmentation/), [NERC CIP compliance evidence you own](https://codeatoms.ai/nerc-cip-compliance/), [Critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/); designs: [Grid Context Watch](https://codeatoms.ai/ot-security-cip-evidence-us/), [A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States](https://codeatoms.ai/ot-vulnerability-utility-us/).
- **Factory or plant.** [OT incident response you own](https://codeatoms.ai/ot-incident-response/), [Critical infrastructure cybersecurity you own](https://codeatoms.ai/critical-infrastructure-cybersecurity/); designs: [Sovereign AI Reference Architectures for Connected Machine Defense at a Farm Equipment Maker in the United States](https://codeatoms.ai/connected-machine-defence-us/), [Depot Operating Object Model](https://codeatoms.ai/factory-ontology-rebuild-depot-us/).

## Build this with us

Bring the result, one operation and the person who approves changes. We start from the nearest published design and build the owned system with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/)

