"""Condition registry: the broad scope agreed 2026-09-07.

tier 1: core post-viral / dysautonomia cluster, gets full text and annotations first.
tier 2: sister post-infectious syndromes and autoimmune links, metadata always,
        full text and annotations on request.
tier 3: context literatures that are not conditions of interest themselves but
        are the bridging "B literature" for discovery and backtests (acute
        COVID-19 for the 2021-2022 gold entries). Ingested only when asked.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Condition:
    key: str
    name: str
    tier: int
    epmc_query: str
    mesh_id: str | None = None
    pubtator_id: str | None = None
    min_date: str | None = None  # earliest plausible literature date; links dated before it are tagging noise


CONDITIONS: list[Condition] = [
    Condition("pasc", "Post-acute sequelae of SARS-CoV-2 (long COVID)", 1,
              '("long covid" OR "long-covid" OR "post-acute sequelae" OR "post-COVID-19 condition" OR "post COVID-19 syndrome" OR "post-acute COVID" OR PASC)',
              "D000094024", "@DISEASE_Post_Acute_COVID_19_Syndrome", min_date="2020-03-01"),
    Condition("mecfs", "ME/CFS", 1,
              '("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "systemic exertion intolerance disease")',
              "D015673", "@DISEASE_Fatigue_Syndrome_Chronic"),
    Condition("pots", "Postural orthostatic tachycardia syndrome", 1,
              '("postural orthostatic tachycardia" OR "postural tachycardia syndrome")',
              "D054972", "@DISEASE_Postural_Orthostatic_Tachycardia_Syndrome"),
    Condition("dysautonomia", "Post-infectious dysautonomia", 1,
              '(dysautonomia OR "autonomic dysfunction") AND (postinfectious OR "post-infectious" OR postviral OR "post-viral" OR "chronic fatigue" OR "long covid")',
              "D001342", "@DISEASE_Autonomic_Nervous_System_Diseases"),
    Condition("mcas", "Mast cell activation syndrome", 1,
              '("mast cell activation syndrome" OR "mast cell activation disorder")'),
    Condition("sfn", "Small fiber neuropathy", 1,
              '("small fiber neuropathy" OR "small fibre neuropathy")'),
    Condition("postviral_general", "Post-viral / post-infectious syndromes (general)", 1,
              '("post-viral" OR postviral OR "post-infectious" OR postinfectious) AND (fatigue OR syndrome OR autoimmun*)'),
    Condition("gulf_war", "Gulf War illness", 1,
              '("Gulf War illness" OR "Gulf War syndrome")', "D018923", "@DISEASE_Persian_Gulf_Syndrome"),
    Condition("post_lyme", "Post-treatment Lyme disease", 1,
              '("post-treatment Lyme" OR "post-Lyme" OR "chronic Lyme")', "D062784", "@DISEASE_Post_Lyme_Disease_Syndrome"),
    Condition("qfever_fatigue", "Q fever fatigue syndrome", 1,
              '("Q fever fatigue" OR ("Q fever" AND fatigue))'),
    Condition("fibromyalgia", "Fibromyalgia", 2, "(fibromyalgia)", "D005356", "@DISEASE_Fibromyalgia"),
    Condition("post_ebola", "Post-Ebola syndrome", 2,
              '("post-Ebola" OR ("Ebola" AND (survivors OR sequelae)))'),
    Condition("chikungunya_chronic", "Chronic chikungunya", 2,
              '(chikungunya AND (chronic OR persistent OR arthritis))', "D065632", "@DISEASE_Chikungunya_Fever"),
    Condition("post_sepsis", "Post-sepsis syndrome", 2,
              '("post-sepsis syndrome" OR "post sepsis" OR ("sepsis" AND survivors AND "long-term"))'),
    Condition("post_icu", "Post-intensive care syndrome", 2,
              '("post-intensive care syndrome" OR "post-ICU syndrome")'),
    Condition("post_dengue", "Post-dengue sequelae", 2,
              '(dengue AND (sequelae OR "post-dengue" OR "persistent symptoms"))'),
    Condition("misc", "MIS-C", 2,
              '("multisystem inflammatory syndrome in children" OR "MIS-C")', min_date="2020-04-01"),
    Condition("post_influenza", "Post-influenza sequelae", 2,
              '(influenza AND ("post-viral fatigue" OR "postviral fatigue" OR "post-infectious fatigue" OR sequelae))'),
    Condition("ebv_ms", "EBV and multiple sclerosis", 2,
              '("Epstein-Barr" AND "multiple sclerosis")'),
    Condition("sjogren_viral", "Sjogren's, viral angle", 2,
              '(Sjögren OR Sjogren) AND (virus OR viral OR "Epstein-Barr")'),
    Condition("gbs_postinfectious", "Post-infectious Guillain-Barre", 2,
              '("Guillain-Barré" OR "Guillain-Barre") AND (infection OR "post-infectious" OR Campylobacter OR virus)',
              "D020275", "@DISEASE_Guillain_Barre_Syndrome"),
    Condition("covid19_acute", "COVID-19 (acute; context literature)", 3,
              '(TITLE:"COVID-19" OR TITLE:"SARS-CoV-2" OR TITLE:coronavirus) AND (SRC:MED OR SRC:PPR) NOT ("long covid" OR "post-acute sequelae" OR "post-COVID-19 condition")',
              "D000086382", "@DISEASE_COVID_19", min_date="2019-12-01"),
    Condition("multiple_sclerosis", "Multiple sclerosis (context for the EBV gold entry)", 3,
              '(TITLE:"multiple sclerosis") AND (SRC:MED OR SRC:PPR)', "D009103", "@DISEASE_Multiple_Sclerosis"),
]

DEFAULT_TIER = 2

BY_KEY = {c.key: c for c in CONDITIONS}


def select(keys: list[str] | None, tier: int | None) -> list[Condition]:
    """Explicit keys win; otherwise conditions up to `tier` (default DEFAULT_TIER, which excludes context corpora)."""
    if keys:
        return [BY_KEY[k] for k in keys]
    return [c for c in CONDITIONS if c.tier <= (tier if tier is not None else DEFAULT_TIER)]
