# Vibe Skills porting report

Command: `skill-porter.py convert-to-webp hook-and-human markdown-converter readability report-builder --force --report report-pilot-code.md`
Target: Vibe Code
Destination: `/Users/kevinburns/Developer/vibe-skills`

Line numbers refer to the **source** files.

| skill | files copied | files skipped | ✅ mechanical | ⚠ judgement | ❌ unportable-as-is | 📄 scripts |
|---|---|---|---|---|---|---|
| convert-to-webp | 1 | 0 | 1 | 0 | 0 | 0 |
| hook-and-human | 3 | 1 | 1 | 10 | 0 | 0 |
| markdown-converter | 2 | 1 | 1 | 0 | 0 | 0 |
| readability | 4 | 2 | 2 | 14 | 0 | 1 |
| report-builder | 4 | 4 | 3 | 4 | 0 | 1 |

## convert-to-webp

**✅ Translated mechanically**
- `SKILL.md` L3: frontmatter: license (MIT) kept, also in NOTICE.md

**⚠ Needs agent judgement (Phase 2)**
- (none)

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `SKILL.md`
Files skipped: (none)

## hook-and-human

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md

**⚠ Needs agent judgement (Phase 2)**
- `SKILL.md` L5: frontmatter: allowed-tools (Read, Write, Edit, Grep, Glob, AskUserQuestion) kept; Vibe reads it but does not enforce it, and Claude tool names mean nothing to Vibe — map or drop
- `SKILL.md` L11: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L13: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L25: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L35: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L37: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L68: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L70: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L74: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/channels-marketing.md` L28: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `SKILL.md`, `references/channels-marketing.md`, `references/frameworks.md`
Files skipped: `evals.json`

## markdown-converter

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md

**⚠ Needs agent judgement (Phase 2)**
- (none)

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `SKILL.md`, `references/python-api.md`
Files skipped: `evals/evals.json`

## readability

**✅ Translated mechanically**
- `README.md` L19: path: $HOME/.claude/skills/readability -> ~/.vibe/plugins/vibe-skills/skills/readability
- `SKILL.md` L41: path: $HOME/.claude/skills/readability -> ~/.vibe/plugins/vibe-skills/skills/readability

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L28: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L22: check.sh: host repo pipeline script; port it too or drop the reference
- `SKILL.md` L75: general-purpose: Claude agent type; Vibe Code spawns a generic subagent or a custom one
- `SKILL.md` L76: sonnet: Claude model name; drop or genericise for Vibe
- `SKILL.md` L99: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L140: check.sh: host repo pipeline script; port it too or drop the reference
- `SKILL.md` L141: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L143: ghost-publish: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L146: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L156: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/evidence.md` L89: sonnet: Claude model name; drop or genericise for Vibe
- `references/evidence.md` L95: check.sh: host repo pipeline script; port it too or drop the reference
- `references/evidence.md` L96: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/evidence.md` L126: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `readability/scripts/cohesion_report.py` — reads argv paths (--json, --terms, --top); stdout only; stdlib only, runs under plain python3

Files copied: `README.md`, `SKILL.md`, `references/evidence.md`, `scripts/cohesion_report.py`
Files skipped: `evals/evals.json`, `tests/test_cohesion_report.py`

## report-builder

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) kept, also in NOTICE.md
- `SKILL.md` L30: path: ~/.claude/skills/report-builder -> ~/.vibe/plugins/vibe-skills/skills/report-builder
- `SKILL.md` L40: path: $HOME/.claude/skills/report-builder -> ~/.vibe/plugins/vibe-skills/skills/report-builder

**⚠ Needs agent judgement (Phase 2)**
- `SKILL.md` L114: c7search: sibling skill not ported to vibe-skills; adjust reference
- `SKILL.md` L115: c7search: sibling skill not ported to vibe-skills; adjust reference
- `SKILL.md` L116: c7search: sibling skill not ported to vibe-skills; adjust reference
- `SKILL.md` L120: fact-verifier: named Claude agent; no equivalent in Vibe, drop or rephrase

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- `report-builder/scripts/render.py` — reads argv paths (--data, --out, --template, --title); writes argv-specified files; PEP 723 inline deps: jinja2>=3.1 — sandbox: pip install them, run with python3

Files copied: `README.md`, `SKILL.md`, `assets/report-template.html.j2`, `scripts/render.py`
Files skipped: `evals/evals.json`, `evals/fixtures/spend.json`, `evals/fixtures/tests.csv`, `evals/grade.py`


**--strict FAILED**: 28 judgement item(s), 0 unportable item(s) remain.