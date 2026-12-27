"""Faceted multi-database literature harvest & DOI verification via Sitaka engine."""

from __future__ import annotations

import asyncio
import json
import os
from dataclasses import asdict
from pathlib import Path

from sitaka_research.providers.registry import deduplicate_papers, search_all
from sitaka_research.resolver import resolve_identifier, verify_doi

# Configure polite email for Crossref/Unpaywall in process env only (not committed to git)
os.environ.setdefault("CROSSREF_EMAIL", "research-audit@example.org")
os.environ.setdefault("UNPAYWALL_EMAIL", "research-audit@example.org")

FACET_QUERIES = [
    # Facet 1: LLM Mechanisms, Hallucination, Attention Decay, Sycophancy
    {
        "facet": "F1_Mechanisms_Hallucination",
        "domain": "D14",
        "query": "survey of hallucination in natural language generation large language models",
        "providers": ["openalex", "crossref", "semantic_scholar", "arxiv", "opencitations"],
        "limit": 8,
    },
    {
        "facet": "F1_Mechanisms_Attention",
        "domain": "D14",
        "query": "Lost in the Middle How Language Models Use Long Contexts",
        "providers": ["openalex", "crossref", "semantic_scholar", "arxiv", "opencitations"],
        "limit": 6,
    },
    {
        "facet": "F1_Mechanisms_Sycophancy",
        "domain": "D14",
        "query": "Towards Understanding Sycophancy in Language Models",
        "providers": ["openalex", "crossref", "semantic_scholar", "arxiv", "opencitations"],
        "limit": 6,
    },
    # Facet 2: Evidence-Based Prompting & Context Engineering
    {
        "facet": "F2_Prompt_Engineering",
        "domain": "D14",
        "query": "The Prompt Report A Systematic Survey of Prompting Techniques",
        "providers": ["openalex", "crossref", "semantic_scholar", "arxiv", "opencitations"],
        "limit": 8,
    },
    {
        "facet": "F2_Verification_Prompting",
        "domain": "D14",
        "query": "Chain-of-Verification Reduces Hallucination in Large Language Models",
        "providers": ["openalex", "crossref", "semantic_scholar", "arxiv", "opencitations"],
        "limit": 6,
    },
    {
        "facet": "F2_RAG_Grounding",
        "domain": "D14",
        "query": "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks",
        "providers": ["openalex", "crossref", "semantic_scholar", "arxiv", "opencitations"],
        "limit": 6,
    },
    # Facet 3: Iteration, Self-Correction, Multi-Turn Degradation & Agentic Loops
    {
        "facet": "F3_Self_Correction",
        "domain": "D14",
        "query": "Large Language Models Cannot Self-Correct Reasoning Yet",
        "providers": ["openalex", "crossref", "semantic_scholar", "arxiv", "opencitations"],
        "limit": 6,
    },
    {
        "facet": "F3_MultiTurn_Degradation",
        "domain": "D14+D08",
        "query": "LLMs Get Lost in Multi-Turn Conversation",
        "providers": ["openalex", "crossref", "semantic_scholar", "arxiv", "opencitations"],
        "limit": 6,
    },
    {
        "facet": "F3_Agentic_Reflexion",
        "domain": "D14",
        "query": "Reflexion Language Agents with Verbal Reinforcement Learning",
        "providers": ["openalex", "crossref", "semantic_scholar", "arxiv", "opencitations"],
        "limit": 6,
    },
    {
        "facet": "F3_Self_Refine",
        "domain": "D14",
        "query": "Self-Refine Iterative Refinement with Self-Feedback",
        "providers": ["openalex", "crossref", "semantic_scholar", "arxiv", "opencitations"],
        "limit": 6,
    },
    # Facet 4: AI-Slop, Lexical Homogenization & Human-AI Writing Quality
    {
        "facet": "F4_AI_Slop_Vocabulary",
        "domain": "D14+D08",
        "query": "Delving into LLM-assisted writing in biomedical publications excess vocabulary",
        "providers": ["openalex", "crossref", "semantic_scholar", "arxiv", "doaj", "opencitations"],
        "limit": 8,
    },
    {
        "facet": "F4_Homogenization",
        "domain": "D14+D08",
        "query": "generative AI homogenization human writing diversity creativity",
        "providers": ["openalex", "crossref", "semantic_scholar", "arxiv", "doaj", "opencitations"],
        "limit": 8,
    },
]

# Known canonical benchmark identifiers to verify directly if missing or to enrich with exact registry cards
KEY_IDENTIFIERS = [
    "10.1162/tacl_a_00638",          # Liu et al. (2024) Lost in the Middle (TACL)
    "10.1145/3571730",               # Ji et al. (2023) Survey of Hallucination in NLG (ACM CSUR)
    "10.1145/3703155",               # Huang et al. (2025) Survey on Hallucination in LLMs (ACM TOIS)
    "10.1126/sciadv.adq1814",        # Kobak et al. (2025) Delving into LLM-assisted writing (Science Advances)
    "10.1126/sciadv.adn5290",        # Doshi & Hauser (2024) Generative AI enhances individual creativity but reduces collective diversity (Science Advances)
    "arXiv:2310.13548",              # Sharma et al. (2024) Towards Understanding Sycophancy in Language Models (ICLR 2024)
    "arXiv:2310.01798",              # Huang et al. (2024) Large Language Models Cannot Self-Correct Reasoning Yet (ICLR 2024)
    "arXiv:2309.11495",              # Dhuliawala et al. (2024) Chain-of-Verification Reduces Hallucination in LLMs (ACL Findings 2024)
    "arXiv:2406.06608",              # Schulhoff et al. (2024) The Prompt Report
    "arXiv:2505.06120",              # Laban et al. (2025) LLMs Get Lost in Multi-Turn Conversation
    "arXiv:2303.11366",              # Shinn et al. (2023) Reflexion (NeurIPS 2023)
    "arXiv:2303.17651",              # Madaan et al. (2023) Self-Refine (NeurIPS 2023)
    "arXiv:2005.11401",              # Lewis et al. (2020) RAG (NeurIPS 2020)
    "arXiv:2201.11903",              # Wei et al. (2022) Chain-of-Thought Prompting (NeurIPS 2022)
    "arXiv:2305.10601",              # Yao et al. (2023) Tree of Thoughts (NeurIPS 2023)
    "arXiv:2210.03629",              # Yao et al. (2023) ReAct (ICLR 2023)
    "arXiv:2402.07927",              # Tonmoy et al. (2024) Comprehensive Survey of Hallucination Mitigation
    "arXiv:2310.03051",              # Liang et al. (2024) Mapping the Increasing Use of LLMs in Scientific Papers / Monitoring AI-Modified Content
    "10.1145/3613904.3642134",       # CHI 2024 prompt/AI writing paper check
]


async def main() -> None:
    out_dir = Path("/home/antigravity/ai-working-framework-research/data")
    out_dir.mkdir(parents=True, exist_ok=True)

    all_papers = []
    facet_map: dict[str, list[str]] = {}
    facet_logs = []
    provider_totals: dict[str, dict[str, int]] = {}

    for fq in FACET_QUERIES:
        print(f"Searching [{fq['facet']}]: {fq['query']}")
        papers, statuses = await search_all(
            query=fq["query"],
            limit_per_provider=fq["limit"],
            provider_ids=fq["providers"],
        )
        for p in papers:
            key = p.normalized_doi() or p.normalized_arxiv_id() or p.normalized_title()
            if key:
                flist = facet_map.setdefault(key, [])
                if fq["facet"] not in flist:
                    flist.append(fq["facet"])
            all_papers.append(p)

        status_summary = []
        for s in statuses:
            pid = s.provider_id
            st = s.status
            cnt = len(s.papers)
            provider_totals.setdefault(pid, {"queries": 0, "ok": 0, "hits": 0, "errors": 0, "blocked": 0, "skipped": 0})
            provider_totals[pid]["queries"] += 1
            provider_totals[pid]["hits"] += cnt
            if st == "ok":
                provider_totals[pid]["ok"] += 1
            elif st == "blocked":
                provider_totals[pid]["blocked"] += 1
            elif st == "skipped_missing_key":
                provider_totals[pid]["skipped"] += 1
            else:
                provider_totals[pid]["errors"] += 1
            status_summary.append({"provider": pid, "status": st, "hits": cnt, "message": s.message})

        facet_logs.append(
            {
                "facet": fq["facet"],
                "domain": fq["domain"],
                "query": fq["query"],
                "providers_requested": fq["providers"],
                "unique_in_facet": len(papers),
                "statuses": status_summary,
            }
        )

    deduped = deduplicate_papers(all_papers)
    print(f"\nHarvested raw: {len(all_papers)} | Deduplicated unique: {len(deduped)}")

    # Verify key canonical identifiers + top cited harvested DOIs
    verified_cards = []
    seen_ids = set()

    for ident in KEY_IDENTIFIERS:
        seen_ids.add(ident.lower())
        try:
            card = await resolve_identifier(ident, include_citations=True)
            verified_cards.append({"requested": ident, "card": card})
            st = card.get("status", "UNKNOWN")
            title = (card.get("paper") or {}).get("title", "")[:70]
            print(f"  [{st}] {ident} -> {title}")
        except Exception as exc:
            verified_cards.append({"requested": ident, "error": str(exc)})
            print(f"  [ERR] {ident} -> {exc}")

    # Also verify top 15 harvested papers with DOIs (by citations) that weren't in KEY_IDENTIFIERS
    harvested_with_doi = [
        p for p in deduped if p.normalized_doi() and p.normalized_doi().lower() not in seen_ids
    ]
    harvested_with_doi.sort(key=lambda p: (p.citations or 0), reverse=True)
    for p in harvested_with_doi[:15]:
        doi = p.normalized_doi()
        assert doi is not None
        seen_ids.add(doi.lower())
        key = doi or p.normalized_arxiv_id() or p.normalized_title()
        try:
            card = await verify_doi(doi, include_citations=True, verbose=False)
            verified_cards.append(
                {
                    "requested": doi,
                    "source_facets": facet_map.get(key, []),
                    "card": card,
                }
            )
            st = card.get("status", "UNKNOWN")
            title = (card.get("paper") or {}).get("title", "")[:70]
            print(f"  [{st}] {doi} -> {title}")
        except Exception as exc:
            verified_cards.append({"requested": doi, "error": str(exc)})

    corpus_payload = {
        "harvested_raw_count": len(all_papers),
        "deduplicated_count": len(deduped),
        "provider_totals": provider_totals,
        "facet_logs": facet_logs,
        "papers": [
            {
                "title": p.title,
                "authors": p.authors,
                "year": p.year,
                "venue": p.venue,
                "doi": p.doi,
                "arxiv_id": p.arxiv_id,
                "url": p.url,
                "pdf_url": p.pdf_url,
                "open_access": p.open_access,
                "citations": p.citations,
                "abstract": p.abstract,
                "sources": list(p.sources),
                "facets": facet_map.get(p.normalized_doi() or p.normalized_arxiv_id() or p.normalized_title(), []),
            }
            for p in deduped
        ],
    }

    (out_dir / "harvested_corpus.json").write_text(
        json.dumps(corpus_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (out_dir / "verified_papers.json").write_text(
        json.dumps(verified_cards, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"\nSaved corpus ({len(deduped)} unique) and {len(verified_cards)} verified registry cards.")


if __name__ == "__main__":
    asyncio.run(main())
