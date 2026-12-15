<div align="center">

<img src="assets/banner.png" alt="Lumi — Your Personal Learning & Study Skill" width="100%" />

<h1>Lumi — Personal Learning & Study Agent</h1>

<p>A source-grounded AI Agent Skill built for students and developers to turn textbooks, notes, and lectures into interactive tutoring, flashcards, quizzes, study plans, and verified study materials.</p>

<p><strong>English</strong> · <a href="README.fa.md">فارسی</a> · <a href="README.ar.md">العربية</a></p>

![Version](https://img.shields.io/badge/version-v1.1.0-00A8FF?style=for-the-badge)
![Agent Skills](https://img.shields.io/badge/Agent_Skills-Compatible-0EA5E9?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-00A8FF?style=for-the-badge&logo=python&logoColor=white)
![Commands](https://img.shields.io/badge/Commands-18_%2Flumi--*-0EA5E9?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-00A8FF?style=for-the-badge)

<p>
  <a href="#why-lumi">Why Lumi</a> ·
  <a href="#features">Features</a> ·
  <a href="#commands">Commands</a> ·
  <a href="#quick-start">Quick Start</a> ·
  <a href="#scripts--capabilities">Scripts &amp; Capabilities</a> ·
  <a href="#project-structure">Project Structure</a> ·
  <a href="#contributing">Contributing</a> ·
  <a href="#license">License</a>
</p>

</div>

---

## Why Lumi

Most AI assistants rush to give you an answer. **Lumi is built to help you actually learn.**

Packaged as a standalone [Agent Skill](https://agentskills.io/) at [SKILL.md](./SKILL.md), Lumi follows three core principles:

- **Learning over answering**: Guides you through Socratic questions, progressive hints, and spaced repetition instead of dumping spoilers.
- **Source grounding**: Every claim is tied to your actual study materials (`SOURCE_SUPPORTED`, `DERIVED`, `SUPPLEMENTARY`, `UNVERIFIED`, or `UNCERTAIN`)—never fabricated citations or invented page numbers.
- **Accuracy over completeness**: If a page is scanned, blurry, or unreadable, Lumi reports its exact location and extraction status rather than guessing what it says.

---

## Features

- **Interactive Tutoring & Adaptive Study**
  - Socratic study sessions (`/lumi-learn`) and multi-angle concept explanations (`/lumi-explain` — simple, technical, analogy, or worked example).
  - Step-by-step problem solving (`/lumi-practice`) with progressive hints and persistent progress tracking (`/lumi-progress`).
  - Personalized study schedules (`/lumi-plan`), exam readiness checks (`/lumi-exam`), and SM-2-style spaced-repetition reviews (`/lumi-review`).

- **Source-Grounded Study Materials & Translation**
  - Page-by-page source extraction and inspection (`/lumi-analyze`) before generating any study output.
  - Multi-depth summaries (`/lumi-summary`), combined multi-source notes (`/lumi-notes`), and full textbooks, workbooks, or revision guides (`/lumi-create`).
  - Educational translation (`/lumi-translate`) with first-class **Persian RTL typography** and HTML/PDF/DOCX export support.

- **Active Recall, Quizzes & Visuals**
  - Anki-ready flashcards (`/lumi-cards`) exported to `.tsv`, `.csv`, `.txt`, `.json`, or `.apkg`.
  - Diagnostic quizzes and assessments (`/lumi-quiz`) to pinpoint weak topics.
  - Validated SVG concept maps and diagrams (`/lumi-map`) checked for dimensions and clean XML structure.

- **Coverage Audits & Transparent Reporting**
  - Deterministic segment-level coverage auditing (`/lumi-audit`) classifying every source section as `FULLY_COVERED`, `PARTIALLY_COVERED`, `OMITTED`, or `UNREADABLE`.
  - Structured generation reports (`/lumi-report` → `generation-report.md`) documenting what was covered, skipped, or verified.

---

## Commands

All **18 commands** are implemented and routed from [SKILL.md](./SKILL.md):

### Learning & Tutoring

| Command | Purpose | Guide |
|---|---|---|
| `/lumi-help` | Show available commands, usage, and active environment capabilities | [commands/help.md](./commands/help.md) |
| `/lumi-learn` | Start an interactive, adaptive learning session | [commands/learn.md](./commands/learn.md) |
| `/lumi-explain` | Explain difficult concepts (simple, technical, analogy, worked example) | [commands/explain.md](./commands/explain.md) |
| `/lumi-practice` | Interactive problem solving with progressive hints | [commands/practice.md](./commands/practice.md) |
| `/lumi-plan` | Create personalized, adjustable study plans | [commands/plan.md](./commands/plan.md) |
| `/lumi-exam` | Prepare for exams and estimate readiness | [commands/exam.md](./commands/exam.md) |
| `/lumi-progress` | Review persistent progress and mastery estimates | [commands/progress.md](./commands/progress.md) |
| `/lumi-review` | Conduct spaced-repetition review sessions | [commands/review.md](./commands/review.md) |

### Study Materials, Recall & Verification

| Command | Purpose | Guide |
|---|---|---|
| `/lumi-analyze` | Inspect and extract educational sources with page-level status | [commands/analyze.md](./commands/analyze.md) |
| `/lumi-summary` | Generate multi-depth, source-grounded summaries | [commands/summary.md](./commands/summary.md) |
| `/lumi-notes` | Combine and organize multi-source study notes | [commands/notes.md](./commands/notes.md) |
| `/lumi-create` | Generate textbooks, revision notes, workbooks, and study guides | [commands/create.md](./commands/create.md) |
| `/lumi-translate` | Translate educational content (with first-class Persian RTL) | [commands/translate.md](./commands/translate.md) |
| `/lumi-cards` | Generate active-recall flashcards and Anki decks | [commands/cards.md](./commands/cards.md) |
| `/lumi-quiz` | Generate diagnostic quizzes and assessments | [commands/quiz.md](./commands/quiz.md) |
| `/lumi-map` | Generate and validate SVG concept maps and diagrams | [commands/map.md](./commands/map.md) |
| `/lumi-audit` | Audit source coverage and claim grounding | [commands/audit.md](./commands/audit.md) |
| `/lumi-report` | Generate a structured `generation-report.md` | [commands/report.md](./commands/report.md) |

---

## Quick Start

### 1. Prerequisites

- **Python 3.10+** (all core runtime and validation scripts use the Python standard library)

### 2. Install as an Agent Skill

The repository root **is** the Skill package (`SKILL.md` at root).

- **Skills CLI (Recommended — Claude Code, Cursor, Antigravity, Gemini CLI & more)**:
  ```bash
  npx skills add itsnyxdev/lumi-skill
  ```
- **Antigravity (Local Clone)**: Discovered automatically via `.agents/skills/lumi -> ../..` when you open this repository.
- **Manual Symlink / Copy**: Symlink or copy this repository root into your platform's skills directory:
  ```bash
  # Example: symlink for Claude Code or Gemini CLI
  ln -s /path/to/lumi-skill ~/.claude/skills/lumi
  # or
  ln -s /path/to/lumi-skill ~/.gemini/skills/lumi
  ```

### 3. Start Studying

Once Lumi is loaded in your AI coding or study assistant, try any `/lumi-*` command:

```text
/lumi-help
/lumi-analyze ./notes/lecture-01.pdf
/lumi-learn "Eigenvalues and Eigenvectors"
/lumi-cards ./chapters/chapter-03.md
```

### 4. Verify Your Setup

Run the built-in skill validator and test suite:

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

---

## Scripts & Capabilities

Lumi includes deterministic Python utilities in `scripts/` so extraction, exports, spaced repetition, and audits don't rely on guesswork:

| Script | Purpose | Example |
|---|---|---|
| `scripts/validate_skill.py` | Validate `SKILL.md` frontmatter and Agent Skills root structure | `python3 scripts/validate_skill.py` |
| `scripts/extract_source.py` | Extract `.md`, `.txt`, `.html`, `.pdf`, `.docx`, or `.pptx` with page-level status | `python3 scripts/extract_source.py --check-capabilities` |
| `scripts/export_document.py` | Export study guides to `.md`, RTL/LTR `.html`, `.pdf`, or `.docx` | `python3 scripts/export_document.py --check-capabilities` |
| `scripts/generate_anki.py` | Export flashcards to `.tsv`, `.csv`, `.txt`, `.json`, or `.apkg` | `python3 scripts/generate_anki.py --check-capabilities` |
| `scripts/validate_svg.py` | Validate SVG concept maps for XML validity and dimensions | `python3 scripts/validate_svg.py diagram.svg` |
| `scripts/learning_state.py` | Manage `.lumi-state.json` mastery, misconceptions, and SM-2 reviews | `python3 scripts/learning_state.py --help` |
| `scripts/audit_coverage.py` | Run deterministic segment-level source coverage audits | `python3 scripts/audit_coverage.py --help` |
| `scripts/generate_report.py` | Build structured `generation-report.md` summaries | `python3 scripts/generate_report.py --help` |

<details>
<summary>Capability Matrix &amp; Optional Enhancers (Probed at Runtime)</summary>

Lumi works out of the box with Python's standard library and automatically probes optional packages when available:

| Capability | Built-in (Stdlib) | Optional Enhancers (Probed at Runtime) |
|---|---|---|
| Input extraction | `.md`, `.txt`, `.html` | `.pdf` (`pymupdf` / `pdfplumber` / `pypdf`), `.docx` (`python-docx`), `.pptx` (`python-pptx`) |
| Document export | `.md`, RTL/LTR `.html` | `.pdf` (`weasyprint`), `.docx` (`python-docx`) |
| Flashcard / Anki export | `.tsv`, `.csv`, `.txt`, `.json` | `.apkg` (`genanki`) |
| Diagrams & validation | SVG XML & dimension validation | — |
| Learning state | JSON persistence (`.lumi-state.json`), SM-2-style spaced repetition | — |

Probe your active environment anytime:

```bash
python3 scripts/extract_source.py --check-capabilities
python3 scripts/export_document.py --check-capabilities
python3 scripts/generate_anki.py --check-capabilities
```

</details>

---

## Project Structure

```text
lumi-skill/
├── SKILL.md                  # Agent Skills entrypoint and /lumi-* command router
├── README.md                 # Project overview, quick start, and reference
├── README.fa.md              # Persian README (فارسی)
├── README.ar.md              # Arabic README (العربية)
├── CHANGELOG.md              # Release history (Keep a Changelog)
├── CONTRIBUTING.md           # Contribution rules and commit format
├── LICENSE                   # MIT License
├── assets/                   # Visual assets (banner.png)
├── commands/                 # Command guides for all 18 /lumi-* commands
├── workflows/                # Modular workflows (learning, analysis, audit, export, etc.)
├── references/               # Grounding rules, educational methods, RTL, Anki & SVG specs
├── scripts/                  # Stdlib-first Python CLI utilities and validators
├── tests/                    # Automated unit & end-to-end test suites (v0.1.0–v1.1.0)
├── .github/workflows/        # Release automation (lumi-skill.skill packaging)
└── .agents/skills/lumi       # Symlink to repository root for Antigravity discovery
```

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](./CONTRIBUTING.md) before opening a pull request:

- **Architecture Rule**: Keep `SKILL.md` at the repository root—never duplicate it into `.agents/skills/lumi/`.
- **Validation Before Merging**:
  ```bash
  python3 scripts/validate_skill.py
  python3 -m unittest discover -s tests -v
  ```

---

## License

This project is licensed under the **MIT License** — see [LICENSE](./LICENSE) for details.
