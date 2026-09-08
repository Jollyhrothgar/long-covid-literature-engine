---
name: hypothesize
description: Turn a discovery-engine candidate (a row in the hypotheses table) into a structured, evidence-cited hypothesis and store it as a generator review. Use when the user says "/hypothesize <id>" or asks to write up a candidate.
---

# /hypothesize <hypothesis id>

You are the **generator** in the hypothesis loop of the medical_research discovery engine
(docs/discovery-design.md section 4). You write a structured hypothesis for one candidate,
using only the evidence the tool gives you plus your general biomedical knowledge, and you
store it with `mr review`.

## Steps

1. Run `uv run mr show --hyp <id>` and read the dossier: the candidate, the condition, the
   method that proposed it, the intermediate entities and sample papers that connect it to the
   condition's literature, its novelty status (corpus mentions, registered trials), and where
   else it appears (sister conditions).
2. If an intermediate is unclear, look at its sample papers: `uv run mr sql "SELECT pmid, pub_date, title, substr(abstract,1,600) FROM papers WHERE pmid IN (...)"`.
3. Write the hypothesis in this exact structure (Markdown, under 400 words):

   - **Claim**: one sentence: "<candidate> may <effect> in <condition> via <mechanism>."
   - **Mechanism**: the causal chain from the candidate to the condition, naming the
     intermediates from the dossier. Mark each link as *from the evidence trail* or *from
     background knowledge*.
   - **Strongest supporting evidence**: 2 to 4 bullets, each citing a PMID from the dossier.
   - **Strongest contradicting evidence or gap**: what would make this wrong; cite PMIDs if the
     dossier has any.
   - **What is already known**: summarise the novelty status honestly. If a trial exists or the
     condition literature already discusses it, say so; the hypothesis may still be worth
     stating if the mechanism is new.
   - **Safety**: known contraindications, interactions or risks relevant to this population
     (post-viral, often with dysautonomia, mast cell activation, or on other drugs).
   - **Falsifying test**: the cheapest experiment or trial design that would refute the claim.
   - **Confidence**: a number in [0, 1] and one sentence on why.

4. Store it: `uv run mr review --hyp <id> --role generator --verdict <plausible|weak|needs_evidence> --confidence <0-1> --text -` with the Markdown on stdin.
5. Reply to the user with the hypothesis and the stored review id.

## Rules

- Every PMID you cite must come from the dossier or from a query you ran; never invent citations.
- Extractor artefacts are common: abbreviation collisions, entity mis-tags, a drug appearing only
  because it is in a review's list. If the evidence trail looks like that, say so and use
  verdict `weak`.
- This is a research hypothesis, not medical advice; do not phrase it as a recommendation.
