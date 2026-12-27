# 3-Axis Research Gap Map & Research Questions (`/sitaka-gap` Sub-Mode D1)

- **Source Corpus:** [`../research/2026-12-27_llm-mechanisms-prompting-iteration-anti-slop.md`](../research/2026-12-27_llm-mechanisms-prompting-iteration-anti-slop.md) (`20` verified primary studies, `0` retractions)
- **Date:** 2026-12-27
- **Mode:** Sitaka Mode D1 (Light-Touch Matrix Reuse Guard) + Orchestra Ideation Synthesis

---

## 1. State-of-the-Art Comparative Matrix

| Dimension | Established Findings (Verified Corpus) | Dominant Blind Spot |
|---|---|---|
| **LLM Failure Mechanics** | Next-token likelihood ($P(y \mid x')$), U-shaped long-context attention decay (Liu et al., 2024), RLHF sycophancy (Sharma et al., 2023), knowledge-boundary hallucination (Ji et al., 2023; Huang et al., 2025). | Usually studied in isolated NLP benchmarks rather than mapped to concrete user prompting & session-management decisions. |
| **Prompting & Grounding** | 58+ prompting techniques cataloged (Schulhoff et al., 2024); RAG (Lewis et al., 2020), ReAct (Yao et al., 2022), and CoVe (Dhuliawala et al., 2024) cut hallucination via external or decoupled verification. | Over-indexes on clever prompt phrasing while under-specifying *context architecture*, *information placement*, and *verifiable output contracts*. |
| **Iteration Dynamics** | Unverified self-correction fails or degrades reasoning (Huang et al., 2023); multi-turn underspecification drops accuracy by 39% (Laban et al., 2025); grounded loops (Reflexion 80%→91%, SWE-Search +23%, ToT 4%→74%) succeed. | Practitioners conflate conversational back-and-forth with structured verification loops, lacking explicit stopping and context-reset rules. |
| **AI-Slop & Homogenization** | Excess LLM style vocabulary in >=13.5%–40% of 2024 biomedical abstracts (Kobak et al., 2025); collective diversity drops despite higher individual scores (Doshi & Hauser, 2024); high scaffolding lowers user ownership (Dhillon et al., 2024). | Hallucination research (factuality) and AI-slop research (stylistic/lexical homogenization) are treated as separate literatures, with no unified anti-hallucination + anti-slop working framework. |

---

## 2. Three-Axis Research Gaps

### Axis 1 — Epistemological Gap (How Knowledge & Verification Are Justified)
Existing prompting and agent papers validate factuality (`CoVe`, `RAG`, `Reflexion`) and stylistic fidelity (`Kobak et al., 2025`; `Doshi & Hauser, 2024`) in separate silos. No unified empirical taxonomy links **epistemic reliability** (verifiable claims, zero fabricated DOIs, external grounding) with **stylistic authenticity** (measurable suppression of RLHF-induced sycophancy and excess AI vocabulary) within a single operational verification loop.

### Axis 2 — Ontological Gap (What Unit of Work Should Be Engineered)
Traditional "prompt engineering" treats the **single prompt string** as the primary unit of optimization (Liu et al., 2023; Schulhoff et al., 2024). Yet empirical findings on positional attention decay (Liu et al., 2024) and -39% multi-turn collapse (Laban et al., 2025) prove that the true failure unit is the **multi-turn stateful context trajectory** — spanning specification lock, context window placement, external verification, and state reset.

### Axis 3 — Axiological Gap (Operational Trade-Offs & Human Agency)
High AI scaffolding improves short-term speed and individual quality ratings while simultaneously eroding collective originality (Doshi & Hauser, 2024) and user ownership/satisfaction (Dhillon et al., 2024). Current prompt guides optimize for fluent output speed rather than **calibrated human-in-the-loop governance** (preserving human intent, epistemic provenance, and honest refusal when evidence is missing).

---

## 3. Research Questions (Locked for Track 1 & Authoring)

- **RQ1 (Mechanistic):** How do four core architectural and alignment properties of LLMs (autoregressive next-token decoding, U-shaped long-context attention, RLHF preference sycophancy, and multi-turn assumption lock-in) jointly generate both factual hallucination and stylistic AI-slop?
- **RQ2 (Empirical Synthesis):** Across verified empirical benchmarks, what distinguishes iterative workflows that reliably improve performance from iterative workflows that degrade accuracy?
- **RQ3 (Operational Measurement):** To what extent does a verification-gated, constraint-specified prompting and polishing workflow reduce measurable AI-slop signatures (`U1`–`U24`, `EN-1`–`EN-6`) and ungrounded claims compared to unconstrained single-pass generation?
- **RQ4 (Framework Design):** What unified, layered working framework (accessible to general users, practitioners, and AI engineers) translates these empirical mechanisms into concrete prompting rules, iteration stopping criteria, and anti-slop/anti-hallucination gates?
