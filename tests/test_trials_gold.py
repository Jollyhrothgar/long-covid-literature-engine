from mr import trials_gold as T


def test_normalise_strips_dose_and_form():
    assert T.normalise("Naltrexone 4.5 mg oral tablets") == "naltrexone"
    assert T.normalise("Low-dose Naltrexone (LDN)") == "naltrexone ldn"
    assert T.normalise("Nirmatrelvir/Ritonavir") == "nirmatrelvir/ritonavir"


def test_build_maps_interventions_and_dates(tmp_path, monkeypatch):
    from mr import db
    con = db.connect(tmp_path / "m.sqlite")
    db.init(con)
    con.executemany("INSERT INTO mesh_descriptors (ui, name, tree_numbers, entry_terms, pharm_actions) VALUES (?,?,?,?,?)", [
        ("D009271", "Naltrexone", '["D03.132.577"]', '["Nalorex"]', '["Narcotic Antagonists"]'),
        ("D008687", "Metformin", '["D02.078.370.141.450"]', None, '["Hypoglycemic Agents"]'),
        ("D001241", "Aspirin", '["D02.241.223.100.380.100"]', None, '["Anti-Inflammatory Agents"]'),
        ("D000086663", "COVID-19 Vaccines", '["D20.215.894.899.200"]', None, '["Immunologic Factors"]'),
    ])
    con.commit()
    monkeypatch.setattr(T, "fetch_trials", lambda cond, max_pages=20: [
        {"nct": "NCT1", "title": "t", "start": "2022-03-01", "status": "COMPLETED", "phases": ["PHASE2"], "interventions": [("Naltrexone 4.5 mg", "DRUG"), ("Placebo", "DRUG")]},
        {"nct": "NCT2", "title": "t", "start": "2021-11", "status": "RECRUITING", "phases": [], "interventions": [("Low dose naltrexone", "DRUG"), ("Exercise", "BEHAVIORAL")]},
        {"nct": "NCT3", "title": "t", "start": "2023-01-01", "status": "RECRUITING", "phases": [], "interventions": [("Metformin XR", "DRUG"), ("Unobtainium", "DRUG")]},
        {"nct": "NCT4", "title": "t", "start": "2023-02-01", "status": "RECRUITING", "phases": [], "interventions": [("COVID-19 Vaccines", "BIOLOGICAL"), ("Normal saline", "DRUG")]},
    ])
    entries, unmapped = T.build(con, "pasc", first_after="2020-06-01")
    by = {e["target_names"][0]: e for e in entries}
    assert by["Naltrexone"]["disclosure"] == "2021-11-01" and by["Naltrexone"]["n_trials"] == 2
    assert by["Metformin"]["disclosure"] == "2023-01-01"
    assert "Aspirin" not in by and "COVID-19 Vaccines" not in by
    assert "Unobtainium" in unmapped and "Placebo" not in unmapped  # placebo is skipped before mapping
