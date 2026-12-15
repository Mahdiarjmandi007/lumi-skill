# Contributing to Lumi Skill

## Architecture Rule
The repository root **is** the Skill package (`SKILL.md` at root). Never create a nested `lumi/` Skill directory or duplicate `SKILL.md` into `.agents/skills/lumi/`.

## Branching & Conventional Commits
- `main`: Stable, validated releases.
- Feature/fix branches: `feat/<desc>`, `fix/<desc>`, `docs/<desc>`, `test/<desc>`, `chore/<desc>`, `release/vX.Y.Z`.
- Commits MUST use `<type>(<scope>): <short description>` followed by a blank line and a descriptive body explaining purpose, decisions, and validation.

## Validation Before Merging
```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```
