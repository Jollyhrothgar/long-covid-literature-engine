# medical_research

Personal, local-first discovery engine for long COVID (PASC) and overlapping
post-viral / autoimmune conditions (ME/CFS, POTS, MCAS, fibromyalgia and other
sister conditions). It builds a dated evidence graph from open literature and
preprints, proposes connections and treatments that the literature has not
made, and scores each method by how far ahead of time it would have found
known discoveries.

Status: substrate, harness and evidence graphs built and scored with baseline
methods; sister-condition transfer methods implemented. See
`docs/validation.md` section 5 for the current scoreboard.

## Layout

- `docs/scoping.md` — verified data sources, tooling survey, corpus sizing, decisions
- `docs/discovery-design.md` — generative layer: substrate, open knowledge graphs, discovery methods, hypothesis loop, phase plan
- `docs/validation.md` — lead-time backtesting design
- `docs/seeds.md` — MeSH terms, search strings, mechanism clusters, landmark reviews
- `gold/pasc_discoveries.json` — hand-verified gold set of landmark connections with disclosure dates
- `src/mr/` — the `mr` package: sources (Europe PMC, PubTator3, LitCovid, MeSH), SQLite schema, methods, backtest
- `scripts/` — one-off probes and demos
- `data/` (gitignored) — `mr.sqlite` corpus, `global.sqlite` PubMed-wide relation graph, full text, caches, logs
- `reports/` — backtest reports

## Setup

```bash
uv sync
uv run mr init                       # create data/mr.sqlite and load the condition registry
uv run mr conditions                 # list conditions and tiers
```

## Build the substrate

```bash
uv run mr ingest epmc                # metadata + abstracts + MeSH headings for tier 1-2 conditions (~290k records, ~1 h)
uv run mr ingest litcovid            # tag PASC papers from the LitCovid Long COVID weekly release
uv run mr ingest mesh                # MeSH descriptors; link curated headings as entities
uv run mr annotate pubtator          # PubTator3 entities + relations per PMID (batches of 100)
uv run mr annotate epmc -t 1         # Europe PMC text-mined annotations (covers preprints), tier 1
uv run mr fulltext -t 1              # OA full-text XML from Europe PMC, tier 1
uv run mr ingest pubtator-bulk       # PubMed-wide relation graph (40M rows) into data/global.sqlite, with PMID dates
uv run mr ingest epmc -c covid19_acute   # tier-3 context literature when needed for backtests
uv run mr stats
```

All ingest commands are resumable and record runs in `ingest_runs`.

## Backtest

```bash
uv run mr backtest                                   # random, popularity, abc on the local corpus
uv run mr backtest -m abc_global -m popularity_global # same over the PubMed-wide graph
uv run mr backtest -m dwpc_transfer_mesh              # intermediates borrowed from sister conditions
uv run mr ingest mesh-graph                           # (re)build the MeSH co-occurrence graph after ingest changes
uv run mr auto-gold --condition pasc --kind treatment # emerging-link gold from the corpus itself
uv run mr sql "SELECT ..."                            # read-only queries
```

Reports land in `reports/` and in the `backtests` table.

## Discover

```bash
uv run mr discover --condition pasc --kind treatment --method treat_transfer_global --top 150   # ranked candidates + evidence trails -> hypotheses table, reports/discover_*.md
uv run mr novelty --run <id>                       # corpus mentions + ClinicalTrials.gov -> status novel/proposed/in_trial/established, reports/novelty_*.md
uv run mr sql "SELECT rank, name, status FROM hypotheses WHERE run_id=<id> AND status='novel'"
```

Then, in Claude Code: `/hypothesize <id>` writes a structured, PMID-cited hypothesis from the dossier
(`uv run mr show --hyp <id>`) and stores it; `/critique <id>` attacks it and stores a verdict;
`uv run mr queue` lists candidates awaiting review. Gold sets: `gold/pasc_discoveries.json` (landmarks),
`gold/auto_*.json` (emerging MeSH links), `gold/trials_pasc_treatment.json` (drugs chosen for PASC trials).

## Tests

```bash
uv run pytest -q
```
