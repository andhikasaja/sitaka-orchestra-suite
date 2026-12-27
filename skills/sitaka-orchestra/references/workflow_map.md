# Sitaka × Orchestra Multidisciplinary Workflow Map

Detailed handoff contract connecting the **12 Sitaka skills** and **8 domain-agnostic Orchestra skills** into a single end-to-end research pipeline.

## 1. End-to-End Architecture

```mermaid
flowchart TD
    Start["Raw Topic / Research Idea"] --> Track{"Research Type?"}

    Track -->|"Track 1: Empirical / Quant / Meta-Analysis"| Ideate1["Orchestra: brainstorming-research-ideas\n+ creative-thinking-for-research"]
    Track -->|"Track 2: Qualitative / Normative / Classical"| Ideate2["Orchestra: brainstorming-research-ideas\n+ creative-thinking-for-research"]

    Ideate1 --> Lit1["Sitaka: /sitaka-research (25 DBs, D00-D15)\n→ /sitaka-extract (OA PDFs + CSV/XLSX)\n→ /sitaka-gap D1 (3-Axis Gap Map)"]
    Ideate2 --> Lit2["Sitaka: /sitaka-research (25 DBs + Shamela M02)\n→ /sitaka-extract (artikel_bersih.md quotes)\n→ /sitaka-gap D1 (3-Axis Gap Map)"]

    Lit1 --> Auto["Orchestra × Sitaka: autoresearch-sitaka\n- Lock protocol.md (git commit)\n- Inner Loop: stats / econometrics / meta-analysis / sim\n- Outer Loop: findings.md (DEEPEN/BROADEN/PIVOT/CONCLUDE)\n- Figures: academic-plotting"]
    Auto --> ARA1["Orchestra ARA Layer\n- ara-research-manager (session epilogue DAG)\n- ara-rigor-reviewer (6-dim epistemic audit)"]

    Lit2 --> ARA2["Orchestra ARA Layer\n- ara-compiler (claims + evidence structure)\n- ara-rigor-reviewer (argument & scope audit)"]

    ARA1 --> Write["Sitaka Authoring & QA\n/sitaka-write (IMRaD / Essay)\n→ /sitaka-audit (DOI + PDF claim check)\n→ /sitaka-polish (EN/ID anti-AI-slop)"]
    ARA2 --> Write

    Write --> Pub["Sitaka Publishing & Export\n/sitaka-publish (SINTA/Scopus 3-Gate)\n→ /sitaka-mendeley (optional CSL)\n→ /sitaka-word (lossless A4 .docx)"]
    Pub --> Talks["Orchestra: presenting-conference-talks\n(Beamer PDF / PPTX + speaker notes)"]
```

## 2. Domain-Specific Playbooks (Outside AI/ML)

### A. Pharmacy, Clinical & Biomedical Sciences (`D09`–`D10` + `M03` SUPP.AI)
1. **Ideate:** `brainstorming-research-ideas` (Problem-First clinical bottleneck).
2. **Evidence Harvest:** `/sitaka-research` (`pubmed`, `pmc`, `europe_pmc`, `openalex`, `crossref`, `plos` + `supp_ai_lookup` for herbal/supplement–drug interactions).
3. **Full-Text & Data Table:** `/sitaka-extract` (extract sample size, study design, effect size, CI, heterogeneity into CSV/XLSX).
4. **Quantitative Loop:** `autoresearch-sitaka` (lock `protocol.md` for subgroup/sensitivity meta-analysis in Python/R; forest & funnel plots via `academic-plotting`).
5. **Rigor & Manuscript:** `ara-rigor-reviewer` → `/sitaka-write` (IMRaD + PRISMA/CONSORT alignment) → `/sitaka-audit` (flag `RETRACTED` trials!) → `/sitaka-polish` → `/sitaka-publish` → `/sitaka-word`.

### B. Economics, Business, Finance & Public Policy (`D05`–`D06` + `M01`)
1. **Ideate:** `creative-thinking-for-research` (constraint manipulation on policy/market assumptions).
2. **Evidence Harvest:** `/sitaka-research` (`openalex`, `crossref`, `doaj`, `semantic_scholar`, `google_scholar` + `M01` `REGIONAL_ID` for Indonesian context) → `/sitaka-gap` D1.
3. **Econometric / Simulation Loop:** `autoresearch-sitaka` (pre-register `protocol.md` with baseline specification + robustness checks; distinguish confirmatory main model from exploratory subgroup tests; plot coefficient & policy charts via `academic-plotting`).
4. **Provenance & Rigor:** `ara-research-manager` (log dropped specifications as dead ends to prevent p-hacking) → `ara-rigor-reviewer`.
5. **Draft & Publish:** `/sitaka-write` → `/sitaka-audit` → `/sitaka-polish` → `/sitaka-publish` (SINTA/Scopus) → `/sitaka-word` → `presenting-conference-talks`.

### C. Law, Humanities, Social Sciences & Islamic Studies (`D01`–`D05`, `D07` + `M01`/`M02`)
1. **Track 2 (Skip metric loop):** `brainstorming-research-ideas` → `/sitaka-research` (splits classical Arabic `M02` `shamela-mcp` and modern academic facets) → `/sitaka-extract` (`artikel_bersih.md` for verified verbatim quotes).
2. **Structure & Epistemic Audit:** `/sitaka-gap` D1 → `ara-compiler` (map claims to primary textual/statutory evidence) → `ara-rigor-reviewer` (check scope calibration & argument coherence).
3. **Draft, Footnotes & Export:** `/sitaka-write` → `/sitaka-audit` (checks both DOIs and Shamela `M02` page citations) → `/sitaka-polish` (`--preset akademik` EN/ID) → `/sitaka-mendeley` (Chicago/Turabian/Indonesian campus footnotes) → `/sitaka-word` (`thesis-id` or `book-arabic-rtl` preset).

## 3. Handoff Artifact Matrix

| From Skill | Artifact Passed | To Skill |
|---|---|---|
| `brainstorming-research-ideas` | Ranked problem statement & hypotheses | `/sitaka-research` |
| `/sitaka-research` | `./sitaka_output/research/*.md` (verified 6-section report) | `/sitaka-extract`, `/sitaka-gap` D1, `autoresearch-sitaka` |
| `/sitaka-extract` | `artikel_bersih.md` & provenance-verified CSV/XLSX | `autoresearch-sitaka`, `/sitaka-write`, `/sitaka-audit` |
| `/sitaka-gap` D1 | `*_gap.md` (3-Axis Gap Map & RQs) | `autoresearch-sitaka`, `/sitaka-write` |
| `autoresearch-sitaka` | `findings.md`, `experiments/`, `data/`, `figures/` | `ara-compiler`, `ara-research-manager`, `/sitaka-write` |
| `ara-rigor-reviewer` | `./ara/level2_report.json` (6-dim score & revisions) | `/sitaka-write`, `/sitaka-gap` D2 |
| `/sitaka-write` | `./sitaka_output/drafts/*.md` | `/sitaka-audit`, `/sitaka-polish` |
| `/sitaka-publish` + `/sitaka-word` | Final `.md` & `.docx` | `presenting-conference-talks` |
