import json

import typer
from rich.console import Console
from rich.table import Table

from mr import config, db
from mr.conditions import CONDITIONS, select

app = typer.Typer(help="mr: local-first discovery engine for long COVID and post-viral conditions", no_args_is_help=True)
ingest_app = typer.Typer(help="Pull metadata into the local corpus", no_args_is_help=True)
annotate_app = typer.Typer(help="Attach entities and relations to papers", no_args_is_help=True)
app.add_typer(ingest_app, name="ingest")
app.add_typer(annotate_app, name="annotate")
index_app = typer.Typer(help="Passage index for question answering (chunks, BM25, embeddings)", no_args_is_help=True)
app.add_typer(index_app, name="index")
out = Console()

CondOpt = typer.Option(None, "--condition", "-c", help="Condition key (repeatable)")
TierOpt = typer.Option(None, "--tier", "-t", help="Include conditions with tier <= N")
LimitOpt = typer.Option(None, "--limit", "-n", help="Max papers to process")


@app.command()
def init():
    """Create the database and load the condition registry."""
    con = db.connect()
    db.init(con)
    out.print(f"initialised {config.DB_PATH} with {len(CONDITIONS)} conditions")


@app.command()
def conditions():
    """List the condition registry."""
    t = Table("key", "tier", "name", "mesh", "pubtator")
    for c in CONDITIONS:
        t.add_row(c.key, str(c.tier), c.name, c.mesh_id or "", c.pubtator_id or "")
    out.print(t)


@ingest_app.command("epmc")
def ingest_epmc(condition: list[str] = CondOpt, tier: int = TierOpt, limit: int = LimitOpt):
    """Search Europe PMC for each condition and upsert metadata plus abstracts."""
    from mr.sources import epmc

    con = db.connect()
    db.init(con)
    for c in select(condition, tier):
        out.print(f"[bold]{c.key}[/] {c.epmc_query}")
        seen, new = epmc.ingest_condition(con, c, max_records=limit, progress=lambda n: out.print(f"  {n} …", end="\r"))
        con.commit()
        out.print(f"  {seen} seen, {new} new")


@ingest_app.command("litcovid")
def ingest_litcovid(release: str = typer.Option(None, help="e.g. 2026W32; default latest"), no_fetch: bool = False):
    """Tag PASC papers from the LitCovid Long COVID release; fetch metadata for PMIDs not yet in the corpus."""
    from mr.sources import litcovid

    con = db.connect()
    db.init(con)
    res = litcovid.ingest(con, release, fetch_missing=not no_fetch, progress=lambda i, n: out.print(f"  fetched {i}/{n}", end="\r"))
    out.print(res)


@ingest_app.command("mesh")
def ingest_mesh(year: int = typer.Option(None), link: bool = typer.Option(True, help="Also link papers' MeSH headings into paper_entities")):
    """Load MeSH descriptors (name, UI, tree numbers) and link papers' curated MeSH headings as entities."""
    from mr.sources import mesh

    con = db.connect()
    db.init(con)
    n = mesh.ingest(con, year)
    out.print(f"{n} MeSH descriptors loaded")
    if link:
        out.print(f"linked headings for {mesh.link_headings(con)} papers")


@ingest_app.command("pubtator-bulk")
def ingest_pubtator_bulk(skip_load: bool = False, samples: int = 3000):
    """Load the PubMed-wide PubTator3 relation dump into data/global.sqlite and build PMID dates."""
    from mr.sources import pubtator_bulk as pb

    g = pb.connect()
    if not skip_load:
        n = pb.load_relations(g, progress=lambda n: out.print(f"  {n:,} relations", end="\r"))
        out.print(f"\nloaded {n:,} relations")
    out.print(f"exact dates from corpus: {pb.import_exact_dates(g, db.connect())}")
    out.print(f"sampled dates: {pb.sample_dates(g, samples, progress=lambda i, n: out.print(f'  {i}/{n}', end='\r'))}")
    out.print(f"interpolated dates: {pb.materialise_dates(g, progress=lambda i, n: out.print(f'  {i:,}/{n:,}', end='\r'))}")
    out.print(f"dated relation table: {pb.build_dated(g, progress=lambda k, n: out.print(f'  {k} {n:,}')):,} rows")
    out.print(json.dumps(pb.stats(g), indent=1))


@ingest_app.command("pubtator-dated")
def ingest_pubtator_dated():
    """(Re)build the fast time-sliced relation table and per-entity yearly counts in data/global.sqlite."""
    from mr.sources import pubtator_bulk as pb

    g = pb.connect()
    out.print(f"{pb.build_dated(g, progress=lambda k, n: out.print(f'  {k} {n:,}')):,} rows")


@ingest_app.command("mesh-graph")
def ingest_mesh_graph(cond_only: bool = typer.Option(False, help="Only rebuild the per-condition monthly counts table"),
                      entities_only: bool = typer.Option(False, help="Only rebuild the entities table (intermediate eligibility)")):
    """Build data/mesh_graph.sqlite: time-sliced co-occurrence of curated MeSH headings in the corpus."""
    from mr import graph as G

    if cond_only:
        g = G.MeshGraph()
        out.print(f"{G.build_cond_entity_month(g.con):,} condition-entity-month rows")
        return
    if entities_only:
        g = G.MeshGraph()
        out.print(f"{G.refresh_entities(g.con):,} headings eligible as intermediates")
        return
    con = db.connect()
    n = G.build_mesh_graph(con, progress=lambda m: out.print(f"  {m}"))
    out.print(f"{n:,} co-occurrence rows")


@app.command()
def fulltext(condition: list[str] = CondOpt, tier: int = TierOpt, limit: int = LimitOpt, retry_errors: bool = False,
             workers: int = typer.Option(5, help="Concurrent downloads (global per-host pacing still applies)")):
    """Download OA full-text XML from Europe PMC for papers that have it."""
    from concurrent.futures import ThreadPoolExecutor

    from mr.sources import epmc

    con = db.connect()
    where = "p.fulltext_status IS NULL AND (p.pmcid IS NOT NULL OR p.is_preprint=1) AND (p.is_oa=1 OR p.in_epmc=1 OR p.is_preprint=1)"
    if retry_errors:
        where = where.replace("p.fulltext_status IS NULL", "(p.fulltext_status IS NULL OR p.fulltext_status LIKE 'error%')")
    rows = db.paper_ids_for(con, condition, tier, where, limit)
    out.print(f"{len(rows)} papers to fetch")
    stats: dict[str, int] = {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for i, (p, result) in enumerate(zip(rows, pool.map(epmc.download_fulltext, rows)), 1):
            epmc.record_fulltext(con, p, result)
            stats[result[0]] = stats.get(result[0], 0) + 1
            if i % 100 == 0:
                con.commit()
                out.print(f"  {i}/{len(rows)} {stats}", end="\r")
    con.commit()
    out.print(stats)


@annotate_app.command("pubtator")
def annotate_pubtator(condition: list[str] = CondOpt, tier: int = TierOpt, limit: int = LimitOpt, full: bool = typer.Option(True, help="Request full-text annotations where PubTator3 has PMC text")):
    """Fetch PubTator3 entities and relations for papers with a PMID."""
    from mr.sources import pubtator

    con = db.connect()
    rows = db.paper_ids_for(con, condition, tier, "p.pubtator_status IS NULL AND p.pmid IS NOT NULL", limit)
    out.print(f"{len(rows)} papers to annotate")
    tot_e = tot_r = 0
    for i in range(0, len(rows), 100):
        e, r = pubtator.annotate(con, rows[i : i + 100], full=full)
        tot_e += e
        tot_r += r
        con.commit()
        out.print(f"  {min(i + 100, len(rows))}/{len(rows)} entities={tot_e} relations={tot_r}", end="\r")
    out.print(f"\nentities={tot_e} relations={tot_r}")


@annotate_app.command("epmc")
def annotate_epmc(condition: list[str] = CondOpt, tier: int = TierOpt, limit: int = LimitOpt):
    """Fetch Europe PMC text-mined annotations (covers preprints and full text)."""
    from mr.sources import epmc

    con = db.connect()
    rows = db.paper_ids_for(con, condition, tier, "p.epmc_annot_status IS NULL AND p.has_tm_terms=1", limit)
    out.print(f"{len(rows)} papers to annotate")
    done = 0
    for i in range(0, len(rows), 8):
        done += epmc.annotate(con, rows[i : i + 8])
        if (i // 8) % 10 == 0:
            con.commit()
            out.print(f"  {min(i + 8, len(rows))}/{len(rows)} done={done}", end="\r")
    con.commit()
    out.print(f"\nannotated {done}")


@app.command()
def backtest(
    method: list[str] = typer.Option(["popularity_mesh", "abc_mesh", "dwpc_mesh"], "--method", "-m"),
    offsets: str = typer.Option("0,6,12,24,36", help="months before the anchor"),
    anchor: str = typer.Option("first-link", help="first-link | disclosure"),
    tag: list[str] = typer.Option(None, "--tag", help="only these gold tags"),
    gold: str = typer.Option("gold/pasc_discoveries.json"),
    report: str = typer.Option(None, help="write Markdown report here (default reports/backtest_<date>.md)"),
    note: str = "",
):
    """Lead-time backtest of candidate-generation methods against the gold set."""
    from mr import backtest as bt

    con = db.connect()
    res = bt.run(con, bt.load_gold(config.ROOT / gold), method, tuple(int(x) for x in offsets.split(",")), tag, anchor=anchor)
    md = bt.to_markdown(res)
    path = config.ROOT / (report or f"reports/backtest_{res['run_date'][:10]}.md")
    path.parent.mkdir(exist_ok=True)
    path.write_text(md)
    rid = bt.store(con, res, note)
    out.print(md.split("## All ranks")[0])
    out.print(f"stored as backtest #{rid}; report {path}")


@app.command("auto-gold")
def auto_gold(condition: str = "pasc", kind: str = "treatment", min_papers: int = 5, first_after: str = "2021-01-01",
              min_prior: int = 20, limit: int = 200, source: str = typer.Option("mesh", help="mesh | pubtator | pubtator_full"),
              out_path: str = typer.Option(None, "--out")):
    """Generate an emerging-link gold file: entities first co-mentioned with a condition after a date.
    With --source trials: drugs chosen for ClinicalTrials.gov trials in the condition, dated by first trial start."""
    from mr import autogold

    con = db.connect()
    if source == "trials":
        from mr import trials_gold

        entries, unmapped = trials_gold.build(con, condition, first_after)
        path = config.ROOT / (out_path or f"gold/trials_{condition}_treatment.json")
        autogold.write(entries, path)
        out.print(f"{len(entries)} drugs with trials -> {path}; {len(unmapped)} intervention names unmapped")
        for e in entries[:20]:
            out.print(f"  {e['disclosure']}  {e['target_names'][0]:40s} trials={e['n_trials']}")
        out.print("unmapped sample: " + "; ".join(sorted(set(unmapped))[:25]))
        return
    entries = autogold.emerging_links(con, condition, kind, min_papers, first_after, min_prior, source)[:limit]
    path = config.ROOT / (out_path or f"gold/auto_{condition}_{kind}.json")
    autogold.write(entries, path)
    out.print(f"{len(entries)} entries -> {path}")
    for e in entries[:15]:
        out.print(f"  {e['disclosure']}  {e['target_names'][0]:45s} A papers={e['n_a_papers_total']} prior outside={e['n_prior_outside_a']}")


@app.command()
def discover(condition: str = "pasc", kind: str = "treatment", method: str = "abc_transfer_mesh",
             cutoff: str = typer.Option(None, help="ISO date; default today"), top: int = 100, note: str = ""):
    """Run a method at a cutoff and store ranked candidates with evidence trails in the hypotheses table."""
    from mr import discover as D
    from mr.methods.graph_methods import SISTERS

    con = db.connect()
    run_id, rows = D.run(con, condition, kind, method, cutoff, top, note)
    cut = rows and con.execute("SELECT cutoff FROM discover_runs WHERE id=?", (run_id,)).fetchone()[0]
    md = D.to_markdown(condition, kind, method, cut, rows, SISTERS.get(condition, []) if "transfer" in method else [])
    path = config.ROOT / "reports" / f"discover_{condition}_{kind}_{method}_{cut}.md"
    path.write_text(md)
    out.print(f"run #{run_id}: {len(rows)} candidates stored; report {path}")
    for r in rows[:15]:
        via = ", ".join(e["x_name"] for e in r["evidence"].get("intermediates", [])[:3])
        out.print(f"  {r['rank']:3d}  {r['name'][:45]:45s} {r['score']:8.3g}  via {via}")


@app.command()
def novelty(run_id: int = typer.Option(..., "--run"), no_trials: bool = False):
    """Novelty-check a discovery run: corpus mentions (abstract, full text, MeSH) and ClinicalTrials.gov."""
    from mr import novelty as N

    con = db.connect()
    counts = N.run(con, run_id, check_trials=not no_trials, progress=lambda i, n: out.print(f"  {i}/{n}", end="\r"))
    md = N.to_markdown(con, run_id)
    r = con.execute("SELECT condition_key, kind, method, cutoff FROM discover_runs WHERE id=?", (run_id,)).fetchone()
    path = config.ROOT / "reports" / f"novelty_{r[0]}_{r[1]}_{r[2]}_{r[3]}.md"
    path.write_text(md)
    out.print(f"\n{counts}; report {path}")
    for row in con.execute("SELECT rank, name, status, notes FROM hypotheses WHERE run_id=? AND status IN ('novel','proposed') ORDER BY rank LIMIT 20", (run_id,)):
        out.print(f"  {row[0]:3d}  {row[1][:45]:45s} {row[2]:10s} {json.loads(row[3])['mentions']}")


@app.command()
def show(hyp: int = typer.Option(..., "--hyp"), as_json: bool = typer.Option(False, "--json")):
    """Print the evidence dossier for a hypothesis (what the /hypothesize and /critique skills read)."""
    from mr import review as R

    con = db.connect()
    d = R.dossier(con, hyp)
    out.print(json.dumps(d, indent=1) if as_json else R.to_markdown(d), markup=False, highlight=False)


@app.command()
def review(hyp: int = typer.Option(..., "--hyp"), role: str = typer.Option(..., help="generator | critic | human"),
           verdict: str = typer.Option(..., help="plausible | weak | reject | promote | needs_evidence"),
           confidence: float = typer.Option(None), text: str = typer.Option("", help="review text; or - to read stdin")):
    """Store a review verdict for a hypothesis; reject/promote also update its status."""
    import sys

    from mr import review as R

    if text == "-":
        text = sys.stdin.read()
    con = db.connect()
    rid = R.add_review(con, hyp, role, verdict, confidence, text)
    out.print(f"review #{rid} stored for hypothesis #{hyp} ({role}: {verdict})")


@app.command("queue")
def queue(run_id: int = typer.Option(None, "--run"), status: str = typer.Option("proposed,novel"), unreviewed: bool = True, limit: int = 30):
    """List hypotheses awaiting review."""
    con = db.connect()
    con.executescript(__import__("mr.review", fromlist=["SCHEMA"]).SCHEMA)
    sts = [x.strip() for x in status.split(",")]
    q = f"""SELECT h.id, h.run_id, h.rank, h.name, h.status, (SELECT count(*) FROM hypothesis_reviews r WHERE r.hypothesis_id = h.id) n_rev
            FROM hypotheses h WHERE h.status IN ({','.join('?' * len(sts))})"""
    args: list = sts
    if run_id:
        q += " AND h.run_id=?"
        args.append(run_id)
    if unreviewed:
        q += " AND NOT EXISTS (SELECT 1 FROM hypothesis_reviews r WHERE r.hypothesis_id = h.id)"
    q += " ORDER BY h.run_id, h.rank LIMIT ?"
    args.append(limit)
    t = Table("id", "run", "rank", "candidate", "status", "reviews")
    for r in con.execute(q, args):
        t.add_row(*[str(x) for x in r])
    out.print(t)


@app.command()
def stats():
    """Corpus, entity and relation counts, per condition."""
    con = db.connect()
    one = lambda sql, *a: con.execute(sql, a).fetchone()[0]  # noqa: E731
    out.print(f"papers: {one('SELECT count(*) FROM papers')}  preprints: {one('SELECT count(*) FROM papers WHERE is_preprint=1')}  "
              f"fulltext: {one('SELECT count(*) FROM fulltext')}  entities: {one('SELECT count(*) FROM entities')}  "
              f"relations: {one('SELECT count(*) FROM relations')}")
    t = Table("condition", "tier", "papers", "preprints", "fulltext", "pubtator", "epmc annot", "relations", "earliest", "latest")
    for c in con.execute("SELECT * FROM conditions ORDER BY tier, key"):
        row = con.execute(
            """SELECT count(DISTINCT p.id) n, sum(p.is_preprint) pp,
                      count(DISTINCT f.paper_id) ft,
                      sum(CASE WHEN p.pubtator_status LIKE 'done%' THEN 1 ELSE 0 END) pt,
                      sum(CASE WHEN p.epmc_annot_status='done' THEN 1 ELSE 0 END) ea,
                      (SELECT count(*) FROM relations r JOIN paper_conditions pc2 ON pc2.paper_id=r.paper_id WHERE pc2.condition_key=?) rel,
                      min(p.pub_date), max(p.pub_date)
               FROM paper_conditions pc JOIN papers p ON p.id=pc.paper_id
               LEFT JOIN fulltext f ON f.paper_id=p.id
               WHERE pc.condition_key=?""",
            (c["key"], c["key"]),
        ).fetchone()
        if row[0]:
            t.add_row(c["key"], str(c["tier"]), *[str(x or 0) for x in row[:6]], str(row[6] or ""), str(row[7] or ""))
    out.print(t)
    runs = con.execute("SELECT source, params, started, finished, n_seen, n_new FROM ingest_runs ORDER BY id DESC LIMIT 5").fetchall()
    if runs:
        out.print("recent runs:", *[dict(r) for r in runs], sep="\n  ")


@index_app.command("build")
def index_build(condition: list[str] = CondOpt, tier: int = TierOpt, limit: int = LimitOpt, body: bool = typer.Option(True, help="Chunk downloaded full text too")):
    """Chunk in-scope papers into the passage index (abstracts, and full-text sections where downloaded)."""
    from mr import index

    con = index.connect()
    stats = index.build(con, tier, condition, body, limit, progress=lambda i, n, st: out.print(f"  {i}/{n} {st}", end="\r"))
    out.print(stats)
    out.print(index.stats(con))


@index_app.command("embed")
def index_embed(kind: list[str] = typer.Option(["abstract", "body"], "--kind"), batch: int = 64, limit: int = LimitOpt):
    """Embed unembedded chunks with the sentence-transformers model (Apple MPS if available). Resumable."""
    from mr import index

    con = index.connect()
    n = index.embed(con, kinds=tuple(kind), batch=batch, limit=limit,
                    progress=lambda n, dt: out.print(f"  {n} chunks {n / dt:.1f}/s", end="\r"))
    out.print(f"\nembedded {n}")
    out.print(index.stats(con))


@index_app.command("verify")
def index_verify(sample: int = 300, kind: str = typer.Option(None, "--kind")):
    """Re-embed a random sample and count stored vectors that disagree (GPU memory errors corrupt silently)."""
    from mr import index

    out.print(index.verify(index.connect(), sample=sample, kind=kind))


@index_app.command("reset-embeddings")
def index_reset(kind: str = typer.Option(None, "--kind"), yes: bool = typer.Option(False, "--yes")):
    """Mark chunks as not embedded so `mr index embed` recomputes them (vectors are overwritten in place)."""
    from mr import index

    if not yes:
        raise typer.BadParameter("pass --yes to confirm")
    con = index.connect()
    n = con.execute("UPDATE chunks SET embedded=0" + (" WHERE kind=?" if kind else ""), ((kind,) if kind else ())).rowcount
    con.commit()
    out.print(f"reset {n} chunks")


@index_app.command("stats")
def index_stats():
    """Passage index counts."""
    from mr import index

    out.print(index.stats(index.connect()))


@index_app.command("eval")
def index_eval(gold: str = "gold/qa_eval.json", k: int = 20, dense: bool = True, kind: list[str] = typer.Option(None, "--kind")):
    """Retrieval check: for each gold question, are the expected papers among the top-k? Prints recall@k and MRR."""
    from mr import index, qa_eval

    con = index.connect()
    res = qa_eval.run(con, gold, k=k, dense=dense, kinds=tuple(kind) if kind else None)
    out.print(qa_eval.to_markdown(res))


@app.command()
def ask(question: str, k: int = typer.Option(12, "-k", help="Passages to return"), condition: list[str] = CondOpt,
        since: str = typer.Option(None, help="Earliest pub date, e.g. 2023 or 2023-06-01"), until: str = typer.Option(None),
        kind: list[str] = typer.Option(None, "--kind", help="abstract and/or body"), dense: bool = True,
        as_json: bool = typer.Option(False, "--json"), per_paper: int = 2):
    """Retrieve the passages most relevant to a question (hybrid BM25 + embeddings). The /ask skill writes the answer."""
    from mr import index

    con = index.connect()
    hits = index.search(con, question, k=k, kinds=tuple(kind) if kind else None, conditions=condition,
                        since=since, until=until, dense=dense, per_paper=per_paper)
    if as_json:
        print(index.to_json(hits))
    else:
        print(index.to_markdown(question, hits))


@app.command()
def sql(query: str, limit: int = 50):
    """Run a read-only SQL query against the corpus."""
    con = db.connect()
    con.execute("PRAGMA query_only=ON")
    rows = con.execute(query).fetchmany(limit)
    if not rows:
        out.print("(no rows)")
        return
    t = Table(*rows[0].keys())
    for r in rows:
        t.add_row(*[str(v)[:80] if v is not None else "" for v in r])
    out.print(t)
    _ = json
