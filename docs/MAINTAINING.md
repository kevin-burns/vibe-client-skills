# Maintaining vibe-skills

The Vibe port of [claude-skills](https://github.com/kevin-burns/claude-skills) — the same MIT-licensed skills,
staged for Mistral Vibe instead of Claude Code. Each skill is a self-contained
directory with a `SKILL.md`; some bundle scripts or reference files.

This repo is an [Agent Plugins 1.0](https://agent-plugins.org/) plugin, the format
[Vibe Code loads](https://docs.mistral.ai/vibe/code/cli/plugins): `plugin.json` at the
root and one directory per skill under `skills/`. Vibe exposes each skill as
`vibe-skills:<name>`, so `/vibe-skills:pg-capacity` runs it from the prompt, and the agent
can also load it on its own from the description.

claude-skills itself cannot be loaded this way: Agent Plugins 1.0 finds skills only under
`skills/`, and claude-skills keeps them at its root and carries both `.claude-plugin/` and
`.codex-plugin/` markers, which Vibe refuses to load together. Hence the copies here.

Vibe has two products, and they load skills differently:

- **Vibe Code** (the CLI, and Code mode in the desktop app) reads local plugin folders.
  Link or copy this directory to `~/.vibe/plugins/vibe-skills/`, start a new session (or
  run `/reload-plugins`), and check `/plugins` and `/skills`. Vibe rejects any file or
  symlink inside a plugin that resolves outside it, so link the whole directory, not the
  skills inside it. This reaches local sessions only: Code's remote sessions run in a
  cloud sandbox against a GitHub repo and do not see `~/.vibe/plugins`. Each session
  works from its own copy of the plugin, taken when it starts (under
  `~/.vibe/logs/session/plugins/packages/`), so an edit reaches only sessions started
  after it. The CLI has `/reload-plugins`; Vibe Desktop has no such command, so start a
  new session or toggle the plugin off and on under Plugins in the sidebar.
- **Vibe Work** (the assistant) does not read local folders. Its skills live in the
  account's own registry: create one under Context > Skills > New skill, or ask the
  assistant to create it, and paste in a skill's `SKILL.md`. It is invoked with `/` or
  `@`. Scripts there run in Work's sandbox, which the pilot found to have Python 3.12
  (standard library only), Node, and no pip or uv.

Not every claude-skills skill belongs here. Each port is chosen, not swept in.

## Porting workflow

`skill-porter.py` (stdlib-only, mirrors the `yt_transcribe` shape) stages
Claude skills into this repo:

```
skill-porter.py SKILL... [--all] [--repo ~/Developer/claude-skills]
                [--dest ~/Developer/vibe-skills] [--report docs/report-code.md]
                [--dry-run] [--strict] [--force] [--check]
```

Per skill it applies only mechanical translations, then reports. Two hard rules:

1. **The script never rewrites prose.** Token substitutions from the path and
   vocabulary tables are applied verbatim; everything else is flagged for the
   agent to fix in Phase 2 from the report.
2. **Path rewrites point into `vibe-skills/<name>/`**, never at
   `~/.claude/skills/...`, so each skill is a self-contained package.

**Target: Vibe Code** (decided 2026-12-10). `--target code`, the default, keeps `uv run`,
Homebrew and macOS tools, since Code runs on the local machine, and rewrites skill paths
to `~/.vibe/plugins/vibe-skills/skills/<name>`. `--target work` applies the Vibe Work
sandbox rules below (stdlib `python3`, no uv or Homebrew). The five pilot skills were
first ported for Work (`report-pilot-work.md`, `PORTING-NOTES.md`) and re-ported for Code
on 2026-12-10 (`report-code.md`); their Work hand fixes, including the stdlib
render engine in report-builder, are in git history at `757e298`. Renames for Le Chat
collisions apply only to `--target work`, so `readability` keeps its name.

**Hand fixes are patches.** A fix to a ported file is saved as `patches/<name>.patch`
(`git diff -- skills/<name> > patches/<name>.patch`), and the porter re-applies it after
every port, so `--force` reproduces the fixes instead of erasing them. If the source has
changed under a fix, the patch fails, the run exits 2, and the skill is left unpatched for
someone to look at. `report-code.md` describes the ports before patching; the judgement
items left in it are deliberate (graded eval results naming Claude models, dated history,
links to c7search's repository).

Three guards, added 2026-12-10:

- **A staged skill is not overwritten without `--force`.** Staged skills carry hand fixes
  (see `PORTING-NOTES.md`); a re-port would erase them silently.
- **`SOURCES.json` records where each port came from**: the claude-skills commit and the
  git tree hash of the skill's directory.
- **`skill-porter.py --check`** compares those tree hashes with claude-skills now, prints
  OK / STALE / DIRTY / GONE per skill and the skills not ported, and exits 1 if any port
  is out of date.

What the pipeline does per skill:

- **Frontmatter**: keeps `name`, `description`, `license` (also listed in
  [`NOTICE.md`](../NOTICE.md)) and `allowed-tools`, which Vibe reads but does not enforce;
  Claude tool names in it are flagged for mapping. Renames
  names that collide with Vibe built-ins (blocklist at the top of the script,
  e.g. `readability` → `readability-vibe`; `--target work` only).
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
- **Report** ([`report-code.md`](./report-code.md)): per skill, four buckets — ✅ translated
  mechanically, ⚠ needs agent judgement (with line numbers and reason), ❌
  unportable as-is, 📄 scripts needing sandbox conversion with a one-line
  contract note. `--strict` fails while any ⚠/❌ remains.

## Status

Pilot batch, as first ported for Vibe Work (superseded for Code; see above):

| skill | portability notes |
|---|---|
| `convert-to-webp` | ❌ test case: no converter ships inside the Vibe sandbox; rewrote to detect cwebp/sips/ffmpeg and say so when none exists |
| `markdown-converter` | uvx → pip-once where installs are allowed; inside Vibe its native file reading covers PDF/Word/PPT/Excel |
| `readability-vibe` | renamed (Vibe collision); `cohesion_report.py` is stdlib-only and verified to run in the sandbox under plain python3; second-reader step rewritten for a fresh conversation |
| `report-builder` | `render.py` prefers jinja2 (PEP 723, `uv run` on your machine) and falls back to a built-in stdlib engine when it's missing, so it also runs in the Vibe sandbox; verified against the starter template incl. XSS-escape cases |
| `hook-and-human` | prose port; `allowed-tools` header dropped, no other changes needed |

The other claude-skills are not ported. Port a chosen skill with
`python3 skill-porter.py <name>`, work the ⚠/❌ buckets in the report (see
[`PORTING-NOTES.md`](./PORTING-NOTES.md) for how the pilot items were resolved), and run
`--check` before each release.

Open questions, to settle inside Vibe:

- **One tree, two runtimes.** The pilot's sandbox finding (no pip or uv, stdlib-only
  Python) was made in Vibe Work, and the porter rewrites `uv run` to `python3` on that
  basis. Vibe Code runs on the local machine, where uv may exist. A script that is
  stdlib-only runs in both under `python3`; one with dependencies runs only in Code, and
  needs a stdlib fallback to work in Work (report-builder's Work-era `render.py` had one;
it is in history at `757e298`).
- **Whether the rename blocklist is still needed.** It lists Le Chat built-ins; plugin
  skills are prefixed with the plugin name, so they may not collide at all.
- The pilot skills lost `license` and `allowed-tools` under the old frontmatter rule.

## Layout

```
vibe-skills/
├── README.md            # for visitors
├── plugin.json          # Agent Plugins 1.0 manifest
├── SOURCES.json         # per skill: source commit and tree hash
├── skill-porter.py      # the porter (stdlib-only)
├── patches/             # hand fixes, re-applied after every port
├── docs/
│   ├── MAINTAINING.md   # this file
│   ├── report-code.md   # porter report for all 25 skills (Vibe Code)
│   ├── report-pilot-work.md  # pilot report (Vibe Work, superseded)
│   └── PORTING-NOTES.md # pilot hand fixes (Vibe Work, superseded)
├── NOTICE.md            # per-skill licenses, generated from frontmatter
├── LICENSE              # MIT
└── skills/<skill>/
    ├── SKILL.md
    ├── README.md        # where the source had one
    ├── scripts/         # where the source had them
    ├── references/
    └── assets/
```
