# Findings — Outer-Loop Research Synthesis (`findings.md`)

## 1. Current Understanding (Paper Backbone)
Modern Large Language Models do not retrieve verified truth from an internal database; they generate high-probability next-token continuations conditioned on the active context window ($P(y \mid x')$; Liu et al., 2023). Four interacting mechanisms explain why everyday prompting yields hallucination and AI-slop:
1. **Parametric Knowledge Boundaries & Decoding:** Models interpolate fluently beyond what they know, producing plausible non-factual text across open-ended tasks (Ji et al., 2023; Huang et al., 2025).
2. **Positional Attention Decay ("Lost in the Middle"):** Retrieval accuracy is U-shaped across long contexts—highest at the beginning and end, degraded sharply in the middle, even in long-context models (Liu et al., 2024).
3. **RLHF Preference Sycophancy & Homogenization:** Human preference optimization rewards convincingly written agreement over truthfulness (Sharma et al., 2023), leaves measurable excess-vocabulary fingerprints in `>=13.5%` (up to `40%` in peak subcorpora) of 2024 PubMed biomedical abstracts (Kobak et al., 2025), and narrows collective diversity even when individual ratings improve (Doshi & Hauser, 2024).
4. **Multi-Turn Assumption Lock-In & Unverified Self-Correction:** Underspecified multi-turn chat degrades accuracy by an average of `39%` across six generation tasks in 200,000+ simulated conversations because models lock onto premature early assumptions and fail to recover (Laban et al., 2025). Meanwhile, intrinsic self-correction without external feedback fails on reasoning tasks and can degrade performance (Huang et al., 2023).

## 2. Patterns & Mechanistic Resolution
The apparent contradiction between `Self-Refine` (`~+20%` average absolute gain across 7 tasks; Madaan et al., 2023) and *Cannot Self-Correct* (Huang et al., 2023) resolves into a clean operational law:
- **Iteration works when feedback is externally grounded or contextually decoupled**—such as external environment/test feedback (`Reflexion`: HumanEval `80% -> 91%`, Shinn et al., 2023), tool/API interleaving (`ReAct`: `+34 pp` ALFWorld, `+10 pp` WebShop, Yao et al., 2022), independent verification questioning (`CoVe`, Dhuliawala et al., 2024), or backtracking/tree search (`Tree of Thoughts`: `4% -> 74%` Game of 24, Yao et al., 2023; `SWE-Search`: `+23%` relative on SWE-bench, Antoniades et al., 2025).
- **Iteration degrades performance when it merely extends a polluted chat thread without new external signal.**
- **Scaffolding requires agency calibration:** Dhillon et al. (2024) show in a field experiment ($N=131$) that high paragraph-level scaffolding raises speed and quality—especially for less experienced writers—but lowers author ownership and satisfaction.

## 3. Lessons, Dead Ends & Instrument Checks (Honest Trace)
- **Caught Hallucinated / Mismatched Identifiers in Live Verification:** During Step 2 harvesting, an initially candidate DOI (`10.1126/sciadv.adq1814`) failed resolution and was corrected via live Sitaka search to the real verified DOI `10.1126/sciadv.adt3813` (Kobak et al., 2025). Similarly, `arXiv:2310.03051` resolved to a Theory-of-Mind paper rather than a writing-monitoring paper and was excluded under Gate 1.
- **Caught Regex Blind Spot in `slop_auditor.py`:** Initial H2 run reported `0.333` verified citation ratio for Regime C because the first regex only matched parenthetical citations `(Author, Year)` and missed narrative APA citations `Author et al. (Year)`. Fixing `NARRATIVE_CITE_RE` restored exact `1.000` measurement.
- **Scope Calibration Boundary for H2:** H2 validates our deterministic stylometric/grounding instrument (`U1`–`U24`, `EN-1`–`EN-6`) across 18 controlled paired specimens (`176.71 -> 25.05 -> 0.00` slop markers/1k words; sentence CV `0.199 -> 0.539`), NOT a stochastic multi-model API trial. All manuscripts must state this scope explicitly.

## 4. Outer-Loop Decision
- **Decision:** `CONCLUDE` experimental phase → compile ARA (`./ara/`) → run 6-dimension semantic epistemic review (`ara-rigor-reviewer`) → draft all 3 layered deliverables (IMRaD Paper, Practitioner & Technical Playbook, and Quick-Start Guide) → verify citations & slop gate → export lossless `.docx`.
