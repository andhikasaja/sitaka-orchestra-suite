# Experiment H1 Protocol — Quantitative Evidence Synthesis of Grounded vs. Ungrounded LLM Iteration

- **Hypothesis ID:** H1 (`h1-corpus-evidence-synthesis`)
- **Pre-Registration Date:** 2026-12-27 (committed BEFORE execution)
- **Type:** Confirmatory Quantitative Evidence Synthesis (strictly restricted to verbatim metrics reported in the 20 verified primary studies in `data/curated_verified_set.json`)

## 1. Mechanistic Prediction
Because autoregressive LLMs lack an internal truth verifier and exhibit RLHF sycophancy plus early-turn assumption lock-in, **we predict:**
1. Every benchmarked workflow with **external environment feedback, decoupled verification, or tree-structured search** (Reflexion, ReAct, SWE-Search, Tree of Thoughts, CoVe) will show strictly positive performance deltas over single-pass or linear baselines.
2. Benchmarked workflows relying on **underspecified multi-turn conversation** (Laban et al., 2025) or **unverified intrinsic self-correction on reasoning** (Huang et al., 2023) will show negative or degraded deltas, while `Self-Refine` (Madaan et al., 2023) succeeds specifically on structured-rubric/open-ended feedback tasks.
3. Bibliometric analysis of the 152 unique harvested records will confirm rapid post-2022 concentration across all four facets (`F1`–`F4`), with stylometric AI-slop research (`F4`) lagging hallucination/prompting research (`F1`/`F2`) by 1–2 years.

## 2. Primary Measurements & Output Files
- Extract exact verbatim reported benchmark effect sizes from `data/curated_verified_set.json` (zero estimated or imputed benchmark numbers).
- Compute facet-by-year distribution and citation/OA breakdown on `data/harvested_corpus.json` (`n = 152` unique papers) and `data/curated_verified_set.json` (`n = 20` verified anchors).
- Save raw quantitative tables to `data/h1_benchmark_effects.csv` and `data/h1_corpus_by_year.csv`.
- Generate publication-grade Figure 1 (`figures/fig1_verified_benchmark_synthesis.png`) and Figure 2 (`figures/fig2_corpus_trends_and_taxonomy.png`) using `matplotlib`/`seaborn`.

## 3. Falsification Criteria
H1 is falsified if any verified study in our corpus demonstrates consistent positive gains from *purely unverified intrinsic self-correction on objective reasoning tasks* OR if *external/decoupled verification* fails to outperform linear single-pass baselines on verified benchmarks.
