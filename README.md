# Long COVID literature engine

A local engine over 721,718 research papers on long COVID and the conditions that resemble it
(ME/CFS, POTS, fibromyalgia, mast cell activation syndrome and other post-infectious
illnesses). It does two things with one corpus:

- **Proposes connections the literature has not made yet:** mechanisms and drugs that are
  prominent in the older, related literatures but not yet linked to long COVID, each with the
  papers that support the link.
- **Answers questions from the papers:** retrieval-augmented generation (RAG) over 1.66 million
  passages, where every claim in an answer cites a paper the retriever returned.

What makes it more than a search engine is that **every discovery method is scored before its
output is trusted.** The backtest harness hides everything published after a cutoff date, runs
the method, and asks how highly it ranks a finding the literature went on to make. That turns
"this looks promising" into a number, and it shows which ideas don't work: most of the obvious
ones.

The engine has not found a new treatment, and nothing in it is medical advice. Its output is a
ranked list of research hypotheses for a person to check.

![For 12 landmark long COVID findings, the largest number of months before the literature
linked them at which a method ranked them in its top 50. Borrowing from sister conditions
reached 36 months for five of them; four were never reached.](docs/lead-time.svg)

*Drawn by [`scripts/make_figure.py`](scripts/make_figure.py) from the backtest reports in
[`reports/`](reports/).*

## What the backtests found

Every number below is from [`docs/validation.md`](docs/validation.md) and the reports it cites.

- **Borrowing from related conditions is what works.** Long COVID has existed only since 2020,
  so methods that look for links within its own literature have nothing to work with more than a
  year back. Letting it borrow from decades of ME/CFS, POTS and fibromyalgia research was the
  first method to beat the popularity baseline: median rank 77 against 132 for later landmark
  findings, six months before the literature linked them. With it, five findings were in the top
  50 more than a year ahead; without it, two.
- **Five landmark findings were in the top 50 three years ahead**: GPCR autoantibodies,
  circulating spike protein, viral antigen in the gut, the low-cortisol and Epstein-Barr immune
  profile, and low serotonin. Microclots were in the top 50 a year ahead. Four of the twelve
  scored findings (viral persistence, WASF3, muscle damage after exertion, the blood-brain
  barrier) were never in the top 50 at any lead.
- **Landmark papers are rarely first mentions.** The blood-brain barrier, mitochondria and
  fibrin all appear in long COVID papers from 2020 and 2021, before the papers that made them
  famous. The landmark paper usually confirmed an idea already circulating, so the harness
  measures lead from each finding's first link in the data, not from the famous paper's date.
- **The naive methods fail.** Plain literature-based discovery (the classic "A relates to B,
  B relates to C, so maybe A relates to C") and popularity over a 40-million-relation
  PubMed-wide graph put the landmark findings at median ranks in the hundreds to thousands.
- **Drugs tested in trials:** of 50 drugs tested in registered long COVID trials, half were
  already in the long COVID literature a year before their first trial. Of the 37 that could be
  scored on the gene-level graph, the best method had 5 in its top 50 and 20 in its top 200 a
  year before the trial started. The validation notes call this "real but modest lead".
- **Retrieval:** keyword search (BM25) alone returned 13 of 14 landmark papers in its top 20
  (mean reciprocal rank 0.61). The questions were written by the same person who chose the
  papers, so this shows the pipeline works, not that it is good. The hybrid keyword-plus-vector
  retrieval was built but never scored.

The first hypothesis taken all the way through the loop is a fair sample of what to expect.
The engine proposed fenofibrate, a cholesterol drug, through its effect on fibrinogen. The
evidence dossier then turned up a January 2026 paper that had already proposed it for long
COVID's gut symptoms, with animal data, and no registered trial. The critic's verdict:
plausible, but "a trial-gap flag, not a novel mechanism". Of 450 candidates from four discovery
runs, 150 had their novelty checked: 7 came out novel, 111 already proposed in the literature,
25 already in trials and 7 established.

## How it works

```
Europe PMC, LitCovid, PubTator3 ──► SQLite corpus ──► two time-sliced graphs ──► discovery methods
 (abstracts, MeSH headings,          721,718 papers,   MeSH headings;                  │
  preprints, open full text)         23 conditions     40M dated gene-level            ▼
                                           │           relations                backtest harness
                                           ▼                                           │
                                 passage index (BM25 +                                 ▼
                                 nomic embeddings) ◄──────────── /ask   /hypothesize   /critique
```

1. **Corpus.** Metadata, abstracts and MeSH headings from Europe PMC (which also covers
   preprints) for 23 conditions in three tiers: long COVID and its closest relatives, other
   post-infectious and autoimmune conditions, and context literatures (acute COVID-19, multiple
   sclerosis) used only in backtests. 41,880 papers are long COVID; 59,872 have open-access full
   text. PubTator3 adds 276,405 normalised entities (genes, chemicals, diseases) and 21 million
   paper-to-entity links. Every ingest is resumable and logged; everything lives in SQLite.
2. **Two graphs that see different things.** A co-occurrence graph of curated MeSH headings
   knows concepts such as fibrin, autoantibodies and mitochondria. A PubMed-wide relation graph
   from the PubTator3 bulk dump (40 million relations, each dated by its paper) knows genes such
   as FGB, SERPINF2 and C5AR1 that MeSH can't express. Both can be cut at any date; with the
   date in the row and covering indexes, each method call takes 3 to 8 seconds, so a full
   backtest takes minutes on a laptop.
3. **Discovery methods.** Random and popularity baselines, ABC literature-based discovery,
   degree-weighted path counts, predicate-aware paths, and sister-condition transfer, which
   draws intermediates and popularity from the related literatures while still counting a link
   as known only once a long COVID paper makes it.
4. **Backtest harness, built before any method.** Three gold sets: 14 landmark findings with
   their first disclosure dates, checked against Crossref
   ([`gold/pasc_discoveries.json`](gold/pasc_discoveries.json)); 40 emerging treatment links
   generated from the corpus; and 50 drugs from registered long COVID trials, dated by first
   trial start. Each run reports rank, hits at 10, 50 and 200, mean reciprocal rank, and lead
   time at 0 to 36 months, and is stored in the database.
5. **Hypothesis loop.** `mr discover` writes ranked candidates with their evidence trails;
   `mr novelty` checks each against the corpus and ClinicalTrials.gov. Two Claude Code skills
   close the loop: `/hypothesize` writes a structured hypothesis citing PubMed IDs from the
   dossier, and `/critique` attacks it (abbreviation collisions, popularity confounding,
   circularity, prior work, safety) and records a verdict. Language models never generate or
   rank candidates: they have read about every landmark finding and would "rediscover" them from
   memory, so that step could not be backtested.
6. **Question answering.** Papers are chunked one passage per abstract and one per section of
   open-access full text (boilerplate sections dropped). SQLite FTS5 gives a BM25 index;
   `nomic-embed-text-v1.5`, run on the laptop's GPU, gives vectors in sqlite-vec. `mr ask` fuses
   the two rankings by reciprocal rank, keeps two passages per paper, and filters by condition
   and date. The `/ask` skill writes an answer with an evidence list, a gaps section and a note
   on retrieval quality; it cites only identifiers the retriever returned and declines to answer
   from memory when nothing relevant comes back.

## Running it

Python 3.12 and [uv](https://docs.astral.sh/uv/). All the sources are open and need no API keys;
set `MR_EMAIL` to send a contact address with requests, as Europe PMC and NCBI ask.

```bash
uv sync
uv run pytest -q                     # unit tests; no network or data needed
uv run mr init                       # create data/mr.sqlite and the condition registry
uv run mr ingest epmc                # ~290k records for tiers 1 and 2, about an hour
```

Backtests, discovery and question answering need the rest of the build (annotations, full
text, the PubMed-wide graph, the passage index), which comes to about 20 GB on disk. Every
command, in order, is in [`docs/commands.md`](docs/commands.md). Once it is built:

```bash
uv run mr backtest -m popularity_transfer_mesh -m abc_transfer_mesh
uv run mr ask "Is complement dysregulated in long COVID?" -k 16 -c pasc --since 2023
```

Further reading: [`docs/discovery-design.md`](docs/discovery-design.md) (methods and phase
plan), [`docs/validation.md`](docs/validation.md) (backtest design and every scoreboard),
[`docs/scoping.md`](docs/scoping.md) (data sources and decisions), [`reports/`](reports/)
(raw backtest, discovery and novelty reports).

## Limits

- **Paused, not finished.** Built in September 2026 and paused on 13 September. Embedding
  stopped at 80% of passages (1.32 of 1.66 million). Learned link prediction, a triage UI for
  reviewing hypotheses, and a weekly refresh were planned and never built.
- **No new treatment.** The one hypothesis reviewed end to end had already been proposed in the
  literature. Others (RECOVER-TLC, PolyBio, groups mining drug knowledge graphs) already mine
  long COVID drug repurposing; what differs here is the sister-condition transfer and the
  scoring.
- **Small, self-made evaluation sets.** 14 landmarks and 14 retrieval questions, chosen and
  written by one person. The emerging-treatment gold set was rescored after a change to the
  intermediate filter, and its summary in `docs/validation.md` predates the rescore: the
  committed report has 6 of 40 in the top 50 at six months, not about half.
- **Only keyword retrieval is measured.** There is no score for embedding or hybrid retrieval.
- **Extraction noise.** Entity tagging confuses abbreviations and invents links; the novelty
  check and the critic exist to catch that, and their output still needs a person to read it.
- **Not medical advice.** Every output is a research hypothesis with its evidence, for a person
  to check against the papers.

## License

The code is under the [MIT License](LICENSE). Text and data from the papers and databases it reads
keep their own terms.
