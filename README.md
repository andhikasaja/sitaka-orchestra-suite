# Sitaka × Orchestra — Multidisciplinary Research Suite (21 Curated Skills)

Bundel kurasi yang menggabungkan **Sitaka Academic Research Suite (12 skill)** dengan **8 skill lintas disiplin dari Orchestra Research (`AI-Research-SKILLs`)** plus **1 router jembatan (`sitaka-orchestra`)** — tanpa membawa ~88 skill khusus ML/GPU/CUDA agar konteks AI agent tetap tajam untuk riset di **segala bidang ilmu** (farmasi, kesehatan, ekonomi, kebijakan publik, hukum, pendidikan, ilmu sosial, humaniora, studi Islam/klasik, hingga teknik & STEM).

## Isi 21 Skill dalam Bundel Ini

### 1. Master Bridge Router (1 skill)
- [`skills/sitaka-orchestra/`](skills/sitaka-orchestra/SKILL.md) — Router pusat yang membagi riset ke **Track 1 (Empiris / Kuantitatif / Eksperimental / Meta-Analisis)** dan **Track 2 (Kualitatif / Normatif / Pustaka / Klasik)**, menetapkan 1 *owner skill* per tahap (*zero overlap*), serta menyelaraskan aturan *Zero-Hallucination* Sitaka dengan *Protocol Lock* & *ARA* Orchestra.

### 2. Lapisan Ideasi, Eksperimen, Provenansi & Visual dari Orchestra (8 skill)
1. [`skills/brainstorming-research-ideas/`](skills/brainstorming-research-ideas/SKILL.md) — 10 lensa ideasi terstruktur (telah diarahkan ke `/sitaka-research` untuk survei literatur).
2. [`skills/creative-thinking-for-research/`](skills/creative-thinking-for-research/SKILL.md) — Kerangka kognitif (*bisociation*, *structure-mapping*, *constraint manipulation*).
3. [`skills/autoresearch-sitaka/`](skills/autoresearch-sitaka/SKILL.md) — Adaptasi *Two-Loop Autoresearch* untuk riset empiris/kuantitatif lintas disiplin (literatur & penulisan diarahkan 100% ke Sitaka, mempertahankan *protocol-lock git commit*, `CONFIRMATORY` vs `EXPLORATORY`, dan `findings.md`).
4. [`skills/ara-compiler/`](skills/ara-compiler/SKILL.md) — Mengompilasi PDF/catatan/kode menjadi artefak terstruktur `./ara/`.
5. [`skills/ara-research-manager/`](skills/ara-research-manager/SKILL.md) — *Post-session epilogue* pencatat keputusan, eksperimen, *dead ends* (`exploration_tree.yaml`), dan tag provenansi (`user` vs `ai-executed`).
6. [`skills/ara-rigor-reviewer/`](skills/ara-rigor-reviewer/SKILL.md) — Audit epistemik semantik 6 dimensi (*evidence relevance, falsifiability, scope calibration, argument coherence, exploration integrity, methodological rigor*).
7. [`skills/academic-plotting/`](skills/academic-plotting/SKILL.md) — Grafik data publikasi (`matplotlib`/`seaborn`) & diagram alur konseptual.
8. [`skills/presenting-conference-talks/`](skills/presenting-conference-talks/SKILL.md) — Pembuatan slide presentasi seminar/sidang/konferensi (Beamer PDF & PPTX + *speaker notes*).

### 3. Lapisan Literatur 25-Database, Audit & Publikasi dari Sitaka (12 skill)
- `sitaka` (router), `sitaka-research` (A), `sitaka-cite` (B), `sitaka-doi` (C), `sitaka-gap` (D), `sitaka-write` (E), `sitaka-polish` (F), `sitaka-publish` (G), `sitaka-word` (H), `sitaka-audit` (I), `sitaka-extract` (J), `sitaka-mendeley` (K).

## Cara Instalasi & Pemakaian

### 1. Pasang Backend Sitaka (25 Database & MCP)
Pastikan mesin CLI/MCP Sitaka sudah terpasang (cukup 1 email untuk membuka 18/25 database gratis):
```bash
uv tool install https://github.com/triwifarma-commits/sitaka-academic-research-suite/archive/refs/tags/v1.3.1.zip
sitaka-research setup
```

### 2. Sinkronkan Skill Gabungan ke Platform AI Anda
Gunakan [`install-bridge.sh`](install-bridge.sh) (mendukung `--dry-run` dan backup otomatis `*.bak.<timestamp>`):
```bash
# Preview dulu (hanya 9 skill bridge + Orchestra jika Sitaka sudah terpasang lewat sitaka-research setup)
./install-bridge.sh --platform antigravity --bridge-only --dry-run

# Pasang 9 skill bridge + Orchestra ke Antigravity
./install-bridge.sh --platform antigravity --bridge-only

# Atau pasang sekaligus semua 21 skill ke platform pilihan (antigravity | claude | codex | cursor | agents)
./install-bridge.sh --platform claude --all
```

### 3. Pasang `AGENTS.md` ke Folder Proyek Riset Anda
Salin [`AGENTS.md`](AGENTS.md) ke root folder proyek riset Anda agar agent otomatis memakai struktur direktori terpadu (`./sitaka_output/`, `./experiments/`, `./data/`, `./figures/`, `./ara/`, `./slides/`) dan mematuhi seluruh kontrak kualitas.

## Worked End-to-End Showcase (`examples/grounded-loop-llm-research/`)
Lihat contoh hasil lengkap pipeline **Sitaka × Orchestra** pada riset *"From Next-Token Fluency to Verified Reliability (GROUNDED-LOOP Framework)"* di [`examples/grounded-loop-llm-research/`](examples/grounded-loop-llm-research/):
- 20 studi primer terverifikasi live (0 retraksi) + 6-Section Master Report & 3-Axis Gap Map
- 2 eksperimen Track 1 ter-preregistrasi (`H1` & `H2`) + 4 grafik 300 DPI + auditor anti-slop deterministik (`src/slop_auditor.py`)
- Artefak ARA (`ara/`) + review epistemik 6 dimensi (`4.67 / 5.00`)
- 3 naskah (IMRaD Paper, Practitioner & Technical Playbook, Quick-Start Guide) dalam Markdown & `.docx` lolos strict gate (`diff = 0`) + deck presentasi 15 slide (`.pptx` & Beamer `.tex`).

## Lisensi & Atribusi
Lihat [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). Kedua proyek sumber berlisensi **MIT**.
