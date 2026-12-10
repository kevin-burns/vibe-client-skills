# Vibe Skills porting report

Command: `skill-porter.py convert-to-webp markdown-converter readability report-builder hook-and-human --repo ./claude-skills --dest ./out/vibe-skills --report ./out/report.md --strict`
Destination: `out/vibe-skills`

Line numbers refer to the **source** files.

| skill | files copied | files skipped | ✅ mechanical | ⚠ judgement | ❌ unportable-as-is | 📄 scripts |
|---|---|---|---|---|---|---|
| convert-to-webp | 1 | 0 | 1 | 0 | 5 | 0 |
| markdown-converter | 2 | 1 | 1 | 17 | 0 | 0 |
| readability → readability-vibe | 4 | 3 | 4 | 23 | 2 | 1 |
| report-builder | 4 | 3 | 4 | 11 | 2 | 1 |
| hook-and-human | 3 | 1 | 1 | 10 | 0 | 0 |

## convert-to-webp

**✅ Translated mechanically**
- `SKILL.md` L3: frontmatter: license (MIT) moved to NOTICE.md

**⚠ Needs agent judgement (Phase 2)**
- (none)

**❌ Unportable as-is (Phase 2 substitute or drop)**
- `SKILL.md` L24: brew install: NO-IMPORT: Homebrew install path does not exist in the Vibe sandbox
- `SKILL.md` L25: sips: NO-IMPORT: macOS-only binary (Apple sips)
- `SKILL.md` L37: sips: NO-IMPORT: macOS-only binary (Apple sips)
- `SKILL.md` L44: brew install: NO-IMPORT: Homebrew install path does not exist in the Vibe sandbox
- `SKILL.md` L45: sips: NO-IMPORT: macOS-only binary (Apple sips)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `SKILL.md`
Files skipped: (none)

## markdown-converter

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) moved to NOTICE.md

**⚠ Needs agent judgement (Phase 2)**
- `SKILL.md` L10: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L17: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L21: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L26: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L27: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L38: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L41: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L42: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L45: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L82: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L85: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L88: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L91: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L94: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L102: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L115: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `references/python-api.md` L8: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3

**❌ Unportable as-is (Phase 2 substitute or drop)**
- (none)

**📄 Scripts needing sandbox conversion (contract note)**
- (none)

Files copied: `SKILL.md`, `references/python-api.md`
Files skipped: `evals/evals.json`

## readability → `readability-vibe` (renamed, Vibe collision)

**✅ Translated mechanically**
- `README.md` L19: path: $HOME/.claude/skills/readability -> vibe-skills/readability-vibe
- `README.md` L19: uv contract: `uv run "$SCRIPT.py"` seeded with `python3` (script flagged for sandbox conversion review)
- `SKILL.md` L41: path: $HOME/.claude/skills/readability -> vibe-skills/readability-vibe
- `SKILL.md` L41: uv contract: `uv run "$SCRIPT.py"` seeded with `python3` (script flagged for sandbox conversion review)

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L12: subagent: Claude subagent mechanics; rewrite for Vibe (fresh conversation, not a fork)
- `README.md` L18: uv resolution shim (command -v uv / fallback paths) is host-specific; drop it and call python3 directly in Phase 2
- `README.md` L28: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `README.md` L50: uv-run invocation without a seedable skill-script path; Phase 2: replace with a python3 module invocation
- `SKILL.md` L22: check.sh: host repo pipeline script; port it too or drop the reference
- `SKILL.md` L40: uv resolution shim (command -v uv / fallback paths) is host-specific; drop it and call python3 directly in Phase 2
- `SKILL.md` L44: readability: self-reference to pre-rename name; now `readability-vibe`
- `SKILL.md` L48: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L71: subagent: Claude subagent mechanics; rewrite for Vibe (fresh conversation, not a fork)
- `SKILL.md` L75: general-purpose: Claude subagent mechanics; rewrite for Vibe (fresh conversation, not a fork)
- `SKILL.md` L76: sonnet: Claude model name; drop or genericise for Vibe
- `SKILL.md` L99: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L132: subagent: Claude subagent mechanics; rewrite for Vibe (fresh conversation, not a fork)
- `SKILL.md` L140: check.sh: host repo pipeline script; port it too or drop the reference
- `SKILL.md` L141: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L143: ghost-publish: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L146: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `SKILL.md` L156: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/evidence.md` L89: subagent: Claude subagent mechanics; rewrite for Vibe (fresh conversation, not a fork)
- `references/evidence.md` L89: sonnet: Claude model name; drop or genericise for Vibe
- `references/evidence.md` L95: check.sh: host repo pipeline script; port it too or drop the reference
- `references/evidence.md` L96: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing
- `references/evidence.md` L126: clear-and-human: references sibling skill from the source repo; port it too or adjust the phrasing

**❌ Unportable as-is (Phase 2 substitute or drop)**
- `README.md` L18: opt/homebrew: NO-IMPORT: Homebrew install path does not exist in the Vibe sandbox
- `SKILL.md` L40: opt/homebrew: NO-IMPORT: Homebrew install path does not exist in the Vibe sandbox

**📄 Scripts needing sandbox conversion (contract note)**
- `readability-vibe/scripts/cohesion_report.py` — reads argv paths (--json, --terms, --top); stdout only; stdlib only, runs under plain python3

Files copied: `README.md`, `SKILL.md`, `references/evidence.md`, `scripts/cohesion_report.py`
Files skipped: `.pytest_cache/lastfailed`, `evals/evals.json`, `tests/test_cohesion_report.py`

## report-builder

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) moved to NOTICE.md
- `SKILL.md` L30: path: ~/.claude/skills/report-builder -> vibe-skills/report-builder
- `SKILL.md` L40: path: $HOME/.claude/skills/report-builder -> vibe-skills/report-builder
- `SKILL.md` L40: uv contract: `uv run "$SCRIPT.py"` seeded with `python3` (script flagged for sandbox conversion review)

**⚠ Needs agent judgement (Phase 2)**
- `README.md` L80: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `README.md` L91: uv-run invocation without a seedable skill-script path; Phase 2: replace with a python3 module invocation
- `SKILL.md` L32: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L37: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L38: uv/uvx provisioning is unavailable in the Vibe sandbox; Phase 2: install once (pip) and call the module with python3
- `SKILL.md` L39: uv resolution shim (command -v uv / fallback paths) is host-specific; drop it and call python3 directly in Phase 2
- `SKILL.md` L114: c7search: sibling tool (repo skill) not necessarily present in Vibe; adjust reference
- `SKILL.md` L115: c7search: sibling tool (repo skill) not necessarily present in Vibe; adjust reference
- `SKILL.md` L116: c7search: sibling tool (repo skill) not necessarily present in Vibe; adjust reference
- `SKILL.md` L120: fact-verifier: named Claude agent; no equivalent in Vibe, drop or rephrase
- `SKILL.md` L126: uv-run invocation without a seedable skill-script path; Phase 2: replace with a python3 module invocation

**❌ Unportable as-is (Phase 2 substitute or drop)**
- `SKILL.md` L38: Homebrew: NO-IMPORT: Homebrew install path does not exist in the Vibe sandbox
- `SKILL.md` L39: opt/homebrew: NO-IMPORT: Homebrew install path does not exist in the Vibe sandbox

**📄 Scripts needing sandbox conversion (contract note)**
- `report-builder/scripts/render.py` — reads argv paths (--data, --out, --template, --title); writes argv-specified files; PEP 723 inline deps: jinja2>=3.1 — sandbox: pip install them, run with python3

Files copied: `README.md`, `SKILL.md`, `assets/report-template.html.j2`, `scripts/render.py`
Files skipped: `evals/evals.json`, `evals/fixtures/spend.json`, `evals/grade.py`

## hook-and-human

**✅ Translated mechanically**
- `SKILL.md` L4: frontmatter: license (MIT) moved to NOTICE.md

**⚠ Needs agent judgement (Phase 2)**
- `SKILL.md` L5: frontmatter: allowed-tools (Read, Write, Edit, Grep, Glob, AskUserQuestion) dropped; Vibe chooses its own tools — check the skill still makes sense without the gating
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


**--strict FAILED**: 61 judgement item(s), 9 unportable item(s) remain.