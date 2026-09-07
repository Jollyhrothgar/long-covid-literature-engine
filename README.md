# medical_research

Personal, local-first research platform for long COVID (PASC) and overlapping
post-viral / autoimmune conditions (ME/CFS, POTS, MCAS).

Status: scoping. No pipeline built yet.

- `docs/scoping.md` — verified data sources, tooling survey, corpus sizing, recommended phased approach, open decisions
- `docs/discovery-design.md` — generative layer: entity/relation substrate, open knowledge graphs, discovery methods, hypothesis loop, backtest harness
- `docs/seeds.md` — MeSH terms, search strings, mechanism clusters, landmark reviews for citation chasing
- `scripts/probe_sources.sh` — re-run the live API probes behind the corpus-size numbers
- `scripts/pubtator_transfer_demo.py` — naive cross-condition treatment transfer via PubTator3, with its known false positives
