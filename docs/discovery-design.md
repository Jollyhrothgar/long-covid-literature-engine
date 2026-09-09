# Discovery layer: generating hypotheses, not just retrieving papers

Date: 2026-09-07. Extends `docs/scoping.md`. Goal: use AI to surface
connections and treatments that people may have missed, with provenance and a
way to test whether the method actually works before trusting its output.

## 1. Principle

"Generative" here means hypothesis generation over a structured evidence
graph, with every hypothesis carrying the literature paths that support it,
a novelty check, an adversarial critique, and a backtest showing the method
recovers discoveries that were later confirmed. Free-form LLM brainstorming
over abstracts is cheap and produces plausible-sounding noise; the structure
is what makes outputs worth a human's time.

This is the literature-based discovery (LBD) lineage: Swanson's ABC model
(fish oil and Raynaud's, 1986), SemMedDB predication graphs, Hetionet /
Rephetio metapath scoring, DRKG (drug repurposing KG built for COVID-19), and
2025 agent systems: FutureHouse's Robin (literature agents proposed ripasudil
for dry AMD), Google's AI co-scientist (generate, debate, rank), MIT's
SciAgents. None of these is long COVID specific. That is the opportunity.

## 2. Substrate to add

### 2a. Entity and relation layer (verified 2026-09-07)

PubTator3 (NCBI, free, no key, bulk on FTP at `ftp.ncbi.nlm.nih.gov/pub/lu/PubTator3/`)
annotates every PubMed abstract and PMC full text with normalized entities
(disease MeSH, gene NCBI Gene ID, chemical MeSH, species, variants, cell
lines) and extracted relations (treat, cause, associate, stimulate, inhibit,
prevent, correlations). Live probe:

| Entity | Relations in PubTator3 | Of which "treat" |
|---|---|---|
| Post-Acute COVID-19 Syndrome (`@DISEASE_Post_Acute_COVID_19_Syndrome`) | 2,094 | 523 |
| Fatigue Syndrome, Chronic | | 293 |
| Postural Orthostatic Tachycardia Syndrome | | 180 |
| Fibromyalgia | | 358 |

Endpoints: `pubtator3-api/search/`, `publications/export/biocjson?pmids=`,
`relations?e1=&type=&e2=`, `entity/autocomplete/`. Entity IDs use underscores
(`Post_Acute_COVID_19_Syndrome`), not hyphens.

Europe PMC's Annotations API covers the same ground for its OA full text and
adds Gene Ontology terms, experimental methods, and accession numbers. Use
both; union by MeSH / Gene ID.

Known noise, seen in the probe: "Paclitaxel treats PASC", "Levodopa treats
POTS" (77 papers, almost certainly an abbreviation collision). Relation
extraction has real precision and recall problems. Treat these edges as
candidates with a paper count, never as facts.

### 2a-bis. PubMed-wide graph from PubTator3 bulk files (found 2026-09-07)

The FTP dump (`ftp.ncbi.nlm.nih.gov/pub/lu/PubTator3/`, monthly, public
domain) contains every extracted relation in PubMed with its PMID in a
single 284 MB file (`relation2pubtator3.gz`), plus per-type entity mention
files (`disease2pubtator3.gz` 2.0 GB, `chemical2pubtator3.gz` 1.7 GB,
`gene2pubtator3.gz` 721 MB, `bioconcepts2pubtator3.gz` 5.7 GB for all).
That gives the bridging "B literature" for every method without ingesting
36 million papers. Time slicing needs a date per PMID; PMIDs are assigned
roughly in order, so a lookup table built from a few thousand sampled PMIDs
(dates from Europe PMC) interpolates to month precision, and exact dates
are used for every paper in the local corpus. Phase 2 builds the evidence
graph from this file first and treats the per-paper API annotations as the
high-resolution layer (full text, sentence provenance) on top.

Acute COVID-19 (446k records) and multiple sclerosis (70k) are registered
as tier-3 context conditions and ingested as metadata only, because the
2021-2022 gold entries and the EBV-MS entry need them as A or B literature.

### 2b. Open knowledge graphs to merge

| Graph | Content | Access |
|---|---|---|
| Hetionet | 47k nodes, 2.2M edges: compounds, genes, diseases, pathways, symptoms, side effects | open, JSON/TSV |
| PrimeKG (Harvard) | 4M relations incl. drug indications, contraindications, phenotypes | open, Dataverse |
| DRKG | drug repurposing KG built for COVID, with pretrained embeddings | open, GitHub |
| CTD | chemical-gene-disease curated interactions | open, TSV |
| Open Targets | disease-target associations, drug mechanisms, clinical precedence | open, GraphQL + Parquet |
| ChEMBL / DrugCentral | drug targets, mechanisms, approval status | open |
| Reactome / WikiPathways | pathways | open |
| HPO / Mondo (Monarch) | phenotype and disease ontologies, phenotype-disease annotations | open |
| ClinicalTrials.gov v2 | which drug has been trialled for which condition | open, already scoped |
| openFDA labels / FAERS | contraindications, interactions, adverse events | open, optional |
| LINCS L1000 | drug-induced transcriptomic signatures | open, optional, Phase 7 |

Normalization: MeSH (from PubTator3) to Mondo / ChEBI / HGNC via the
ontology cross-references shipped with Mondo and PrimeKG. UMLS is not needed.

### 2c. Sister-condition corpus expansion

The long COVID literature is young (2020 on) and sparse, so co-occurrence
signals are weak. The ME/CFS literature goes back to the 1980s. Add the
literature for conditions sharing mechanisms or phenotype so the graph has
somewhere to transfer from:

ME/CFS, POTS and dysautonomia, fibromyalgia, MCAS, post-Lyme, Q fever fatigue
syndrome, post-Ebola syndrome, chikungunya arthritis, Gulf War illness,
post-sepsis syndrome, post-ICU syndrome, post-dengue, MIS-C, EBV-associated
MS and Sjogren's, Guillain-Barre, small fiber neuropathy, long influenza.

## 3. Discovery methods

Each method produces the same output shape: candidate (A, C) link, the B
paths that support it, paper counts per edge, source databases, and a
novelty score. Methods are ranked by backtest (section 5), not by intuition.

1. **Cross-condition treatment transfer.** Treatments with evidence in a
   sister condition, sharing a mechanism edge with PASC, absent from the PASC
   literature and trials. Prototype run today (`scripts/pubtator_transfer_demo.py`):
   ME/CFS yields 23 chemicals with 3+ papers not linked to PASC by PubTator3,
   including valacyclovir and valganciclovir (herpesvirus reactivation
   overlap), dichloroacetate (mitochondrial), low-dose aripiprazole,
   Robuvit. Also yields midodrine and fludrocortisone, which are false
   positives from extractor recall gaps. Hence the novelty check in section 4.
2. **Swanson ABC over the merged graph.** Open discovery: A = PASC, B =
   mechanism entities with strong cause/associate evidence (genes, cytokines,
   pathways, metabolites, cell types), C = compounds acting on B (from ChEMBL,
   Open Targets, CTD, Hetionet) with no A-C edge anywhere. Score with
   Rephetio-style degree-weighted path counts over metapaths
   (Compound-binds-Gene-associates-Disease, Compound-treats-Disease-resembles-Disease, and so on).
   Closed discovery: user supplies A and C, system finds and ranks B chains.
3. **Link prediction.** Train knowledge-graph embeddings (PyKEEN: TransE,
   RotatE, ComplEx) or node2vec on the merged graph, predict missing
   Compound-treats-PASC and Gene-associates-PASC edges. DRKG did exactly this
   for acute COVID; we redo it for PASC with the added sister-condition edges.
4. **Mechanism-to-trial gap analysis.** Mechanisms with many PASC papers
   whose druggable targets (Open Targets tractability, approved drugs in
   ChEMBL) have zero registered PASC trials. Cheap, concrete, directly
   actionable. Output: ranked table of target, drug, evidence count, trial count.
5. **Claim-level mining with an LLM.** Extract a structured claim table from
   full text: subject, predicate, object, effect direction, evidence type
   (in vitro, animal, observational, RCT, case report), sample size,
   population, preprint flag. Then query for: findings reported once and
   never replicated, contradictions between studies, mechanisms with no
   downstream intervention, and "future work" statements never followed up.
   Claude with structured outputs for extraction on the mechanistic subset
   (roughly 8k papers), gemma3:12b for cheap pre-filtering.
6. **Phenotype similarity.** Encode PASC subtype symptom profiles in HPO
   terms; compute semantic similarity against all Monarch diseases; surface
   diseases with similar phenotype and different aetiology whose treatments
   are untested in PASC. Captures the "related autoimmune conditions" angle
   without presupposing which conditions.
7. **Signature reversal (optional, Phase 7).** Derive a PASC transcriptomic
   signature from GEO datasets already listed in `docs/seeds.md`, query LINCS
   L1000 for compounds whose signature reverses it. Standard drug repurposing
   move; heavy on data wrangling.

## 4. Hypothesis loop

Each candidate from section 3 goes through a fixed pipeline.

1. **Novelty check (librarian).** Not "absent from PubTator3 relations" but:
   full-text co-occurrence of A and C in the local corpus (sentence level),
   Europe PMC and OpenAlex search for the pair, ClinicalTrials.gov query for
   the drug and condition, and RECOVER-TLC's public list. Output: novel,
   proposed-but-untested, in-trial, or established, with links.
2. **Generation (Claude Code skill).** Given the graph paths and the
   supporting sentences, write a structured hypothesis: proposed mechanism, prediction,
   the strongest supporting and contradicting evidence with PMIDs, known
   contraindications and interactions (openFDA / DrugCentral), an experiment
   or trial design that would falsify it, and a calibrated confidence.
3. **Critique (Claude Code skill, adversarial prompt).** Attack the hypothesis:
   entity-normalization errors, abbreviation collisions, confounding,
   publication bias, preprint-only support, circularity (C already implied by
   A's definition), safety. Critic can reject, downgrade, or request more
   evidence, which triggers a targeted retrieval and a second pass.
4. **Ranking.** Score = plausibility (from critique) x novelty x
   actionability (approved drug beats tool compound; oral beats infusion).
   Optionally a pairwise-comparison tournament with Elo, the AI co-scientist
   pattern, when the candidate pool is over a few hundred.
5. **Human triage.** Hypotheses land in the swipe UI from Phase 3. Right
   swipe promotes to a Markdown note with the full evidence trail; left swipe
   feeds back as a negative example for ranking.

Agents are prompts plus tools, not a framework. The LLM steps run inside
Claude Code as skills (`/hypothesize <id>`, `/critique <id>`,
`/extract-claims <pmids>`, `/novelty <id>`) that call a small project CLI
(`mr`) to read and write the SQLite store, so they use the existing Claude
Code subscription rather than the API. Batch work such as claim extraction
over thousands of papers runs the same skills headlessly (`claude -p`) from
a queue script, with gemma3:12b doing cheap pre-filtering so Claude only
sees papers worth extracting. The API stays as an optional backend behind
the same CLI if a batch ever needs it.

Every LLM step is judged on labelled examples and planted false positives
(see `docs/validation.md` section 2), never on lead time, because Claude
already knows the discoveries in the gold set.

## 5. Validation harness (build before trusting anything)

Time-sliced backtesting is the standard LBD evaluation and long COVID gives a
clean natural experiment. Build the graph from literature up to a cutoff
(2021-12-31 and 2022-12-31), run every method, and check whether predicted
Compound-treats-PASC links appear as trials or papers afterward. Known later
developments to recover: baricitinib (RECOVER-TLC), low-dose naltrexone,
metformin, extended nirmatrelvir, ivabradine, IVIG, BC007, anticoagulant
triple therapy, LDN, nattokinase, semaglutide. Report precision at k and mean
reciprocal rank per method, with a random-drug baseline and a negative
control disease. Methods that fail to recover known findings are dropped or
reweighted. Rerun the backtest whenever the graph or a method changes.

## 6. Data model additions

`entities` (id, type, mesh_id, gene_id, name), `mentions` (entity_id,
paper_id, sentence, offset, source), `relations` (subject, predicate, object,
paper_id, sentence, source, confidence), `kg_edges` (subject, predicate,
object, source_db, provenance), `claims` (structured claim fields plus
paper_id), `hypotheses` (a, b_path, c, method, scores, status),
`hypothesis_evidence`, `hypothesis_reviews` (critic output), `backtests`
(cutoff, method, metrics, run date).

## 7. Phase plan (discovery engine, not a paper reader)

The product is the hypothesis table with evidence trails and the backtest
report. Retrieval and RAG are internal tools the novelty and critique steps
call; they get no UI of their own. The triage UI shows hypotheses, not
papers. Reading lists are a by-product, not a deliverable.

| Phase | Deliverable | Done when |
|---|---|---|
| 0 | Substrate: corpus (LitCovid, Europe PMC, sister conditions), full-text XML, PubTator3 and Europe PMC entities and relations with dates and PMIDs, SQLite schema | `mr stats` reports papers, entities, dated relations for PASC and sister conditions |
| 1 | Backtest harness with the gold set in `docs/validation.md`, baselines, negative control, report generator | Harness runs end to end on a co-occurrence baseline and produces the report |
| 2 | Evidence graph: citation edges, merged open KGs with release dates, ID normalization | Time-sliced graph builds for any cutoff |
| 3 | Candidate-generation methods 1 to 4 (transfer, ABC, link prediction, trial gap), each scored by the harness | Report shows which methods beat baselines at 12 months lead |
| 4 | Hypothesis loop as Claude Code skills: novelty, generation, critique, ranking, with the `mr` CLI | A candidate goes from graph to reviewed hypothesis record without manual steps |
| 5 | Triage UI (copied from personal-feed) over hypotheses, Markdown notes with evidence trails, weekly refresh | Weekly run produces new ranked hypotheses for swiping |
| 6 | Optional: claim-level mining, phenotype similarity, LINCS signature reversal, PaperQA2 as a critic tool | Each added only if the harness shows a gain |

The harness comes second, before any discovery method, so every method is
built against a scoreboard from day one.

Status 2026-09-08: Phases 0 to 3 built. Corpus with context literatures;
entity layers from PubTator3 (634k papers) and curated MeSH (441k); two
time-sliced graphs with covering indexes; methods scored on both graphs
(`docs/validation.md` section 5): baselines, sister-condition transfer (the
first to beat plain popularity and to give lead times beyond a year),
predicate-aware paths, and mechanism-matched treatment transfer. Phase 4
started: `mr discover` writes ranked candidates with evidence trails to the
`hypotheses` table and `mr novelty` classifies them by corpus mentions and
ClinicalTrials.gov. The generation and critique steps exist as
Claude Code skills (`.claude/skills/hypothesize`, `.claude/skills/critique`)
over `mr show`, `mr review` and `mr queue`; first end-to-end example is
hypothesis #337 (fenofibrate for PASC): the engine proposed it via a
fibrinogen path, the dossier surfaced a January 2026 paper that had already
proposed it for GI sequelae with animal data, and the critic's verdict was
"plausible, but a trial-gap flag rather than a novel mechanism". That is the
expected shape of most early output. Not started: link prediction, triage
UI, weekly refresh.

Added 2026-09-08 evening, outside the phase table: a question-answering
layer over the same corpus, because the user wants to ask the corpus
questions directly and not only mine it for candidates. `mr index` builds
a passage store in `data/index.sqlite` (abstract chunks for tier 1 and 2,
JATS section chunks for downloaded open-access full text, boilerplate
sections dropped), with an FTS5 BM25 index and `nomic-embed-text-v1.5`
vectors in sqlite-vec (Apple MPS, about 19 chunks/s; Ollama managed 7/s).
`mr ask` fuses both rankings (reciprocal rank, two passages per paper,
condition and date filters) and the `/ask` skill writes the cited answer.
Retrieval quality is scored by `mr index eval` on `gold/qa_eval.json`
(`docs/validation.md` section 6). This layer also gives the critique step
a passage-level source it lacked; the novelty check still uses entity
mentions and the trial registry.

## 8. Honest caveats

- Drug repurposing for long COVID is already being mined by RECOVER-TLC,
  PolyBio, and several DRKG-style groups. The differentiators here are the
  sister-condition transfer, claim-level gap mining, and a personal filter on
  what counts as interesting. Expect most top-ranked candidates to be
  already known; the value is in the tail and in the evidence trails.
- Extraction noise dominates naive novelty. The probe found both real leads
  and obvious extractor artefacts in the same list. The novelty check and
  critic exist to separate them; skipping them makes the output worthless.
- Outputs are research hypotheses with evidence grades, not treatment
  recommendations. Contraindication and interaction flags are shown on every
  drug hypothesis for that reason.
