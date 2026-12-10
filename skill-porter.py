#!/usr/bin/env python3
"""skill-porter: stage Claude skills into a self-contained Vibe skills repo.

Reads skills from a Claude skills repo, stages them into a Vibe skills repo,
and writes a porting report. Mechanical translations only; the script never
paraphrases prose. Everything that needs judgement is flagged in the report,
and --strict fails if any flagged item remains.

Pipeline per skill:
  1. frontmatter map (keep name/description/license/allowed-tools; Vibe follows the
     Agent Skills spec, reads allowed-tools and does not enforce it; license also
     recorded in NOTICE.md)
  2. asset copy (SKILL.md + scripts/references/assets; skip evals/, fixtures/,
     tests/, .pytest_cache/, __pycache__/, *workspace* by default)
  3. path rewrite table (~/.claude/skills, ~/.agents, ~/.codex -> vibe-skills/<name>)
  4. vocabulary rewrite table (Bash -> sandbox bash, Read(<f>) -> read_file,
     TodoWrite -> Checklist, WebFetch -> open_url)
  5. uv contract detection (uv run "$UV" run -> python3, seeded; uvx/uv blocks flagged)
  6. report (per skill: /translated mechanically, warned, blocked, script contracts)

Output is an Agent Plugins 1.0 plugin: <dest>/plugin.json plus
<dest>/skills/<name>/SKILL.md (the frontmatter name matches the directory).
Each staged skill's source commit and tree hash go to <dest>/SOURCES.json;
`--check` compares them with the source repo and lists stale skills.

A skill already staged is NOT overwritten without --force: staged skills carry
hand fixes (PORTING-NOTES.md) that a re-port would erase.

Standard library only. Python 3.9+.
"""
from __future__ import annotations

import argparse
import json
import posixpath
import subprocess
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Callable, Optional

# --- constants --------------------------------------------------------------

# Names that collide with Vibe built-ins or existing account skills.
# Edit this set as your Vibe account grows.
BLOCKLIST = {
    # Vibe built-in skills
    "artifacts", "canvas", "canvas-react", "data-analysis", "deep-research",
    "discover-knowledge", "build-my-knowledge", "build-knowledge-from-connectors",
    "create-skill-from-knowledge", "interview-my-knowledge", "knowledge-mutations",
    "knowledge-onboarding", "mistral-self-knowledge", "presentation-builder",
    "rich-ui", "sanitize-knowledge", "skill-creator", "spreadsheet-builder",
    "vibe-work-onboarding",
    # Known account-side collisions (from the porting brief)
    "research", "readability",
}

RENAME_SUFFIX = "-vibe"

EXCLUDE_DIRS = {"evals", "tests", "fixtures", ".pytest_cache", "__pycache__", ".git"}
EXCLUDE_FILES = {"evals.json"}
EXCLUDE_SUBSTR = ("workspace",)

# (pattern, kind, note-template) -- kind: "ok" (rewrite, mechanical) or line-flag kinds
PATH_RE = re.compile(r"""(?:\$HOME|~)/(?:\.claude|\.agents|\.codex)/(?:skills/)?([\w.-]+)""")

VOCAB_RULES: list[tuple[re.Pattern, str]] = [
    (re.compile(r"\bTodoWrite\b"), "Checklist"),
    (re.compile(r"\bWebFetch\b"), "open_url"),
    (re.compile(r"\bRead(\s*\()"), r"read_file\1"),
    (re.compile(r"\bBash\b"), "the sandbox bash tool"),
]

# Vibe Code (the CLI and desktop Code mode) runs on the local machine, so uv,
# Homebrew and macOS binaries are available, and it has subagents. Tool names
# below are from docs.mistral.ai/vibe/code (safety-approvals-permissions and
# skills pages, read 2026-12-10). Vibe Code's web-fetch and to-do tools are not
# named there, so those are flagged rather than rewritten.
# The rules above (VOCAB_RULES, FLAG_RULES, the uv contract) are Vibe WORK's.
CODE_VOCAB_RULES: list[tuple[re.Pattern, str]] = [
    (re.compile(r"\bRead(\s*\()"), r"read_file\1"),
    (re.compile(r"\bAskUserQuestion\b"), "ask_user_question"),
    (re.compile(r"\bBash tool\b"), "bash tool"),
]
CODE_FLAG_RULES: list[tuple[re.Pattern, str]] = [
    (re.compile(r"""\b(sonnet|opus|haiku|fable)\b""", re.I),
     "Claude model name; drop or genericise for Vibe"),
    (re.compile(r"""\b(TodoWrite|WebFetch|WebSearch)\b"""),
     "Claude tool name; Vibe Code's equivalent is not documented, rephrase"),
    (re.compile(r"""\b(general-purpose|claude-code-guide)\b"""),
     "Claude agent type; Vibe Code spawns a generic subagent or a custom one"),
    (re.compile(r"""check\.sh"""),
     "host repo pipeline script; port it too or drop the reference"),
    (re.compile(r"""\bc7search\b"""),
     "sibling skill not ported to vibe-skills; adjust reference"),
    (re.compile(r"""\bfact-verifier\b"""),
     "named Claude agent; no equivalent in Vibe, drop or rephrase"),
    (re.compile(r"""~/\.claude\b|\bCLAUDE\.md\b"""),
     "Claude Code config path; Vibe Code uses ~/.vibe and AGENTS.md-style files"),
]
TARGET = "code"

UV_RESOLVE_RE = re.compile(r"""UV="\$\(command -v uv|command -v uv\b""")
# `uv run` / `"$UV" run` seeded with python3, only when they launch a skill script.
UV_RUN_RE = re.compile(r"""(?:"\$UV"|(?<![\w$./-])uv)(\s+)run(\s+)(?=(?:["']?)[\w./$~"'-]*scripts/)""")
UV_ANY_RUN_RE = re.compile(r"""(?:"\$UV"|(?<![\w$./-])uv)\s+run\b""")
UV_INSTALL_RE = re.compile(r"""\buvx\b|\buv pip\b|\buv\b(?! run\b)""")
FENCE_RE = re.compile(r"""^\s*(```|~~~)""")

FLAG_RULES: list[tuple[re.Pattern, str]] = [
    (re.compile(r"""\b(su(b)?agent|general-purpose)\b""", re.I),
     "Claude subagent mechanics; rewrite for Vibe (fresh conversation, not a fork)"),
    (re.compile(r"""\b(sonnet|opus|haiku)\b""", re.I),
     "Claude model name; drop or genericise for Vibe"),
    (re.compile(r"""\bAskUserQuestion\b"""),
     "Claude tool name; Vibe asks questions through its own flow, rephrase if load-bearing"),
    (re.compile(r"""check\.sh"""),
     "host repo pipeline script; port it too or drop the reference"),
    (re.compile(r"""\b(opt/homebrew|brew install|Homebrew)\b"""),
     "NO-IMPORT: Homebrew install path does not exist in the Vibe sandbox"),
    (re.compile(r"""\bsips\b"""),
     "NO-IMPORT: macOS-only binary (Apple sips)"),
    (re.compile(r"""\bc7search\b"""),
     "sibling tool (repo skill) not necessarily present in Vibe; adjust reference"),
    (re.compile(r"""\bfact-verifier\b"""),
     "named Claude agent; no equivalent in Vibe, drop or rephrase"),
]

PEP723_RE = re.compile(r"""# /// script.*?dependencies\s*=\s*\[(.*?)\]""", re.S)
PEP723_DEP_ITEM_RE = re.compile(r"""["']([^"']+)["']""")
ARG_FLAG_RE = re.compile(r"""["'](--[a-z][a-z-]+)["']""")
URL_RE = re.compile(r"""https?://\S+""")

FRONT_MATTER_RE = re.compile(r"""\A---\s*\n(.*?\n)---\s*(?:\n|\Z)""", re.S)
FM_KEY_RE = re.compile(r"""^([A-Za-z][\w-]*):\s*(.*)$""")

KEEP_FRONTMATTER = {"name", "description", "license", "allowed-tools"}


# --- exceptions --------------------------------------------------------------

class RepoNotFound(Exception):
    pass


class SkillNotFound(Exception):
    pass


# --- data types --------------------------------------------------------------

@dataclass
class Item:
    file: str
    line: int        # line number in the SOURCE file
    note: str

    def fmt(self) -> str:
        return f"`{self.file}` L{self.line}: {self.note}"


@dataclass
class ScriptItem:
    path: str
    note: str

    def fmt(self) -> str:
        return f"`{self.path}` — {self.note}"


@dataclass
class SkillResult:
    src: str                 # original dir name
    name: str                # staged skill name (post-rename)
    renamed: bool = False
    ok: list[Item] = field(default_factory=list)
    warn: list[Item] = field(default_factory=list)
    blocked: list[Item] = field(default_factory=list)
    scripts: list[ScriptItem] = field(default_factory=list)
    copied: list[str] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)
    license: Optional[str] = None

    def summary(self) -> str:
        return (f"| {self.src}{' → ' + self.name if self.renamed else ''} "
                f"| {len(self.copied)} | {len(self.skipped)} "
                f"| {len(self.ok)} | {len(self.warn)} | {len(self.blocked)} "
                f"| {len(self.scripts)} |")


# --- frontmatter -----------------------------------------------------------

def parse_frontmatter(text: str):
    """Return (blocks, body_offset, raw_end) where blocks preserve order.

    blocks: list of (key, head_value, continuation_lines, line_number)
    body_offset: number of source lines the front matter occupies
    """
    m = FRONT_MATTER_RE.match(text)
    if not m:
        return [], 0, 0
    fm_lines = m.group(1).split("\n")
    blocks: list[list] = []
    cur = None
    for i, ln in enumerate(fm_lines, start=1):
        km = FM_KEY_RE.match(ln)
        if km:
            if cur:
                blocks.append(cur)
            cur = [km.group(1), km.group(2).strip(), [], i]
        elif cur is not None:
            cur[2].append(ln)
    if cur:
        blocks.append(cur)
    body_offset = m.group(0).count("\n") if m.group(0) else 0
    return blocks, body_offset - 1, len(m.group(0))


def rebuild_frontmatter(blocks, new_name: str) -> str:
    out = ["---"]
    emitted_name = False
    for key, head, conts, _ in blocks:
        if key == "allowed-tools" and TARGET == "code":
            continue  # Claude tool names; Vibe reads the key but does not enforce it
        if key == "name":
            out.append(f"name: {new_name}")
            emitted_name = True
        elif key == "description":
            out.append(f"description: {head}")
            out.extend(conts)
        else:
            out.append(f"{key}: {head}")
            out.extend(conts)
    if not emitted_name:
        out.insert(1, f"name: {new_name}")
    out.append("---")
    return "\n".join(out)


# --- line-level processing ---------------------------------------------------

def mask_urls(line: str) -> tuple[str, list[str]]:
    urls = []

    def stash(m):
        urls.append(m.group(0))
        return f"\x00U{len(urls) - 1}\x00"

    return URL_RE.sub(stash, line), urls


def unmask_urls(line: str, urls: list[str]) -> str:
    return re.sub(r"\x00U(\d+)\x00", lambda m: urls[int(m.group(1))], line)


UPSTREAM_BLOB = "https://github.com/kevin-burns/claude-skills/blob/main/"
REL_LINK_RE = re.compile(r"""\]\(((?:\.\./)+[^)\s#]+)(#[^)\s]*)?\)""")


def rewrite_escaping_links(line: str, rel: str, sr: SkillResult, lineno: int) -> str:
    """Relative links that leave the skill pointed into claude-skills.

    In the plugin a skill sits one level deeper (skills/<name>/), so they would
    resolve nowhere. The repo README becomes the plugin README; anything else
    becomes its claude-skills URL on GitHub.
    """
    def sub(m):
        target = posixpath.normpath(posixpath.join(sr.src, posixpath.dirname(rel),
                                                   m.group(1)))
        anchor = m.group(2) or ""
        if target == sr.src or target.startswith(sr.src + "/"):
            return m.group(0)  # stays inside the skill
        if target.startswith("../"):
            sr.warn.append(Item(rel, lineno, f"link {m.group(1)} leaves the source repo"))
            return m.group(0)
        if target == "README.md":
            depth = len(PurePosixPath(rel).parent.parts) + 2  # skills/<name>/<rel dir>
            new = "../" * depth + "README.md"
        else:
            new = UPSTREAM_BLOB + target
        sr.ok.append(Item(rel, lineno, f"link: {m.group(1)} -> {new}"))
        return f"]({new}{anchor})"
    return REL_LINK_RE.sub(sub, line)


def rewrite_line(line: str, rel: str, sr: SkillResult, lineno: int,
                 rename_map: dict, siblings: set, in_fence: bool) -> str:
    """Apply mechanical rewrites; flag anything needing judgement. Mutates sr."""
    line = rewrite_escaping_links(line, rel, sr, lineno)
    line, urls = mask_urls(line)

    # 1. path rewrite table
    def path_sub(m):
        stem = m.group(1)
        new_stem = rename_map.get(stem, stem)
        # Code: where the plugin is installed (README); Work: a label only
        target = (f"~/.vibe/plugins/vibe-skills/skills/{new_stem}" if TARGET == "code"
                  else f"vibe-skills/{new_stem}")
        sr.ok.append(Item(rel, lineno, f"path: {m.group(0)} -> {target}"))
        return target

    line = PATH_RE.sub(path_sub, line)

    # 2. vocabulary rewrite table
    for pattern, repl in (CODE_VOCAB_RULES if TARGET == "code" else VOCAB_RULES):
        new_line, n = pattern.subn(repl, line)
        if n:
            sr.ok.append(Item(rel, lineno,
                              f"vocab: {pattern.pattern} -> {repl}"))
            line = new_line

    # 3. uv contract (Vibe Work only: Code runs locally, where uv exists)
    if TARGET == "code":
        pass
    elif UV_RESOLVE_RE.search(line):
        sr.warn.append(Item(rel, lineno,
                            "uv resolution shim (command -v uv / fallback paths) is "
                            "host-specific; drop it and call python3 directly in Phase 2"))
    else:
        new_line, n = UV_RUN_RE.subn("python3\\g<2>", line)
        if n:
            sr.ok.append(Item(rel, lineno,
                              'uv contract: `uv run "$SCRIPT.py"` seeded with `python3` '
                              "(script flagged for sandbox conversion review)"))
            line = new_line
        elif UV_ANY_RUN_RE.search(line):
            sr.warn.append(Item(rel, lineno,
                                "uv-run invocation without a seedable skill-script "
                                "path; Phase 2: replace with a python3 module invocation"))
        elif UV_INSTALL_RE.search(line):
            sr.warn.append(Item(rel, lineno,
                                "uv/uvx provisioning is unavailable in the Vibe sandbox; "
                                "Phase 2: install once (pip) and call the module with "
                                "python3"))

    # 4. flag rules (never rewritten)
    for pattern, note in (CODE_FLAG_RULES if TARGET == "code" else FLAG_RULES):
        m = pattern.search(line)
        if m:
            bucket = sr.blocked if note.startswith("NO-IMPORT") else sr.warn
            bucket.append(Item(rel, lineno, f"{m.group(0)}: {note}"))

    # 5. sibling-skill references and stale self-references. Never plain
    #    English prose for the non-hyphenated names (avoids "research"-style
    #    false positives); fenced lines are scanned as pipeline/invocation text.
    if re.search(r"\b[\w.-]+\.(com|net|org|io|dev|ai)\b", line):
        # bare domain (e.g. an upstream provenance link): name matches here are
        # citations, not skill references
        return unmask_urls(line, urls)
    old_self = next(iter({k for k, v in rename_map.items() if k != v}), None)
    names = set(siblings) | set(rename_map)
    for name in sorted(names, key=len, reverse=True):
        if name == sr.name or not name:
            continue  # the new own name is never a sibling reference
        if not re.search(r"\b" + re.escape(name) + r"\b", line):
            continue
        hyphenated = "-" in name

        def _flag(note):
            sr.warn.append(Item(rel, lineno, f"{name}: {note}"))

        backticked = ("`" + name) in line
        arrowed = re.search(r"[\u2192>-]+\s*" + re.escape(name), line)
        pathlike = re.search(re.escape(name) + r"/", line)
        if name == old_self and (backticked or (in_fence and (arrowed or pathlike))
                                 or pathlike):
            _flag(f"self-reference to pre-rename name; now `{rename_map[name]}`")
        elif in_fence and (hyphenated or arrowed or pathlike or backticked):
            _flag("references sibling skill from the source repo; port it too or "
                  "adjust the phrasing")
        elif hyphenated or backticked:
            _flag("references sibling skill from the source repo; port it too or "
                  "adjust the phrasing")
    return unmask_urls(line, urls)


# --- scripts ----------------------------------------------------------------

def script_contract_note(content: str) -> str:
    deps: list[str] = []
    m = PEP723_RE.search(content)
    pep723 = bool(m)
    if pep723:
        deps = PEP723_DEP_ITEM_RE.findall(m.group(1))
    flags = sorted(set(ARG_FLAG_RE.findall(content)))
    writes = "write_text" in content or "write_bytes" in content \
        or re.search(r"""open\([^)]*['"]w""", content) is not None
    note = "reads argv paths"
    if flags:
        note += f" ({', '.join(flags)})"
    note += "; " + ("writes argv-specified files" if writes else "stdout only")
    if pep723:
        note += f"; PEP 723 inline deps: {', '.join(deps)} — sandbox: pip install them, run with python3"
    else:
        third_party = []
        for im in re.findall(r"""^(?:import|from)\s+([\w.]+)""", content, re.M):
            top = im.split(".")[0]
            try:
                import importlib.util
                if importlib.util.find_spec(top) is None:
                    third_party.append(top)
            except Exception:
                third_party.append(top)
        third_party = sorted({t for t in third_party}) or ["none"]
        if third_party != ["none"]:
            note += f"; third-party imports: {', '.join(third_party or third_party)} — verify available in sandbox or pip install"
        else:
            note += "; stdlib only, runs under plain python3"
    return note


# --- per-skill pipeline -------------------------------------------------------

def select_files(skill_dir: Path) -> tuple[list[Path], list[Path]]:
    """Files git tracks in the source skill, minus the excluded ones.

    Only tracked files: a working tree also holds .venv/, gitignored vendor
    bundles and caches, which are not part of the skill (a first run of this
    batch copied 190 MB of them).
    """
    listed = subprocess.run(["git", "-C", str(skill_dir), "ls-files", "-z", "."],
                            check=True, capture_output=True, text=True).stdout
    keep, skip = [], []
    for rel in sorted(r for r in listed.split("\0") if r):
        p = skill_dir / rel
        if not p.is_file():  # tracked but deleted in the working tree
            continue
        parts = p.relative_to(skill_dir).parts
        if any(seg in EXCLUDE_DIRS for seg in parts[:-1]) \
                or parts[-1] in EXCLUDE_FILES \
                or any(s in str(p.relative_to(skill_dir)) for s in EXCLUDE_SUBSTR):
            skip.append(p)
        else:
            keep.append(p)
    return keep, skip


def process_skill(repo: Path, dest: Path, src_name: str, siblings: set,
                  dry_run: bool) -> SkillResult:
    skill_dir = repo / src_name
    if not skill_dir.is_dir():
        raise SkillNotFound(str(skill_dir))
    sr = SkillResult(src=src_name, name=src_name)

    # -- frontmatter + rename decision ----------------------------------------
    skill_md = skill_dir / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    blocks, _, fm_end = parse_frontmatter(text)
    rename_map: dict = {}
    for key, head, conts, ln in blocks:
        if key == "license":
            sr.license = head
            sr.ok.append(Item("SKILL.md", ln,
                              f"frontmatter: license ({head}) kept, also in NOTICE.md"))
        elif key == "name":
            base = head.strip()
            sr.name = base
        elif key == "allowed-tools":
            if TARGET == "code":
                sr.ok.append(Item("SKILL.md", ln,
                                  f"frontmatter: allowed-tools ({head}) dropped; Claude "
                                  "tool names, and Vibe does not enforce the key"))
            else:
                sr.warn.append(Item(
                    "SKILL.md", ln,
                    f"frontmatter: allowed-tools ({head}) kept; Vibe reads it but does "
                    "not enforce it, and Claude tool names mean nothing to Vibe"))
        elif key not in KEEP_FRONTMATTER:
            sr.warn.append(Item("SKILL.md", ln,
                                f"frontmatter: unknown key `{key}` kept; check Vibe import"))
    if TARGET == "work" and sr.name in BLOCKLIST:
        rename_map[sr.name] = sr.name + RENAME_SUFFIX
        sr.name = rename_map[sr.name]
        sr.renamed = True
    rename_map[src_name] = sr.name  # dir-ref self-references

    # -- file selection --------------------------------------------------------
    keep, skip = select_files(skill_dir)
    sr.copied = [str(p.relative_to(skill_dir)) for p in keep]
    sr.skipped = [str(p.relative_to(skill_dir)) for p in skip]

    # -- transform and stage ---------------------------------------------------
    out_dir = dest / "skills" / sr.name
    for p in keep:
        rel = str(p.relative_to(skill_dir))
        raw = p.read_bytes()
        try:
            content = raw.decode("utf-8")
        except UnicodeDecodeError:  # binary (images, fonts): copy the bytes untouched
            if not dry_run:
                target = out_dir / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(raw)
            continue
        if rel == "SKILL.md" or p.suffix == ".md":
            if rel == "SKILL.md":
                new_blocks, _, _2 = parse_frontmatter(content)
                front = rebuild_frontmatter(new_blocks, sr.name)
                body, offset = content[fm_end:], content[:fm_end].count("\n")
            else:
                front, body, offset = None, content, 0
            in_fence = False
            new_lines = []
            for i, ln in enumerate(body.split("\n")):
                if FENCE_RE.match(ln):
                    in_fence = not in_fence
                new_lines.append(
                    rewrite_line(ln, rel, sr, i + 1 + offset, rename_map, siblings,
                                 in_fence))
                if FENCE_RE.match(ln):
                    in_fence = not in_fence
            out_text = ("\n".join(new_lines) if front is None
                        else front + "\n" + "\n".join(new_lines))
        else:
            if p.suffix in {".py", ".sh"}:
                sr.scripts.append(ScriptItem(f"{sr.name}/{rel}",
                                            script_contract_note(content)))
            out_text = content
        if not dry_run:
            target = out_dir / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(out_text, encoding="utf-8",
                              errors="surrogateescape")
    return sr


# --- NOTICE ------------------------------------------------------------------

def write_notice(dest: Path, results: list[SkillResult], dry_run: bool) -> None:
    if dry_run:
        return
    notice = dest / "NOTICE.md"
    incoming = {r.name: r.license or "MIT (repo-level)" for r in results}
    rows: dict[str, str] = {}
    if notice.exists():
        for ln in notice.read_text(encoding="utf-8").splitlines():
            m = re.match(r"""^\|\s*`?([\w.-]+)`?\s*\|\s*(.+?)\s*\|$""", ln)
            if m:
                rows[m.group(1)] = m.group(2)
    rows.update(incoming)
    lines = ["# NOTICE", "",
             "Skills in this repo are ported from the MIT-licensed `claude-skills`",
             "repository. Per-skill licenses recorded from their source frontmatter:", "",
             "| skill | license |", "|---|---|"]
    for name in sorted(rows):
        lines.append(f"| `{name}` | {rows[name]} |")
    lines.append("")
    notice.parent.mkdir(parents=True, exist_ok=True)
    notice.write_text("\n".join(lines), encoding="utf-8")


# --- hand fixes ---------------------------------------------------------------

def apply_patch(dest: Path, name: str) -> bool:
    """Re-apply patches/<name>.patch, the hand fixes, after a port.

    Hand fixes live as patches so a re-port reproduces them instead of erasing
    them. Make one with: git diff -- skills/<name> > patches/<name>.patch
    A patch that no longer applies means the source changed under the fix:
    the port is left unpatched and the run fails, so someone looks.
    """
    patch = dest / "patches" / f"{name}.patch"
    if not patch.exists():
        return True
    r = subprocess.run(["git", "-C", str(dest), "apply", "--whitespace=nowarn",
                        str(patch.relative_to(dest))], capture_output=True, text=True)
    if r.returncode:
        print(f"error: {patch.name} no longer applies; {name} is staged WITHOUT its "
              f"hand fixes:\n{r.stderr.strip()}", file=sys.stderr)
        return False
    print(f"patched: {name}", file=sys.stderr)
    return True


# --- provenance and manifest --------------------------------------------------

SOURCES = "SOURCES.json"
MANIFEST = {
    "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
    "name": "vibe-skills",
    "version": "0.1.0",
    "description": "Skills ported from the MIT-licensed claude-skills repo for "
                   "Mistral Vibe: writing, CV work, cloud/IaC, docs, images and "
                   "reports, each with its boundaries written down.",
    "author": {"name": "Kevin Burns", "url": "https://github.com/kevin-burns"},
    "license": "MIT",
}


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True,
                          capture_output=True, text=True).stdout.strip()


def source_state(repo: Path, src: str) -> dict:
    return {"commit": git(repo, "rev-parse", "--short", "HEAD"),
            "tree": git(repo, "rev-parse", f"HEAD:{src}"),
            "dirty": bool(git(repo, "status", "--porcelain", "--", src))}


def load_sources(dest: Path) -> dict:
    f = dest / SOURCES
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def write_sources(repo: Path, dest: Path, results: list[SkillResult]) -> None:
    data = load_sources(dest)
    for r in results:
        st = source_state(repo, r.src)
        if st["dirty"]:
            print(f"warning: {r.src} has uncommitted changes in {repo}; the recorded "
                  "tree hash does not describe what was staged", file=sys.stderr)
        data[r.name] = {"source": r.src, **st}
    (dest / SOURCES).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n",
                                encoding="utf-8")


def write_manifest(dest: Path) -> None:
    f = dest / "plugin.json"
    if not f.exists():  # never overwrite a hand-edited manifest
        f.write_text(json.dumps(MANIFEST, indent=2) + "\n", encoding="utf-8")


def check_sources(repo: Path, dest: Path) -> int:
    data = load_sources(dest)
    if not data:
        print(f"error: no {SOURCES} in {dest}", file=sys.stderr)
        return 2
    bad = 0
    for name, rec in sorted(data.items()):
        try:
            now = source_state(repo, rec["source"])
        except subprocess.CalledProcessError:
            print(f"GONE   {name}: {rec['source']} no longer exists in {repo}")
            bad += 1
            continue
        if now["tree"] != rec["tree"]:
            changed = git(repo, "log", "--oneline", f"{rec['commit']}..HEAD",
                          "--", rec["source"]).splitlines()
            print(f"STALE  {name}: {len(changed)} commit(s) since {rec['commit']}")
            bad += 1
        elif now["dirty"]:
            print(f"DIRTY  {name}: uncommitted changes in {rec['source']}")
            bad += 1
        else:
            print(f"OK     {name}")
    staged = {rec["source"] for rec in data.values()}
    unported = sorted(d.name for d in repo.iterdir()
                      if (d / "SKILL.md").is_file() and d.name not in staged)
    print(f"not ported ({len(unported)}): {', '.join(unported) or '-'}")
    return 1 if bad else 0


# --- report ------------------------------------------------------------------

def build_report(results: list[SkillResult], argv: list[str], dry_run: bool,
                 dest: Path) -> str:
    tw = sum(len(r.warn) for r in results)
    tb = sum(len(r.blocked) for r in results)
    out = ["# Vibe Skills porting report", "",
           f"Command: `{' '.join(argv)}`",
           f"Target: Vibe {TARGET.title()}",
           f"Destination: `{dest.name}`" + (" (dry run, nothing written)" if dry_run else ""),
           "",
           "Line numbers refer to the **source** files.",
           "",
           "| skill | files copied | files skipped | ✅ mechanical | ⚠ judgement | "
           "❌ unportable-as-is | 📄 scripts |",
           "|---|---|---|---|---|---|---|"]
    out += [r.summary() for r in results]
    out.append("")
    for r in results:
        title = r.src + (f" → `{r.name}` (renamed, Vibe collision)" if r.renamed else "")
        out += [f"## {title}", ""]
        out.append("**✅ Translated mechanically**")
        out += [f"- {i.fmt()}" for i in r.ok] or ["- (none)"]
        out += ["", "**⚠ Needs agent judgement (Phase 2)**"]
        out += [f"- {i.fmt()}" for i in r.warn] or ["- (none)"]
        out += ["", "**❌ Unportable as-is (Phase 2 substitute or drop)**"]
        out += [f"- {i.fmt()}" for i in r.blocked] or ["- (none)"]
        out += ["", "**📄 Scripts needing sandbox conversion (contract note)**"]
        out += [f"- {s.fmt()}" for s in r.scripts] or ["- (none)"]
        out += ["", f"Files copied: {', '.join(f'`{c}`' for c in r.copied) or '(none)'}",
                f"Files skipped: {', '.join(f'`{c}`' for c in r.skipped) or '(none)'}",
                ""]
    out += ["",
            ("**--strict FAILED**: " if (tw or tb) else "")
            + f"{tw} judgement item(s), {tb} unportable item(s) remain."]
    return "\n".join(out)


# --- main --------------------------------------------------------------------

def main() -> int:
    p = argparse.ArgumentParser(
        prog="skill-porter.py",
        description=__doc__.split("\n")[0],
        epilog="Hard rules: never rewrites prose (tables substitute tokens only); "
               "path rewrites point into vibe-skills/<name>/ so skills are "
               "self-contained packages.")
    p.add_argument("skills", nargs="*", help="skill directory names under --repo")
    p.add_argument("--all", action="store_true", help="stage every skill with a SKILL.md")
    p.add_argument("--repo", default=str(Path.home() / "Developer/claude-skills"),
                   help="source Claude skills repo")
    p.add_argument("--dest", default=str(Path.home() / "Developer/vibe-skills"),
                   help="destination Vibe skills repo")
    p.add_argument("--report", default=None,
                   help="report path (default: <dest>/docs/report-code.md; stdout on --dry-run)")
    p.add_argument("--dry-run", action="store_true", help="write nothing, print the report")
    p.add_argument("--target", choices=("code", "work"), default="code",
                   help="code: Vibe Code, local machine, keeps uv (default); "
                        "work: Vibe Work sandbox, stdlib python3, no uv or Homebrew")
    p.add_argument("--force", action="store_true",
                   help="overwrite skills that are already staged (erases hand fixes)")
    p.add_argument("--check", action="store_true",
                   help="compare SOURCES.json with the source repo; exit 1 if any "
                        "staged skill is stale or its source has uncommitted changes")
    p.add_argument("--strict", action="store_true",
                   help="exit 1 if any ⚠ or ❌ item remains in the report")
    a = p.parse_args()

    repo, dest = Path(a.repo).expanduser(), Path(a.dest).expanduser()
    if not repo.is_dir():
        print(f"error: repo not found: {repo}", file=sys.stderr)
        return 2
    global TARGET
    TARGET = a.target
    if a.check:
        return check_sources(repo, dest)
    if not a.skills and not a.all:
        print("error: pass skills or --all", file=sys.stderr)
        return 2

    names = list(a.skills)
    if a.all:
        names += [d.name for d in sorted(repo.iterdir())
                  if (d / "SKILL.md").is_file() and d.is_dir()]
    seen: set = set()
    names = [n for n in names if not (n in seen or seen.add(n))]

    # Only skills that are NOT ported count as sibling references to flag: a
    # ported sibling ships in the same plugin, so a reference to it resolves.
    ported = {rec["source"] for rec in load_sources(dest).values()} | set(names)
    siblings = {d.name for d in repo.iterdir()
                if (d / "SKILL.md").is_file() and d.name not in ported}

    if not a.dry_run:
        dest.mkdir(parents=True, exist_ok=True)

    results: list[SkillResult] = []
    failed = False
    for name in names:
        try:
            try_name = None
            fm_probe = (repo / name / "SKILL.md").read_text(encoding="utf-8")
            blocks = parse_frontmatter(fm_probe)[0]
            base = next((b[1].strip() for b in blocks if b[0] == "name"), name)
            try_name = base + RENAME_SUFFIX if (a.target == "work" and base in BLOCKLIST) else base
            existing = dest / "skills" / try_name
            if existing.exists() and not a.dry_run and not a.force:
                print(f"skip: {existing} is already staged and may carry hand fixes; "
                      "pass --force to overwrite it", file=sys.stderr)
                continue
            res = process_skill(repo, dest, name, siblings, a.dry_run)
            results.append(res)
            if not a.dry_run and not apply_patch(dest, res.name):
                failed = True
            print(f"{'staged' if not a.dry_run else 'checked'}: "
                  f"{res.src} -> {res.name}", file=sys.stderr)
        except SkillNotFound as e:
            print(f"error: skill not found: {e}", file=sys.stderr)
            failed = True
    if not results:
        return 2 if failed else 3

    write_notice(dest, results, a.dry_run)
    if not a.dry_run:
        write_sources(repo, dest, results)
        write_manifest(dest)
    report = build_report(results, sys.argv, a.dry_run, dest)

    if a.dry_run:
        print(report)
    else:
        rp = Path(a.report).expanduser() if a.report else dest / "docs" / "report-code.md"
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(report, encoding="utf-8")
        print(f"report: {rp}", file=sys.stderr)

    tw = sum(len(r.warn) for r in results)
    tb = sum(len(r.blocked) for r in results)
    if a.strict and (tw or tb):
        print(f"--strict: failed with {tw} judgement and {tb} unportable items",
              file=sys.stderr)
        return 1
    if failed:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
