---
name: sitaka-orchestra
description: >-
  Unified multidisciplinary research router combining Sitaka Academic Research
  Suite (25 scholarly databases, zero-hallucination DOI verification, SUPP.AI,
  Maktabah al-Shamela, Modes A-K, SINTA/Scopus/DOCX publishing) with the 8
  domain-agnostic Orchestra Research skills (Ideation, Two-Loop Autoresearch,
  ARA Provenance & Epistemic Rigor Review, Academic Plotting, and Conference
  Talks). Use for end-to-end research across ANY discipline (biomedical,
  pharmacy, economics, public policy, law, social sciences, education,
  humanities, Islamic/classical studies, engineering, or STEM).
version: 1.0.0
license: MIT
---

# /sitaka-orchestra — Unified Multidisciplinary Research Suite (21 Skills)

Master router uniting **Sitaka's zero-hallucination literature & publishing backbone (12 skills)** with **Orchestra's domain-agnostic ideation, experimentation, provenance, and visual communication layer (8 skills)** — cleanly excluding the ~88 ML/GPU-only skills so agent context stays sharp across any academic discipline.

For full phase-by-phase diagrams and file contracts, read [references/workflow_map.md](references/workflow_map.md).

---

## 1. Choose the Research Track First

Classify the user's project into one of two tracks before launching heavy workflows:

| Track | Best For | Active Skill Chain |
|---|---|---|
| **Track 1 — Empirical / Quantitative / Experimental / Meta-Analysis** | Pharmacy/clinical trials, public health, epidemiology, economics/econometrics, finance, quantitative education, psychometrics, engineering, computational science, systematic reviews & meta-analysis | `brainstorming-research-ideas` / `creative-thinking-for-research` → `/sitaka-research` → `/sitaka-extract` → `/sitaka-gap` (D1) → **`autoresearch-sitaka`** (Two-Loop + protocol-lock + `academic-plotting`) → `ara-research-manager` + `ara-rigor-reviewer` → `/sitaka-write` → `/sitaka-audit` → `/sitaka-polish` → `/sitaka-publish` → `/sitaka-mendeley` (opt) → `/sitaka-word` → `presenting-conference-talks` |
| **Track 2 — Qualitative / Normative / Literature / Classical Heritage** | Law, public policy, humanities, sociology, philosophy, Islamic & classical Arabic studies (Shamela `M02`), narrative/scoping reviews, conceptual essays | `brainstorming-research-ideas` / `creative-thinking-for-research` → `/sitaka-research` → `/sitaka-extract` (for full-text quotes) → `/sitaka-gap` (D1/D2) → `ara-compiler` + `ara-rigor-reviewer` (argument & scope audit) → `/sitaka-write` → `/sitaka-audit` → `/sitaka-polish` → `/sitaka-publish` → `/sitaka-mendeley` (opt) → `/sitaka-word` → `presenting-conference-talks` |

> **Rule:** Never force `autoresearch-sitaka`'s metric-optimization loop onto Track 2 (purely qualitative/normative studies). Use `ara-rigor-reviewer` instead to stress-test logical coherence, evidence calibration, and falsifiability.

---

## 2. Single-Owner Skill Dispatch Table (Zero Overlap)

Every task has **exactly one** owner skill. Never duplicate work across ecosystems:

| Stage / User Intent | Owner Skill | Ecosystem | Output Location |
|---|---|---|---|
| Brainstorm angles, reframe vague topic, generate novel hypotheses | `brainstorming-research-ideas` or `creative-thinking-for-research` | Orchestra | Chat + `./experiments/` or `./sitaka_output/ideation/` |
| Broad literature survey (25 DBs, `D00`–`D15` + `M01`–`M04`, SUPP.AI, Shamela) | `/sitaka-research` | Sitaka | `./sitaka_output/research/YYYY-MM-DD_<slug>.md` |
| Ground claims inside an existing paragraph | `/sitaka-cite` | Sitaka | `./sitaka_output/cite/YYYY-MM-DD_<slug>.md` |
| Verify a single DOI, URL, PMID, PMCID, or arXiv ID | `/sitaka-doi` | Sitaka | `./sitaka_output/doi/YYYY-MM-DD_<slug>.md` |
| Download OA PDFs/XML, clean full text, search verbatim quotes, extract datasets | `/sitaka-extract` | Sitaka | `./sitaka_output/extract/<slug>/` (`artikel_bersih.md`, CSV/XLSX) |
| Map 3-Axis research gaps (D1) or 9-dim draft audit (D2) | `/sitaka-gap` | Sitaka | `./sitaka_output/gap/YYYY-MM-DD_<slug>_gap.md` / `*_audit.md` |
| Iterative empirical analysis, stats, simulation, meta-analysis, or experiment loop | `autoresearch-sitaka` | Orchestra × Sitaka | `./research-state.yaml`, `./findings.md`, `./experiments/` |
| Create publication-ready charts (`matplotlib`/`seaborn`) or conceptual diagrams | `academic-plotting` | Orchestra | `./figures/` |
| Compile existing repo/PDFs/notes into structured ARA knowledge package | `ara-compiler` | Orchestra | `./ara/` |
| Post-session epilogue: log decisions, dead ends, & provenance (`user` vs `ai`) | `ara-research-manager` | Orchestra | `./ara/trace/exploration_tree.yaml` + `sessions/` |
| Semantic epistemic audit (6 dimensions: evidence, falsifiability, scope, rigor) | `ara-rigor-reviewer` | Orchestra | `./ara/level2_report.json` |
| Draft IMRaD manuscript, research design, or essay from verified findings | `/sitaka-write` | Sitaka | `./sitaka_output/drafts/YYYY-MM-DD_<slug>.md` |
| Audit bibliography (EN/ID), parallel DOI sweep, retraction & PDF claim check | `/sitaka-audit` | Sitaka | `./sitaka_output/audit/YYYY-MM-DD_<slug>.md` + `.json` |
| Polish EN/ID prose, remove AI-slop & calques, XML-safe `.docx` sync | `/sitaka-polish` | Sitaka | `*-polished.<ext>` + metrics report |
| Journal targeting (SINTA/Scopus), pre-flight stats, mock review, submission pack | `/sitaka-publish` | Sitaka | `sitaka_publish_report.md` + `<journal_slug>/` |
| Mendeley library ops & CSL citation rendering (*Ibid./Op. cit.*, Cite-O-Matic) | `/sitaka-mendeley` | Sitaka | `*_Footnoted.md` or `.docx` |
| Compile multi-chapter Markdown to verified lossless A4 `.docx` (10 presets, RTL) | `/sitaka-word` | Sitaka | `./sitaka_output/export/YYYY-MM-DD_<slug>.docx` |
| Build defense / seminar / conference slides (Beamer PDF + editable PPTX) | `presenting-conference-talks` | Orchestra | `./slides/` |

---

## 3. Five Non-Negotiable Bridge Invariants

1. **Sitaka Owns All Literature & Citations (Zero Hallucination):**
   - Override any legacy instruction inside Orchestra skills that asks to search papers with raw Exa, ad-hoc scripts, or `ml-paper-writing`.
   - **Every** literature search must run through `/sitaka-research` (`sitaka-mcp` `search_papers` / `sitaka-research search`), and **every** DOI/citation must be verified via `verify_doi` / `/sitaka-doi` / `/sitaka-audit`.
   - Surface `RETRACTED`, `BLOCKED`, `skipped_missing_key`, and `[NEEDS_LITERATURE: ...]` transparently.
2. **Protocol Lock Before Running Analysis (Track 1):**
   - Before executing any statistical test, econometric model, simulation, or experiment in `experiments/{hypothesis-slug}/`, write `protocol.md` (hypothesis, method, primary metric, prediction) and commit it (`research(protocol): ...`) **before** generating results.
   - Always label outputs `CONFIRMATORY` (pre-registered) vs `EXPLORATORY` (discovered post-hoc).
3. **Epilogue Isolation for ARA Provenance:**
   - Never run `ara-research-manager` mid-task; run it **only at the end of a work session** to append decisions, experiments, dead ends, claims, and provenance tags (`user`, `ai-suggested`, `ai-executed`, `user-revised`) into `./ara/`.
4. **Epistemic Rigor Gate Before Final Drafting:**
   - Before moving from `findings.md` / `ara/` to final submission via `/sitaka-publish`, run `ara-rigor-reviewer` (6 semantic dimensions) alongside `/sitaka-audit` (bibliographic & full-text claim check) so both **logic** and **citations** are verified.
5. **Single Unified Workspace Contract:**
   - Keep all outputs in the active project root using the shared directories: `./sitaka_output/`, `./experiments/`, `./data/`, `./figures/`, `./ara/`, `./to_human/`, and `./slides/`. Never scatter artifacts inside skill installation directories.

---

## 4. Conflict Resolution Rules (Sitaka vs. Orchestra)

| Potential Overlap | Resolution |
|---|---|
| Literature search (`autoresearch` vs `/sitaka-research`) | **Sitaka wins.** Always use `/sitaka-research` (`D00`–`D15` + `M01`–`M04` routing across 25 databases). |
| Paper writing (`ml-paper-writing` vs `/sitaka-write`) | **Sitaka wins** for multidisciplinary journals/theses (DOCX/APA/Chicago/SINTA/Scopus). Use Orchestra's `ml-paper-writing` only if the user explicitly targets a CS/ML LaTeX venue (NeurIPS/ICML/ICLR/ACL). |
| Citation checking (`ml-paper-writing` script vs `/sitaka-audit`) | **Sitaka wins.** Always use `/sitaka-doi` (single DOI) or `/sitaka-audit` (bulk manuscript & PDF entailment). |
| Gap analysis (`brainstorming` vs `/sitaka-gap`) | **Sequential, no overlap:** `brainstorming-research-ideas` explores raw problem space *before* survey; `/sitaka-gap` D1 maps formal Epistemological/Ontological/Axiological gaps *from* a verified literature matrix. |
| Review (`ara-rigor-reviewer` vs `/sitaka-gap` D2 vs `/sitaka-publish`) | **Complementary layers:** `ara-rigor-reviewer` audits research-artifact logic & exploration honesty (`ara/`); `/sitaka-gap` D2 audits manuscript prose structure (9 dimensions); `/sitaka-publish` runs journal-specific compliance & mock peer review. |
