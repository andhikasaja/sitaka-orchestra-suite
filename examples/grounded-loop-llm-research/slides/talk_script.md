# Timed Oral Talk Script — From Next-Token Fluency to Verified Reliability (~18 Minutes)

Generated from `2026-12-27_GROUNDED_LOOP_Talk.pptx` (15 slides, 16:9).

## Slide 1: Title (`1 min`)
Welcome. Today we examine why fluent AI models routinely produce hallucinations and formulaic AI-slop, what 20 live-verified studies prove about prompting and iteration, and how the GROUNDED-LOOP framework turns next-token prediction into auditable, reliable work.

## Slide 2: The Reliability Gap (`1.5 min`)
Four headline empirical findings frame our talk: Laban et al. show a 39% average drop in multi-turn underspecified chats; Kobak et al. detect LLM excess vocabulary in at least 13.5% to 40% of 2024 PubMed abstracts; Liu et al. show U-shaped attention decay; and Huang et al. show unverified intrinsic self-correction can degrade reasoning.

## Slide 3: Four Mechanistic Failure Modes (`1.5 min`)
Hallucination and AI-slop are not separate accidents. They are coupled outputs of four structural properties: parametric interpolation, U-shaped attention, RLHF sycophancy, and distribution collapse toward safe, homogeneous phrasing.

## Slide 4: Three Research Gaps (`1 min`)
Using Sitaka's 3-Axis Gap framework, we identify three gaps: epistemological separation of fact vs style checks, ontological focus on single prompts instead of multi-turn trajectories, and axiological neglect of human agency.

## Slide 5: Methodology (`1.5 min`)
We practiced what we preach. Every citation was live-verified via Sitaka—actually catching a bad candidate DOI and an off-topic arXiv ID in real time—and both H1 and H2 protocols were git-committed before running analysis scripts.

## Slide 6: Corpus Trends and Slop Signal (`1.5 min`)
Panel A shows our 152 deduplicated scholarly records: 90.8% appeared from 2022 onward, with iteration and AI-slop research surging most recently. Panel B visualizes Kobak et al.'s (2025) verified estimate of >=13.5% to 40% LLM-processed PubMed biomedical abstracts in 2024.

## Slide 7: H1 Verified Benchmark Synthesis (`2 min`)
This is our headline empirical synthesis. Six of six verified workflows using external tools, decoupled verification, structured feedback, or backtracking search deliver +10 pp to +70 pp gains. Underspecified multi-turn chat drops 39% on average, confirming H1.

## Slide 8: Resolving the Self-Correction Paradox (`1.5 min`)
This slide resolves the apparent contradiction between Self-Refine and Cannot Self-Correct: iteration only improves accuracy when you inject external ground truth, decouple verification from the draft, or supply concrete rubric/search signals.

## Slide 9: H2 Deterministic Benchmark (`1.5 min`)
Experiment H2 validates our deterministic slop_auditor.py instrument across 18 paired specimens. Negative lexical rules alone cut slop 85.8% in Regime B, but leave cadence flat and citations ungrounded. Adding registry verification and polish in Regime C brings slop to 0.0, widens natural cadence CV to 0.539, and reaches 100% verified citations.

## Slide 10: The GROUNDED-LOOP Framework (`2 min`)
Here is the unified GROUNDED-LOOP framework. Each of the four top stages counters a specific empirical failure mode: Front-Loaded Specification counters -39% drift, Context Hygiene counters Lost in the Middle, Bounded Grounded Iteration counters intrinsic self-correction failure, and the Dual Quality Gate counters sycophancy and AI-slop—operationalized across three user depth layers.

## Slide 11: Layer A Quick-Start (`1 min`)
For everyday knowledge workers, four habits deliver immediate results: front-load the 5-part card, enforce a 3-turn reset cap, critique in a fresh window, and run a 30-second anti-slop scan.

## Slide 12: Layers B and C (`1 min`)
Practitioners map these rules to Sitaka × Orchestra research SOPs, while AI engineers implement them as decoupled Generator-Oracle-Critic-Epilogue agent harnesses with deterministic CI gates.

## Slide 13: Self-Audit Proof (`1 min`)
We ran our own Dual Quality Gate on all three deliverables: 4.67/5 on ARA epistemic review, 100% 1:1 citation parity, 0 em-dashes and 0 blinding leaks, and lossless diff=0 DOCX exports across all three files.

## Slide 14: Limitations and Future Work (`1 min`)
Good research states what it does not prove. Half our anchors are preprints, Kobak et al.'s rates apply specifically to PubMed, and H2 is a controlled deterministic specimen audit—setting up live multi-model API trials as clear next work.

## Slide 15: Summary and Takeaways (`1 min`)
To wrap up: engineer context trajectories instead of magic prompts, iterate only with external or decoupled verification signals, and gate both factuality and style. All code, data, figures, and verified manuscripts are openly available in the repository. Thank you.
