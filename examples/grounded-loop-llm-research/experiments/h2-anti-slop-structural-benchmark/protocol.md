# Experiment H2 Protocol — Deterministic AI-Slop & Verification-Gated Structural Benchmark

- **Hypothesis ID:** H2 (`h2-anti-slop-structural-benchmark`)
- **Pre-Registration Date:** 2026-12-27 (committed BEFORE execution)
- **Type:** Confirmatory Controlled Stylometric & Grounding Audit (deterministic Python scorer implementing Sitaka's `U1`–`U24` & `EN-1`–`EN-6` anti-slop ruleset)

## 1. Scope Calibration (Important Honesty Boundary)
This benchmark does **not** claim to measure live stochastic sampling across external commercial LLM APIs (no external LLM API keys are invoked in this offline VM). Instead, it provides a **reproducible, deterministic instrument validation & paired-specimen benchmark** across 6 controlled academic/technical passages representing 3 distinct workflow regimes on identical factual topics:
- **Regime A (Unconstrained Baseline / Typical Raw AI Output):** High-fluency unconstrained prose exhibiting common RLHF default artifacts (prestige buzzwords like *delve/tapestry/underscore*, significance inflation, copula avoidance, uniform cadence, mechanical triplets, vague "experts say" attribution, unverified citations).
- **Regime B (Prompt-Constrained / Context-Structured Output):** Produced under explicit structural constraints, negative word-ban lists, and task decomposition, without external DOI verification or deterministic stylometric audit.
- **Regime C (Full Sitaka × Orchestra Gated Output):** Produced under structured constraints + external registry verification (`verify_doi`) + deterministic anti-slop polish (`U1`–`U24`, `EN-1`–`EN-6`).

## 2. Pre-Registered Quantitative Metrics (Computed Deterministically)
For every specimen (6 topic tasks × 3 regimes = 18 paired specimens):
1. **Slop Density (`slop_per_1k`):** Total regex-verified matches across 6 slop categories (`significance_inflation`, `ai_prestige_buzzwords`, `copula_avoidance_and_fillers`, `vague_attribution`, `rhetorical_tells_triplets_negparallel`, `chatbot_or_cliche_residue`) normalized per 1,000 words.
2. **Sentence-Length Burstiness (`sent_len_cv`):** Coefficient of variation ($\sigma / \mu$) of sentence word counts (higher CV reflects natural human rhythmic variation; low CV reflects monotonous LLM cadence).
3. **Lexical Specificity / Content Ratio (`lexical_diversity_rttr`):** Root Type-Token Ratio ($V / \sqrt{N}$, length-invariant lexical richness).
4. **Verifiable Claim Grounding Rate (`verified_citation_ratio`):** Share of factual claims accompanied by a specific verifiable citation (`Author, Year` + registry-confirmed DOI/arXiv) vs. vague attribution (`experts say`, `studies show`) or ungrounded assertions.

## 3. Directional Predictions
- `slop_per_1k`: Regime A > Regime B > Regime C (target: >=85% reduction from A to C).
- `sent_len_cv`: Regime C > Regime A (wider natural cadence variance).
- `verified_citation_ratio`: Regime C > Regime B >= Regime A (target: 100% verified grounding in Regime C).

## 4. Output Files
- Deterministic detector module: `src/slop_auditor.py` (reusable on our own final manuscripts!).
- Benchmark runner: `experiments/h2-anti-slop-structural-benchmark/code/run_h2.py`.
- Raw specimen metrics: `data/h2_slop_benchmark_results.csv` and summary JSON.
- Publication-grade Figure 3: `figures/fig3_slop_and_grounding_benchmark.png`.
