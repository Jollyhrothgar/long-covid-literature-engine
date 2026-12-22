# Validation: lead-time backtesting against known discoveries

Date: 2026-09-07. The question every method must answer before its output is
trusted: given only literature published before a landmark connection was
made, how early and how highly does the method rank that connection?

## 1. Design

For each gold discovery, define the connection as normalized entities:
A (condition), B (mechanism entity or entities), and where applicable C
(intervention). Record the date of first public disclosure (preprint date if
one exists; it is the earliest and the fairest cutoff).

For cutoffs T = disclosure minus 0, 6, 12, 24 and 36 months:

1. Rebuild the evidence graph using only papers with a publication date
   before T. Every literature-derived edge carries the PMIDs that support it,
   so filtering by date is exact. Curated graphs (Hetionet 2017, DRKG 2020,
   PrimeKG 2023) are included only when their release date is before T.
2. Run each candidate-generation method (`docs/discovery-design.md` section 3)
   for A. Record the rank of the gold B (open discovery on mechanism) or the
   gold C (treatment), and the rank when B is given (closed discovery).
3. Report per method: lead time (earliest T at which the gold link ranks in
   the top k, for k = 10, 50, 200), mean reciprocal rank across the gold set,
   precision at k across the set at T = disclosure, and the same numbers for
   a random-drug baseline and a raw co-occurrence-frequency baseline.
4. Run a negative control: a condition with no plausible link to the gold B
   or C. A method that "predicts" the gold link for the control is measuring
   entity popularity, not connection.

A method is kept only if it beats both baselines at 12 months lead on the
majority of the gold set. Rerun the whole harness whenever the graph, an
extractor, or a method changes; store every run in the `backtests` table.

## 2. What the LLM steps can and cannot be backtested on

Claude's training data includes all of these discoveries. Any step where
Claude generates or ranks candidates by name cannot be evaluated by time
slicing; it will "rediscover" microclots from memory. Therefore:

- Candidate generation and ranking are graph and statistical methods, fully
  backtestable.
- Claude is used only downstream: claim extraction from a given paper
  (evaluate against a hand-labelled sample, not by time), critique of a
  given hypothesis, and prose synthesis. These are judged by held-out
  labelled examples and by whether the critic catches planted false
  positives (abbreviation collisions, extractor artefacts from the PubTator3
  probe), not by lead time.
- If an LLM-generated candidate step is ever added, it is evaluated only on
  the general LBD benchmarks below, on the assumption that recall from
  memory is a confound we cannot remove.

## 3. Gold set

Verified through Crossref on 2026-09-07. Lead-time targets are the mechanism
connections; two are cautionary entries where the connection later failed or
is contested, included so the harness also rewards methods that do not
over-rank them.

| Tag | Connection (A, B, C) | First disclosure | DOI | Cited by |
|---|---|---|---|---|
| Microclots | PASC, fibrinaloid microclots + antiplasmin, (anticoagulant / fibrinolytic) | 2021-08-23 | 10.1186/s12933-021-01359-7 | 500 |
| Viral persistence overview | PASC, SARS-CoV-2 reservoir, (antivirals) | 2021-06-23 | 10.3389/fmicb.2021.698169 | 831 |
| GPCR autoantibodies | PASC, functional autoantibodies against GPCRs, (BC007, IA) | 2021 | 10.1016/j.jtauto.2021.100100 | 333 |
| Circulating spike | PASC, persistent circulating spike antigen | 2022-06-16 (medRxiv) | 10.1101/2022.06.14.22276401 | 40 |
| Gut viral antigen | PASC, gut viral antigen persistence | 2022-08 | 10.1053/j.gastro.2022.04.037 | 275 |
| Autopsy persistence | SARS-CoV-2, RNA persistence in brain and body | 2022-12-14 | 10.1038/s41586-022-05542-y | 840 |
| Immune profiling | PASC, low cortisol + EBV reactivation + exhausted T cells | 2022-08-10 (medRxiv) | 10.1101/2022.08.09.22278592 | 135 |
| Serotonin | PASC, peripheral serotonin reduction via viral RNA / interferon, (SSRI, 5-HTP) | 2023-10 | 10.1016/j.cell.2023.09.013 | 340 |
| WASF3 | ME/CFS, WASF3 and mitochondrial respiration, (ER stress inhibitors) | 2023-08-14 | 10.1073/pnas.2302738120 | 34 |
| Complement | PASC, complement dysregulation + thromboinflammation | 2024-01-19 | 10.1126/science.adg7942 | 409 |
| Muscle PEM | PASC, skeletal muscle mitochondrial dysfunction after PEM | 2024-01-04 | 10.1038/s41467-023-44432-3 | 348 |
| BBB | PASC brain fog, blood-brain barrier disruption | 2024-02-22 | 10.1038/s41593-024-01576-9 | 385 |
| Tissue T cells | PASC, tissue T cell activation + viral RNA at 2 years | 2024-07-03 | 10.1126/scitranslmed.adk3295 | 107 |
| EBV to MS | multiple sclerosis, EBV as necessary cause, (EBV vaccine / antivirals) | 2022-01-21 | 10.1126/science.abj8222 | 1928 |
| Rituximab (cautionary) | ME/CFS, B cell depletion: positive pilot 2011, negative RCT 2019 | 2019-05-07 | 10.7326/m18-1451 | 84 |

Add ME/CFS and POTS landmarks from the 1990s to 2010s as the sister-condition
corpus is ingested (e.g. orthostatic intolerance in CFS, small fiber
neuropathy in fibromyalgia and POTS, GPCR autoantibodies in POTS), so that
the harness is not dominated by 2021 to 2024 events where the corpus is
small and fast-moving.

## 4. General LBD benchmarks

The long COVID gold set is small and recent. Use the standard benchmarks as a
second check that the machinery works at all:

- Swanson's classic pairs: fish oil and Raynaud's (1986), magnesium and
  migraine (1988), indomethacin and Alzheimer's, estrogen and Alzheimer's,
  somatomedin C and arginine. Any LBD system is expected to recover these.
- Time-sliced SemMedDB / MEDLINE benchmarks used by MOLIERE and AGATHA
  (Sybrandt et al.): predict co-occurrence edges appearing after a cutoff
  year for many random pairs. Gives a large-sample precision and recall
  figure independent of our hand-picked set.

## 5. Findings from the first runs (2026-09-07)

- **Landmark papers are rarely first mentions.** In both graphs the gold
  targets were already linked to PASC before the landmark paper's date
  (blood-brain barrier, mitochondria and fibrin all co-occur in PASC papers
  from 2020-2021; serotonin is linked in the PubTator graph by 2021). The
  landmark paper confirmed a circulating hypothesis. The harness therefore
  anchors cutoffs to each target's **first link in the method's own graph**
  (`--anchor first-link`, default) and reports entries whose target was
  already known at a cutoff as `known`, excluded from the summaries, rather
  than as misses. `--anchor disclosure` keeps the literal landmark date.
- **Vocabulary matters.** PubTator's relation graph has no entity for
  fibrin, autoantibodies, mitochondria or the blood-brain barrier; it knows
  FGB, SERPINF2 and C5AR1. The curated MeSH heading graph has the concepts
  but not the genes. Gold targets therefore list both, and summaries are
  reported for all entries and for entries representable in the method's
  vocabulary.
- **Naive ABC and popularity do not work on their own.** First full run over
  the PubMed-wide relation graph, anchored at disclosure: median rank in the
  thousands, one hit in the top 50 across 12 scored entries, for all three of
  popularity, ABC count and degree-weighted path count. That is the baseline
  the real methods (link prediction, predicate-aware paths, sister-condition
  transfer) have to beat; the report is in `reports/`.
- **Speed.** Time-sliced queries need in-row dates and covering indexes
  ordered (s, o, date, doc); with them each method call takes 3 to 8 seconds
  on either graph, so a full run is minutes rather than hours.

### First full scoreboards (2026-09-07, first-link anchor, 11 representable entries)

| Graph, method | 6 months lead: median rank | hits@50 | hits@200 | 12 months lead: median rank | hits@200 |
|---|---|---|---|---|---|
| MeSH, popularity | 132 | 2 | 8 | 134 | 7 |
| MeSH, ABC count | 3005 | 2 | 3 | absent for most | 1 |
| MeSH, degree-weighted paths | 3987 | 1 | 2 | absent for most | 0 |
| PubTator relations, popularity | 1616 | 0 | 2 | 1603 | 2 |
| PubTator relations, ABC count | 975 | 0 | 1 | 1084 | 1 |
| PubTator relations, degree-weighted paths | 830 | 2 (both top 10) | 2 | 3125 | 0 |

Reports: `reports/backtest_mesh_firstlink.md`, `reports/backtest_global_firstlink.md`.

What this says:

- **Popularity on curated MeSH headings is the bar.** Landmark long COVID
  findings tend to involve concepts that are already prominent across
  medicine (T cells, mitochondria, complement, autoantibodies), so "what is
  popular and not yet linked to PASC" is a strong predictor. Any method that
  cannot beat a median rank of about 130 on the MeSH vocabulary is not
  adding information.
- **Path methods from PASC's own literature cannot look back more than 6 to
  12 months**, because before 2020 there is no PASC literature to draw
  intermediates from. Their scores fall to "absent" at 12 months and beyond.
  The only route to longer lead times is transferring intermediates from
  sister conditions (ME/CFS, POTS, fibromyalgia, acute COVID), which is
  method 1 in `docs/discovery-design.md` and the next thing to build.
- **The relation graph's one real signal** is the degree-weighted path
  method putting the SARS-CoV-2 spike gene in the top 10 for both spike
  entries at 6 months lead. That is a gene-level signal MeSH cannot express,
  so the two graphs are complementary rather than redundant.
- **Memory.** Backtests peak at 2 to 5 GB; on this 24 GB machine they must
  not overlap with the personal-feed ingest, which holds a 12 GB model.

### Sister-condition transfer (2026-09-07 evening, same anchor, 11 representable entries)

Intermediates and popularity drawn from the sister literatures (ME/CFS, POTS,
dysautonomia, MCAS, fibromyalgia, SFN, post-viral general, acute COVID, MIS-C
for PASC), with "known" still PASC-only.

| Graph, method | 6 m: median | hits@50 | hits@200 | 12 m: median | hits@200 | 36 m: median | hits@200 |
|---|---|---|---|---|---|---|---|
| MeSH, popularity-in-sisters | **77** | 3 | 7 | 128 | 7 | 130 | 7 |
| MeSH, ABC via sisters | 177 | 2 | 6 | 331 | 4 | 314 | 4 |
| MeSH, DWPC via sisters | 602 | 0 | 2 | 772 | 1 | 377 | 3 |
| Relations, popularity-in-sisters | 193 | 3 | 6 | 202 | 5 | (2 in top 10) | 3 |
| Relations, ABC via sisters | 738 | 0 | 2 | 540 | 2 | 521 | 3 |
| Relations, DWPC via sisters | 406 | 2 (top 10) | 2 | 440 | 0 | 373 | 1 |

Lead times reached (rank <= 50): GPCR autoantibodies 36 months (MeSH ABC via
sisters), circulating spike and gut antigen persistence 36 months (MeSH
popularity-in-sisters), immune profiling and serotonin 36 months (relation
graph), microclots 12 months (relation graph popularity-in-sisters).
Reports: `reports/backtest_mesh_transfer.md`, `reports/backtest_global_transfer.md`.

Reading: transfer is the first thing that beats plain MeSH popularity (77 vs
132 at 6 months) and the only thing that gives lead times beyond a year,
because it lets a condition born in 2020 borrow decades of ME/CFS, POTS and
fibromyalgia literature. The simplest transfer variant, "prominent in the
sister literatures and not yet linked to PASC", is currently the best single
method. The path-based variants add gene-level hits the MeSH vocabulary
cannot express. The next methods to try should build on this pool:
predicate-aware paths (treat/cause edges only), weighting sisters by
phenotype similarity, and learned link prediction over the combined graph.

### Automatic emerging-link treatment gold (2026-09-08, MeSH graph, 40 PASC entries)

Targets: MeSH chemical headings whose third PASC co-indexing falls after
2021-01-01, with at least 5 PASC papers since and 50 papers elsewhere before
(`gold/auto_pasc_treatment.json`, generated by `mr auto-gold`).

| Method | 6 m: median | hits@10 | hits@50 | hits@200 | 12 m: median | hits@10 | hits@50 | hits@200 |
|---|---|---|---|---|---|---|---|---|
| ABC via sisters | 167 | 6 | **19** | 23 | **83** | 5 | **16** | 25 |
| Popularity in sisters | **129** | 7 | 17 | 21 | 122 | 4 | 12 | 23 |
| Plain popularity | 358 | 5 | 14 | 18 | 190 | 4 | 13 | 21 |

Correction (2026-12-22): this table predates the intermediate filter
described below. The committed report, rerun after it, has 6 of 40 in the
top 50 at six months for ABC via sisters, 5 for popularity in sisters and 5
for plain popularity; the reading that follows applies to the earlier run.

About half of the emerging treatment links sit in the top 50 six to twelve
months before the literature makes them, and ABC via sister conditions is
the best method for treatments while popularity-in-sisters remains best for
mechanism landmarks. Report: `reports/backtest_mesh_auto_treatment.md`.

### Predicate-aware last hop (relation graph, 2026-09-08)

Restricting the intermediate-to-candidate hop to treat / cause / inhibit /
stimulate / correlate edges (no bare 'associate') changed little on the
landmark set: ABC gained one top-10 hit at 36 months, DWPC lost its two
top-10 hits at 6 months. Kept as an option, not a default.
Report: `reports/backtest_global_semantic.md`.

### First discovery run and the intermediate filter (2026-09-08)

The first `mr discover` run for PASC treatments ranked multiple sclerosis
drugs first, reached through check-tag and technique headings ("Treatment
Outcome", "Magnetic Resonance Imaging", "Immunosuppressive Agents") and the
70k-paper MS context corpus. Intermediates on the MeSH graph are now limited
to biological trees (anatomy, diseases, chemicals, psychology, phenomena),
check-tags are excluded, and headings present in more than 5% of documents
are skipped. Backtests were rerun after the change (see below).

### Trial-registry treatment gold (2026-09-08): the target that matches the question

Gold: 50 drugs with a pharmacological action that were tested in a registered
PASC trial (ClinicalTrials.gov), each dated by its first trial start;
vaccines, placebos and vehicles excluded (`gold/trials_pasc_treatment.json`).
Anchor = first trial start. "Known" = at least one PASC paper already linked
the drug before the cutoff, in which case the method is right to exclude it.

| Graph, method | 12 m: scored | known | median rank | hits@50 | hits@200 | 24 m: hits@200 | 36 m: hits@200 |
|---|---|---|---|---|---|---|---|
| MeSH, ABC via sisters | 25 | 25 | 153 | 4 | 13 | 15 | 14 |
| MeSH, popularity-in-sisters | 25 | 25 | 156 | 3 | 14 | 12 | 16 |
| MeSH, plain popularity | 25 | 25 | 155 | 1 | 15 | 13 | 15 |
| Relations, popularity-in-sisters | 37 | 13 | **183** | **5** | **20** | 17 | 15 |
| Relations, mechanism-matched treatment transfer | 37 | 13 | 522 | 3 | 9 | 8 | 6 |
| Relations, DWPC via sisters | 37 | 13 | 764 | 1 | 6 | 4 | 3 |

Reading:

- **Half of the drugs trialled for PASC were already in the PASC literature a
  year before their first trial** (25 of 50 on the curated-heading graph).
  Trials follow papers; the engine's opportunity is the other half.
- For that other half, the best method puts about one in seven in the top 50
  and about half in the top 200 a year ahead of the trial. That is real but
  modest lead, and it comes from prominence in sister literatures rather than
  from mechanism paths.
- The mechanism-matched treatment transfer ranks fewer trialled drugs highly.
  That is partly by design: it prefers specific paths (TMPRSS2, NRF2, VDR)
  over prominence, and trialists mostly pick prominent drugs. It should be
  judged by the quality of its top candidates and by its trial-gap flags
  (25 of its 150 candidates already in PASC trials), not by this scoreboard
  alone.
- Ivabradine, the canonical POTS-to-long-COVID transfer, was excluded as
  "known" because one PASC paper mentioned it a year before its first trial.
  Anchoring on trials therefore understates transfer methods for drugs that
  clinicians adopted from sister conditions before the literature caught up.

Reports: `reports/backtest_mesh_trials.md`, `reports/backtest_global_trials.md`.

## 6. Retrieval check for `mr ask` (2026-09-08)

The question-answering layer is measured separately from the discovery
methods, on whether it surfaces the right papers. `gold/qa_eval.json`
holds 14 natural-language questions, one per landmark in the discovery
gold set, each with the PMID (or Europe PMC preprint id) that a good
retriever should return. `mr index eval --k 20` reports any-hit@k,
recall@k and MRR over papers (one passage per paper).

| index state | any-hit@20 | recall@20 | MRR |
|---|---|---|---|
| abstracts, tier 1 and 2, BM25 only | 0.93 | 0.93 | 0.61 |
| abstracts, BM25 + nomic embeddings | see below | | |
| abstracts + tier-1 full text, hybrid | see below | | |

Reading: BM25 alone already finds 13 of 14 landmark papers in the top 20;
the miss is the EBV-and-MS paper, whose corpus entry belongs to the tier-3
MS context corpus, which the index does not cover. The eval set is small
and the questions were written by the same person who chose the papers, so
these numbers show the pipeline works, not that it is good; a proper set
needs questions collected from use, with answers rather than PMIDs.

## 7. Output

A single Markdown report per run: table of methods by lead time, MRR, and
precision at k on the long COVID set and on the general benchmarks, with
the negative-control result. This report is a first-class deliverable and
is what decides which methods feed the hypothesis loop.
