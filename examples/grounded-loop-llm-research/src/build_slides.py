"""Generate 15-slide 16:9 PPTX (with embedded 300 DPI figures + speaker notes), Beamer .tex, and talk_script.md."""

from __future__ import annotations

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

BASE = Path("/home/antigravity/ai-working-framework-research")
FIGS = BASE / "figures"
SLIDES_DIR = BASE / "slides"
SLIDES_DIR.mkdir(parents=True, exist_ok=True)

NAVY = RGBColor(0x0F, 0x17, 0x2A)
BLUE = RGBColor(0x1D, 0x4E, 0xD8)
EMERALD = RGBColor(0x05, 0x96, 0x69)
AMBER = RGBColor(0xD9, 0x77, 0x06)
RED = RGBColor(0xDC, 0x26, 0x26)
SLATE = RGBColor(0x33, 0x41, 0x55)
MUTED = RGBColor(0x64, 0x74, 0x8B)
LIGHT_BG = RGBColor(0xF8, 0xFA, 0xFC)
CARD_BG = RGBColor(0xF1, 0xF5, 0xF9)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

SCRIPT_SECTIONS: list[tuple[int, str, str, str]] = []


def add_footer(slide, page_num: int, total: int = 15) -> None:
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(10.0), Inches(0.3))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = "GROUNDED-LOOP Working Framework  |  Sitaka × Orchestra Multidisciplinary Research Suite"
    p.font.name = "Calibri"
    p.font.size = Pt(10)
    p.font.color.rgb = MUTED

    nb = slide.shapes.add_textbox(Inches(11.7), Inches(7.05), Inches(1.0), Inches(0.3))
    ntf = nb.text_frame
    np_ = ntf.paragraphs[0]
    np_.text = f"{page_num} / {total}"
    np_.alignment = PP_ALIGN.RIGHT
    np_.font.name = "Calibri"
    np_.font.size = Pt(10)
    np_.font.color.rgb = MUTED


def add_header(slide, title: str, kicker: str = "") -> None:
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.15), Inches(13.333), Inches(0.06))
    accent.fill.solid()
    accent.fill.fore_color.rgb = BLUE
    accent.line.fill.background()

    if kicker:
        kb = slide.shapes.add_textbox(Inches(0.6), Inches(0.14), Inches(12.0), Inches(0.28))
        kp = kb.text_frame.paragraphs[0]
        kp.text = kicker.upper()
        kp.font.name = "Calibri"
        kp.font.size = Pt(10.5)
        kp.font.bold = True
        kp.font.color.rgb = RGBColor(0x93, 0xC5, 0xFD)

    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.42 if kicker else 0.28), Inches(12.1), Inches(0.65))
    p = tb.text_frame.paragraphs[0]
    p.text = title
    p.font.name = "Calibri"
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = WHITE


def set_notes(slide, idx: int, title: str, timing: str, note_text: str) -> None:
    slide.notes_slide.notes_text_frame.text = f"[{timing}] {note_text}"
    SCRIPT_SECTIONS.append((idx, title, timing, note_text))


def add_bullets(slide, left: float, top: float, width: float, height: float, items: list[tuple[str, str]], font_size: int = 16) -> None:
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(12)
        p.line_spacing = 1.2
        r0 = p.add_run()
        r0.text = "▸ "
        r0.font.name = "Calibri"
        r0.font.size = Pt(font_size)
        r0.font.bold = True
        r0.font.color.rgb = BLUE
        if lead:
            r1 = p.add_run()
            r1.text = lead + " "
            r1.font.name = "Calibri"
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = NAVY
        r2 = p.add_run()
        r2.text = body
        r2.font.name = "Calibri"
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = SLATE


def add_stat_card(slide, left: float, top: float, w: float, h: float, value: str, label: str, cite: str, accent_rgb: RGBColor) -> None:
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(w), Inches(h))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = accent_rgb
    card.line.width = Pt(1.5)

    vb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.18), Inches(w - 0.36), Inches(0.75))
    vp = vb.text_frame.paragraphs[0]
    vp.text = value
    vp.font.name = "Calibri"
    vp.font.size = Pt(32)
    vp.font.bold = True
    vp.font.color.rgb = accent_rgb

    lb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.95), Inches(w - 0.36), Inches(0.85))
    lb.text_frame.word_wrap = True
    lp = lb.text_frame.paragraphs[0]
    lp.text = label
    lp.font.name = "Calibri"
    lp.font.size = Pt(13.5)
    lp.font.bold = True
    lp.font.color.rgb = NAVY

    cb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + h - 0.42), Inches(w - 0.36), Inches(0.32))
    cp = cb.text_frame.paragraphs[0]
    cp.text = cite
    cp.font.name = "Calibri"
    cp.font.size = Pt(10.5)
    cp.font.color.rgb = MUTED


# ============================================================
# SLIDE 1: TITLE
# ============================================================
s1 = prs.slides.add_slide(BLANK)
bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
bg.fill.solid()
bg.fill.fore_color.rgb = NAVY
bg.line.fill.background()

stripe = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.28), Inches(7.5))
stripe.fill.solid()
stripe.fill.fore_color.rgb = EMERALD
stripe.line.fill.background()

tb = s1.shapes.add_textbox(Inches(0.9), Inches(1.45), Inches(11.6), Inches(2.2))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "From Next-Token Fluency to Verified Reliability"
p.font.name = "Calibri"
p.font.size = Pt(42)
p.font.bold = True
p.font.color.rgb = WHITE

p2 = tf.add_paragraph()
p2.space_before = Pt(14)
p2.text = "Mechanistic Foundations of Prompting, Grounded Iteration, and Anti-Slop / Anti-Hallucination Working Frameworks for LLMs"
p2.font.name = "Calibri"
p2.font.size = Pt(21)
p2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

meta = s1.shapes.add_textbox(Inches(0.9), Inches(4.85), Inches(11.4), Inches(1.6))
mtf = meta.text_frame
mtf.word_wrap = True
mp1 = mtf.paragraphs[0]
mp1.text = "Sitaka × Orchestra Multidisciplinary Research Suite  |  Oral Presentation (15–18 min)"
mp1.font.name = "Calibri"
mp1.font.size = Pt(15)
mp1.font.bold = True
mp1.font.color.rgb = RGBColor(0x6E, 0xE7, 0xB7)

mp2 = mtf.add_paragraph()
mp2.space_before = Pt(8)
mp2.text = "20 Live-Verified Primary Studies (0 Retractions)  •  Pre-Registered Track 1 Analyses (H1 & H2)  •  ARA Epistemic Review (4.67/5.0)"
mp2.font.name = "Calibri"
mp2.font.size = Pt(13)
mp2.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

mp3 = mtf.add_paragraph()
mp3.space_before = Pt(6)
mp3.text = "December 2026"
mp3.font.name = "Calibri"
mp3.font.size = Pt(12)
mp3.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

set_notes(
    s1, 1, "Title", "1 min",
    "Welcome. Today we examine why fluent AI models routinely produce hallucinations and formulaic AI-slop, what 20 live-verified studies prove about prompting and iteration, and how the GROUNDED-LOOP framework turns next-token prediction into auditable, reliable work."
)

# ============================================================
# SLIDE 2: THE PROBLEM IN NUMBERS
# ============================================================
s2 = prs.slides.add_slide(BLANK)
add_header(s2, "The Reliability Gap: Fluent Outputs Hide Four Measurable Failures", "1. Problem Context")
add_stat_card(s2, 0.6, 1.55, 2.85, 2.35, "-39%", "Average performance drop in multi-turn underspecified chats", "Laban et al. (2025), 200k+ convs", RED)
add_stat_card(s2, 3.68, 1.55, 2.85, 2.35, ">=13.5%", "2024 PubMed abstracts showing LLM excess vocabulary (up to 40%)", "Kobak et al. (2025), >15M abstracts", AMBER)
add_stat_card(s2, 6.76, 1.55, 2.85, 2.35, "U-Shaped", "Attention decay: middle-of-context facts systematically missed", "Liu et al. (2024), TACL", BLUE)
add_stat_card(s2, 9.84, 1.55, 2.85, 2.35, "Degrades", "Intrinsic self-correction without external feedback on reasoning", "Huang et al. (2023), arXiv", RED)

add_bullets(s2, 0.6, 4.25, 12.1, 2.45, [
    ("Core Root:", "LLMs model conditional token probability P(y|x') rather than querying a verified truth table (Liu et al., 2023; Ji et al., 2023; Huang et al., 2025)."),
    ("Why Ad-Hoc Advice Fails:", "Clever prompt phrasing and long corrective chat threads fight against the underlying mechanics of attention, RLHF sycophancy, and early-turn lock-in."),
    ("Research Goal:", "Unite factuality verification and deterministic anti-slop discipline inside one operational working framework."),
], font_size=15.5)
add_footer(s2, 2)
set_notes(
    s2, 2, "The Reliability Gap", "1.5 min",
    "Four headline empirical findings frame our talk: Laban et al. show a 39% average drop in multi-turn underspecified chats; Kobak et al. detect LLM excess vocabulary in at least 13.5% to 40% of 2024 PubMed abstracts; Liu et al. show U-shaped attention decay; and Huang et al. show unverified intrinsic self-correction can degrade reasoning."
)

# ============================================================
# SLIDE 3: FOUR MECHANISTIC FAILURE MODES
# ============================================================
s3 = prs.slides.add_slide(BLANK)
add_header(s3, "How LLM Architecture & Alignment Produce Both Hallucination and Slop", "2. Mechanistic Foundations")
add_bullets(s3, 0.6, 1.5, 12.1, 5.2, [
    ("1. Parametric Interpolation at Knowledge Boundaries:", "Autoregressive decoding generates plausible continuations even when parametric weights lack verified facts (Ji et al., 2023; Huang et al., 2025)."),
    ("2. Positional Attention Decay ('Lost in the Middle'):", "Accuracy peaks at the beginning and end of long inputs and drops sharply in the middle, even in long-context models (Liu et al., 2024)."),
    ("3. RLHF Preference Sycophancy:", "Across five frontier assistants, human raters and preference models reward convincingly written agreement over blunt factual correction (Sharma et al., 2023)."),
    ("4. Collective Homogenization & Ownership Loss:", "Generative AI ideas boost individual writing scores while narrowing collective diversity (Doshi & Hauser, 2024), and high paragraph scaffolding reduces user ownership (Dhillon et al., 2024; N = 131)."),
], font_size=16)
add_footer(s3, 3)
set_notes(
    s3, 3, "Four Mechanistic Failure Modes", "1.5 min",
    "Hallucination and AI-slop are not separate accidents. They are coupled outputs of four structural properties: parametric interpolation, U-shaped attention, RLHF sycophancy, and distribution collapse toward safe, homogeneous phrasing."
)

# ============================================================
# SLIDE 4: RESEARCH GAPS (3-AXIS)
# ============================================================
s4 = prs.slides.add_slide(BLANK)
add_header(s4, "Three Research Gaps Bridging NLP Literature and Daily Practice", "2. Gap Mapping (/sitaka-gap D1)")
add_bullets(s4, 0.6, 1.55, 12.1, 5.1, [
    ("Epistemological Gap (Siloed Verification):", "Factuality methods (RAG, CoVe, Reflexion) and stylometric AI-slop audits (Kobak et al., 2025) are studied separately rather than unified inside a single quality gate."),
    ("Ontological Gap (Prompt String vs. Context Trajectory):", "Prompt taxonomies catalog 58+ techniques (Schulhoff et al., 2024), yet -39% multi-turn collapse proves the true design unit is the stateful multi-turn context trajectory (Laban et al., 2025)."),
    ("Axiological Gap (Speed vs. Agency & Provenance):", "Workflows optimize generation speed while neglecting author ownership (Dhillon et al., 2024), collective originality (Doshi & Hauser, 2024), and auditable provenance."),
], font_size=16.5)
add_footer(s4, 4)
set_notes(
    s4, 4, "Three Research Gaps", "1 min",
    "Using Sitaka's 3-Axis Gap framework, we identify three gaps: epistemological separation of fact vs style checks, ontological focus on single prompts instead of multi-turn trajectories, and axiological neglect of human agency."
)

# ============================================================
# SLIDE 5: ZERO-HALLUCINATION METHODOLOGY
# ============================================================
s5 = prs.slides.add_slide(BLANK)
add_header(s5, "Methodology: Zero-Hallucination Harvest + Pre-Registered Track 1", "3. Research Design")
add_bullets(s5, 0.6, 1.5, 12.1, 5.2, [
    ("Faceted Multi-Database Retrieval (Sitaka Mode A):", "12 faceted queries (D14 + D08) across OpenAlex, Crossref, arXiv, Semantic Scholar, DOAJ, and OpenCitations -> 159 raw hits -> 152 unique records -> 34 registry cards audited."),
    ("Live Anti-Hallucination Proof:", "Registry verification caught and corrected an invalid candidate DOI (10.1126/sciadv.adq1814 -> real 10.1126/sciadv.adt3813) and rejected an off-topic arXiv ID (arXiv:2310.03051). Final set: 20 verified zero-retraction studies."),
    ("Pre-Registered Protocol Lock (Orchestra Autoresearch):", "Both H1 (verbatim empirical benchmark synthesis) and H2 (deterministic 18-specimen slop/grounding audit) were locked in Git commit fef8b82 BEFORE executing code (results in commit 8604cb1)."),
    ("Independent Epistemic Audit (ARA Seal Level 2):", "Compiled exploration tree (including dead ends and a caught narrative-citation regex bug) reviewed across 6 semantic dimensions -> 4.67 / 5.00."),
], font_size=15.5)
add_footer(s5, 5)
set_notes(
    s5, 5, "Methodology", "1.5 min",
    "We practiced what we preach. Every citation was live-verified via Sitaka—actually catching a bad candidate DOI and an off-topic arXiv ID in real time—and both H1 and H2 protocols were git-committed before running analysis scripts."
)

# ============================================================
# SLIDE 6: FIGURE 2 — CORPUS TRENDS & SLOP FOOTPRINT
# ============================================================
s6 = prs.slides.add_slide(BLANK)
add_header(s6, "Corpus Surge (90.8% Post-2022) & Empirical AI-Slop Footprint", "4. Results — Bibliometrics & Prevalence")
s6.shapes.add_picture(str(FIGS / "fig2_corpus_trends_and_taxonomy.png"), Inches(0.65), Inches(1.42), width=Inches(12.0))
add_footer(s6, 6)
set_notes(
    s6, 6, "Corpus Trends and Slop Signal", "1.5 min",
    "Panel A shows our 152 deduplicated scholarly records: 90.8% appeared from 2022 onward, with iteration and AI-slop research surging most recently. Panel B visualizes Kobak et al.'s (2025) verified estimate of >=13.5% to 40% LLM-processed PubMed biomedical abstracts in 2024."
)

# ============================================================
# SLIDE 7: FIGURE 1 — H1 VERIFIED BENCHMARK SYNTHESIS
# ============================================================
s7 = prs.slides.add_slide(BLANK)
add_header(s7, "H1 Result: Grounded Iteration Wins; Underspecified Chat Drops -39%", "4. Results — Experiment H1 (Confirmatory)")
s7.shapes.add_picture(str(FIGS / "fig1_verified_benchmark_synthesis.png"), Inches(0.95), Inches(1.38), width=Inches(11.4))
add_footer(s7, 7)
set_notes(
    s7, 7, "H1 Verified Benchmark Synthesis", "2 min",
    "This is our headline empirical synthesis. Six of six verified workflows using external tools, decoupled verification, structured feedback, or backtracking search deliver +10 pp to +70 pp gains. Underspecified multi-turn chat drops 39% on average, confirming H1."
)

# ============================================================
# SLIDE 8: RESOLVING THE SELF-CORRECTION PARADOX
# ============================================================
s8 = prs.slides.add_slide(BLANK)
add_header(s8, "Key Insight: Resolving Self-Refine (+20%) vs. Cannot Self-Correct", "4. Results — Mechanistic Reconciliation")
add_bullets(s8, 0.6, 1.55, 12.1, 5.1, [
    ("Why Unverified Loops Fail:", "Huang et al. (2023) show intrinsic self-correction without external feedback fails on objective reasoning and can flip right answers to wrong ones—amplified by sycophancy (Sharma et al., 2023)."),
    ("When Iteration Succeeds (3 Verified Conditions):", "1) External Oracle Feedback: unit tests, compilers, APIs (Reflexion 80%->91%, Shinn et al., 2023; ReAct +34/+10 pp, Yao et al., 2022)."),
    ("2) Decoupled Independent Verification:", "Chain-of-Verification (CoVe) answers fact-check questions in isolation from the biased initial draft (Dhuliawala et al., 2024)."),
    ("3) Explicit Rubric Feedback or Branching Search:", "Self-Refine gains ~20% abs on structured feedback tasks (Madaan et al., 2023); Tree of Thoughts (4%->74%) and SWE-Search (+23% rel) outperform linear single-pass trajectories."),
], font_size=15.5)
add_footer(s8, 8)
set_notes(
    s8, 8, "Resolving the Self-Correction Paradox", "1.5 min",
    "This slide resolves the apparent contradiction between Self-Refine and Cannot Self-Correct: iteration only improves accuracy when you inject external ground truth, decouple verification from the draft, or supply concrete rubric/search signals."
)

# ============================================================
# SLIDE 9: FIGURE 3 — H2 DETERMINISTIC SLOP & GROUNDING BENCHMARK
# ============================================================
s9 = prs.slides.add_slide(BLANK)
add_header(s9, "H2 Result: Deterministic Slop Audit Drops Markers 176.7 -> 0.0 / 1k", "4. Results — Experiment H2 (Controlled Specimen Audit)")
s9.shapes.add_picture(str(FIGS / "fig3_slop_and_grounding_benchmark.png"), Inches(0.55), Inches(1.52), width=Inches(12.2))
tb9 = s9.shapes.add_textbox(Inches(0.6), Inches(6.25), Inches(12.1), Inches(0.65))
tb9.text_frame.word_wrap = True
p9 = tb9.text_frame.paragraphs[0]
p9.text = "Scope Calibration: Controlled deterministic audit of 18 paired specimens (6 topics × 3 regimes) validating src/slop_auditor.py (Sitaka U1–U24, EN-1–EN-6); not a live stochastic multi-API trial."
p9.font.name = "Calibri"
p9.font.size = Pt(12)
p9.font.italic = True
p9.font.color.rgb = MUTED
add_footer(s9, 9)
set_notes(
    s9, 9, "H2 Deterministic Benchmark", "1.5 min",
    "Experiment H2 validates our deterministic slop_auditor.py instrument across 18 paired specimens. Negative lexical rules alone cut slop 85.8% in Regime B, but leave cadence flat and citations ungrounded. Adding registry verification and polish in Regime C brings slop to 0.0, widens natural cadence CV to 0.539, and reaches 100% verified citations."
)

# ============================================================
# SLIDE 10: FIGURE 4 — THE GROUNDED-LOOP FRAMEWORK
# ============================================================
s10 = prs.slides.add_slide(BLANK)
add_header(s10, "The GROUNDED-LOOP Working Framework (4 Stages × 3 Depth Layers)", "5. Operational Framework")
s10.shapes.add_picture(str(FIGS / "fig4_grounded_loop_framework.png"), Inches(0.65), Inches(1.38), width=Inches(12.0))
add_footer(s10, 10)
set_notes(
    s10, 10, "The GROUNDED-LOOP Framework", "2 min",
    "Here is the unified GROUNDED-LOOP framework. Each of the four top stages counters a specific empirical failure mode: Front-Loaded Specification counters -39% drift, Context Hygiene counters Lost in the Middle, Bounded Grounded Iteration counters intrinsic self-correction failure, and the Dual Quality Gate counters sycophancy and AI-slop—operationalized across three user depth layers."
)

# ============================================================
# SLIDE 11: LAYER A — QUICK-START (EVERYDAY USERS)
# ============================================================
s11 = prs.slides.add_slide(BLANK)
add_header(s11, "Layer A (Everyday Users): 5-Part Prompt Card & 3-Turn Reset Rule", "5. Operationalization — Quick-Start")
add_bullets(s11, 0.6, 1.5, 12.1, 5.2, [
    ("5-Part Prompt Card (Turn 1):", "Goal (top) + Source Material (middle, trimmed) + Honesty Rule ('write [MISSING] instead of guessing') + Output Schema + Anti-Slop Ban List (bottom)."),
    ("The 3-Turn Reset Rule:", "Turn 1 = full spec; Turn 2 = concrete surgical edits; Turn 3 = final polish. Still broken after Turn 3? Open a fresh chat instead of arguing for 10 turns."),
    ("Fresh-Window Critique Trick (CoVe):", "Paste your draft into a NEW chat without telling the AI you like it; ask bluntly for unverified claims, logical leaps, and buzzwords."),
    ("30-Second Pre-Send Scan:", "Click every link/DOI; cut delve/pivotal/tapestry/underscore; replace 'experts say' with a real source; vary monotonous sentence lengths."),
], font_size=15.5)
add_footer(s11, 11)
set_notes(
    s11, 11, "Layer A Quick-Start", "1 min",
    "For everyday knowledge workers, four habits deliver immediate results: front-load the 5-part card, enforce a 3-turn reset cap, critique in a fresh window, and run a 30-second anti-slop scan."
)

# ============================================================
# SLIDE 12: LAYER B & C — PRACTITIONER SOP & AGENT HARNESS
# ============================================================
s12 = prs.slides.add_slide(BLANK)
add_header(s12, "Layers B & C: Researcher SOP and Production Agent Harness", "5. Operationalization — Technical & Research")
add_bullets(s12, 0.6, 1.5, 5.8, 5.2, [
    ("Layer B — Researcher SOP:", "Lock scope/outline first; retrieve via 25-DB Sitaka router + verify_doi (0 guessed IDs); git-commit protocol.md before running stats; apply dual Fact + Style gates; keep human ownership of framing and voice."),
], font_size=15.5)
add_bullets(s12, 6.8, 1.5, 5.9, 5.2, [
    ("Layer C — AI Engineer Harness:", "Decouple Generator, Deterministic Oracle (tests/DOI/schema), Independent CoVe Critic, and ARA Epilogue Recorder. Persist state on disk; backtrack/branch on failure; enforce CI gates (slop/1k < 5, CV >= 0.35, 1:1 parity)."),
], font_size=15.5)
add_footer(s12, 12)
set_notes(
    s12, 12, "Layers B and C", "1 min",
    "Practitioners map these rules to Sitaka × Orchestra research SOPs, while AI engineers implement them as decoupled Generator-Oracle-Critic-Epilogue agent harnesses with deterministic CI gates."
)

# ============================================================
# SLIDE 13: SELF-AUDIT & ARA EPISTEMIC REVIEW
# ============================================================
s13 = prs.slides.add_slide(BLANK)
add_header(s13, "Empirical Proof on Our Own Deliverables (Eating Our Own Cooking)", "6. Verification & QA")
add_stat_card(s13, 0.6, 1.55, 2.85, 2.25, "4.67 / 5", "ARA Seal Level 2 semantic epistemic review (6 dimensions)", "ara/level2_report.json", EMERALD)
add_stat_card(s13, 3.68, 1.55, 2.85, 2.25, "100%", "1:1 citation-to-bibliography parity across all 3 manuscripts", "20/20, 17/17, 12/12 refs", BLUE)
add_stat_card(s13, 6.76, 1.55, 2.85, 2.25, "0 / 0", "Prose em-dashes & blinding leaks on IMRaD pre-flight", "manuscript_stats.py", EMERALD)
add_stat_card(s13, 9.84, 1.55, 2.85, 2.25, "diff = 0", "Lossless MD -> DOCX verification gate PASS on all 3 files", "sitaka_word.py HEALTHY", BLUE)

add_bullets(s13, 0.6, 4.15, 12.1, 2.5, [
    ("Real Bugs Caught by Our Gates:", "(1) Invalid candidate DOI corrected to 10.1126/sciadv.adt3813; (2) narrative-citation regex bug in slop_auditor.py caught by sanity check; (3) 24 prose em-dashes and 3 fake bold headings caught and fixed before final DOCX export."),
    ("Takeaway:", "Automated verification gates catch subtle errors that even careful drafting misses."),
], font_size=15)
add_footer(s13, 13)
set_notes(
    s13, 13, "Self-Audit Proof", "1 min",
    "We ran our own Dual Quality Gate on all three deliverables: 4.67/5 on ARA epistemic review, 100% 1:1 citation parity, 0 em-dashes and 0 blinding leaks, and lossless diff=0 DOCX exports across all three files."
)

# ============================================================
# SLIDE 14: LIMITATIONS & FUTURE WORK
# ============================================================
s14 = prs.slides.add_slide(BLANK)
add_header(s14, "Honest Boundaries, Limitations, and Future Work", "7. Scope Calibration")
add_bullets(s14, 0.6, 1.55, 12.1, 5.1, [
    ("Preprint Proportion:", "10 of our 20 verified primary anchors are arXiv preprints (explicitly labeled) alongside 10 peer-reviewed journal/conference DOIs."),
    ("Domain Scope of Slop Prevalence:", "Kobak et al.'s (2025) 13.5%–40% excess-vocabulary bound measures PubMed biomedical abstracts; rates in law, engineering, or Indonesian journals require domain-specific corpora."),
    ("H2 Offline Specimen Scope:", "Experiment H2 validates deterministic stylometric & grounding auditability on 18 controlled specimens rather than stochastic commercial API sampling."),
    ("Priority Future Work:", "Randomized multi-model live API benchmark comparing GROUNDED-LOOP vs. baseline chat with blinded human domain raters."),
], font_size=16)
add_footer(s14, 14)
set_notes(
    s14, 14, "Limitations and Future Work", "1 min",
    "Good research states what it does not prove. Half our anchors are preprints, Kobak et al.'s rates apply specifically to PubMed, and H2 is a controlled deterministic specimen audit—setting up live multi-model API trials as clear next work."
)

# ============================================================
# SLIDE 15: SUMMARY & TAKEAWAY
# ============================================================
s15 = prs.slides.add_slide(BLANK)
bg15 = s15.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
bg15.fill.solid()
bg15.fill.fore_color.rgb = NAVY
bg15.line.fill.background()

tb15 = s15.shapes.add_textbox(Inches(0.85), Inches(1.1), Inches(11.6), Inches(1.0))
p15 = tb15.text_frame.paragraphs[0]
p15.text = "Three Takeaways to Apply Today"
p15.font.name = "Calibri"
p15.font.size = Pt(36)
p15.font.bold = True
p15.font.color.rgb = WHITE

items15 = [
    ("1. Engineer Context Trajectories, Not Magic Sentences", "Front-load specifications, place hard rules at prompt boundaries, and reset cleanly past Turn 3."),
    ("2. Never Iterate Without External or Decoupled Signal", "Replace 'Are you sure?' with deterministic tests, live registry checks, rubrics, or fresh-window CoVe."),
    ("3. Gate Both Factuality and Style", "Pair zero-hallucination citation verification with deterministic anti-slop checks—and keep human framing in charge."),
]
y = 2.4
for head, desc in items15:
    card = s15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.85), Inches(y), Inches(11.6), Inches(1.18))
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    card.line.color.rgb = EMERALD
    card.line.width = Pt(1.2)
    ctb = s15.shapes.add_textbox(Inches(1.15), Inches(y + 0.14), Inches(11.0), Inches(0.95))
    ctf = ctb.text_frame
    ctf.word_wrap = True
    cp1 = ctf.paragraphs[0]
    cp1.text = head
    cp1.font.name = "Calibri"
    cp1.font.size = Pt(18)
    cp1.font.bold = True
    cp1.font.color.rgb = RGBColor(0x6E, 0xE7, 0xB7)
    cp2 = ctf.add_paragraph()
    cp2.space_before = Pt(4)
    cp2.text = desc
    cp2.font.name = "Calibri"
    cp2.font.size = Pt(14)
    cp2.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
    y += 1.42

foot15 = s15.shapes.add_textbox(Inches(0.85), Inches(6.72), Inches(11.6), Inches(0.45))
fp15 = foot15.text_frame.paragraphs[0]
fp15.text = "Thank you  |  Suite & Full Reproducible Artifacts: https://github.com/andhikasaja/sitaka-orchestra-suite"
fp15.font.name = "Calibri"
fp15.font.size = Pt(13)
fp15.font.color.rgb = RGBColor(0x93, 0xC5, 0xFD)

set_notes(
    s15, 15, "Summary and Takeaways", "1 min",
    "To wrap up: engineer context trajectories instead of magic prompts, iterate only with external or decoupled verification signals, and gate both factuality and style. All code, data, figures, and verified manuscripts are openly available in the repository. Thank you."
)

pptx_path = SLIDES_DIR / "2026-12-27_GROUNDED_LOOP_Talk.pptx"
prs.save(str(pptx_path))

# --- Write Beamer .tex source ---
tex_content = r"""\documentclass[aspectratio=169,11pt]{beamer}
\usetheme{metropolis}
\usepackage{booktabs}
\usepackage{graphicx}
\usepackage{xcolor}

\definecolor{primary}{HTML}{0F172A}
\definecolor{accent}{HTML}{059669}
\setbeamercolor{frametitle}{bg=primary, fg=white}
\setbeamercolor{progress bar}{fg=accent}
\graphicspath{{../figures/}}

\title{From Next-Token Fluency to Verified Reliability}
\subtitle{Mechanistic Foundations of Prompting, Grounded Iteration, and Anti-Slop Working Frameworks for LLMs}
\author{Sitaka $\times$ Orchestra Multidisciplinary Research Suite}
\date{December 2026}

\begin{document}
\maketitle

\begin{frame}{The Reliability Gap in Numbers}
  \begin{itemize}
    \item \textbf{-39\% average performance drop} in multi-turn underspecified conversations (Laban et al., 2025; 200k+ conversations).
    \item \textbf{$\ge$13.5\% to 40\%} of 2024 PubMed biomedical abstracts exhibit LLM excess style vocabulary (Kobak et al., 2025; $>$15M abstracts).
    \item \textbf{U-shaped attention decay:} mid-context evidence is systematically missed (Liu et al., 2024).
    \item \textbf{Intrinsic self-correction fails} or degrades reasoning without external feedback (Huang et al., 2023).
  \end{itemize}
\end{frame}

\begin{frame}{Four Mechanistic Failure Modes}
  \begin{enumerate}
    \item \textbf{Parametric Interpolation:} $P(y \mid x')$ produces fluent text beyond knowledge boundaries (Liu et al., 2023; Ji et al., 2023; Huang et al., 2025).
    \item \textbf{Positional Attention Decay:} Performance peaks at prompt boundaries (Liu et al., 2024).
    \item \textbf{RLHF Sycophancy:} Preference models reward agreement over correction (Sharma et al., 2023).
    \item \textbf{Homogenization \& Agency Loss:} Lower collective diversity (Doshi \& Hauser, 2024) and reduced ownership under high scaffolding (Dhillon et al., 2024).
  \end{enumerate}
\end{frame}

\begin{frame}{Corpus Growth and Empirical AI-Slop Signal}
  \begin{center}
    \includegraphics[width=0.95\textwidth]{fig2_corpus_trends_and_taxonomy.png}
  \end{center}
\end{frame}

\begin{frame}{H1 Result: Grounded Iteration Wins vs. Multi-Turn Drift}
  \begin{center}
    \includegraphics[width=0.92\textwidth]{fig1_verified_benchmark_synthesis.png}
  \end{center}
\end{frame}

\begin{frame}{H2 Result: Deterministic Anti-Slop \& Grounding Benchmark}
  \begin{center}
    \includegraphics[width=0.96\textwidth]{fig3_slop_and_grounding_benchmark.png}
  \end{center}
  \footnotesize\textit{Scope note: Controlled deterministic audit on 18 paired specimens validating \texttt{slop\_auditor.py}; not a live stochastic API trial.}
\end{frame}

\begin{frame}{The GROUNDED-LOOP Working Framework}
  \begin{center}
    \includegraphics[width=0.95\textwidth]{fig4_grounded_loop_framework.png}
  \end{center}
\end{frame}

\begin{frame}{Self-Audit Proof \& Takeaways}
  \begin{itemize}
    \item \textbf{ARA Seal Level 2 Review:} 4.67 / 5.00 across 6 semantic epistemic dimensions.
    \item \textbf{Zero-Hallucination Parity:} 100\% 1:1 citation parity across IMRaD Paper (20/20), Playbook (17/17), and Quick-Start Guide (12/12); 0 retractions.
    \item \textbf{Lossless DOCX Gate:} \texttt{diff = 0}, \texttt{Status: HEALTHY} on all 3 exported deliverables.
    \item \textbf{Takeaway:} Engineer context trajectories, ground every loop externally, and gate both factuality and style.
  \end{itemize}
\end{frame}

\end{document}
"""
tex_path = SLIDES_DIR / "2026-12-27_GROUNDED_LOOP_Talk.tex"
tex_path.write_text(tex_content, encoding="utf-8")

# --- Write standalone talk script ---
script_lines = [
    "# Timed Oral Talk Script — From Next-Token Fluency to Verified Reliability (~18 Minutes)",
    "",
    "Generated from `2026-12-27_GROUNDED_LOOP_Talk.pptx` (15 slides, 16:9).",
    "",
]
for idx, title, timing, note in SCRIPT_SECTIONS:
    script_lines.append(f"## Slide {idx}: {title} (`{timing}`)")
    script_lines.append(note)
    script_lines.append("")

script_path = SLIDES_DIR / "talk_script.md"
script_path.write_text("\n".join(script_lines), encoding="utf-8")

print(f"Created PPTX: {pptx_path} ({pptx_path.stat().st_size:,} bytes, {len(prs.slides)} slides)")
print(f"Created TeX : {tex_path}")
print(f"Created Script: {script_path}")
