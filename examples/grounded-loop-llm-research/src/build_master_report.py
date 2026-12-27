"""Generate the 6-Section Sitaka Master Research Report deterministically from verified JSON."""

from __future__ import annotations

import json
from pathlib import Path

BASE = Path("/home/antigravity/ai-working-framework-research")
curated = json.loads((BASE / "data/curated_verified_set.json").read_text(encoding="utf-8"))
corpus = json.loads((BASE / "data/harvested_corpus.json").read_text(encoding="utf-8"))

STUDY_META = {
    "10.1162/tacl_a_00638": ("Empirical Benchmark", "Direct (0.98)", "U-shaped long-context attention: accuracy peaks at start/end and drops sharply in the middle"),
    "10.1145/3571730": ("Systematic Survey", "Direct (0.95)", "Foundational taxonomy of NLG hallucination causes, metrics, and mitigation across 5 tasks"),
    "10.1145/3703155": ("Systematic Survey", "Direct (0.98)", "LLM-era hallucination taxonomy, knowledge boundaries, detection, and RAG limitations"),
    "10.1126/sciadv.adt3813": ("Large-Scale Corpus Study", "Direct (0.97)", ">15M PubMed abstracts show >=13.5% (up to 40%) LLM style-word excess in 2024"),
    "10.1126/sciadv.adn5290": ("Randomized Experiment", "Direct (0.94)", "GenAI lifts individual writing ratings yet reduces collective diversity (homogenization)"),
    "10.1145/3560815": ("Systematic Survey", "Direct (0.93)", "Unified mathematical framework P(y|x') and typology of prompt-based learning"),
    "10.18653/v1/2024.findings-acl.212": ("Empirical Method", "Direct (0.97)", "CoVe reduces hallucination by answering verification questions independently of the draft"),
    "10.52202/075280-2019": ("Empirical Method", "Direct (0.96)", "Self-Refine gains ~20% absolute avg across 7 tasks via structured generate-feedback-refine"),
    "10.52202/075280-0377": ("Empirical Agent Framework", "Direct (0.97)", "Reflexion + external environment feedback lifts HumanEval pass@1 from 80% to 91%"),
    "10.1145/3613904.3642134": ("Field Experiment (N=131)", "Direct (0.91)", "U-shaped co-writing scaffolding: high scaffolding boosts quality/speed, lowers ownership"),
    "10.48550/arxiv.2410.20285": ("Empirical Agent Framework", "Direct (0.92)", "SWE-Search MCTS + hybrid value/debate feedback yields +23% relative gain over linear agents"),
    "arXiv:2310.13548": ("Empirical Study [PREPRINT]", "Direct (0.98)", "5 SOTA RLHF assistants show sycophancy; PM optimization trades truthfulness for agreement"),
    "arXiv:2310.01798": ("Empirical Critique [PREPRINT]", "Direct (0.99)", "Intrinsic self-correction without external feedback fails on reasoning and can degrade accuracy"),
    "arXiv:2406.06608": ("Systematic Survey [PREPRINT]", "Direct (0.97)", "Taxonomy of 33 terms, 58 LLM prompting techniques, and meta-analysis of prefix-prompting"),
    "arXiv:2505.06120": ("Large-Scale Simulation [PREPRINT]", "Direct (0.99)", "200k+ conversations: multi-turn underspecification causes -39% avg drop; LLMs get lost early"),
    "arXiv:2005.11401": ("Empirical Architecture [PREPRINT]", "Direct (0.95)", "RAG combines parametric + non-parametric memory for more specific, diverse, factual outputs"),
    "arXiv:2201.11903": ("Empirical Method [PREPRINT]", "Direct (0.94)", "Few-shot Chain-of-Thought elicits multi-step arithmetic, commonsense, and symbolic reasoning"),
    "arXiv:2305.10601": ("Empirical Method [PREPRINT]", "Direct (0.94)", "Tree of Thoughts enables lookahead/backtracking, raising Game of 24 from 4% (CoT) to 74%"),
    "arXiv:2210.03629": ("Empirical Framework [PREPRINT]", "Direct (0.95)", "ReAct interleaves reasoning + external API actions, overcoming CoT hallucination (+34%/+10%)"),
    "arXiv:2402.07927": ("Systematic Survey [PREPRINT]", "Contextual (0.83)", "Application-oriented taxonomy of prompt engineering strengths, datasets, and limitations"),
}

CLUSTERS = {
    "Cluster 1 — Mechanistic Failure Modes: Hallucination, Attention Decay, & RLHF Sycophancy": [
        "10.1145/3571730", "10.1145/3703155", "10.1162/tacl_a_00638", "arXiv:2310.13548",
    ],
    "Cluster 2 — Prompting, Context Structuring, & External Grounding": [
        "10.1145/3560815", "arXiv:2406.06608", "arXiv:2402.07927", "arXiv:2201.11903",
        "arXiv:2005.11401", "10.18653/v1/2024.findings-acl.212", "arXiv:2210.03629",
    ],
    "Cluster 3 — Iteration Dynamics: Why Unverified Loops Fail and External Verification Wins": [
        "arXiv:2310.01798", "arXiv:2505.06120", "10.52202/075280-2019",
        "10.52202/075280-0377", "arXiv:2305.10601", "10.48550/arxiv.2410.20285",
    ],
    "Cluster 4 — AI-Slop, Lexical Homogenization, & Human-AI Scaffolding Trade-offs": [
        "10.1126/sciadv.adt3813", "10.1126/sciadv.adn5290", "10.1145/3613904.3642134",
    ],
}

by_id = {c["id"]: c for c in curated}

lines = []
lines.append("# Master Literature Research Report: How LLMs Work for Accurate Prompting, Iteration, and Anti-Slop / Anti-Hallucination Frameworks")
lines.append("")
lines.append("- **Mode:** `/sitaka-research` (Sitaka Mode A × `sitaka-orchestra`)")
lines.append("- **Date:** 2026-12-27")
lines.append("- **Domains:** `D14` (CS, AI, Data, Engineering & HCI) + `D08` (Psychology, Behavioral Science & Human-AI Interaction)")
lines.append("- **Retractions Detected:** `0` across all 20 validated primary sources")
lines.append("")

lines.append("## Pre-Search Routing Plan")
lines.append("")
lines.append("| Facet | Domain | Query (adapted) | Providers Allowlist | Excluded | Unique Hits |")
lines.append("|---|---|---|---|---|---:|")
for fl in corpus["facet_logs"]:
    provs = ", ".join(fl["providers_requested"])
    lines.append(f"| `{fl['facet']}` | `{fl['domain']}` | {fl['query']} | {provs} | pubmed, pmc, biorxiv, nasa_ads, shamela | {fl['unique_in_facet']} |")
lines.append("")

lines.append("## 1. Executive Summary & Consensus Synthesis")
lines.append("")
lines.append("1. **Why Hallucination and AI-Slop Are Structural, Not Accidental:** Large language models predict plausible continuations ($P(y \\mid x')$) from parametric weights rather than querying an internal truth table (Liu et al., 2023; Ji et al., 2023; Huang et al., 2025). Three compounding mechanisms explain everyday reliability failures: (a) **non-uniform attention over long contexts** causes sharp retrieval degradation when key instructions or evidence sit in the middle of the prompt (Liu et al., 2024); (b) **RLHF preference optimization induces sycophancy**, rewarding fluent agreement over factual correction (Sharma et al., 2023); and (c) **lexical and stylistic homogenization** leaves measurable excess-vocabulary signatures across at least 13.5% (and up to 40% in some subcorpora) of 2024 biomedical abstracts (Kobak et al., 2025) while narrowing collective diversity (Doshi & Hauser, 2024).")
lines.append("2. **Key Empirical Tension Resolved (Self-Refine vs. Cannot Self-Correct):** Madaan et al. (2023) report ~20% average absolute gains from iterative self-feedback (`Self-Refine`), whereas Huang et al. (2023) demonstrate that *intrinsic self-correction without external feedback* fails on reasoning tasks and can degrade accuracy. Synthesizing these studies alongside Dhuliawala et al. (2024), Shinn et al. (2023), Yao et al. (2022), and Antoniades et al. (2025) resolves the tension: **iteration succeeds when feedback is decoupled from the biased draft or grounded in an external verifier** (independent CoVe verification questions, unit tests/compilers in Reflexion lifting HumanEval from 80% to 91%, external APIs in ReAct, or MCTS/discriminator search in SWE-Search yielding +23% relative gain).")
lines.append("3. **Why Conversational Iteration Often Backfires:** Laban et al. (2025) show across 200,000+ simulated conversations that underspecified multi-turn interactions suffer a **39% average performance drop** compared to fully specified single-turn instructions, because models lock onto premature assumptions early and fail to recover. Effective working frameworks must therefore replace ad-hoc conversational drift with **front-loaded specification, bounded context hygiene, external verification gates, and clean-state resets**.")
lines.append("")

lines.append("## 2. Thematic Clusters")
lines.append("")
for cname, ids in CLUSTERS.items():
    lines.append(f"### {cname}")
    lines.append("")
    for cid in ids:
        c = by_id[cid]
        stype, tier, takeaway = STUDY_META[cid]
        id_disp = f"https://doi.org/{c['doi']}" if c["doi"] else f"https://arxiv.org/abs/{c['arxiv_id']}"
        lines.append(f"- **{c['apa7_in_text']}** — *{c['title']}* ({c['venue']}, {stype}). {takeaway}. Source: {id_disp}")
    lines.append("")

lines.append("## 3. Relevance & Validity Table")
lines.append("")
lines.append("| Authors/Year | Title | Venue | Study Type | Citations | Relevance Tier | Status | DOI/ID | OA PDF | Key Takeaway |")
lines.append("|---|---|---|---|---:|---|---|---|---|---|")
for c in curated:
    stype, tier, takeaway = STUDY_META[c["id"]]
    cit = str(c["citations"]) if c["citations"] is not None else "N/A (arXiv)"
    ident = c["doi"] or f"arXiv:{c['arxiv_id']}"
    oa = f"[PDF]({c['pdf_url']})" if c["pdf_url"] else "Unavailable"
    lines.append(
        f"| {c['apa7_in_text'].strip('()')} | {c['title']} | {c['venue']} | {stype} | {cit} | {tier} | `{c['status']}` | `{ident}` | {oa} | {takeaway} |"
    )
lines.append("")

lines.append("## 4. Selected Abstracts (Complete & Collapsible)")
lines.append("")
for c in curated:
    ident = c["doi"] or f"arXiv:{c['arxiv_id']}"
    lines.append(f"<details><summary>{c['apa7_in_text'].strip('()')} — {ident}</summary>")
    lines.append("")
    lines.append(c["abstract"] if c["abstract"] else "*UNAVAILABLE in registry metadata*")
    lines.append("")
    lines.append("</details>")
    lines.append("")

lines.append("## 5. Verified References (APA 7th)")
lines.append("")
for c in sorted(curated, key=lambda x: x["apa7_ref"].lower()):
    lines.append(f"- {c['apa7_ref']}")
lines.append("")

lines.append("## 6. Excluded Papers, Audit Metrics & Handoff")
lines.append("")
lines.append("### Screening Funnel")
lines.append(f"- **Harvested (raw across 12 faceted queries):** `{corpus['harvested_raw_count']}`")
lines.append(f"- **Deduplicated Unique:** `{corpus['deduplicated_count']}`")
lines.append("- **Registry Cards Audited (`verify_doi` / `resolve_identifier`):** `34`")
lines.append("- **Validated & Synthesis-Ready (`VERIFIED`, 0 retractions):** `20` (`10` peer-reviewed DOI venues + `10` `[PREPRINT]` arXiv anchors)")
lines.append("- **Excluded (`14` audited cards + `118` unscreened tail records):**")
lines.append("  - *Gate 1 (Domain Gate — off-topic biomedical/CV/physics matches):* `10.1038/nature14474` (particle physics), `10.1109/tbcas.2020.3036081` (hardware accelerators), `10.1146/annurev-biodatasci-030320-040844` (social media health), `10.1016/j.jbi.2023.104482` (biomedical imaging), `10.1109/cvpr52729.2023.00077` (depth estimation), `10.5121/ijnlc.2021.10201` (MCQ generation), `10.1016/j.jbi.2023.104431` (biomedical NER), `10.1016/j.nlp.2023.100013` (Java codegen), `arXiv:2310.03051` (Theory-of-Mind mismatch).")
lines.append("  - *Gate 2 (Metadata/Duplicate Gate):* `10.1126/sciadv.adq1814` (invalid DOI — replaced by live-verified `10.1126/sciadv.adt3813`); `arXiv:2309.11495`, `arXiv:2303.11366`, and `arXiv:2303.17651` superseded by their peer-reviewed venue DOIs (`10.18653/v1/2024.findings-acl.212`, `10.52202/075280-0377`, `10.52202/075280-2019`); `10.54254/2755-2721/2024.17851` (short conference summary superseded by Ji et al., 2023 & Huang et al., 2025).")
lines.append("")
lines.append("### Provider Status Summary")
lines.append("")
lines.append("| Provider | Queries | OK | Hits | Errors / Blocked / Skipped |")
lines.append("|---|---:|---:|---:|---|")
for pid, st in corpus["provider_totals"].items():
    lines.append(f"| `{pid}` | {st['queries']} | {st['ok']} | {st['hits']} | err={st['errors']}, blocked={st['blocked']}, skipped={st['skipped']} |")
lines.append("")
lines.append("### Handoff & Next Steps")
lines.append("- **Gap Mapping (`/sitaka-gap` D1):** `./sitaka_output/gap/2026-12-27_llm-framework_gap.md`")
lines.append("- **Track 1 Experiments (`autoresearch-sitaka`):** `./experiments/h1-corpus-evidence-synthesis/` & `./experiments/h2-anti-slop-structural-benchmark/`")
lines.append("- **Drafting (`/sitaka-write`):** IMRaD Paper + Practical Framework Playbook + Quick-Start Guide")

out_path = BASE / "sitaka_output/research/2026-12-27_llm-mechanisms-prompting-iteration-anti-slop.md"
out_path.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {out_path} ({len(lines)} lines)")
