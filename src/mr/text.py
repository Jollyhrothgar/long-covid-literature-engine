"""Turn papers into retrieval passages: title+abstract chunks for every paper, section chunks for JATS full text."""

import gzip
import re
from pathlib import Path

from lxml import etree

# Section titles / sec-types that carry no answerable content.
SKIP_SEC = re.compile(
    r"^(ref(erence)?s?|ref-list|fn-group|footnotes?|ack|acknowledg|glossary|abbreviations?|funding|"
    r"author contributions?|data availability|associated-data|associated data|conflicts? of interest|"
    r"competing interests?|institutional review|informed consent|supplementary|supplemental|"
    r"declarations?|ethics|disclosure|copyright|highlights)",
    re.I,
)
STRIP_TAGS = ("xref", "table-wrap", "fig", "disp-formula", "inline-formula", "supplementary-material", "graphic", "media")
TARGET_WORDS = 260
MAX_WORDS = 420
MIN_WORDS = 40
MAX_PAPER_WORDS = 60_000  # conference abstract books and the like get truncated, not indexed whole
_SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9(])")
_WS = re.compile(r"\s+")
_TAG = re.compile(r"<[^>]{1,40}>")  # Europe PMC abstracts carry <h4> section labels


def clean(s: str) -> str:
    return _WS.sub(" ", _TAG.sub(" ", s)).strip()


def abstract_chunk(title: str | None, abstract: str | None) -> str | None:
    t = clean(title or "")
    a = clean(abstract or "")
    if not a and not t:
        return None
    return f"{t}\n{a}".strip()


def _sec_title(sec) -> str:
    ti = sec.find("title")
    return clean("".join(ti.itertext())) if ti is not None else (sec.get("sec-type") or "")


def _skip(sec) -> bool:
    label = f"{sec.get('sec-type') or ''} {_sec_title(sec)}"
    label = re.sub(r"^[\s\d.]+", "", label.strip())
    return bool(SKIP_SEC.match(label))


def _paragraphs(sec) -> list[str]:
    """Direct paragraphs of a section (nested secs are handled by the caller)."""
    out = []
    for p in sec.findall("p"):
        p = _strip(p)
        txt = clean("".join(p.itertext()))
        if txt:
            out.append(txt)
    return out


def _strip(el):
    el = etree.fromstring(etree.tostring(el))  # copy so the tree is untouched
    etree.strip_elements(el, *STRIP_TAGS, with_tail=False)
    return el


def sections(root) -> list[tuple[str, list[str]]]:
    """Flatten body into (section path, paragraphs), skipping boilerplate sections."""
    body = root.find("body")
    if body is None:
        return []
    out: list[tuple[str, list[str]]] = []

    def walk(sec, path):
        if _skip(sec):
            return
        title = _sec_title(sec)
        here = f"{path} > {title}" if path and title else (title or path)
        paras = _paragraphs(sec)
        if paras:
            out.append((here, paras))
        for sub in sec.findall("sec"):
            walk(sub, here)

    top = _paragraphs(body)
    if top:
        out.append(("", top))
    for sec in body.findall("sec"):
        walk(sec, "")
    return out


def split_words(text: str, max_words: int) -> list[str]:
    """Split a long paragraph at sentence boundaries into pieces of at most max_words."""
    pieces, cur, n = [], [], 0
    for s in _SENT.split(text):
        w = len(s.split())
        if cur and n + w > max_words:
            pieces.append(" ".join(cur))
            cur, n = [], 0
        cur.append(s)
        n += w
    if cur:
        pieces.append(" ".join(cur))
    return pieces


def chunk_paragraphs(paras: list[str], target: int = TARGET_WORDS, max_words: int = MAX_WORDS) -> list[str]:
    """Merge consecutive paragraphs up to ~target words; split paragraphs longer than max_words."""
    units: list[str] = []
    for p in paras:
        units.extend(split_words(p, max_words) if len(p.split()) > max_words else [p])
    chunks, cur, n = [], [], 0
    for u in units:
        w = len(u.split())
        if cur and n + w > target:
            chunks.append("\n".join(cur))
            cur, n = [], 0
        cur.append(u)
        n += w
    if cur:
        if chunks and n < MIN_WORDS:
            chunks[-1] += "\n" + "\n".join(cur)
        else:
            chunks.append("\n".join(cur))
    return chunks


def body_chunks(path: Path) -> list[tuple[str, str]]:
    """(section, chunk text) for a gzipped JATS file; [] when the record has no body."""
    with gzip.open(path, "rb") as f:
        root = etree.parse(f).getroot()
    out: list[tuple[str, str]] = []
    total = 0
    for sec, paras in sections(root):
        for c in chunk_paragraphs(paras):
            w = len(c.split())
            if w < MIN_WORDS and len(out) and out[-1][0] == sec:
                out[-1] = (sec, out[-1][1] + "\n" + c)
                continue
            out.append((sec, c))
            total += w
            if total > MAX_PAPER_WORDS:
                return out
    return out
