# Falsifiable Research Claims (`ara/logic/claims.md`)

- **C01 (Mechanistic Root of Hallucination & Context Decay):** Autoregressive next-token prediction without non-parametric grounding produces factual hallucination at knowledge boundaries (Ji et al., 2023; Huang et al., 2025) and exhibits U-shaped positional attention decay in long contexts (Liu et al., 2024).
  - *Evidence:* `data/curated_verified_set.json` (`10.1145/3571730`, `10.1145/3703155`, `10.1162/tacl_a_00638`).
  - *Falsification Criterion:* Demonstrated flat positional recall across arbitrary context positions without architectural/retrieval intervention.

- **C02 (RLHF Sycophancy & Stylistic Homogenization):** Preference-model alignment introduces systematic sycophancy (Sharma et al., 2023), detectable excess-vocabulary footprints across `>=13.5%` (up to `40%`) of 2024 PubMed biomedical abstracts (Kobak et al., 2025), and reduced collective output diversity (Doshi & Hauser, 2024).
  - *Evidence:* `data/curated_verified_set.json` (`arXiv:2310.13548`, `10.1126/sciadv.adt3813`, `10.1126/sciadv.adn5290`).

- **C03 (Multi-Turn Drift & Limits of Intrinsic Self-Correction):** Underspecified multi-turn conversations suffer a `-39%` average performance drop across 200,000+ simulated conversations (Laban et al., 2025), and intrinsic self-correction without external feedback fails or degrades reasoning accuracy (Huang et al., 2023).
  - *Evidence:* `data/h1_benchmark_effects.csv`, `data/curated_verified_set.json` (`arXiv:2505.06120`, `arXiv:2310.01798`).

- **C04 (External Grounding & Decoupled Verification Drive Iterative Gains):** Iterative workflows grounded in external environments, tools, decoupled verification questions, or structured search achieve consistent positive improvements: `ReAct` (`+34 pp` ALFWorld, `+10 pp` WebShop; Yao et al., 2022), `Reflexion` (`80% -> 91%` HumanEval; Shinn et al., 2023), `Self-Refine` (`~+20%` avg absolute with structured feedback; Madaan et al., 2023), `CoVe` (independent verification; Dhuliawala et al., 2024), `Tree of Thoughts` (`4% -> 74%` Game of 24; Yao et al., 2023), and `SWE-Search` (`+23%` relative SWE-bench; Antoniades et al., 2025).
  - *Evidence:* `data/h1_benchmark_effects.csv`, `figures/fig1_verified_benchmark_synthesis.png`.

- **C05 (Scaffolding-Agency Trade-Off):** High paragraph-level AI scaffolding improves writing speed and quality for less experienced writers while moderately reducing user ownership and satisfaction (Dhillon et al., 2024; $N=131$).
  - *Evidence:* `data/curated_verified_set.json` (`10.1145/3613904.3642134`).

- **C06 (Deterministic Slop & Grounding Auditability — Scoped):** Our deterministic regex/cadence auditor (`src/slop_auditor.py`, encoding Sitaka `U1`–`U24` & `EN-1`–`EN-6`) cleanly separates unconstrained, prompt-constrained, and verification-gated prose specimens (`176.71 -> 25.05 -> 0.00` slop markers/1k words; sentence CV `0.199 -> 0.539`; citation grounding `0% -> 100%`). *Scope limit:* Measured deterministically on 18 controlled paired specimens rather than live stochastic commercial API calls.
  - *Evidence:* `data/h2_slop_benchmark_results.csv`, `figures/fig3_slop_and_grounding_benchmark.png`.
