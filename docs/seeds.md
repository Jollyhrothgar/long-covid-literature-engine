# Seeds: search strings, MeSH, mechanism clusters, landmark reviews

## MeSH and identifiers

- Post-Acute COVID-19 Syndrome, D000094024 (introduced 2023). Entry terms: Long COVID, Long Haul COVID-19, PASC, Post-COVID Conditions.
- Fatigue Syndrome, Chronic (ME/CFS).
- Postural Orthostatic Tachycardia Syndrome.
- Mast cell activation syndrome has no MeSH heading; search free text.

## PubMed string for mechanistic (not epidemiological) literature

```
("Post-Acute COVID-19 Syndrome"[Mesh] OR "long covid"[tiab] OR "PASC"[tiab])
AND ("Fatigue Syndrome, Chronic"[Mesh] OR "Postural Orthostatic Tachycardia Syndrome"[Mesh]
  OR "mast cell activation"[tiab] OR "viral persistence"[tiab] OR "microclot*"[tiab]
  OR "endothelial dysfunction"[Mesh] OR "mitochondria"[Mesh] OR "neuroinflammation"[tiab]
  OR "autoimmun*"[tiab])
NOT ("epidemiology"[sh] OR "prevalence"[tiab])
```

## Europe PMC strings

```
("long covid" OR "post-acute sequelae" OR "post-COVID-19 condition" OR PASC)
("long covid" OR "post-acute sequelae") AND SRC:PPR                        # preprints
("long covid" OR "post-acute sequelae") AND HAS_FT:Y AND OPEN_ACCESS:Y     # full text
```

## Mechanism clusters and seed concepts

| Cluster | Seed concepts |
|---|---|
| Viral persistence | SARS-CoV-2 reservoir, spike antigen persistence, gut biopsy viral RNA |
| Immune / autoimmunity | GPCR autoantibodies, EBV reactivation, T cell exhaustion, complement |
| Vascular / coagulation | fibrin(aloid) microclots, endothelial dysfunction, impaired fibrinolysis |
| Autonomic / POTS | postural orthostatic tachycardia, small fiber neuropathy, dysautonomia |
| Mast cell / MCAS | mast cell activation post-viral, histamine intolerance |
| Mitochondrial / metabolic | WASF3, oxidative phosphorylation, metabolomics PASC, post-exertional malaise |
| Neuroinflammation | blood-brain barrier, microglial activation, cognitive impairment |

## Landmark reviews as citation-chasing seed nodes

All DOIs below resolved via Crossref on 2026-09-06.

| DOI | Title | Cited by (Crossref) |
|---|---|---|
| 10.1038/s41579-022-00846-2 | Davis et al., Long COVID: major findings, mechanisms and recommendations (Nat Rev Microbiol 2023) | 3861 |
| 10.1038/s41577-023-00904-7 | Altmann et al., The immunology of long COVID (Nat Rev Immunol 2023) | 398 |
| 10.1038/s43856-025-01300-z | Current status and future perspectives on the mechanistic understanding of long COVID (Commun Med 2025) | 9 |
| 10.1152/physiol.00056.2024 | Wood et al., Mitochondrial dysfunction in ME/CFS (Physiology 2025) | 31 |
| 10.1186/s12967-025-07506-y | ME/CFS: diagnosis and management (J Transl Med 2025) | 10 |
| 10.1016/j.jacadv.2025.101873 | Characterization of POTS in long COVID, LISTEN study (JACC Adv 2025) | 8 |
| 10.1080/25785826.2025.2570902 | Long COVID: mechanisms of disease, multisystem sequelae, and prospects for treatment (2025) | 8 |
| PMID 39603702 | Interventions for the management of long covid, living systematic review (BMJ 2024) | |
| 10.1101/2024.04.25.24306335 | German Multicenter Registry for ME/CFS, MECFS-R (medRxiv 2024) | |

## Related open datasets to index later

GEO: GSE224615, GSE169687, GSE251849, GSE217948. PRIDE: PXD045508.
Metabolomics Workbench: MTBLS9103. ClinicalTrials.gov: `query.cond=long covid` (732 trials).
