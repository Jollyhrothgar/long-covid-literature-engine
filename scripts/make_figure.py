"""Draw docs/lead-time.svg from the committed backtest reports.

For each scored landmark finding in gold/pasc_discoveries.json, the figure shows the largest lead
(months before the finding was first linked to long COVID in the method's own graph) at which any
method ranked it in its top 50, with everything published after the cutoff hidden. Hollow markers:
methods that use only the long COVID literature (popularity, ABC, degree-weighted paths). Filled
markers: the same methods drawing on the sister-condition literatures. Both graphs (curated MeSH
headings and PubTator3 relations) are pooled.

    uv run python scripts/make_figure.py
"""

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
OUT = ROOT / "docs" / "lead-time.svg"

PLAIN = ["backtest_mesh_firstlink.md", "backtest_global_firstlink.md"]
TRANSFER = ["backtest_mesh_transfer.md", "backtest_global_transfer.md"]
TOP_K = 50

LABELS = {
    "microclots": "Microclots",
    "viral_persistence": "Viral persistence",
    "gpcr_autoantibodies": "GPCR autoantibodies",
    "circulating_spike": "Circulating spike protein",
    "gut_antigen_persistence": "Viral antigen in the gut",
    "immune_profiling_cortisol_ebv": "Low cortisol, EBV, T cells",
    "serotonin": "Low serotonin",
    "wasf3": "WASF3 (ME/CFS)",
    "complement": "Complement activation",
    "muscle_mitochondria_pem": "Muscle damage after exertion",
    "blood_brain_barrier": "Blood-brain barrier",
    "tissue_t_cells": "T cells in tissue at 2 years",
}

INK, INK_2, INK_3, RULE, ACCENT, BG = "#1a1a1a", "#444444", "#8a8a8a", "#e6e6e6", "#1f6f8b", "#ffffff"
SERIF = "Playfair Display, Georgia, serif"
SANS = "Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"


def best_leads(files: list[str]) -> dict[str, int | None]:
    """Largest offset with rank <= TOP_K per tag, across every method in the reports."""
    best: dict[str, int | None] = {}
    for name in files:
        table = (REPORTS / name).read_text().split("## All ranks", 1)[1]
        for line in table.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 11 or cells[0] in ("tag", "---") or "unscored" in cells[0]:
                continue
            tag, offset, status, rank = cells[0], int(cells[2]), cells[9], cells[10]
            best.setdefault(tag, None)
            if status == "ranked" and rank != "-" and int(rank) <= TOP_K:
                if best[tag] is None or offset > best[tag]:
                    best[tag] = offset
    return best


def text(x, y, s, size, fill=INK, anchor="start", weight=400, family=SANS):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" font-family="{family}">{escape(s)}</text>')


def main() -> None:
    plain, transfer = best_leads(PLAIN), best_leads(TRANSFER)
    tags = [t for t in LABELS if t in plain or t in transfer]
    order = lambda t: (-(transfer.get(t) if transfer.get(t) is not None else -1),
                       -(plain.get(t) if plain.get(t) is not None else -1), list(LABELS).index(t))
    tags.sort(key=order)

    x0, x1 = 300, 756  # 36 months before -> 0
    X = lambda months: x1 - (x1 - x0) * months / 36
    top, step = 150, 25

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" role="img" '
           f'aria-label="For 12 landmark long COVID findings, how many months before the literature linked '
           f'them a method ranked them in its top 50: borrowing from sister conditions reached 36 months for 5 '
           f'of them; 4 were not reached by any method.">',
           f'<rect width="800" height="500" fill="{BG}"/>',
           text(34, 54, "How early could it have seen them?", 30, weight=700, family=SERIF),
           text(34, 84, f"Months before each landmark finding was linked to long COVID that a method", 15, INK_2),
           text(34, 104, f"ranked it in its top {TOP_K}, using only papers published before that point", 15, INK_2)]

    axis_y = top - 18
    for m in (36, 24, 12, 6, 0):
        out.append(f'<line x1="{X(m):.1f}" y1="{axis_y + 6}" x2="{X(m):.1f}" y2="{top + step * (len(tags) - 1) + 10}" '
                   f'stroke="{RULE}" stroke-width="1"/>')
        out.append(text(X(m), axis_y, f"{m} mo" if m == 36 else str(m), 13, INK_3, "middle", 500))

    for i, tag in enumerate(tags):
        y = top + i * step
        p, t = plain.get(tag), transfer.get(tag)
        out.append(text(34, y + 5, LABELS[tag], 16, INK if t is not None or p is not None else INK_3, weight=500))
        if p is None and t is None:
            out.append(text(x1, y + 5, "not reached", 13, INK_3, "end"))
            continue
        if p is not None and t is not None and p != t:
            out.append(f'<line x1="{X(p):.1f}" y1="{y}" x2="{X(t):.1f}" y2="{y}" stroke="{INK_3}" stroke-width="2"/>')
        if p is not None:
            # When both reach the same lead, the hollow marker rings the filled one
            r = 10 if p == t else 6
            out.append(f'<circle cx="{X(p):.1f}" cy="{y}" r="{r}" fill="{BG}" stroke="{INK_3}" stroke-width="2"/>')
        if t is not None:
            out.append(f'<circle cx="{X(t):.1f}" cy="{y}" r="6" fill="{ACCENT}" stroke="{BG}" stroke-width="2"/>')

    ly = 470
    out.append(f'<circle cx="40" cy="{ly - 5}" r="6" fill="{ACCENT}"/>')
    out.append(text(54, ly, "Borrowing from ME/CFS, POTS and other sister conditions", 14, INK_2))
    out.append(f'<circle cx="516" cy="{ly - 5}" r="6" fill="{BG}" stroke="{INK_3}" stroke-width="2"/>')
    out.append(text(530, ly, "Without them", 14, INK_2))
    out.append("</svg>")
    OUT.write_text("\n".join(out) + "\n")
    for tag in tags:
        print(f"{tag:32} plain={plain.get(tag)} transfer={transfer.get(tag)}")
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
