# Workspace Research Rules — Sitaka × Orchestra Multidisciplinary Suite

Drop this `AGENTS.md` into the root of any research project to enforce a unified, zero-hallucination workflow combining **Sitaka Academic Research Suite (Modes A–K)** and the **8 domain-agnostic Orchestra Research skills**.

## 1. Track Selection
- **Track 1 (Empirical / Quantitative / Experimental / Meta-Analysis):** Ideation (`brainstorming-research-ideas`, `creative-thinking-for-research`) → Sitaka literature & data extraction (`/sitaka-research`, `/sitaka-extract`, `/sitaka-gap` D1) → `autoresearch-sitaka` (protocol-locked Two-Loop analysis + `academic-plotting`) → ARA provenance & audit (`ara-research-manager`, `ara-rigor-reviewer`) → Sitaka writing & publishing (`/sitaka-write`, `/sitaka-audit`, `/sitaka-polish`, `/sitaka-publish`, `/sitaka-mendeley`, `/sitaka-word`) → `presenting-conference-talks`.
- **Track 2 (Qualitative / Normative / Literature / Classical Heritage):** Skip `autoresearch-sitaka`'s metric loop. Use Ideation → `/sitaka-research` (+ Shamela `M02` if applicable) → `/sitaka-extract` → `/sitaka-gap` D1 → `ara-compiler` + `ara-rigor-reviewer` → `/sitaka-write` → `/sitaka-audit` → `/sitaka-polish` → `/sitaka-publish` → `/sitaka-mendeley` → `/sitaka-word` → `presenting-conference-talks`.

## 2. Shared Workspace Layout
- `./sitaka_output/` — Verified literature reports (`research/`), extracted OA full texts & CSV/XLSX (`extract/`), gap/audit reports (`gap/`, `audit/`), drafts (`drafts/`), and final `.docx` exports (`export/`).
- `./experiments/` — Pre-registered analysis/experiment protocols (`protocol.md`), scripts (`code/`), raw outputs (`results/`), and interpretations (`analysis.md`).
- `./data/` — Cleaned datasets and statistical output tables (never fabricate or alter raw inputs).
- `./figures/` — Publication-ready charts (`matplotlib`/`seaborn`) and conceptual diagrams (`academic-plotting`).
- `./ara/` — Agent-Native Research Artifact (`logic/claims.md`, `trace/exploration_tree.yaml`, `evidence/`, `level2_report.json`).
- `./to_human/` — Periodic human-readable progress reports.
- `./slides/` — Seminar, defense, or conference slide decks (`presenting-conference-talks`).

## 3. Hard Invariants
1. **Zero Hallucination (Sitaka Authority):** Every scholarly search must go through `/sitaka-research` (`sitaka-mcp` / `sitaka-research` CLI across 25 databases), and every cited DOI/ID must be verified via `verify_doi` / `/sitaka-doi` / `/sitaka-audit`. Flag `RETRACTED`, `BLOCKED`, and `[NEEDS_LITERATURE: ...]` transparently.
2. **Protocol Lock Before Running (Track 1):** Commit `experiments/<slug>/protocol.md` (`research(protocol): ...`) *before* executing statistical/computational runs. Label findings `CONFIRMATORY` vs `EXPLORATORY`.
3. **Epilogue-Only Provenance Logging:** Run `ara-research-manager` **only at the end of a session** to capture decisions, experiments, and dead ends into `./ara/` with explicit provenance tags (`user`, `ai-suggested`, `ai-executed`, `user-revised`).
4. **Dual Quality Gate Before Submission:** Run both `ara-rigor-reviewer` (6 semantic epistemic dimensions) and `/sitaka-audit` (bibliographic & full-text entailment check) before `/sitaka-publish` and `/sitaka-word`.
