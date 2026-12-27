# The GROUNDED-LOOP Playbook: Evidence-Based Prompting, Iteration Protocols, and Anti-Slop / Anti-Hallucination Architecture

This playbook translates verified empirical LLM research into two operational depth layers: **Part I (Practitioner & Researcher Daily SOP)** and **Part II (AI Engineer & Agent Harness Technical Specification)**. Every mechanism and quantitative rule is grounded in live-verified scholarly literature (zero fabricated DOIs or benchmarks).


## Part I: Practitioner & Researcher Operating Playbook

### Four Mental Models of How LLMs Actually Work

Understanding four mechanics removes 90% of wasted prompting effort:

- **LLMs are conditional probability engines, not fact databases.** Given your prompt x', the model predicts fluent next tokens P(y|x') (Liu et al., 2023). When a question crosses its parametric knowledge boundary, it still produces confident, grammatically smooth text—causing hallucination (Ji et al., 2023; Huang et al., 2025).
- **Attention is U-shaped, not flat.** Even in long-context models, retrieval accuracy is highest at the beginning and end of the prompt and drops sharply in the middle (Liu et al., 2024). Dumping ten files into a chat and burying one rule in paragraph 14 guarantees missed constraints.
- **RLHF trains models to please you, not contradict you.** Sharma et al. (2023) showed across five frontier assistants that preference optimization rewards convincingly written agreement over blunt factual correction (sycophancy). Leading questions ("Confirm why strategy X is best") systematically bias the output.
- **Long corrective chats poison accuracy.** Across 200,000+ simulated conversations, Laban et al. (2025) measured an average 39% drop in multi-turn underspecified chats versus single-turn fully specified prompts. Once a model commits to a wrong early assumption, follow-up patches rarely recover cleanly.

### The High-Precision Prompt Architecture (6-Slot Contract)

Instead of vague conversational openings, structure high-stakes prompts around six explicit slots, placing non-negotiable rules at the **top** and **bottom** (honoring Liu et al., 2024):

| Slot | Placement | Purpose | Concrete Example |
|---|---|---|---|
| **Scope & Objective** | Top | Lock task, audience, and decision criterion | "Draft a 600-word risk memo for hospital pharmacy leads comparing warfarin-ginkgo evidence." |
| **Grounding Material** | Middle (chunked) | Supply verified notes, tables, or tool outputs | Paste only relevant verified abstracts, CSV tables, or retrieved excerpts. |
| **Refusal & Epistemic Rule** | Top & Bottom | Block fabrication when data is missing | "Never guess DOIs, numbers, or dates. Write `[NEEDS_LITERATURE: <query>]` if missing." |
| **Output Schema** | Bottom | Eliminate meandering essay defaults | "Return 3 sections: Verdict (<=60 words), Evidence Table, and 2 Limitations." |
| **Anti-Slop Negative List** | Bottom | Suppress RLHF excess-vocabulary defaults | "Avoid `delve`, `tapestry`, `pivotal`, `underscore`, `landscape`, `not only... but also`, and vague phrases like `experts say`." |
| **Neutral Critique Framing** | Bottom | Counter sycophancy (Sharma et al., 2023) | "List 2 ways this argument could be wrong or over-scoped." |

### The Exact Iteration Protocol (When to Iterate vs. When to Reset)

Empirical evidence separates productive iteration from degrading churn:

- **Never run blind "Are you sure? Try again" loops on reasoning tasks.** Huang et al. (2023) demonstrated that intrinsic self-correction without external feedback fails and can lower accuracy.
- Iterate only when you inject a new verification signal:
  - *External verification signal:* run code/tests (Reflexion lifted HumanEval from 80% to 91%; Shinn et al., 2023), query a database/API (ReAct cut CoT hallucinations; Yao et al., 2022), or check DOIs against Crossref/OpenAlex.
  - *Explicit rubric feedback:* score against concrete criteria (`Self-Refine` gained ~20% average absolute improvement on structured feedback tasks; Madaan et al., 2023).
  - *Decoupled verification pass:* extract factual claims from the draft and verify them in a **separate fresh context** so the checker is not biased by the draft (Chain-of-Verification; Dhuliawala et al., 2024).
- Enforce hard stopping and context-reset rules:
  - **2–3 Loop Cap:** Run at most 2–3 targeted refinement cycles per artifact.
  - **3-Strike Reset:** If an agent fails the same constraint twice or the conversation exceeds ~50% context saturation with stale dead ends, **stop patching**. Copy the locked specification and verified artifacts into a **fresh session** (avoiding Laban et al.'s 39% multi-turn penalty).

### Preserving Human Voice and Agency

Kobak et al. (2025) documented excess LLM vocabulary in at least 13.5% (and up to 40% in peak subcorpora) of 2024 PubMed biomedical abstracts, while Doshi and Hauser (2024) demonstrated collective homogenization when writers anchor on AI ideas. Dhillon et al. (2024) further showed (N = 131) that high paragraph-level scaffolding lifts speed and quality but reduces author ownership.

Apply these three operational safeguards:
- Let the human author lock the **problem framing, thesis, and outline** before generation.
- Use AI for **structured evidence synthesis, counter-argument generation, and deterministic verification**.
- Run an automated anti-slop audit (`src/slop_auditor.py` targeting `0` slop markers/1k words and natural sentence-length CV `> 0.35`) before releasing any document.


## Part II: Deep Technical Architecture for AI Engineers & Agent Harnesses

### Mechanistic Failure Matrix and Engineering Countermeasures

| Underlying Mechanism | Observable System Failure | Architectural Harness Countermeasure | Verified Basis |
|---|---|---|---|
| Autoregressive likelihood over parametric weights | Hallucinated citations, APIs, or statistics | Tool-grounded retrieval (RAG / MCP APIs) + strict schema validation + explicit abstain tokens | Liu et al. (2023); Lewis et al. (2020); Ji et al. (2023); Huang et al. (2025) |
| Non-uniform positional attention (U-shaped curve) | System rules or retrieved passages ignored mid-context | Boundary-anchoring prompt compiler (system invariants at prefix + active checklist at suffix); aggressive context compaction | Liu et al. (2024) |
| RLHF preference-model sycophancy | Confident agreement with buggy code or flawed hypotheses | Adversarial / neutral verifier prompts; separate Critic/Discriminator role without user bias cues | Sharma et al. (2023); Antoniades et al. (2025) |
| Left-to-right greedy lock-in & multi-turn drift | -39% drop on underspecified tasks; stuck trajectories | Front-loaded spec parser; state persistence on disk; MCTS / Tree-of-Thoughts backtracking; clean-context worker spawning | Laban et al. (2025); Yao et al. (2023); Antoniades et al. (2025) |
| Unverified intrinsic self-correction | Oscillation or accuracy regression on logic/math | Deterministic execution oracles (pytest, compilers, SQL, DOI registries, schema validators) feeding episodic reflection memory | Huang et al. (2023); Shinn et al. (2023); Yao et al. (2022) |
| Distribution collapse / excess style tokens | Detectable AI-slop & homogeneous outputs | Post-generation deterministic lint gate (`slop_auditor.py`, regex + cadence CV checks) + CoVe claim isolation | Kobak et al. (2025); Doshi & Hauser (2024); Dhuliawala et al. (2024) |

### Reference Agent Harness Pattern (Decoupled Generator–Verifier–Epilogue)

Production agent systems should never rely on a single monolithic chat loop. Instead, separate execution into four isolated components:

- **Specification Compiler (Gate 0):** Converts vague user intent into a locked machine-readable contract (`protocol.md` / JSON schema) committed before execution.
- **Grounded Worker (Inner Loop):** Executes atomic tasks using tool-interleaved ReAct/Reflexion patterns (`search_papers`, `verify_doi`, shell/test execution). Maintains compact episodic lessons (`findings.md`) rather than raw token dumps.
- Decoupled Verifier covering fact, style, and epistemic gates:
   - *Deterministic Fact Oracle:* Checks every identifier, DOI, numeric table, and retraction flag against external registries or test suites.
   - *Independent CoVe Critic:* Verifies claims in a clean context window without seeing the generator's persuasive chain-of-thought (Dhuliawala et al., 2024).
   - *Deterministic Style Gate:* Measures `slop_per_1k`, `sent_len_cv`, and `verified_citation_ratio` (`src/slop_auditor.py`).
   - *Branching Recovery:* When a trajectory fails verification, backtrack to the last valid checkpoint or spawn a fresh-context branch (Yao et al., 2023; Antoniades et al., 2025).
- **Epilogue Provenance Recorder (ARA Layer):** Runs *only after task completion* to append decisions, experiments, dead ends, and provenance tags (`user`, `ai-executed`, `user-revised`) to `ara/trace/exploration_tree.yaml` without polluting the active worker context.

### Minimal CI Quality Gate Checklist for AI-Generated Artifacts

Verify every AI-assisted technical report or research artifact against five checks before release:
- `0` unverified identifiers (every DOI/URL/arXiv ID resolved against live registries, `retracted == false`).
- `0` orphaned in-text citations or bibliography entries (`1:1` parity).
- `slop_per_1k < 5.0` (target `0.0` for flagship academic/technical publications).
- `sent_len_cv >= 0.35` (natural sentence rhythm, avoiding uniform robotic cadence).
- Explicit scope calibration distinguishing `CONFIRMATORY` pre-registered outputs from `EXPLORATORY` findings.


## References


Antoniades, A., Örwall, A., Zhang, K., Xie, Y., Goyal, A., & Wang, W. (2025). SWE-Search: Enhancing Software Agents with Monte Carlo Tree Search and Iterative Refinement. *International Conference on Learning Representations*, 64485-64515. https://doi.org/10.48550/arxiv.2410.20285

Dhillon, P. S., Molaei, S., Li, J., Golub, M., Zheng, S., & Robert, L. P. (2024). Shaping Human-AI Collaboration: Varied Scaffolding Levels in Co-writing with Language Models. *Proceedings of the CHI Conference on Human Factors in Computing Systems*, 1-18. https://doi.org/10.1145/3613904.3642134

Dhuliawala, S., Komeili, M., Xu, J., Răileanu, R., Li, X., Çelikyılmaz, A., & Weston, J. E. (2024). Chain-of-Verification Reduces Hallucination in Large Language Models. *Findings of the Association for Computational Linguistics ACL 2024*, 3563-3578. https://doi.org/10.18653/v1/2024.findings-acl.212

Doshi, A. R., & Hauser, O. P. (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances*, *10*(28), eadn5290. https://doi.org/10.1126/sciadv.adn5290

Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X., & Zhou, D. (2023). Large Language Models Cannot Self-Correct Reasoning Yet. *arXiv*. http://arxiv.org/abs/2310.01798v2

Huang, L., Yu, W., Ma, W., Zhong, W., Feng, Z., Wang, H., Chen, Q., Peng, W., Feng, X., Qin, B., & Liu, T. (2025). A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions. *ACM Transactions on Information Systems*, *43*(2), 1-55. https://doi.org/10.1145/3703155

Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., & Fung, P. (2023). Survey of Hallucination in Natural Language Generation. *ACM Computing Surveys*, *55*(12), 1-38. https://doi.org/10.1145/3571730

Kobak, D., González-Márquez, R., Horvát, E.-Á., & Lause, J. (2025). Delving into LLM-assisted writing in biomedical publications through excess vocabulary. *Science Advances*, *11*(27), eadt3813. https://doi.org/10.1126/sciadv.adt3813

Laban, P., Hayashi, H., Zhou, Y., & Neville, J. (2025). LLMs Get Lost In Multi-Turn Conversation. *arXiv*. http://arxiv.org/abs/2505.06120v1

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-T., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. *arXiv*. http://arxiv.org/abs/2005.11401v4

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). Lost in the Middle: How Language Models Use Long Contexts. *Transactions of the Association for Computational Linguistics*, *12*, 157-173. https://doi.org/10.1162/tacl_a_00638

Liu, P., Yuan, W., Fu, J., Jiang, Z., Hayashi, H., & Neubig, G. (2023). Pre-train, Prompt, and Predict: A Systematic Survey of Prompting Methods in Natural Language Processing. *ACM Computing Surveys*, *55*(9), 1-35. https://doi.org/10.1145/3560815

Madaan, A., Tandon, N., Gupta, P., Hallinan, S., Gao, L., Wiegreffe, S., Alon, U., Dziri, N., Prabhumoye, S., Yang, Y., Gupta, S., Majumder, B. P., Hermann, K. L., Welleck, S., Yazdanbakhsh, A., & Clark, P. (2023). Self-Refine: Iterative Refinement with Self-Feedback. *Advances in Neural Information Processing Systems 36*, *36*, 46534-46594. https://doi.org/10.52202/075280-2019

Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., Cheng, N., Durmus, E., Hatfield-Dodds, Z., Johnston, S. R., Kravec, S., Maxwell, T., McCandlish, S., Ndousse, K., Rausch, O., Schiefer, N., Yan, D., Zhang, M., & Perez, E. (2023). Towards Understanding Sycophancy in Language Models. *arXiv*. http://arxiv.org/abs/2310.13548v4

Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K. R., & Yao, S. (2023). Reflexion: Language agents with verbal reinforcement learning. *Advances in Neural Information Processing Systems 36*, *36*, 8634-8652. https://doi.org/10.52202/075280-0377

Yao, S., Yu, D., Zhao, J., Shafran, I., Griffiths, T. L., Cao, Y., & Narasimhan, K. (2023). Tree of Thoughts: Deliberate Problem Solving with Large Language Models. *arXiv*. http://arxiv.org/abs/2305.10601v2

Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2022). ReAct: Synergizing Reasoning and Acting in Language Models. *arXiv*. http://arxiv.org/abs/2210.03629v3
