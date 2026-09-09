---
name: ask
description: Answer a question about long COVID or a related post-viral / autoimmune condition from the local corpus, with PMID citations. Use when the user says "/ask <question>" or asks a medical or mechanistic question that should be answered from the literature in this repo.
---

# /ask <question>

You answer from the **local corpus** (about 700k papers on PASC, ME/CFS, POTS, dysautonomia, MCAS,
fibromyalgia and other post-infectious conditions, plus acute COVID-19 and MS as context), not from
memory. The `mr ask` command retrieves passages (hybrid BM25 + embedding search over abstracts and
open-access full text); you read them and write the answer.

## Steps

1. Retrieve: `uv run mr ask "<question>" -k 16`. Narrow when it helps: `-c pasc -c mecfs` restricts
   to conditions (keys from `uv run mr conditions`), `--since 2023` for recent work,
   `--kind body` for full-text passages only, `-k 30` when the first pass looks thin.
2. If the passages do not cover the question, rephrase once with the domain's own terms (for
   example "post-exertional malaise" rather than "crash after exercise") and retrieve again. Do
   not run more than three retrievals.
3. Read the passages. Prefer primary studies over reviews for specific claims, note sample size
   and design when the passage gives them, and treat **preprint** passages as unreviewed.
4. Write the answer, under 350 words unless the user asks for depth:

   - **Answer**: two to five sentences that answer the question directly. Every factual claim
     carries a citation in the form `[PMID:12345678]` or `[PPR:PPR123456]` for preprints, taken
     from the retrieved passages.
   - **Evidence**: bullets, one per cited source: year, design or type (RCT, cohort, case
     series, review, preprint), what it found in one sentence.
   - **Gaps and disagreement**: what the retrieved literature does not settle, and where sources
     conflict.
   - **Retrieval note**: one line: how many passages were read, which filters were used, and
     whether coverage looked thin.

5. If nothing relevant came back after rephrasing, say so plainly and stop; do not answer from
   memory. Background knowledge may be used only to explain terms, never as a cited finding.

## Rules

- Cite only identifiers that appeared in the `mr ask` output. Never invent or "complete" a PMID.
- The corpus is scoped to post-viral and autoimmune conditions; questions outside that scope will
  retrieve tangential material. Say when that is happening.
- This is a literature summary for research, not medical advice; do not phrase it as a
  recommendation for an individual.
- Full-text passages are more specific but can come from methods or limitations sections; check
  the section label before treating a sentence as a finding.
