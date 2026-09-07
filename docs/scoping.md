# Scoping: long COVID / post-viral autoimmunity research platform

Date: 2026-09-06. Status: scoping only, no approach committed yet.

Goal: a personal, local-first system for discovering, citation-chasing, reading,
and synthesizing open-access literature and preprints on long COVID (PASC) and
the overlapping post-viral / autoimmune conditions (ME/CFS, POTS and
dysautonomia, MCAS, viral persistence, microclots, endothelial and
mitochondrial dysfunction, neuroinflammation).

Everything below was checked against live APIs or official docs on the date
above. Where a claim from the original briefing turned out to be wrong, it is
called out.

## 1. Corrections to the original briefing

| Item in briefing | Reality |
|---|---|
| "ArXiv Agent" | Does not exist as a product. Generic description of a RAG-over-arXiv pattern. |
| "AiraXiv" | Real (arXiv 2605.21481, ACL 2026 demo) but it is a *publishing* platform prototype, not a discovery tool. Not useful here. |
| "Claude Science" | Real (Anthropic beta, June 2026), but a desktop workbench for genomics/proteomics on paid plans. Not an API or backend for literature work. |
| "Valyu + OpenAlex" | No such integration. Valyu DeepResearch is a paid full-text retrieval API. OpenAlex is separate and free. |
| Sourcely, Scite, Elicit, SciSpace | Real, all commercial SaaS. Elicit has an API since March 2026 (paid tiers). None self-hostable. |
| OpenScholar | Real (AI2, code + weights public). The 45M-paper retrieval datastore needs far more RAM than a laptop. |
| Guide-RAG / LongCOVID-CQ | Real (arXiv 2510.15782, NeurIPS 2025 demo). Dataset introduced inside that paper. No public code or data found. |
| NIH RECOVER / PIC-SURE | Aggregate counts are open to anyone without login. Participant-level data requires dbGaP plus an institutional signing official, so effectively closed to an individual. |
| LitCovid | Real and still updating (weekly releases through 2026W32). Public domain. |
| CMSS Long COVID Resource Repository | Real, but clinician education (webinars, guidance), not a literature corpus. |
| ME Association Research Index | Real, web A-Z index with lay summaries, monthly updates. Not machine-queryable. |
| MECFS-R | German clinical registry and biobank for enrolled patients. Not queryable from outside. |

## 2. Data sources, verified

### 2a. Literature backbone

| Source | Key | Preprints | Citation graph | Full text | Notes |
|---|---|---|---|---|---|
| Europe PMC REST | none | yes, 31+ servers incl. medRxiv, bioRxiv, Research Square, SSRN | yes (refs, cited-by) | OA full-text XML, plus text-mined Annotations API (genes, chemicals, diseases, GO) | Best single free source. Verified: full-text XML and 111 annotations returned for a 2026 microclot review. |
| OpenAlex | free key mandatory since 2026-02-13 | yes (type=preprint) | yes (`referenced_works`, `cited_by_api_url`) | abstract as inverted index only | Credit metered: roughly 1k search calls, 10k list calls, 100 downloads per day free. Full monthly snapshot on S3 free. `pyalex` 0.20 supports keys. |
| LitCovid Long COVID collection | none | no | no | no | Weekly TSV on FTP (`ftp.ncbi.nlm.nih.gov/pub/lu/LongCovid/`): 490k PMIDs scored, 22k classified Relevant, 8.5k manually annotated Relevant. Public domain. Search API with JSON filters works; the TSV export endpoint with filters returns an error. |
| PubMed E-utilities | optional free key | no | weak | abstracts; PMC OA subset XML | 3 req/s without key, 10 with. MeSH heading "Post-Acute COVID-19 Syndrome" (D000094024, 2023). |
| medRxiv / bioRxiv API | none | native | no | metadata + PDF link | `/details/{server}/{from}/{to}/{cursor}`, 30 per page. `/pubs/` maps preprint DOI to journal DOI. |
| Semantic Scholar | key needed in practice | partial | yes, plus recommendations and TLDR | abstract | Unauthenticated calls returned 429 immediately. 1 req/s with key. |
| Crossref | `mailto` polite pool | no | publisher-dependent | no | ~50 req/s. Reference lists missing for some publishers. |
| OpenCitations Index v2 | optional token | no | yes | no | Fallback citation edges. |
| Unpaywall | email param | partial | no | OA PDF link | ~100k/day. Snapshots now come via OpenAlex. |
| CORE | key, ~5 req/10s | partial | no | full text | Not worth it given Europe PMC. |
| ClinicalTrials.gov v2 | none | n/a | n/a | full records | 732 long COVID trials. |

### 2b. Corpus sizing (live queries, 2026-09-06)

| Query | Count |
|---|---|
| OpenAlex, "long covid" OR "post-COVID condition" OR "post-acute sequelae" | 58,182 works (39.6k articles, 5.5k preprints, 1.6k reviews); ~92% OA |
| Europe PMC, same concept plus PASC | 30,889 records |
| Europe PMC, preprints only | 3,141 |
| Europe PMC, with OA full-text XML | 22,041 |
| Europe PMC, mechanistic subset (viral persistence, endothelial, microclot, mitochondri*, autoantibod*) | 7,986 |
| PubMed, MeSH "Post-Acute COVID-19 Syndrome" | 5,354 |
| LitCovid Long COVID release, classified Relevant | 22,084 |
| medRxiv, all subjects | ~46 new preprints per day |

Adding ME/CFS, POTS and MCAS literature roughly doubles the corpus. Full text
for the OA subset is on the order of 20 to 40k XML documents, which fits
comfortably in SQLite plus a local vector index on a laptop.

### 2c. Domain-specific sources beyond literature

- RECOVER publications list (recovercovid.org/publications) and RECOVER-TLC public trial list (fnih.org): open.
- Patient-Led Research Collaborative: open registry plus the Patient-Generated Hypothesis Journal. Good source of mechanistic hypotheses.
- PolyBio LongCOVID Research Consortium: preprints and symposia open, no data access.
- Solve M.E. You+ME, Open Medicine Foundation Data Center: application-gated.
- Omics: GEO (e.g. GSE224615, GSE169687, GSE251849, GSE217948), PRIDE (PXD045508), Metabolomics Workbench (MTBLS9103), ImmPort. Low tens of relevant datasets, all open, found by programmatic search rather than any index.
- Living reviews: Cochrane long COVID interventions (BMJ 2024, PMID 39603702), COVID-NMA, NICE. Many "living" reviews are stale; check update dates.

## 3. Tooling survey

### 3a. Self-hostable and worth using

| Tool | Role | Status |
|---|---|---|
| PaperQA2 (Future-House/paper-qa) | grounded-citation RAG over a local corpus | 9.2k stars, Apache-2.0, active (Aug 2026). Works with Ollama and Claude. |
| docling | PDF to structured text | 66k stars, MIT, pure Python, CPU-friendly. Only needed for PDFs not in PMC. |
| GROBID | reference-list extraction from PDFs | 5.1k stars, Docker, CPU-only. Best reference fidelity. |
| Local Citation Network | forward/backward citation graph UI over OpenAlex/S2/Crossref | GPL-3.0, static HTML/JS, no account. |
| ASReview | active-learning abstract screening | 1k stars, Apache-2.0, maintained. |
| Zotero + Better BibTeX + zotero-mcp (54yyyu) | reading, annotation, BibTeX | mature, free. Optional. |
| SPECTER2 / SciNCL | paper-level embeddings (title+abstract, 512 tokens) | open weights, run on Apple Silicon. |
| nomic-embed-text (already pulled in Ollama) | chunk-level embeddings | local. |
| sqlite-vec or LanceDB | vector store | both embedded, no server. |
| paper-search-mcp (openags), pubmed-mcp-server (cyanheads) | ad-hoc multi-source search from Claude Code / Desktop | 2.6k and 147 stars, active. Thin wrappers over the APIs above. |

### 3b. Not worth building on

- Commercial SaaS (Scite, Elicit, SciSpace, Sourcely, Valyu): fine for occasional manual use, no self-host, lock-in.
- OpenScholar full stack: RAM requirements.
- STORM: good for topic overviews but stale and not citation QA.
- nougat: unmaintained. PyMuPDF: AGPL.
- CORE: key plus tight limits, redundant with Europe PMC.

## 4. Constraints

- Metadata from PubMed, LitCovid, OpenAlex, Europe PMC is freely reusable. Full text stays under publisher licence; PMC "free to read" does not mean redistributable. Keep full text local, do not publish the corpus.
- Preprints are unreviewed. Store the version and DOI, tag `is_preprint`, and record when a preprint gets a published DOI (medRxiv `/pubs/` or Europe PMC linkage).
- OpenAlex daily credit budget: bulk work should use the S3 snapshot or Europe PMC; live OpenAlex calls reserved for citation lookups.
- Patient registries require formal requests even for aggregates. Do not scrape them.
- Free keys to obtain: OpenAlex (required), NCBI (raises PubMed rate), Semantic Scholar (optional).

## 5. Recommended approach

Local-first pipeline in Python with uv, following the `personal-feed` pattern
already in this workspace. SQLite as system of record, files on disk, no
services beyond Ollama. Phased so each phase is useful on its own.

Phase 0, corpus. Seed set = LitCovid Relevant PMIDs union a Europe PMC query
covering PASC, ME/CFS, POTS, MCAS. Pull metadata and, where available,
Europe PMC full-text XML and annotations. Store in SQLite (`papers`,
`authors`, `concepts`, `sections`, `annotations`). Weekly incremental refresh
from LitCovid releases, Europe PMC, and the medRxiv/bioRxiv API. Deliverable:
a queryable local corpus of roughly 30k papers with 20k+ full texts.

Phase 1, citation chasing. Starting from the seed reviews in `docs/seeds.md`,
walk references and cited-by two hops via OpenAlex (free key) with Europe PMC
citation endpoints as key-free fallback. Store edges in a `citations` table.
Rank candidates by in-corpus citation count, recency, and mechanism cluster.
Deliverable: a citation graph and a ranked reading list per mechanism cluster.

Phase 2, retrieval and synthesis. Chunk full text, embed with nomic-embed-text
into sqlite-vec (or LanceDB), paper-level SPECTER2 vectors for clustering and
near-duplicate detection. Run PaperQA2 over the same corpus for grounded
question answering, with Claude for synthesis and gemma3:12b for cheap
classification. Expose the corpus as a small MCP server so Claude Code and
Claude Desktop can query it directly. Deliverable: ask a mechanistic question,
get an answer with citations into the local corpus.

Phase 3, monitoring and triage. Weekly job classifies new items by mechanism
cluster with the local LLM and feeds a swipe-triage UI reused from
`personal-feed`. Right-swipes become reading list plus positive signal for
ranking. Notes live as Markdown in this repo (Obsidian-compatible).

Phase 4, optional. ClinicalTrials.gov trial tracker, GEO/PRIDE dataset index,
ASReview for formal screening if a systematic-review-style question arises.

## 6. Generative extension

The project is to generate hypotheses (missed connections and treatments), not only retrieve papers. See `docs/discovery-design.md` for the added substrate (PubTator3 relations, open knowledge graphs, sister-condition corpora), the discovery methods, the hypothesis loop, the backtest harness, and the revised phase plan that supersedes section 5.

## 7. Decisions (recorded 2026-09-07)

1. Approach: generative. The project is a discovery engine that proposes missed connections and treatments, not a paper reader. Design in `docs/discovery-design.md`.
2. System of record: SQLite.
3. Retrieval and RAG: whichever produces the best results, chosen by measurement. Methods are scored by lead-time backtesting against landmark discoveries (`docs/validation.md`); RAG is an internal tool for novelty checks and critique, not a deliverable.
4. LLM steps: Claude Code skills and prompt templates over a project CLI, using the existing subscription; `claude -p` for batches; gemma3:12b for cheap pre-filtering; API only as an optional fallback.
5. Triage UI: copy from `personal-feed`, pointed at hypotheses rather than papers.

Open: scope breadth (decision 1 from the previous list). The discovery design assumes the broad set (PASC plus ME/CFS, POTS, MCAS and the sister conditions in `docs/discovery-design.md` section 2c) because transfer from older literatures is one of the main methods.
