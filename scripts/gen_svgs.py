"""Generate the profile README panels (dark + light).

Hallmark Console theme; dark colourway is forest green to match the LinkedIn banner.
ui-ux-pro-max checks: 640px canvas and no text under 22px, so text stays ~12px when GitHub
shrinks images on a phone; lines wrap under ~50 characters; contrast >= 4.5:1 in both modes.
"""
import math
import sys
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
W = 640
PAD = 32


def oklch_hex(l, c, h):
    a, b = c * math.cos(math.radians(h)), c * math.sin(math.radians(h))
    l_ = l + 0.3963377774 * a + 0.2158037573 * b
    m_ = l - 0.1055613458 * a - 0.0638541728 * b
    s_ = l - 0.0894841775 * a - 1.2914855480 * b
    L, M, S = l_ ** 3, m_ ** 3, s_ ** 3
    rgb = (4.0767416621 * L - 3.3077115913 * M + 0.2309699292 * S,
           -1.2684380046 * L + 2.6097574011 * M - 0.3413193965 * S,
           -0.0041960863 * L - 0.7034186147 * M + 1.7076147010 * S)

    def enc(x):
        x = min(max(x, 0.0), 1.0)
        x = 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055
        return round(x * 255)
    return "#%02x%02x%02x" % tuple(enc(v) for v in rgb)


THEMES = {
    "dark": dict(  # forest: same tokens as the LinkedIn banner
        paper=(0.25, 0.045, 152), paper2=(0.295, 0.048, 152), rule=(0.39, 0.045, 152),
        ink=(0.96, 0.012, 120), ink2=(0.87, 0.025, 130), muted=(0.76, 0.035, 140),
        accent=(0.83, 0.14, 80), cool=(0.82, 0.08, 200),
        ok=(0.85, 0.17, 138), oksoft=(0.33, 0.07, 145), bad=(0.74, 0.15, 30), badsoft=(0.30, 0.06, 30),
    ),
    "light": dict(
        paper=(0.98, 0.006, 85), paper2=(0.955, 0.008, 140), rule=(0.86, 0.012, 140),
        ink=(0.19, 0.010, 60), ink2=(0.30, 0.012, 60), muted=(0.42, 0.012, 60),
        accent=(0.50, 0.13, 70), cool=(0.48, 0.13, 250),
        ok=(0.44, 0.12, 150), oksoft=(0.93, 0.04, 150), bad=(0.48, 0.17, 25), badsoft=(0.93, 0.04, 25),
    ),
}
SANS = "'Host Grotesk', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'Atkinson Hyperlegible Mono', ui-monospace, 'SF Mono', Menlo, Consolas, monospace"
BODY, LABEL, NAME, MEAS = 22, 22, 30, 24


def style(t):
    v = ";".join(f"--{k}:{oklch_hex(*val)}" for k, val in THEMES[t].items())
    return f"""<style>svg{{{v}}}
.bg{{fill:var(--paper)}} .p2{{fill:var(--paper2);stroke:var(--rule);stroke-width:1}}
.rule{{stroke:var(--rule);stroke-width:1}}
.s{{font-family:{SANS}}} .m{{font-family:{MONO};font-variant-numeric:tabular-nums slashed-zero}}
.ink{{fill:var(--ink)}} .ink2{{fill:var(--ink2)}} .mut{{fill:var(--muted)}} .amb{{fill:var(--accent)}}
.cool{{fill:var(--cool)}} .ok{{fill:var(--ok)}} .bad{{fill:var(--bad)}} .oks{{fill:var(--oksoft)}} .bads{{fill:var(--badsoft)}}
.w5{{font-weight:500}} .disp{{font-weight:500;letter-spacing:-0.03em}}</style>"""


def wrap(text, size, maxw, ratio=0.52):
    per = max(1, int(maxw / (size * ratio)))
    lines, cur = [], ""
    for word in text.split():
        nxt = f"{cur} {word}".strip()
        if len(nxt) > per and cur:
            lines.append(cur)
            cur = word
        else:
            cur = nxt
    lines = lines + [cur] if cur else lines
    if len(lines) == 2:  # balance two-line wraps so the second line is never a lone word
        words = text.split()
        best = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))))
        lines = [" ".join(words[:best]), " ".join(words[best:])]
    return lines


def txt(x, y, s, cls, size, anchor="start"):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}"{a}>{escape(s)}</text>'


def block(x, y, text, cls, size, maxw, lh=1.3):
    out = []
    for line in wrap(text, size, maxw):
        out.append(txt(x, y, line, cls, size))
        y += size * lh
    return out, y - size * lh


def svg(t, h, body, title, panel=True):
    frame = f'<rect class="p2" x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="12"/>' if panel else f'<rect class="bg" width="{W}" height="{h}" rx="12"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" '
            f'aria-label="{escape(title)}"><title>{escape(title)}</title>{style(t)}{frame}{body}</svg>')


def hero(t):
    b = [txt(PAD, 58, "Nalam Karthik", "s w5 amb", 26)]
    for i, line in enumerate(["Systems that stay", "correct when", "they fail."]):
        b.append(txt(PAD, 138 + i * 60, line, "s disp ink", 56))
    lines, y = block(PAD, 300, "Backend and data engineer, final-year CSE at VIT Vellore.", "s ink2", 24, W - 2 * PAD)
    b += lines
    return svg(t, int(y + 40), "".join(b), "Nalam Karthik. Systems that stay correct when they fail. Backend and data engineer, final-year CSE at VIT Vellore.", panel=False)


def reading(t):
    b = [txt(PAD, 46, "ClaimStream, one broker killed", "s w5 ink", 26)]
    b.append(f'<line class="rule" x1="0" y1="72" x2="{W}" y2="72"/>')
    rows = [("t=0s", "300 claims/s for 60 s", "ink2"), ("t=20s", "kafka-2 killed", "bad"), ("t=40s", "kafka-2 restarted", "ink2")]
    for i, (when, what, cls) in enumerate(rows):
        y = 112 + i * 40
        b.append(txt(PAD, y, when, "m cool", MEAS))
        b.append(txt(PAD + 110, y, what, f"s {cls}", BODY))
    b.append(f'<line class="rule" x1="0" y1="212" x2="{W}" y2="212"/>')
    cw = W / 3
    for i, (label, val, cls) in enumerate([("Acknowledged", "17,953", "ink"), ("Adjudicated", "17,953", "ink"), ("Lost", "0", "ok")]):
        cx = i * cw
        if i:
            b.append(f'<line class="rule" x1="{cx}" y1="212" x2="{cx}" y2="326"/>')
        b.append(txt(cx + 24, 250, label, "s mut", LABEL))
        b.append(txt(cx + 24, 304, val, f"m {cls}", 56 if val == "0" else 34))
    b.append(f'<line class="rule" x1="0" y1="326" x2="{W}" y2="326"/>')
    b.append(txt(PAD, 366, "Every acknowledged claim reached Postgres.", "s mut", BODY))
    return svg(t, 392, "".join(b), "ClaimStream benchmark: a Kafka broker killed mid-run, 17,953 claims acknowledged, 17,953 adjudicated, 0 lost. Every acknowledged claim reached Postgres.")


def diff(t):
    b = [txt(PAD, 46, "Shiftless, one schema change", "s w5 ink", 26),
         txt(PAD, 80, "1,000,000 rows under 300 req/s", "s mut", LABEL)]
    half = W / 2
    b.append(f'<line class="rule" x1="0" y1="104" x2="{W}" y2="104"/>')
    b.append(txt(PAD, 140, "One migration", "s mut", LABEL))
    b.append(txt(half + 24, 140, "Expand, backfill,", "s mut", LABEL))
    b.append(txt(half + 24, 168, "constrain", "s mut", LABEL))
    rows = [("Failed requests", "4,767", "0"), ("Slower than 1 s", "3,419", "0"),
            ("p99 latency", "2,002 ms", "69 ms"), ("Longest lock wait", "12.4 s", "0.2 s")]
    y = 188
    for k, bad, good in rows:
        b.append(f'<line class="rule" x1="0" y1="{y}" x2="{W}" y2="{y}"/>')
        b.append(txt(PAD, y + 34, k, "s ink2", BODY))
        b.append(f'<rect class="bads" x="0.5" y="{y + 48}" width="{half - 0.5}" height="52"/>')
        b.append(f'<rect class="oks" x="{half}" y="{y + 48}" width="{half - 0.5}" height="52"/>')
        b.append(txt(PAD, y + 84, bad, "m bad", 26))
        b.append(txt(half + 24, y + 84, good, "m ok", 26))
        y += 100
    return svg(t, y + 1, "".join(b), "Shiftless benchmark: the same schema change as one migration vs expand, backfill, constrain. Failed requests 4,767 vs 0; slower than 1 s 3,419 vs 0; p99 2,002 ms vs 69 ms; longest lock wait 12.4 s vs 0.2 s.")


PROJECTS = [
    ("claimstream", "ClaimStream", "Insurance claims adjudicated on Kafka, recorded exactly once.", "0 of 17,953 lost", "with a broker killed mid-run"),
    ("ledgerly", "Ledgerly", "Double-entry payments API that never moves money twice.", "20 of 50 succeed, balance 0", "50 concurrent transfers, one account"),
    ("stepwise", "Stepwise", "Durable runtime for LLM agents, exactly-once tool calls.", "1 refund, 1 email", "worker killed at 4 crash points"),
    ("relay", "Relay", "OpenAI-compatible LLM gateway with budgets and failover.", "3,000 of 3,000 answered", "with 15% of upstream calls failing"),
    ("shiftless", "Shiftless", "Zero-downtime Postgres schema changes with Alembic.", "0 vs 4,767 failed", "1M rows under 300 req/s"),
    ("graphrag", "Multi-Agent GraphRAG", "LangGraph agents that build a Neo4j graph from documents.", None, "Hybrid graph and vector retrieval"),
]


def row(t, p):
    _, name, claim, meas, sub = p
    b = [txt(PAD, 52, name, "s w5 ink", NAME)]
    lines, y = block(PAD, 92, claim, "s mut", BODY, W - 2 * PAD)
    b += lines
    y += 26
    b.append(f'<line class="rule" x1="0" y1="{y}" x2="{W}" y2="{y}"/>')
    if meas:
        b.append(txt(PAD, y + 42, meas, "m cool", MEAS))
        b.append(txt(PAD, y + 76, sub, "s mut", LABEL))
        h = y + 100
    else:
        b.append(txt(PAD, y + 42, sub, "s mut", LABEL))
        h = y + 66
    label = f"{name}: {claim}" + (f" {meas}, {sub}." if meas else f" {sub}.")
    return svg(t, int(h), "".join(b), label)


for t in THEMES:
    (OUT / f"hero-{t}.svg").write_text(hero(t))
    (OUT / f"reading-{t}.svg").write_text(reading(t))
    (OUT / f"shiftless-diff-{t}.svg").write_text(diff(t))
    for p in PROJECTS:
        (OUT / f"{p[0]}-{t}.svg").write_text(row(t, p))
print("ok", len(list(OUT.iterdir())))
