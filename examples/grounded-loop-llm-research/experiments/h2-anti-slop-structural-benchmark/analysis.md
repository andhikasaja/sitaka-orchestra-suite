# Experiment H2 Analysis — Deterministic AI-Slop & Grounding Structural Benchmark

- **Classification:** `CONFIRMATORY` (executed strictly per pre-registered protocol commit `fef8b82`)
- **Scope Calibration:** Controlled deterministic audit on 18 paired specimens (6 topics × 3 regimes) validating our `slop_auditor.py` instrument (`U1`–`U24` + `EN-1`–`EN-6`) and demonstrating measurable regime separation; not a stochastic commercial-API sample.

## Key Quantitative Results
| Regime | Mean Slop / 1k Words | Mean Sentence CV | Mean Lexical RTTR | Verified Citation Ratio |
|---|---:|---:|---:|---:|
| Regime A (Unconstrained) | `176.71` | `0.199` | `7.235` | `0.0%` |
| Regime B (Prompt-Constrained) | `25.05` | `0.205` | `7.122` | `0.0%` |
| Regime C (Sitaka×Orchestra Gated) | `0.0` | `0.539` | `7.648` | `100.0%` |

- **Slop Reduction (A → C):** **`100.0%`** (exceeding the pre-registered `>=85%` threshold).
- **Monotonic Slop Order (`A > B > C`):** `True`.
- **Cadence Burstiness Increase (`CV_C > CV_A`):** `True`.
- **100% Verifiable Citation Grounding in Regime C:** `True`.
