# Experiment H1 Analysis — Quantitative Evidence Synthesis

- **Classification:** `CONFIRMATORY` (executed strictly per pre-registered protocol commit `fef8b82`)
- **Verdict:** **SUPPORTED**

## Key Quantitative Results
1. **Grounded / Structured Feedback vs. Ungrounded Drift:** Across all 7 verbatim quantitative deltas extracted from our verified corpus (`data/h1_benchmark_effects.csv`), **6/6** workflows incorporating external environment feedback, decoupled verification, structured feedback, or tree search produced positive gains (`+10 pp` ReAct WebShop, `+11 pp` Reflexion HumanEval 80%→91%, `~+20% abs` Self-Refine, `+23% rel` SWE-Search, `+34 pp` ReAct ALFWorld, `+70 pp` Tree of Thoughts 4%→74%), whereas underspecified multi-turn conversation produced a **`-39%` average performance drop** across 200,000+ simulated conversations (Laban et al., 2025), corroborated by Huang et al.'s (2023) finding that unverified intrinsic self-correction fails or degrades reasoning.
2. **Corpus Temporal Concentration:** `90.8%` of the `152` deduplicated scholarly records harvested across OpenAlex, Crossref, arXiv, Semantic Scholar, DOAJ, and OpenCitations were published from 2022 onward, with stylometric AI-slop evidence (`F4`) surging in 2024–2025 (Kobak et al., 2025 documenting `>=13.5%` overall and up to `40%` excess-vocabulary prevalence in 2024 PubMed abstracts).
3. **Artifacts Generated:** `data/h1_benchmark_effects.csv`, `data/h1_corpus_by_year.csv`, `figures/fig1_verified_benchmark_synthesis.png`, `figures/fig2_corpus_trends_and_taxonomy.png`, `figures/fig4_grounded_loop_framework.png`.
