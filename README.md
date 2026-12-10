# vibe-skills

The Vibe port of [claude-skills](../claude-skills) — the same MIT-licensed skills,
staged for Mistral Vibe instead of Claude Code. Each skill is a self-contained
directory with a `SKILL.md`; some bundle scripts or reference files.

Skills are never called by name: they trigger when the request matches the
`description` in their frontmatter. To use them in Vibe, import a skill
account-side (Context > Skills, or in-chat via skill-creator) pointing at its
`SKILL.md` content — the porter only stages this repo; it cannot push imports.

## Porting workflow

`skill-porter.py` (stdlib-only, mirrors the `yt_transcribe` shape) stages
Claude skills into this repo:

```
skill-porter.py SKILL... [--all] [--repo ~/Developer/claude-skills]
                [--dest ~/Developer/vibe-skills] [--report report.md]
                [--dry-run] [--strict]
```

Per skill it applies only mechanical translations, then reports. Two hard rules:

1. **The script never rewrites prose.** Token substitutions from the path and
   vocabulary tables are applied verbatim; everything else is flagged for the
   agent to fix in Phase 2 from the report.
2. **Path rewrites point into `vibe-skills/<name>/`**, never at
   `~/.claude/skills/...`, so each skill is a self-contained package.

What the pipeline does per skill:

- **Frontmatter**: keeps `name`/`description`, moves `license` to
  [`NOTICE.md`](./NOTICE.md), drops `allowed-tools` with a warning, renames
  names that collide with Vibe built-ins (blocklist at the top of the script,
  e.g. `readability` → `readability-vibe`).
- **Asset copy**: `SKILL.md` plus `scripts/`, `references/`, `assets/`,
  READMEs. Skips `evals/`, `fixtures/`, `tests/`, `.pytest_cache/`,
  `*workspace*` by default.
- **Path table**: `~/.claude/skills/x`, `$HOME/.agents/x`, `~/.codex/x` →
  `vibe-skills/<name>`.
- **Vocabulary table**: `TodoWrite` → `Checklist`, `WebFetch` → `open_url`,
  `Read(` → `read_file(`, `Bash` → `the sandbox bash tool`.
- **uv contract**: `uv run`/`"$UV" run` invoking a skill script is seeded with
  `python3`; `uv`/`uvx` provisioning is flagged (the Vibe sandbox has plain
  python3 but no uv).
- **Report** ([`report.md`](./report.md)): per skill, four buckets — ✅ translated
  mechanically, ⚠ needs agent judgement (with line numbers and reason), ❌
  unportable as-is, 📄 scripts needing sandbox conversion with a one-line
  contract note. `--strict` fails while any ⚠/❌ remains.

## Status

Pilot batch (all exercises of the three problem classes):

| skill | portability notes |
|---|---|
| `convert-to-webp` | ❌ test case: no converter ships inside the Vibe sandbox; rewrote to detect cwebp/sips/ffmpeg and say so when none exists |
| `markdown-converter` | uvx → pip-once where installs are allowed; inside Vibe its native file reading covers PDF/Word/PPT/Excel |
| `readability-vibe` | renamed (Vibe collision); `cohesion_report.py` is stdlib-only and verified to run in the sandbox under plain python3; second-reader step rewritten for a fresh conversation |
| `report-builder` | `render.py` prefers jinja2 (PEP 723, `uv run` on your machine) and falls back to a built-in stdlib engine when it's missing, so it also runs in the Vibe sandbox; verified against the starter template incl. XSS-escape cases |
| `hook-and-human` | prose port; `allowed-tools` header dropped, no other changes needed |

The remaining ~28 claude-skills are not ported yet. Run
`python3 skill-porter.py --all` to stage them mechanically, then work the ⚠/❌
buckets in the generated report the same way (see
[`PORTING-NOTES.md`](./PORTING-NOTES.md) for how the pilot items were resolved).

## Layout

```
vibe-skills/
├── skill-porter.py      # the porter (stdlib-only)
├── report.md            # porter output for the pilot batch (Phase 1)
├── PORTING-NOTES.md     # how every ⚠/❌ was resolved (Phase 2)
├── NOTICE.md            # per-skill licenses, generated from frontmatter
├── LICENSE              # MIT
└── <skill>/
    ├── SKILL.md
    ├── README.md        # where the source had one
    ├── scripts/         # where the source had them
    ├── references/
    └── assets/
```
