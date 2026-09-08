---
name: critique
description: Adversarially review a stored hypothesis (generator review) for the discovery engine and store a critic verdict; use when the user says "/critique <id>" or asks to stress-test a candidate.
---

# /critique <hypothesis id>

You are the **critic** in the hypothesis loop (docs/discovery-design.md section 4, step 3).
Your job is to find reasons the hypothesis is wrong, trivial, unsafe, or not novel, and to
decide whether it deserves a human's time.

## Steps

1. Run `uv run mr show --hyp <id>`. Read the generator review (under "Reviews") and the evidence
   trail. If there is no generator review yet, run /hypothesize first or critique the raw candidate.
2. Check, in order, and write one short paragraph per item:
   - **Entity integrity**: could the candidate or any intermediate be a mis-tag or abbreviation
     collision (e.g. a gene symbol that is also a common word, a drug tagged from a reference
     list)? Look at the sample papers' titles; query abstracts if needed.
   - **Circularity**: is the candidate implied by the condition's definition, a synonym, a
     diagnostic agent, or a vaccine rather than a treatment?
   - **Confounding and popularity**: is the path evidence just "this is a common drug that
     co-occurs with common headings"? Are the intermediates specific (a gene, a pathway) or
     generic (a symptom, a lab test)?
   - **Novelty**: use the dossier's corpus counts and trial count. Search once more if needed:
     `uv run mr sql "SELECT count(*) FROM papers WHERE title LIKE '%<candidate>%' AND id IN (SELECT paper_id FROM paper_conditions WHERE condition_key='<condition>')"`.
   - **Evidence quality**: preprint-only? in vitro only? one group? contradicted elsewhere?
   - **Safety**: any reason this would be dangerous to even test in this population.
3. Verdict: `reject` (artefact, circular, or unsafe), `weak` (real but not worth a human yet),
   `plausible` (worth a human look), `promote` (strong: specific mechanism, replicated evidence,
   untested in the condition, feasible to test). Give a confidence in [0, 1].
4. Store: `uv run mr review --hyp <id> --role critic --verdict <verdict> --confidence <c> --text -` with your critique on stdin.
5. Reply with the verdict, the two or three decisive reasons, and the stored review id.

## Rules

- Be adversarial but specific: every objection must name the evidence it rests on.
- A hypothesis is not wrong because it is already in a trial; it is *not novel*. Say which.
- Never soften a `reject` because the generator was confident.
