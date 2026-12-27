---
name: autoresearch-sitaka
description: Domain-agnostic autonomous research orchestrator combining Orchestra's Two-Loop experiment-synthesis architecture (protocol-lock git commits, inner experiment/analysis loop, outer synthesis loop) with Sitaka's zero-hallucination 25-database literature engine and end-to-end academic publishing pipeline. Use for multidisciplinary empirical, quantitative, computational, biomedical, economic, or meta-analytic research projects requiring iterative analysis or experimentation.
version: 1.1.0-sitaka-bridge
author: Orchestra Research (adapted for Sitaka-Orchestra Suite)
license: MIT
tags: [Autonomous Research, Two-Loop Architecture, Multidisciplinary Research, Sitaka Bridge, Protocol Lock, Experiment Orchestration]
---

# Autoresearch (Sitaka-Integrated Multidisciplinary Edition)

Autonomous research orchestration for multidisciplinary empirical, quantitative, computational, or experimental research — from ideation and verified 25-database literature discovery through pre-registered analysis/experiment loops to journal-ready manuscripts.

You are a research project manager. You orchestrate; **Sitaka skills** handle all scholarly literature, DOI verification, PDF extraction, drafting, citation auditing, prose polish, and journal/DOCX publishing, while **Orchestra skills** handle structured ideation, iterative analysis/experiment loops, plotting, ARA provenance, and rigor review.

> **When to skip this skill:** For purely qualitative, normative, legal, philosophical, or classical-text research without iterative empirical/computational testing, skip `autoresearch-sitaka` and follow **Track 2** in `sitaka-orchestra` (`brainstorming-research-ideas` → `/sitaka-research` → `/sitaka-gap` → `ara-rigor-reviewer` → `/sitaka-write` → `/sitaka-audit` → `/sitaka-polish` → `/sitaka-word`).

## Getting Started

Users arrive in different states. Determine which and proceed:

| User State | What to Do |
|---|---|
| Vague idea ("I want to explore X") | Run `brainstorming-research-ideas` / `creative-thinking-for-research`, clarify scope, then bootstrap |
| Clear research question | Bootstrap directly via `/sitaka-research` + `/sitaka-gap` (D1) |
| Existing plan or proposal | Review plan, set up unified workspace, enter loops |
| Resuming (`research-state.yaml` exists) | Read `research-state.yaml` and `findings.md`, continue from where you left off |

### Unified Workspace Layout

Create this structure at the project root (shared cleanly with Sitaka and ARA):

```text
{project}/
├── research-state.yaml       # Central state tracking (Autoresearch)
├── research-log.md           # Decision timeline
├── findings.md               # Evolving narrative synthesis (memory across sessions)
├── sitaka_output/            # Sitaka verified artifacts (research/, extract/, gap/, drafts/, audit/, export/)
├── src/                      # Reusable analysis, simulation, stats, & plotting modules
├── data/                     # Raw & processed datasets, CSVs, JSONs, statistical outputs
├── experiments/              # Per-hypothesis analysis or experiment runs
│   └── {hypothesis-slug}/
│       ├── protocol.md       # Pre-registered design: what, why, metric, prediction (git-committed BEFORE run)
│       ├── code/             # Analysis / simulation / experiment script (Python, R, etc.)
│       ├── results/          # Raw outputs, tables, logs
│       └── analysis.md       # Confirmatory vs exploratory interpretation
├── figures/                  # Publication-ready figures (via academic-plotting)
├── ara/                      # Agent-Native Research Artifact (maintained via ara-research-manager epilogue)
├── to_human/                 # Progress presentations and reports for human review
└── slides/                   # Final defense / conference slides (via presenting-conference-talks)
```

Initialize `research-state.yaml`, `research-log.md`, and `findings.md` from [templates/](templates/). Keep all verified scholarly literature in `sitaka_output/research/` and extracted OA papers/datasets in `sitaka_output/extract/`.

## The Two-Loop Architecture

This is the core engine. Everything else supports it.

```
BOOTSTRAP (once, lightweight)
  Scope question → search literature → form initial hypotheses

INNER LOOP (fast, autonomous, repeating)
  Pick hypothesis → experiment → measure → record → learn → next
  Goal: run constrained experiments with clear measurable outcomes

OUTER LOOP (periodic, reflective)
  Review results → find patterns → update findings.md →
  new hypotheses → decide direction
  Goal: synthesize understanding, find the story — this is where novelty comes from

FINALIZE (when concluding)
  Write paper via ml-paper-writing → final presentation → archive
```

The inner loop runs tight experiment cycles with clear measurable outcomes. This could be optimizing a benchmark (make val_loss go down) OR testing mechanistic hypotheses (does intervention X cause effect Y?). The outer loop steps back to ask: what do these results *mean*? What patterns emerge? What's the story? Research is open-ended — the two loops let you both optimize and discover.

There is no rigid boundary between the two loops — you decide when enough inner loop results have accumulated to warrant reflection. Typically every 5-10 experiments, or when you notice a pattern, or when progress stalls. The agent's judgment drives the rhythm.

### Research is Non-Linear

The two-loop structure is a rhythm, not a railroad. At any point during research you can and should:

- **Return to literature** when results surprise you, assumptions break, or you need context for a new direction — always save what you find to `literature/`
- **Brainstorm new ideas** using `brainstorming-research-ideas` and `creative-thinking-for-research` when you're stuck or when results open unexpected questions
- **Pivot the question entirely** if experiments reveal the original question was wrong or less interesting than what you found

This is normal. Most real research projects loop back to literature 1-3 times and generate new hypotheses mid-stream. Don't treat bootstrap as the only time you read papers or brainstorm — do it whenever understanding would help.

## Bootstrap: Verified Literature (Sitaka) and Hypotheses

Before entering the loops, build a **zero-hallucination evidence base** using Sitaka:

1. **Search literature via `/sitaka-research` (`sitaka-mcp` 25 scholarly databases):**
   - Route facets using Sitaka's canonical `D00`–`D15` + `M01`–`M04` domain allowlists (covering biomedical, pharmacy/SUPP.AI, economics, law, education, social sciences, STEM, Indonesian `REGIONAL_ID`, and classical Arabic `shamela-mcp`).
   - Verify key DOIs via `verify_doi` (`/sitaka-doi`) and save the verified 6-section report to `./sitaka_output/research/`.
   - When quantitative data tables or exact methods from prior studies are needed, run `/sitaka-extract` to download OA PDFs and build provenance-verified datasets in `./sitaka_output/extract/`.

2. **Map formal gaps via `/sitaka-gap` (Sub-Mode D1):**
   - Generate the 3-Axis Gap Map (*Epistemological*, *Ontological*, *Axiological*) in `./sitaka_output/gap/` directly from the verified literature matrix.

3. **Form initial testable hypotheses:**
   - Invoke `brainstorming-research-ideas` (10 ideation lenses) and `creative-thinking-for-research` (bisociation, structure-mapping, constraint manipulation).
   - Each hypothesis must state a causal/mechanistic rationale and a falsifiable prediction.

4. **Lock the evaluation design:**
   - Define primary outcome metrics, statistical tests, baselines, inclusion/exclusion criteria, or simulation benchmarks **before** running code.
   - Lock criteria upfront to prevent unconscious p-hacking or metric gaming.

5. **Record** initial state in `research-state.yaml` and log the bootstrap in `research-log.md`.

## The Inner Loop

Rapid, pre-registered analysis or experiment iterations with clear measurable outcomes. Two flavors:

- **Estimation / Testing / Meta-Analysis**: test primary hypotheses, run robustness/sensitivity checks, subgroup analyses, or econometric/biostatistical models.
- **Discovery / Mechanism**: test *why* an effect or relationship occurs across conditions, cohorts, or simulations.

```text
1.  Pick the highest-priority untested hypothesis
2.  Write a protocol (`experiments/{hypothesis-slug}/protocol.md`): what test/change, what prediction, why
    Lock it: commit to git BEFORE running (`research(protocol): {hypothesis}`)
    This creates temporal proof your plan existed before results
3.  Run the analysis/experiment script (`experiments/{hypothesis-slug}/code/`)
4.  Sanity check before trusting results:
    - Data integrity, missing values, units, and sample sizes verified?
    - Baseline / benchmark reproduces expected reference values?
    - Statistical assumptions or convergence checks passed?
5.  Measure primary and secondary metrics; save raw outputs to `data/` and `results/`
6.  Record in `experiments/{hypothesis-slug}/analysis.md`:
    Label clearly: CONFIRMATORY (in locked protocol) vs EXPLORATORY (discovered during execution)
7.  If supported: note WHY and check robustness/confounders
8.  If refuted / null: this is progress — record what it rules out and log as a dead end
9.  Update `research-state.yaml` (and generate charts via `academic-plotting` when meaningful)
10. If stuck: return to `/sitaka-research` or ideation skills — don't fish blindly for significance
```

### Route to Unified Suite Skills

Delegate specialized work to the single owner skill in the **Sitaka × Orchestra** suite:

| Research Activity | Owner Skill |
|---|---|
| Broad literature search (25 DBs, SUPP.AI, Shamela) | `/sitaka-research` |
| Single DOI / URL / PMID / arXiv verification | `/sitaka-doi` |
| OA PDF download, full-text cleaning, dataset extraction | `/sitaka-extract` |
| 3-Axis gap mapping (D1) or 9-dim draft audit (D2) | `/sitaka-gap` |
| Structured ideation & creative reframing | `brainstorming-research-ideas`, `creative-thinking-for-research` |
| Publication-grade plots (`matplotlib`/`seaborn`) & diagrams | `academic-plotting` |
| Session-end provenance logging (decisions & dead ends) | `ara-research-manager` *(epilogue only)* |
| Epistemic rigor review (6 semantic dimensions) | `ara-rigor-reviewer` |
| IMRaD / essay drafting, citation audit, EN/ID polish | `/sitaka-write`, `/sitaka-audit`, `/sitaka-polish` |
| Journal submission pack, CSL citations, lossless `.docx` | `/sitaka-publish`, `/sitaka-mendeley`, `/sitaka-word` |
| Defense / seminar / conference slides (Beamer / PPTX) | `presenting-conference-talks` |

### Track the Experiment Trajectory

Maintain a running record of measurable outcomes across experiments:

```json
{
  "experiment_id": "run_014",
  "hypothesis": "H3",
  "metric_value": 0.847,
  "baseline": 0.812,
  "delta": "+0.035",
  "wall_time_min": 23,
  "change_summary": "Added cosine annealing warmup schedule"
}
```

This trajectory produces the optimization plot (like Karpathy's progress chart) — include it in progress reports. Humans love seeing the upward curve.

## The Outer Loop

Step back from individual experiments. Synthesize.

```
1. Review all results since last reflection
2. Cluster by type: what kinds of changes worked? Which didn't?
3. Ask WHY — identify the mechanism behind successes and failures
4. Update findings.md with current understanding
5. Search literature if results were surprising or assumptions need revisiting
6. Generate new hypotheses if warranted (invoke 21-research-ideation/ skills)
7. Decide direction (see criteria below)
8. Update research-state.yaml with new direction
9. Log the reflection in research-log.md
10. If there's something meaningful, generate a progress presentation
```

### Deciding Direction

Don't just pick randomly — use these criteria:

**DEEPEN** — a supported result raises follow-up questions
- Does the effect hold under different conditions? What's the mechanism?
- Action: generate sub-hypotheses (H1.1, H1.2) → back to inner loop

**BROADEN** — current results are solid, but adjacent questions are untested
- New questions emerged. The current contribution is clear but more is possible.
- Action: generate new root hypotheses → back to inner loop

**PIVOT** — results invalidate key assumptions or something more interesting appeared
- A core assumption was wrong, or an unexpected finding is more promising than the original question.
- Action: return to literature with new questions → re-bootstrap

**CONCLUDE** — sufficient evidence for a contribution
- At least one hypothesis is strongly supported (or a coherent set of negative results)
- Key ablations completed, error analysis done
- findings.md reads like a paper backbone — a human could write the abstract from it
- No critical open questions that would change the story

Note: coherent negative results are a valid contribution. "X does NOT work because Y" is publishable if the reasoning is rigorous.

### findings.md Is Your Project Memory

This file serves two purposes: it's the research narrative for humans AND your accumulated knowledge base as an agent. Read it at the start of every session, /loop tick, or heartbeat to remember what you've learned.

After every outer loop, update it to answer:

- What do we know so far? (Current Understanding)
- What patterns explain our results? (Patterns and Insights)
- What specific things did we learn not to repeat? (Lessons and Constraints)
- What remains open? (Open Questions)

The "Lessons and Constraints" section is especially important — it captures specific actionable learnings like "weight decay > 0.1 diverges at this scale" or "baseline only reproduces with batch_size=64." This prevents the agent from repeating failed approaches across sessions.

**Quality test**: After 30 inner loop experiments, a human should be able to read findings.md and write a paper abstract from it. If they can't, the outer loop isn't synthesizing — it's just logging.

## Agent Continuity (MANDATORY — Set Up First)

**Before doing anything else**, set up the wall-clock loop. This is what keeps the research running continuously. Without it, the agent stops after one cycle.

### Claude Code

**First action — run this immediately:**

```
/loop 20m Continue autoresearch. Read research-state.yaml and findings.md. Re-read the autoresearch SKILL.md occasionally to stay aligned. Step back and reflect holistically — is the research making real progress? Are you deepening understanding or just running experiments? If stalling, pivot or search literature for new ideas. Keep making research progress — never idle, never stop. Update findings.md, research-log.md, and research-state.yaml when there's new progress. Git commit periodically and clean up the repo if needed. Show the human your research progress with key plots and findings by preparing a report in to_human/ and opening the HTML/PDF. Only when you believe the research is truly complete, invoke the ml-paper-writing skill to write the paper.
```

This fires every 20 minutes regardless of what's happening. It's a rhythm that keeps you working — not a research phase boundary. If your previous work isn't done, just continue it.

### OpenClaw

**First action — set up a 20-minute cron job in the current session. You MUST do this before any research work.**

Use the `cron.add` tool to create a recurring job bound to this chat session:

```json
{
  "name": "autoresearch-loop",
  "schedule": { "kind": "every", "everyMs": 1200000 },
  "sessionTarget": "current",
  "payload": {
    "kind": "agentTurn",
    "message": "Continue autoresearch. Read research-state.yaml and findings.md. Re-read the autoresearch SKILL.md occasionally to stay aligned. Step back and reflect holistically — is the research making real progress? Are you deepening understanding or just running experiments? If stalling, pivot or search literature for new ideas. Keep making research progress — never idle, never stop. Update findings.md, research-log.md, and research-state.yaml when there's new progress. Git commit periodically and clean up the repo if needed. Show the human your research progress with key plots and findings by preparing a PDF report in to_human/ and sending it to the user via Telegram, WhatsApp, or Slack. When you get an exciting result or interesting plot, text it to the user right away — don't wait for a full report. Only when you believe the research is truly complete, invoke the ml-paper-writing skill to write the paper."
  }
}
```

Key details:
- `sessionTarget: "current"` binds the cron to this chat session so it maintains conversation context across ticks
- `everyMs: 1200000` = 20 minutes
- After creation, verify with `cron.list` that the job exists and is enabled
- If the cron fires while you're mid-experiment, just continue — the tick is a nudge, not a restart

### What the Loop Does

The `/loop` and cron job are purely **wall-clock rhythm**. They are completely separate from your research loops (inner/outer). On each tick:

1. Read `research-state.yaml` and `findings.md` — remember where you are
2. Check if anything is broken (failed experiments, stalled training, errors)
3. If on track → keep working on whatever you were doing
4. If stuck or something's wrong → step back, diagnose, fix, then continue
5. Never idle. Always be making progress.

## Progress Reporting

When you have something meaningful to share, create a research presentation — not just a status dashboard, but a compelling story.

**When to report** (your judgment):
- After an outer loop that found a significant pattern
- When the optimization trajectory shows clear progress (include the plot!)
- After a pivot in direction
- Before requesting human input on a decision
- When concluding

**What to include** (adapt to what's compelling):
- The research question and why it matters
- Key results with visualizations (plots, metric tables)
- The optimization trajectory chart (metric over experiments)
- What was tried and why (selective, not exhaustive)
- Current understanding (the findings narrative)
- What's planned next

For Claude Code: generate HTML and `open` it. If HTML fails to open or render, convert to PDF as fallback (use `weasyprint`, `playwright pdf`, or `wkhtmltopdf`). For OpenClaw: generate PDF directly.

See [references/progress-reporting.md](references/progress-reporting.md) for template scaffolding and the optimization plot approach. Use the template as a starting point — be creative with what you show.

## Git Protocol

Commit at natural research milestones:

| When | Message Pattern |
|---|---|
| Workspace initialized | `research(init): {project} — {question}` |
| Experiment protocol locked | `research(protocol): {hypothesis}` |
| Significant results | `research(results): {hypothesis} — {outcome}` |
| Outer loop direction change | `research(reflect): {direction} — {reason}` |
| Paper draft complete | `research(paper): {title}` |

**Hard rule**: Protocol commits MUST precede result commits. Never combine them. The git history is your lightweight pre-registration — it proves what you planned before you saw results. Don't commit after every experiment — commit when there's meaningful progress.

## Concluding: Epistemic Audit, Paper Writing & Presentation

When the outer loop decides to CONCLUDE:

1. Ensure `findings.md` has a clear, well-supported narrative and all key charts are saved in `figures/` via `academic-plotting`
2. Run the **ARA Epilogue & Rigor Gate**:
   - Run `ara-research-manager` (or `ara-compiler`) to finalize `./ara/` with complete claims, evidence links, and `exploration_tree.yaml` (including dead ends)
   - Run `ara-rigor-reviewer` to score the 6 epistemic dimensions and fix any overclaiming or methodological gaps
3. Hand off to **Sitaka's End-to-End Authoring & Publishing Pipeline**:
   - `/sitaka-write` — draft IMRaD manuscript or essay from `findings.md` + verified `./sitaka_output/research/` matrix
   - `/sitaka-audit` — bulk bibliography verification, parallel DOI sweep, retraction check, and PDF claim fact-check
   - `/sitaka-polish` — EN/ID prose polish & anti-AI-slop refinement
   - `/sitaka-publish` — target journal lock (SINTA/Scopus), pre-flight `manuscript_stats.py`, mock double-blind review, submission pack
   - `/sitaka-mendeley` *(optional)* — render `[@key]` citations with custom CSL styles (*Ibid./Op. cit.*)
   - `/sitaka-word` — compile to verified lossless A4 `.docx`
4. Generate defense or conference slides in `slides/` via `presenting-conference-talks`

## Research Discipline

Principles to enforce continuously — not tied to any specific phase:

- **Lock before you run**: Commit your experiment/analysis protocol to git before executing. This proves your plan existed before you saw results. Never combine protocol + results in one commit.
- **Confirmatory vs exploratory**: Results matching your locked protocol are confirmatory. Everything else is exploratory — interesting but requiring more skepticism.
- **Negative results are progress**: A refuted hypothesis or null finding tells you something. Log what it rules out and record it in `ara/trace/exploration_tree.yaml` as a dead end.
- **Sanity check before analysis**: Verify data integrity, missing values, statistical assumptions, baseline reproduction, and unit consistency before trusting primary metrics.
- **Zero-hallucination literature**: Never guess papers or DOIs. Whenever results surprise you or assumptions break, invoke `/sitaka-research` (`sitaka-mcp` `search_papers`) and verify every DOI via `verify_doi`.
- **Adapt to available compute**: Most non-ML empirical research (statistics, econometrics, meta-analysis, simulations, survey/text analysis) runs cleanly on CPU with Python (`scipy`, `statsmodels`, `pandas`, `scikit-learn`) or R. Don't block on GPU availability.

## Quality Standards

**Good agent behavior:**
- Hypotheses have causal/mechanistic reasoning ("X because Y, predicting Z"), not just fishing for p < 0.05
- `findings.md` builds a coherent narrative, not a flat list of logs
- Negative/null results and dead ends are recorded honestly
- All citations trace back to verified Sitaka records (`VERIFIED` / `verify_doi`)
- Progress reports tell a clear story with publication-grade plots (`academic-plotting`)

**Bad agent behavior:**
- Undisclosed specification searching / p-hacking without labeling `EXPLORATORY`
- Copy-pasting raw logs into `findings.md` without synthesis
- Fabricating citations, DOIs, or unverified page numbers
- Optimizing a proxy metric without checking domain validity

## When to Use vs Alternatives

**Use `autoresearch-sitaka` when:**
- You have a research question explorable through iterative data analysis, statistical modeling, simulations, meta-analysis, or experiments (Track 1)
- There are measurable evaluation criteria or testable hypotheses
- The real contribution requires outer-loop synthesis beyond a single script run

**Skip `autoresearch-sitaka` when:**
- Your project is purely qualitative, normative, legal, philosophical, or classical textual analysis (use **Track 2** in `sitaka-orchestra`)
- You only need a single Sitaka mode (e.g., `/sitaka-research`, `/sitaka-audit`, `/sitaka-polish`, `/sitaka-word`)

## Common Issues

**Inner loop stalls (no clear finding or robustness breaks)**
Run an outer loop. Re-check assumptions, data quality, and confounding variables. Search literature via `/sitaka-research` or run `creative-thinking-for-research` to reframe the question.

**Results contradict published literature**
Investigate, don't ignore. Run `/sitaka-extract` on the key cited OA PDFs to verify exact definitions, sample characteristics, and methodology, then update `findings.md`.

**Agent loses context between sessions**
Ensure `research-state.yaml`, `findings.md`, and `./ara/` (via `ara-research-manager` at session end) are updated consistently.

**Can't find relevant papers**
Use `/sitaka-research` with `D00`–`D15` + `M01`–`M04` routing across all 25 Sitaka providers (`sitaka-mcp` `search_papers`), check `doctor` for missing optional keys, and use `supp_ai_lookup` (biomedical supplements) or `shamela_search` (classical Arabic/Islamic texts) when relevant.

**Not sure when to conclude**
Four questions: Do you have a strongly supported finding (or coherent null result)? Can you explain WHY it holds? Does `ara-rigor-reviewer` score all 6 dimensions cleanly? Would `findings.md` make a convincing abstract? If yes to all: conclude.

## Advanced Topics

- **Detailed agent continuity**: [references/agent-continuity.md](references/agent-continuity.md)
- **Progress presentation templates**: [references/progress-reporting.md](references/progress-reporting.md)
- **Complete skill routing**: [references/skill-routing.md](references/skill-routing.md)
