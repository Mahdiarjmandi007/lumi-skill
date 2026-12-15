# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] - 2026-12-15

### Added
- **Pure-stdlib Skill Validation**: `scripts/validate_skill.py` now parses `SKILL.md` frontmatter without requiring `PyYAML` and validates relative links across `README.md`, `README.fa.md`, `README.ar.md`, and `CONTRIBUTING.md`.
- **Expanded Source Extraction**: `scripts/extract_source.py` now supports `.docx` (`python-docx`), `.pptx` (`python-pptx`), and `pdfplumber` fallback for `.pdf`.
- **Richer Document Export**: `scripts/export_document.py` now converts bold, italic, links, ordered lists, blockquotes, and GFM tables to HTML, and sets `<w:bidi/>` on RTL `.docx` paragraphs.
- **Coverage-Linked Reports**: `scripts/generate_report.py` accepts `--audit` to embed measured `audit_coverage.py` results directly into Section 10 of `generation-report.md`.
- **GitHub Actions CI**: Added `.github/workflows/ci.yml` to run `validate_skill.py` and the full `unittest` suite on `main` pushes and pull requests.
- **Regression Test Suite**: Added `tests/test_improvements.py` (47 total tests across `tests/`).

### Changed
- **Self-Contained Repository**: Removed `LUMI.md` references across `SKILL.md`, `README*.md`, `commands/`, `workflows/`, `references/`, and `CHANGELOG.md`.
- **RTL & Multi-Language Support**: `scripts/generate_anki.py` now escapes HTML safely, isolates inline code spans as LTR, and supports per-card/deck `lang` attributes (e.g., `ar`, `fa`).
- **Cross-Language & Persian Audit**: `scripts/audit_coverage.py` preserves Persian ZWNJ (`U+200C`) in word tokenization and flags cross-script translations with `cross_language_warning` (`NEEDS_REVIEW` instead of false `OMITTED`).

### Fixed
- `scripts/extract_source.py`: Prevented `#` comments inside fenced code blocks from splitting Markdown segments.
- `scripts/validate_svg.py`: Enforced required `xmlns="http://www.w3.org/2000/svg"` on `<svg>` root elements.
- `scripts/learning_state.py`: Added gentle ease adjustment for `Hard` (`rating=2`) reviews and clean error exit (`1`) when state files are missing.

### Removed
- Removed GitHub Spec Kit (`.specify/`, `specs/`, `.agents/skills/speckit-*`) and related workflow/packaging exclusions from `.github/workflows/release.yml` and `tests/test_v1_0_0.py`.

## [1.0.0] - 2026-12-10

### Added
- Support and documentation for one-command installation via `npx skills add itsnyxdev/lumi-skill` across `README.md`, `README.fa.md`, and `README.ar.md`.
- GitHub Actions release workflow (`.github/workflows/release.yml`) that packages project files into `lumi-skill.zip` (excluding `/.specify`, `/.agents`, `/specs`, `/tests`, and `.git`), renames it to `lumi-skill.skill`, and attaches it to published GitHub Releases.
- Spec Kit artifacts (`specs/007-release-distribution/{spec,plan,research,quickstart,tasks}.md`) and automated verification tests (`tests/test_v1_0_0.py`).

### Changed
- Updated `SKILL.md` (`metadata.version: "1.0.0"`) and version badges across all supported READMEs to `v1.0.0`.

## [0.9.0] - 2026-12-10

### Added
- Arabic README (`README.ar.md`) authored with natural Modern Standard Arabic and RTL best practices (`ux-writing-arabic`, `arabic-writing`, `arabic-rtl-fixer-ai-skill`), following the `readme-generator` layout and `#00A8FF` / `#0EA5E9` visual identity.

### Changed
- Added bidirectional language switcher links (`English · فارسی · العربية`), `README.ar.md` project structure entries, and `v0.9.0` version badges in `README.md` and `README.fa.md`.

## [0.8.0] - 2026-12-10

### Added
- Persian README (`README.fa.md`) following the `readme-generator` layout and `#00A8FF` / `#0EA5E9` visual identity.

### Changed
- Added bidirectional language switcher links (`English · فارسی`) and `README.fa.md` entry to `README.md`.

## [0.7.0] - 2026-12-10

### Added
- Visual banner asset: `assets/banner.png`.

### Changed
- Redesigned `README.md` with a centered hero header, `#00A8FF` / `#0EA5E9` badges, student- and developer-friendly feature overview, grouped `/lumi-*` command tables, quick-start guide, scripts & capabilities matrix, and project structure tree.

## [0.6.0] - 2026-12-10

### Added
- Script: `scripts/audit_coverage.py` for deterministic segment-level coverage auditing (`FULLY_COVERED`, `PARTIALLY_COVERED`, `OMITTED`, `UNREADABLE`).
- Updated `workflows/quality-audit.md` and `commands/audit.md` to integrate `audit_coverage.py`.
- Updated `README.md` with full capability & platform compatibility matrix.
- Spec Kit artifacts: `specs/006-quality-integration/{spec,plan,tasks}.md`.
- End-to-end test suite: `tests/test_v0_6_0.py` (5 new tests; 34 total).

## [0.5.0] - 2026-12-10

### Added
- Phase 5 commands: `/lumi-plan`, `/lumi-exam`, `/lumi-progress`, `/lumi-review` (all 18 core commands now implemented).
- Workflows: `workflows/adaptive-learning.md`, `workflows/study-planning.md`, `workflows/progress-tracking.md`.
- Script: `scripts/learning_state.py` (JSON session persistence, evidence-based mastery estimates, misconception tracking, and spaced-repetition scheduling).
- Spec Kit artifacts: `specs/005-adaptive-learning/{spec,plan,tasks}.md`.
- Test suite: `tests/test_v0_5_0.py` (4 new tests; 29 total).

## [0.4.0] - 2026-12-10

### Added
- Phase 4 commands: `/lumi-cards`, `/lumi-quiz`, `/lumi-practice`, `/lumi-map`.
- Workflows: `workflows/flashcard-generation.md`, `workflows/assessment.md`, `workflows/visual-generation.md`.
- References: `references/anki-format.md`, `references/svg-guidelines.md`.
- Scripts: `scripts/generate_anki.py` (`.tsv`/`.csv`/`.txt`/`.json` + duplicate detection + RTL + probed `genanki` `.apkg`) and `scripts/validate_svg.py`.
- Spec Kit artifacts: `specs/004-active-learning/{spec,plan,tasks}.md`.
- Test suite: `tests/test_v0_4_0.py` (7 new tests; 25 total).

## [0.3.0] - 2026-12-10

### Added
- Phase 3 commands: `/lumi-learn` and `/lumi-explain`.
- Workflow: `workflows/interactive-learning.md` (Source-Based, Model-Based, Hybrid modes, diagnostic, one-lesson-at-a-time loop, misconception detection, learner controls).
- Reference: `references/educational-methods.md` (all 10 teaching methodologies).
- Spec Kit artifacts: `specs/003-interactive-learning/{spec,plan,tasks}.md`.
- Test suite: `tests/test_v0_3_0.py` (4 new tests; 18 total).

## [0.2.0] - 2026-12-10

### Added
- Phase 2 commands: `/lumi-create`, `/lumi-summary`, `/lumi-translate`, `/lumi-notes`.
- Workflows: `workflows/content-generation.md`, `workflows/translation.md`.
- Reference: `references/persian-typography.md` (RTL, ZWNJ, mixed-script bidi rules, open-source font guidance).
- Exporter: `scripts/export_document.py` (Markdown, RTL-aware HTML, runtime-probed PDF/DOCX).
- Spec Kit artifacts: `specs/002-educational-content/{spec,plan,tasks}.md`.
- Test suite: `tests/test_v0_2_0.py` (6 new tests; 14 total).

## [0.1.0] - 2026-12-10

### Added
- Repository-root Agent Skill structure (`SKILL.md` compliant with `agentskills.io`).
- Antigravity discovery symlink (`.agents/skills/lumi -> ../..`).
- GitHub Spec Kit constitution (`.specify/memory/constitution.md`) and `001-core-infrastructure` spec/plan/tasks.
- Phase 1 commands: `/lumi-help`, `/lumi-analyze`, `/lumi-audit`, `/lumi-report`.
- Core references (`source-grounding.md`, `quality-standards.md`, `document-formats.md`) and workflows (`source-analysis.md`, `quality-audit.md`).
- Deterministic stdlib-first scripts: `validate_skill.py`, `extract_source.py`, `generate_report.py`.
- Unit and integration test suite (`tests/test_v0_1_0.py`).
- Project documentation: `README.md`, `LICENSE`, `CONTRIBUTING.md`, `.gitignore`.
