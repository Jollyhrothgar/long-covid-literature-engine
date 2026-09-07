# medical_research

Personal, local-first discovery engine for long COVID (PASC) and overlapping
post-viral / autoimmune conditions (ME/CFS, POTS, MCAS). It builds a dated
evidence graph from open literature and preprints, proposes connections and
treatments that the literature has not made, and scores each method by how
far ahead of time it would have found known discoveries.

Status: design agreed, nothing built yet.

- `docs/scoping.md` — verified data sources, tooling survey, corpus sizing, recommended phased approach, open decisions
- `docs/discovery-design.md` — generative layer: entity/relation substrate, open knowledge graphs, discovery methods, hypothesis loop, backtest harness
- `docs/validation.md` — lead-time backtesting against a verified gold set of landmark discoveries
- `docs/seeds.md` — MeSH terms, search strings, mechanism clusters, landmark reviews for citation chasing
- `scripts/probe_sources.sh` — re-run the live API probes behind the corpus-size numbers
- `scripts/pubtator_transfer_demo.py` — naive cross-condition treatment transfer via PubTator3, with its known false positives
