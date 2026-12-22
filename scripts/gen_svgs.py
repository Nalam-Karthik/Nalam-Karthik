"""Generate Console-theme SVG panels for the GitHub profile README (dark + light)."""
import math
import sys
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)


def oklch_hex(l, c, h):
    a, b = c * math.cos(math.radians(h)), c * math.sin(math.radians(h))
    l_ = l + 0.3963377774 * a + 0.2158037573 * b
    m_ = l - 0.1055613458 * a - 0.0638541728 * b
    s_ = l - 0.0894841775 * a - 1.2914855480 * b
    L, M, S = l_ ** 3, m_ ** 3, s_ ** 3
    rgb = (
        4.0767416621 * L - 3.3077115913 * M + 0.2309699292 * S,
        -1.2684380046 * L + 2.6097574011 * M - 0.3413193965 * S,
        -0.0041960863 * L - 0.7034186147 * M + 1.7076147010 * S,
    )

    def enc(x):
        x = min(max(x, 0.0), 1.0)
        x = 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055
        return round(x * 255)

    return "#%02x%02x%02x" % tuple(enc(v) for v in rgb)


# Tokens: Console theme, graphite (dark) and paper (light) colourways.
THEMES = {
    "dark": dict(
        paper=(0.17, 0.008, 250), paper2=(0.21, 0.009, 250), paper3=(0.135, 0.007, 250),
        ink=(0.95, 0.005, 250), ink2=(0.83, 0.008, 250), muted=(0.71, 0.01, 250),
        rule=(0.31, 0.01, 250), rule2=(0.42, 0.012, 250),
        accent=(0.82, 0.15, 80), cool=(0.77, 0.12, 245),
        ok=(0.76, 0.15, 150), oksoft=(0.245, 0.03, 150), bad=(0.70, 0.17, 25), badsoft=(0.245, 0.035, 25),
    ),
    "light": dict(
        paper=(0.98, 0.006, 85), paper2=(0.955, 0.006, 85), paper3=(0.93, 0.006, 85),
        ink=(0.19, 0.010, 60), ink2=(0.32, 0.010, 60), muted=(0.46, 0.010, 60),
        rule=(0.86, 0.008, 85), rule2=(0.76, 0.010, 85),
        accent=(0.54, 0.14, 70), cool=(0.52, 0.14, 250),
        ok=(0.48, 0.13, 150), oksoft=(0.93, 0.04, 150), bad=(0.50, 0.17, 25), badsoft=(0.93, 0.04, 25),
    ),
}

SANS = "'Host Grotesk', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'Atkinson Hyperlegible Mono', ui-monospace, 'SF Mono', Menlo, Consolas, monospace"


def style(t):
    v = {k: oklch_hex(*val) for k, val in THEMES[t].items()}
    vars_ = ";".join(f"--{k}:{h}" for k, h in v.items())
    return f"""<style>
svg{{{vars_}}}
.bg{{fill:var(--paper)}} .p2{{fill:var(--paper2);stroke:var(--rule);stroke-width:1}} .p3{{fill:var(--paper3)}}
.rule{{stroke:var(--rule);stroke-width:1}} .spine{{stroke:var(--rule2);stroke-width:1}}
.s{{font-family:{SANS}}} .m{{font-family:{MONO};font-variant-numeric:tabular-nums slashed-zero}}
.ink{{fill:var(--ink)}} .ink2{{fill:var(--ink2)}} .mut{{fill:var(--muted)}}
.amb{{fill:var(--accent)}} .cool{{fill:var(--cool)}} .ok{{fill:var(--ok)}} .bad{{fill:var(--bad)}}
.oks{{fill:var(--oksoft)}} .bads{{fill:var(--badsoft)}}
.w5{{font-weight:500}} .disp{{font-weight:500;letter-spacing:-0.03em}}
</style>"""


def txt(x, y, s, cls, size, anchor="start"):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}"{a}>{escape(s)}</text>'


def svg(t, w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{style(t)}'
            f'<rect class="bg" width="{w}" height="{h}" rx="10"/>{body}</svg>')


def hero(t):
    b = []
    b.append(txt(40, 60, "Nalam Karthik", "s w5 amb", 16))
    for i, line in enumerate(["Systems that stay", "correct when", "they fail."]):
        b.append(txt(40, 150 + i * 48, line, "s disp ink", 42))
    b.append(txt(40, 318, "Backend and data engineer,", "s ink2", 17))
    b.append(txt(40, 344, "final-year CSE at VIT Vellore.", "s ink2", 17))
    # Signature panel: the ClaimStream broker-kill run, as a trail and a reading.
    px, py, pw, ph = 470, 36, 374, 348
    b.append(f'<rect class="p2" x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10"/>')
    b.append(txt(px + 20, py + 34, "ClaimStream, one broker killed", "s w5 ink", 15))
    b.append(txt(px + pw - 20, py + 34, "bench run", "s mut", 12, "end"))
    b.append(f'<line class="rule" x1="{px}" y1="{py + 54}" x2="{px + pw}" y2="{py + 54}"/>')
    b.append(f'<line class="spine" x1="{px + 30}" y1="{py + 78}" x2="{px + 30}" y2="{py + 166}"/>')
    rows = [("t=0s", "300 claims/s for 60 s", "ink2"), ("t=20s", "kafka-2 killed", "bad"), ("t=40s", "kafka-2 restarted", "ink2")]
    for i, (when, what, cls) in enumerate(rows):
        y = py + 86 + i * 40
        b.append(f'<circle cx="{px + 30}" cy="{y - 4}" r="3" class="p3" stroke="var(--rule2)"/>')
        b.append(txt(px + 46, y, when, "m cool", 13))
        b.append(txt(px + 116, y, what, f"s {cls}", 14))
    b.append(f'<line class="rule" x1="{px}" y1="{py + 196}" x2="{px + pw}" y2="{py + 196}"/>')
    cells = [("Acknowledged", "17,953", "ink"), ("Adjudicated", "17,953", "ink"), ("Lost", "0", "ok")]
    cw = pw / 3
    for i, (label, val, cls) in enumerate(cells):
        cx = px + i * cw
        if i:
            b.append(f'<line class="rule" x1="{cx}" y1="{py + 196}" x2="{cx}" y2="{py + 300}"/>')
        b.append(txt(cx + 18, py + 226, label, "s mut", 12))
        b.append(txt(cx + 18, py + 276, val, f"m {cls}", 40 if val == "0" else 24))
    b.append(f'<line class="rule" x1="{px}" y1="{py + 300}" x2="{px + pw}" y2="{py + 300}"/>')
    b.append(txt(px + 20, py + 328, "Every acknowledged claim reached Postgres.", "s mut", 13))
    return svg(t, 880, 420, "".join(b), "Nalam Karthik. Systems that stay correct when they fail. ClaimStream benchmark: a Kafka broker killed mid-run, 17,953 claims acknowledged, 17,953 adjudicated, 0 lost.")


def diff(t):
    w, h = 880, 279
    b = []
    x0, x1, x2 = 0, 300, 590
    b.append(f'<rect class="p2" x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>')
    b.append(txt(24, 34, "Shiftless, one schema change", "s w5 ink", 15))
    b.append(txt(w - 24, 34, "1,000,000 rows under 300 req/s", "s mut", 12, "end"))
    b.append(f'<line class="rule" x1="0" y1="54" x2="{w}" y2="54"/>')
    b.append(txt(x0 + 24, 80, "Measured", "s mut", 12))
    b.append(txt(x1 + 24, 80, "One migration", "s mut", 12))
    b.append(txt(x2 + 24, 80, "Expand, backfill, constrain", "s mut", 12))
    rows = [("Failed requests", "4,767", "0"), ("Slower than 1 s", "3,419", "0"),
            ("p99 latency", "2,002 ms", "69 ms"), ("Longest lock wait", "12.4 s", "0.2 s")]
    for i, (k, bad, good) in enumerate(rows):
        y = 94 + i * 46
        b.append(f'<line class="rule" x1="0" y1="{y}" x2="{w}" y2="{y}"/>')
        b.append(f'<rect class="bads" x="{x1}" y="{y + 0.5}" width="{x2 - x1}" height="45"/>')
        b.append(f'<rect class="oks" x="{x2}" y="{y + 0.5}" width="{w - x2 - 0.5}" height="45"/>')
        b.append(txt(x0 + 24, y + 29, k, "s ink2", 14))
        b.append(txt(x1 + 24, y + 29, bad, "m bad", 15))
        b.append(txt(x2 + 24, y + 29, good, "m ok", 15))
    return svg(t, w, h, "".join(b), "Shiftless benchmark: the same schema change as one migration vs expand, backfill, constrain. Failed requests 4,767 vs 0; slower than 1 s 3,419 vs 0; p99 2,002 ms vs 69 ms; longest lock wait 12.4 s vs 0.2 s.")


PROJECTS = [
    ("claimstream", "ClaimStream", "Insurance claims adjudicated on Kafka, recorded exactly once.", "0 of 17,953 lost", "with a broker killed mid-run"),
    ("ledgerly", "Ledgerly", "Double-entry payments API that never moves money twice.", "20 of 50 succeed, balance 0", "50 concurrent transfers, one account"),
    ("stepwise", "Stepwise", "Durable runtime for LLM agents, exactly-once tool calls.", "1 refund, 1 email", "worker killed at 4 crash points"),
    ("relay", "Relay", "OpenAI-compatible LLM gateway with budgets and failover.", "3,000 of 3,000 answered", "with 15% of upstream calls failing"),
    ("shiftless", "Shiftless", "Zero-downtime Postgres schema changes with Alembic.", "0 vs 4,767 failed", "1M rows under 300 req/s"),
    ("graphrag", "Multi-Agent GraphRAG", "LangGraph agents that build a Neo4j graph from documents.", None, "Hybrid graph and vector retrieval"),
]


def row(t, p):
    _, name, claim, reading, sub = p
    w, h = 880, 84
    b = [f'<rect class="p2" x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>']
    b.append(txt(24, 36, name, "s w5 ink", 18))
    b.append(txt(24, 62, claim, "s mut", 14))
    b.append(f'<line class="rule" x1="560" y1="0" x2="560" y2="{h}"/>')
    if reading:
        b.append(txt(584, 38, reading, "m cool", 15))
        b.append(txt(584, 62, sub, "s mut", 12))
    else:
        b.append(txt(584, 48, sub, "s mut", 13))
    label = f"{name}: {claim}" + (f" {reading}, {sub}." if reading else f" {sub}.")
    return svg(t, w, h, "".join(b), label)


for t in THEMES:
    (OUT / f"hero-{t}.svg").write_text(hero(t))
    (OUT / f"shiftless-diff-{t}.svg").write_text(diff(t))
    for p in PROJECTS:
        (OUT / f"{p[0]}-{t}.svg").write_text(row(t, p))
print("ok", sorted(x.name for x in OUT.iterdir()))
