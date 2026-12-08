---
{
 "title": "State of the Dataset: 8 December 2026",
 "subtitle": "Forty four designs, 643 ontology objects and 565 register rows, unchanged for a month, while downloads across the 45 DOIs passed 1,100 and five video posts walked existing designs end to end.",
 "author": "CodeNinja Atoms",
 "author_role": "Research distribution",
 "author_url": "https://codeatoms.ai/about/",
 "date": "2026-12-08",
 "tags": [
  "Engineering",
  "Ontologies",
  "Dataset"
 ],
 "audience": "For engineers and their coding agents who build on the open dataset of physical AI system designs and want to know what is in it this week, what changed and where the gaps are.",
 "description": "Weekly dataset note: 44 designs, 643 ontology objects, 565 register rows, 27 of 39 grid cells, 1,126 Zenodo downloads across 45 DOIs.",
 "cover_photo": "plant.jpg",
 "cover_position": "center",
 "cover_credit": "Photo by Johannes Plenio on Pexels (https://www.pexels.com/photo/3105242/), Pexels License",
 "cover_line": "Weekly note on the open dataset",
 "cluster": "dataset",
 "owned_keyword": "ontologies"
}
---

This is the fifth note on the open dataset behind CodeNinja Atoms. It goes out on Tuesdays. The design, object, register and cost numbers below are computed from the published tables in the dataset folder of the repository and nothing else, so you can rerun the count yourself and get the same answer. The reach numbers come from the public Zenodo and OpenAlex APIs, read this morning.

## What is in it

The dataset holds 44 designs, the same 44 as on 24 November. The last design was dated 7 November, so the tables have not grown for a month. Each design is a complete reference architecture for putting intelligence into a physical operation on the operator's own hardware, reasoned on CodeNinja Praxis and published with a DOI.

Together they carry 643 ontology objects joined by 560 typed links, 565 rows in the model and hardware register, and 384 cost lines. Every object model can be browsed object by object on the [industrial ontology examples](https://codeatoms.ai/industrial-ontology-examples/) page, and what [ontologies](https://codeatoms.ai/ontologies/) for physical operations are, and how these ones are built, is answered on its own page.

## What changed

No design was added or corrected. What grew was the way into the designs. Five short videos, each about one real problem in the United States, now have a written post that walks the design behind it, from the data sources to the object model, the models, the compute, the three year cost and the person who approves:

- [Patching a utility's control network](https://codeatoms.ai/blog/ai-for-utility-ot-patch-management/), on the OT vulnerability design
- [Mapping vegetation near power lines from lidar](https://codeatoms.ai/blog/ai-for-lidar-vegetation-mapping/), on the vegetation mapping design
- [Drone watch for ports and wreck sites](https://codeatoms.ai/blog/ai-drone-watch-for-ports-and-wreck-sites/), on the port digital twin
- [Wafer defect review](https://codeatoms.ai/blog/ai-for-wafer-defect-review/), on the wafer inspection design
- [Seeing every device on a water plant's network](https://codeatoms.ai/blog/ai-for-water-plant-network-visibility/), on the OT security and evidence design

If you use the dataset to explain a design to someone who does not read JSON, these posts are the shortest path.

## Who is reading it

All 45 DOIs, the 44 designs and the monthly release, are indexed in OpenAlex. Across the 45 Zenodo records there have been 1,277 views and 1,126 downloads since the first record went up on 3 October, against 1,023 and 824 two weeks ago.

## Coverage against the grid

The goal is thirteen sectors in three countries, Pakistan, Saudi Arabia and the United States, which is 39 cells. The designs touch 12 of the 13 sectors and fill 27 of the 39 cells, unchanged. By country, 19 designs are in the United States, 13 in Saudi Arabia and 11 in Pakistan, with one more in Germany outside the grid.

The 12 empty cells are the same as last time. Defense and intelligence has no design, which is 3 cells. Pakistan holds 7 of the other 9. The next builds we would pick are maritime and ports in Pakistan or warehousing and intralogistics in Pakistan, then oil and gas in Saudi Arabia: each has a neighbour design in another country to carry across.

## Using it

The tables are newline delimited JSON, one row per design, object, register row, cost line or full text, and every row carries its design_id and DOI. The object models import into Hyper Ontology as hyper-ontology/1 JSON. Everything is CC BY 4.0. The full set is on Hugging Face as CodeNinjatools/vertical-driven-architectures and in the dataset folder of the repository, and each design's canonical page is on [codeatoms.ai](https://codeatoms.ai/). If one of these designs is close to an operation you run, [build it with us](https://codeatoms.ai/co-build/).

Learn more at https://codeatoms.ai
