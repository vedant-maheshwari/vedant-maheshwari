"""Generates the animated SVGs used in the GitHub profile README.

Run:  python3 tools/make_assets.py   (from the github-profile folder)
All text lives in this file, so edit here and re-run instead of editing SVGs by hand.
"""
import math
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(OUT, exist_ok=True)

PAPER, CARD, INK, MUTED, RULE, ACCENT = "#f3efe6", "#f8f5ee", "#171512", "#6f685b", "#d9d2c3", "#e0421a"
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" fill="{PAPER}" stroke="{RULE}"/>'
            f"{body}</svg>")


def text(x, y, s, size=14, fam=SANS, fill=INK, weight=400, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" {extra}>{esc(s)}</text>')


def softmax(xs):
    m = max(xs)
    e = [math.exp(x - m) for x in xs]
    t = sum(e)
    return [v / t for v in e]


def write(name, content):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1200, 392
    b = []
    b.append(text(56, 82, "AI RESEARCHER  ·  IAIRO  ·  B.TECH CSE (AI&ML) '27", 13, MONO, ACCENT, 500,
                  'letter-spacing="1.5"'))
    b.append(text(52, 168, "Vedant", 84, SERIF, INK))
    b.append(text(52, 250, "Maheshwari", 84, SERIF, ACCENT, extra='font-style="italic"'))
    b.append(f'<line x1="56" y1="286" x2="660" y2="286" stroke="{RULE}"/>')

    # rotating "typed" lines
    lines = [
        "pretraining a ~500M-param language model from scratch",
        "GRPO on FinQA: accuracy 18.0% -> 52.9%",
        "term extraction for 22 Indian languages, 96.3 F1",
        "do LLMs act differently when they know they're tested?",
    ]
    n, cycle = len(lines), 16.0
    b.append(text(56, 328, "›", 22, MONO, ACCENT, 600))
    for i, ln in enumerate(lines):
        w = int(len(ln) * 10.9) + 4
        s, e = i / n, (i + 1) / n
        kt = f"0;{s:.4f};{s + 0.11:.4f};{e - 0.012:.4f};{e:.4f};1"
        b.append(f'<clipPath id="c{i}"><rect x="80" y="306" height="32" width="0">'
                 f'<animate attributeName="width" dur="{cycle}s" repeatCount="indefinite" '
                 f'keyTimes="{kt}" values="0;0;{w};{w};0;0"/></rect></clipPath>')
        b.append(f'<g clip-path="url(#c{i})">{text(82, 328, ln, 18, MONO, INK)}</g>')
    kts, xs = [], []
    for i, ln in enumerate(lines):
        w = int(len(ln) * 10.9) + 4
        s0, e0 = i / n, (i + 1) / n
        kts += [s0, s0 + 0.11, e0 - 0.012]
        xs += [84, 84 + w, 84 + w]
    kts.append(1.0); xs.append(84)
    b.append(f'<rect x="84" y="312" width="10" height="20" fill="{ACCENT}">'
             f'<animate attributeName="x" dur="{cycle}s" repeatCount="indefinite" '
             f'keyTimes="{";".join(f"{k:.4f}" for k in kts)}" values="{";".join(str(x) for x in xs)}"/>'
             f'<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')

    # causal attention heatmap, alternating between two heads
    toks = ["vedant", "builds", "small", "models", "that", "reason", "across", "languages"]
    N, C, gx, gy = len(toks), 28, 900, 120
    pairs = {(3, 2), (3, 1), (5, 3), (7, 6), (7, 2), (4, 3), (6, 5), (1, 0)}

    def head(i, kind):
        sc = []
        for j in range(i + 1):
            if kind == "local":
                sc.append(-1.3 * (i - j) + (0.4 if i == j else 0))
            else:
                sc.append(3.0 if (i, j) in pairs else (2.2 if j == 0 else (0.6 if i == j else -0.6)))
        return softmax(sc)

    b.append(text(gx - 72, 44, "fig. 0  causal self-attention (toy)", 12, MONO, MUTED))
    for j, t in enumerate(toks):
        cx = gx + j * C + C / 2
        b.append(text(cx, gy - 8, t, 11, MONO, MUTED,
                      extra=f'transform="rotate(-50 {cx} {gy - 8})"'))
    for i, t in enumerate(toks):
        b.append(text(gx - 10, gy + i * C + C / 2 + 4, t, 11, MONO, MUTED, extra='text-anchor="end"'))
        a, bb = head(i, "local"), head(i, "semantic")
        for j in range(N):
            x, y = gx + j * C, gy + i * C
            if j > i:
                b.append(f'<rect x="{x+1}" y="{y+1}" width="{C-2}" height="{C-2}" rx="3" fill="{RULE}" opacity=".35"/>')
                continue
            o1, o2 = 0.08 + 0.92 * a[j], 0.08 + 0.92 * bb[j]
            delay = (i + j) * 0.05
            b.append(f'<rect x="{x+1}" y="{y+1}" width="{C-2}" height="{C-2}" rx="3" fill="{ACCENT}" opacity="{o1:.3f}">'
                     f'<animate attributeName="opacity" dur="8s" begin="{delay:.2f}s" repeatCount="indefinite" '
                     f'keyTimes="0;0.42;0.5;0.92;1" values="{o1:.3f};{o1:.3f};{o2:.3f};{o2:.3f};{o1:.3f}"/></rect>')
    ly = gy + N * C + 28
    for k, (label, vals) in enumerate([("head 3: local", "1;1;0;0;1"), ("head 7: semantic + sink", "0;0;1;1;0")]):
        b.append(f'<g opacity="{vals[0]}"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" '
                 f'keyTimes="0;0.42;0.5;0.92;1" values="{vals}"/>'
                 f'{text(gx, ly, label, 12, MONO, INK, 500)}</g>')
    write("hero.svg", svg(W, H, "".join(b)))


# ---------------------------------------------------------------- now / changelog
def now():
    rows = [
        ("Dec 2026", True, "IAIRO", "AI Researcher. Spectral structure of attention in multi-hop reasoning"),
        ("Nov 2026", False, "AIISC, U. South Carolina", "~500M SLM from scratch. CAMEO accepted at NeurIPS AI4GOOD"),
        ("Aug 2026", False, "CSIR-CSIO", "LLM term extraction across 22 languages. 96.30 F1 on Hindi"),
        ("Jun 2026", False, "IIT Guwahati", "Age-aware sketch-to-photo Transformer-GAN. Q1 journal"),
        ("Apr 2026", False, "Small AI Hackathon, USA", "MedStat wins Best in AI & Healthcare"),
    ]
    W, H = 1200, 96 + len(rows) * 40
    b = [text(40, 48, "CHANGELOG", 13, MONO, MUTED, 600, 'letter-spacing="2"'),
         f'<circle cx="150" cy="44" r="4" fill="{ACCENT}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>',
         text(162, 48, "live", 13, MONO, ACCENT),
         f'<line x1="40" y1="66" x2="{W-40}" y2="66" stroke="{RULE}"/>']
    for i, (d, cur, org, desc) in enumerate(rows):
        y = 102 + i * 40
        g = [text(40, y, d, 14, MONO, MUTED)]
        if cur:
            g.append(f'<circle cx="152" cy="{y-5}" r="5" fill="{ACCENT}"><animate attributeName="r" values="5;7;5" dur="1.6s" repeatCount="indefinite"/></circle>')
        else:
            g.append(f'<circle cx="152" cy="{y-5}" r="4.5" fill="none" stroke="{INK}" stroke-width="1.5"/>')
        g.append(text(176, y, org, 15, SANS, INK, 600))
        g.append(text(430, y, desc, 15, SANS, MUTED))
        b.append(f'<g opacity="0">'
                 f'<animate attributeName="opacity" from="0" to="1" begin="{0.2 + i*0.3:.1f}s" dur=".5s" fill="freeze"/>'
                 f'<animateTransform attributeName="transform" type="translate" from="-12 0" to="0 0" begin="{0.2 + i*0.3:.1f}s" dur=".5s" fill="freeze"/>'
                 f'{"".join(g)}</g>')
    write("now.svg", svg(W, H, "".join(b)))


# ---------------------------------------------------------------- project cards
def card(name, kicker, title, body_lines, footer, viz):
    W, H = 600, 270
    b = [text(28, 42, kicker, 12, MONO, ACCENT, 500, 'letter-spacing="1"'),
         text(28, 80, title, 25, SERIF, INK)]
    for i, ln in enumerate(body_lines):
        b.append(text(28, 112 + i * 21, ln, 14, SANS, MUTED))
    b.append(f'<line x1="28" y1="226" x2="572" y2="226" stroke="{RULE}"/>')
    b.append(text(28, 250, footer, 12, MONO, INK))
    b.append(viz)
    write(name, svg(W, H, "".join(b)))


def bar(x, base, w, h, label, val, color, begin):
    return (f'<rect x="{x}" y="{base}" width="{w}" height="0" rx="4" fill="{color}">'
            f'<animate attributeName="height" from="0" to="{h}" begin="{begin}s" dur="1.2s" fill="freeze" calcMode="spline" keySplines=".2 .8 .2 1" keyTimes="0;1"/>'
            f'<animate attributeName="y" from="{base}" to="{base-h}" begin="{begin}s" dur="1.2s" fill="freeze" calcMode="spline" keySplines=".2 .8 .2 1" keyTimes="0;1"/></rect>'
            f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{begin+1}s" dur=".4s" fill="freeze"/>'
            + text(x + w / 2, base - h - 10, val, 16, MONO, INK, 600, MID) + '</g>'
            + text(x + w / 2, base + 18, label, 12, MONO, MUTED, extra=MID))


MID = 'text-anchor="middle"'


def cards():
    # 1. finance RL
    base = 196
    viz = (f'<line x1="372" y1="{base}" x2="572" y2="{base}" stroke="{INK}"/>'
           + bar(392, base, 64, 18.0 / 60 * 140, "SFT", "18.0%", RULE, 0.3)
           + bar(488, base, 64, 52.9 / 60 * 140, "+GRPO", "52.9%", ACCENT, 0.6))
    card("proj-finance.svg", "RL FINE-TUNING  ·  2026", "Faithful financial reasoning",
         ["GRPO on Qwen2.5-1.5B with a composite", "reward: answer, equation, evidence", "grounding and reasoning completeness.",
          "I rebuilt the reward env to fix DSL", "parsing and reward saturation."],
         "Qwen2.5-1.5B · FinQA · no retriever", viz)

    # 2. MedStat mesh
    cx, cy, n = 468, 120, 13
    parts = []
    nodes = []
    for k in range(n):
        a = -math.pi / 2 + 2 * math.pi * k / n
        nodes.append((cx + 96 * math.cos(a), cy + 78 * math.sin(a)))
    for (x, y) in nodes:
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{RULE}"/>')
    for k, (x, y) in enumerate(nodes):
        d = f"M{cx},{cy} L{x:.1f},{y:.1f}" if k % 2 else f"M{x:.1f},{y:.1f} L{cx},{cy}"
        parts.append(f'<circle r="2.6" fill="{ACCENT}"><animateMotion dur="2.2s" begin="{k*0.17:.2f}s" repeatCount="indefinite" path="{d}"/></circle>')
    for (x, y) in nodes:
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{CARD}" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="19" fill="{ACCENT}"/>')
    parts.append(text(cx, cy + 4, "API", 11, MONO, "#fff", 600, 'text-anchor="middle"'))
    card("proj-medstat.svg", "TELEHEALTH  ·  BEST IN AI & HEALTHCARE", "MedStat",
         ["RAG triage that learns from doctor", "corrections, Hinglish to SOAP notes,", "and a CNN atrial-fibrillation detector",
          "behind one API gateway."],
         "13 services · 80+ endpoints · 15+ physicians", "".join(parts))

    # 3. spectral rank ablation
    x0, base, bw, n = 392, 190, 6, 24
    vals = [math.exp(-k / 5.0) * 150 + 6 for k in range(n)]
    grey, red = [], []
    for k, v in enumerate(vals):
        r = f'<rect x="{x0 + k*(bw+1.5):.1f}" y="{base - v:.1f}" width="{bw}" height="{v:.1f}" rx="1.5" '
        grey.append(r + f'fill="{RULE}"/>')
        red.append(r + f'fill="{ACCENT}"/>')
    span = n * (bw + 1.5)
    xs = f"{x0+20};{x0+span*0.7:.0f};{x0+20}"
    viz = ("".join(grey)
           + f'<clipPath id="rk"><rect x="{x0}" y="20" height="190" width="20"><animate attributeName="width" dur="6s" repeatCount="indefinite" values="20;{span*0.7-0:.0f};20"/></rect></clipPath>'
           + f'<g clip-path="url(#rk)">{"".join(red)}</g>'
           + f'<line y1="30" y2="{base}" stroke="{INK}" stroke-dasharray="3 3"><animate attributeName="x1" dur="6s" repeatCount="indefinite" values="{xs}"/><animate attributeName="x2" dur="6s" repeatCount="indefinite" values="{xs}"/></line>'
           + text(x0, base + 18, "singular values · rank k", 11, MONO, MUTED))
    card("proj-spectral.svg", "INTERPRETABILITY", "Spectral attention",
         ["How much attention rank does harder", "reasoning need? SVD rank ablation of", "multi-head attention in Phi-2 (2.7B),",
          "on CoT prompts graded by Bloom's", "taxonomy."],
         "Phi-2 · SVD · Bloom's taxonomy CoT", viz)

    # 4. agri tokenizer
    def chips(x, y, pieces, hl):
        out, cxp = [], x
        for p in pieces:
            w = len(p) * 7.3 + 14
            fill, col = (ACCENT, "#fff") if hl else (CARD, INK)
            out.append(f'<rect x="{cxp:.1f}" y="{y}" width="{w:.1f}" height="24" rx="5" fill="{fill}" stroke="{ACCENT if hl else INK}" stroke-width="1"/>')
            out.append(text(cxp + 7, y + 16.5, p, 12, MONO, col))
            cxp += w + 4
        return "".join(out)
    viz = (text(352, 56, "pruned Qwen BPE", 11, MONO, MUTED)
           + chips(352, 64, ["inter", "crop", "ping"], False)
           + chips(352, 94, ["ver", "mic", "om", "post"], False)
           + text(352, 144, "hybrid BPE + AGROVOC", 11, MONO, ACCENT)
           + f'<g><animate attributeName="opacity" values="1;.55;1" dur="2.4s" repeatCount="indefinite"/>'
           + chips(352, 152, ["intercropping"], True)
           + chips(352, 182, ["vermicompost"], True) + "</g>")
    card("proj-agri.svg", "PRETRAINING", "Agriculture-domain SLM",
         ["A ~140M Qwen3-style transformer", "trained from scratch, comparing a", "pruned general tokenizer with a",
          "domain BPE that keeps AGROVOC", "terms whole. (Splits illustrative.)"],
         "~140M params · GQA · 8K context", viz)


hero()
now()
cards()
print("wrote", sorted(os.listdir(OUT)))
