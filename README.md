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

## Ask questions

The corpus doubles as a question-answering source. `mr index` chunks papers (one chunk per abstract,
section chunks for downloaded open-access full text), indexes them with FTS5 (BM25) and embeds them
with `nomic-embed-text-v1.5` on Apple MPS into sqlite-vec; `mr ask` returns the passages that best
match a question by reciprocal-rank fusion of both. Retrieval is measured, not assumed:
`gold/qa_eval.json` holds questions with the papers they must surface.

```bash
uv run mr fulltext -t 1                     # open-access full-text XML for tier-1 papers (~80k eligible, ~4 h at the Europe PMC pacing)
uv run mr index build -t 2                  # chunk abstracts (tier<=2) and any downloaded full text; idempotent
uv run mr index embed                       # embed unembedded chunks, abstracts first; resumable
uv run mr index eval --k 20                 # any-hit@k, recall@k, MRR on gold/qa_eval.json (add --no-dense for BM25 alone)
uv run mr ask "Is complement dysregulated in long COVID?" -k 16 -c pasc --since 2023   # passages with PMIDs, preprint flags, sections
```

In Claude Code, `/ask <question>` runs the retrieval and writes a cited answer with an evidence
list, a gaps section and a retrieval note; it refuses to answer from memory when nothing relevant
comes back.

## Tests

```bash
uv run pytest -q
```
