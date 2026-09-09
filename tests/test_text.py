import gzip

from mr import text

JATS = b"""<?xml version="1.0"?><article><front><article-meta><abstract><p>Abs.</p></abstract></article-meta></front>
<body><p>Lead paragraph with a citation<xref>1</xref> and text.</p>
<sec sec-type="intro"><title>1. Introduction</title><p>Intro one.</p><p>Intro two.</p>
  <sec><title>Background</title><p>Nested para.</p></sec></sec>
<sec><title>Materials and Methods</title><p>%s</p></sec>
<sec><title>Author Contributions</title><p>A wrote it.</p></sec>
<sec sec-type="ref-list"><title>References</title><p>Ref 1</p></sec>
<sec><title>Results</title><p>Tiny.</p><table-wrap><p>table junk</p></table-wrap></sec></body></article>"""


def test_body_chunks_skip_boilerplate_and_split_long(tmp_path):
    long = " ".join(f"Sentence number {i} is here." for i in range(300))  # 1500 words
    p = tmp_path / "x.xml.gz"
    with gzip.open(p, "wb") as f:
        f.write(JATS % long.encode())
    chunks = text.body_chunks(p)
    secs = [s for s, _ in chunks]
    joined = " ".join(c for _, c in chunks)
    assert "Author Contributions" not in secs and "References" not in secs
    assert "table junk" not in joined and "Ref 1" not in joined and "A wrote it" not in joined
    assert "Lead paragraph with a citation and text." in joined
    assert "1. Introduction > Background" in secs
    assert all(len(c.split()) <= text.MAX_WORDS + 5 for _, c in chunks)
    assert sum(1 for s in secs if s == "Materials and Methods") >= 4
    assert "Tiny." in joined  # short trailing section still kept (merged or own chunk)


def test_no_body_gives_no_chunks(tmp_path):
    p = tmp_path / "y.xml.gz"
    with gzip.open(p, "wb") as f:
        f.write(b"<article><front><abstract><p>Only abstract.</p></abstract></front></article>")
    assert text.body_chunks(p) == []


def test_chunk_paragraphs_merges_small_ones():
    paras = ["a b c"] * 10
    chunks = text.chunk_paragraphs(paras, target=12)
    assert len(chunks) == 2 and chunks[1].count("a b c") == 6  # 4 + 4 units, tail under MIN_WORDS merged into last
