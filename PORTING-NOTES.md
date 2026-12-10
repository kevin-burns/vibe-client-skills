# Porting notes — Phase 2 resolutions

> **Superseded for Vibe Code (2026-12-10).** These resolutions were made for the Vibe
> Work sandbox. The five pilot skills were re-ported for Code from source; the files
> described here are in git history at `757e298`. Kept for a future `--target work`.

Every ⚠ and ❌ item from [`report.md`](./report.md) (the porter's Phase-1
output) and how it was resolved in the staged files. Ground truth used for the
sandbox claims: the Vibe execution environment ships Python 3.12 (stdlib only)
and Node; `pip install` is forbidden inside it; no cwebp, ffmpeg, pandoc, or
ImageMagick are preinstalled. Verified live during the port, not assumed.

Verified in-sandbox: `readability-vibe/scripts/cohesion_report.py` ran under
plain `python3` on a three-paragraph sample draft and produced the expected
ranked junction report. Attempted and refused: `pip install jinja2 pillow`
(blocked by the sandbox policy).

## convert-to-webp

| Report item | Resolution |
|---|---|
| ❌ brew install (L24, L44) | Kept `brew install webp` only as the macOS install hint, restated as platform-generic ("via your platform's package manager"); scripts no longer assume brew exists |
| ❌ sips (L25, L37, L45) | Kept as a detected option, not an assumption; sips remains macOS-only and is only used when present |

Replaced the two-tool fixed instructions with capability detection: cwebp →
sips → ffmpeg, and an explicit "say so and stop" when the environment has no
converter (the honest behaviour inside the Vibe sandbox). Provenance
unchanged.

## markdown-converter

| Report item | Resolution |
|---|---|
| ⚠ uvx provisioning (L10, L17, L21, L26–27, L38, L41–42, L45, L82, L85, L88, L91, L94, L102, L115) | Replaced with a two-path doctrine: inside Vibe (installs forbidden) use its native file reading, which extracts PDF/Word/PPT/Excel; where pip is allowed, `pip install 'markitdown[all]'` once, then `markitdown` |
| ⚠ `references/python-api.md` L8 (uv pip) | → `pip install 'markitdown[all]'` |

All `uvx 'markitdown…'` invocations in Basic Usage and Examples became plain
`markitdown` calls after a one-time install; the extras matrix, options,
formats and Azure sections are unchanged. "Requires Python 3.10+" kept,
uvx-provisioning sentence dropped.

## readability → readability-vibe

| Report item | Resolution |
|---|---|
| ⚠ subagent / general-purpose / sonnet (SKILL.md L71, L75, L76, L132; README L12; evidence.md L89) | Second-reader step rewritten for Vibe: one fresh conversation, not a subagent fork; model-specific tiering dropped, kept "a strong model reading cold" for the judge seat. Historical narrative in evidence.md kept, minus Claude harness specifics |
| ⚠ check.sh (SKILL.md L22, L140; evidence.md L95) | → "the repo's structural checks"; the blog pipeline fence now shows a generic structure-checks step |
| ⚠ uv resolution shim (SKILL.md L40, README.md L18) | Fence rewritten around a `cohesion()` shell function calling python3 directly on the repo path |
| ⚠ uv-run without seedable path (README.md L50) | Tests section now points at the upstream claude-skills repo (tests are not shipped in the package) |
| ⚠ self-reference to pre-rename name (SKILL.md L44) | Fence rewritten: `→ readability-vibe`; README heading and pipeline diagram updated |
| ⚠ sibling refs (clear-and-human, ghost-publish — SKILL.md L99, L141, L143, L146, L156; README L28; evidence.md L96, L126) | Kept: the sibling skills are part of the same source repo and will be ported in later batches; the README pipeline notes where each sits |
| ❌ /opt/homebrew (SKILL.md L40, README L18) | uv fallback-path lines removed entirely by the fence rewrite |
| 📄 scripts/cohesion_report.py | Contract confirmed by running it: stdlib-only, reads argv paths, writes stdout only, works under plain python3 in the Vibe sandbox (verified) |

The `known-terms.txt` example path changed from `~/.config/readability/…` to a
relative file, since the audience vocabulary file travels with the project.

## report-builder

| Report item | Resolution |
|---|---|
| ⚠ uv/uvx + Homebrew + uv resolve shim (SKILL.md L32, L37–39, L38, L39) | UV= resolution block deleted; `rbuild()` calls python3 on the repo path (the porter's seeded line); the "must run under uv — never bare python" instruction replaced with an honest jinja2/PIP statement: run wherever jinja2 is installed; Vibe sandbox forbids installs, defer to your machine or a stdlib fallback |
| ⚠ c7search (SKILL.md L114–116) | Fact-discipline fence removed; replaced with "check the library's own docs page and CDN release listing" |
| ⚠ fact-verifier (SKILL.md L120) | → "verify twice: docs page and release notes" |
| ⚠ uv-run without seedable path (SKILL.md L126, README L91) | README Requirements and evals/ sections rewritten; evals/ noted as not shipped in the Vibe port (upstream pointer kept) |
| ⚠ README L1 sibling ref | → "Part of `vibe-skills`, the Vibe port of the MIT-licensed claude-skills repo" |
| 📄 scripts/render.py | Contract note stands: PEP 723 inline deps `jinja2>=3.1`; reads `--template`/`--data`, writes `--out`; run with python3 where jinja2 is installed — jinja2 is NOT installable inside the Vibe sandbox (verified), so the SKILL.md says so explicitly |
| (asset note) | `assets/report-template.html.j2` comment "(c7search / official CDN)" → "(official docs / CDN listing)" |

## hook-and-human

| Report item | Resolution |
|---|---|
| ⚠ allowed-tools header dropped (D5) | Accepted drop: Vibe chooses its own tools; the skill body contains no tool-gated behaviour that breaks without it |
| ⚡ clear-and-human / cv-and-human references | No change: the sibling skills port with the rest of the repo |

No prose changes were needed; everything else was already portable.

---

## report-builder addendum: built-in stdlib render engine

Follow-up to the 📄 render.py contract: instead of leaving "jinja2 not installable
in the Vibe sandbox" as a hard limitation, `render.py` now carries a stdlib
fallback engine alongside its jinja2 path:

- Same CLI, same contract: autoescape ON, StrictUndefined, `--template/--data/
  --out/--title`, PEP 723 header unchanged (so `uv run` still provisions real
  jinja2 where available).
- The stdlib engine covers the subset this skill's templates use: `{{ }}` with
  attribute/index access; filters `| tojson`, `| default()`, `| safe`,
  `| length`, `| upper`, `| lower`, `| join()`; `{% if %}/{% elif %}/{% else %}`,
  `{% for %}`, `{# comments #}`; `is [not] defined`; `and/or/not`; inline
  `x if c else y`; comparisons; `trim_blocks` + `lstrip_blocks`. Anything
  outside the subset fails with a "run under real jinja2" error.
- Engine selection is printed to stderr (`engine: jinja2` / `engine: stdlib`)
  so the provenance footer of a report can record which one produced it.

Verified in the Vibe sandbox (stdlib only, jinja2 absent), against the starter
template with a context derived from the upstream `spend.json` eval fixture:

- XSS vectors from the fixture (`</script><img src=x onerror=alert(1)>`):
  entity-escaped in HTML interpolation (`&lt;/script&gt;…`), JSON-escaped in
  `| tojson` script embeddings (`\u003c/script\u003e`) — jinja2-compatible,
  no double-escaping.
- StrictUndefined preserved: missing `title` fails loudly with the variable
  name, exit 1; optional sections (`is defined` guards) are omitted cleanly;
  unsupported constructs (`{% raw %}`) fail with a clear pointer to real jinja2.
- `--title` override and repeated evaluation inside `{% for %}` loops verified.

The staged SKILL.md/README requirements sections document the two engines.
Outputs are expected to match jinja2's for the supported subset; a byte-diff
against real jinja2 on the Mac was not run (no jinja2 in the sandbox) — worth
doing once locally and recording here if you want strict byte equality.

---

Re-run policy: `skill-porter.py --all` re-stages any skill from
`~/Developer/claude-skills` and regenerates `report.md`; work its ⚠/❌
buckets the same way and log resolutions here. Note that re-porting a skill
overwrites the staged (already Phase-2-fixed) files — including the extended
`render.py`, so re-apply the addendum above after any re-port of
report-builder.
