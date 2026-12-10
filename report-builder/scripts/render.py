#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["jinja2>=3.1"]
# ///
"""Render a Jinja2 HTML template against a JSON context into a single HTML file.

Generic, project-agnostic half of the report-builder pattern: prep code produces a
JSON context, this renders it. Autoescape is ON and undefined variables are an error,
so template bugs fail loudly instead of emitting blank/wrong output.

Two engines, one CLI:

- **jinja2** when importable (`uv run`, or any pip-installed environment). Preferred.
- **stdlib fallback** otherwise, because some sandboxes (notably Vibe's) forbid
  package installs. It covers the subset this skill's templates use:
  `{{ expr }}` with attribute/index access and filters `| tojson`, `| default()`,
  `| safe`, `| length`, `| upper`, `| lower`, `| join()`; `{% if %}/{% elif %}/
  {% else %}`, `{% for %}`, `{# comments #}`; `is [not] defined`; `and/or/not`;
  inline `x if cond else y`; comparisons; `trim_blocks` + `lstrip_blocks`;
  StrictUndefined; autoescape with jinja2-compatible `tojson` HTML-safety escapes.
  Templates using anything beyond that subset should run under real jinja2.

Usage:
    uv run render.py --template report.html.j2 --data context.json --out report.html
    python3 render.py --template report.html.j2 --data context.json --out report.html \\
        --title "Q2 Cost Report"     # second form uses the stdlib engine if
                                      # jinja2 is not installed

The context JSON is passed to the template as top-level variables. `--title`, if
given, overrides/sets `title` in the context. Use `{{ value | tojson }}` in the
template to hand data to JavaScript safely.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

    HAVE_JINJA2 = True
except ImportError:  # the Vibe sandbox forbids installs; stdlib engine takes over
    HAVE_JINJA2 = False


def render(template_path: Path, context: dict, *, title: str | None) -> tuple[str, str]:
    """Return (html, engine_name). Same contract whichever engine runs."""
    if title is not None:
        context = {**context, "title": title}
    if HAVE_JINJA2:
        env = Environment(
            loader=FileSystemLoader(str(template_path.parent)),
            autoescape=select_autoescape(
                enabled_extensions=("html", "htm", "xml", "j2"), default_for_string=True
            ),
            undefined=StrictUndefined,
            trim_blocks=True,
            lstrip_blocks=True,
        )
        template = env.get_template(template_path.name)
        return template.render(**context), "jinja2"
    raw = template_path.read_text(encoding="utf-8")
    return StdlibTemplate(raw).render(context), "stdlib"


# ============================================================================
# Stdlib fallback template engine (jinja2 subset; see module docstring)
# ============================================================================

class TemplateError(Exception):
    """Syntax or lookup failure inside a template; render() never swallows it."""


class _Safe(str):
    """Markup that must NOT be autoescaped (e.g. the output of `| tojson`)."""


class _Undefined:
    """Like jinja2's Undefined under StrictUndefined: falsy but unusable."""

    __slots__ = ("name",)

    def __init__(self, name: str) -> None:
        self.name = name

    def __bool__(self) -> bool:
        return False

    def present(self) -> bool:
        return False

    def value(self) -> str:
        raise TemplateError(f"undefined variable: {self.name}")


def _truthy(value) -> bool:
    if isinstance(value, _Undefined):
        return False
    return bool(value)


def _escape(value) -> str:
    """Autoescape, jinja2-style: five HTML entities; _Safe passes untouched."""
    if isinstance(value, _Undefined):
        return value.value()  # raises, like StrictUndefined
    if isinstance(value, _Safe):
        return str(value)
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#39;")
    )


def _tojson(value) -> _Safe:
    # jinja2's tojson: json.dumps then escape <, >, &, ' so the string is safe
    # inside a <script> block, marked safe so autoescape does not double-escape.
    s = json.dumps(value)
    for ch, esc in (("<", "\\u003c"), (">", "\\u003e"),
                    ("&", "\\u0026"), ("'", "\\u0027")):
        s = s.replace(ch, esc)
    return _Safe(s)


def _safe_filter(value) -> _Safe:
    if isinstance(value, _Undefined):
        return value  # stays an error when emitted
    return _Safe(str(value))


def _apply_filter(name: str, value, args: list):
    if name == "default":
        if isinstance(value, _Undefined) or value is None:
            return args[0] if args else ""
        return value
    if name == "tojson":
        return _tojson(value)
    if name == "safe":
        return value if isinstance(value, _Undefined) else _safe_filter(value)
    if name == "length":
        if isinstance(value, _Undefined):
            return value
        return len(value)
    if name == "upper" or name == "lower":
        if isinstance(value, _Undefined):
            return value
        return str(value).upper() if name == "upper" else str(value).lower()
    if name == "join":
        if isinstance(value, _Undefined):
            return value
        sep = args[0] if args else ""
        return sep.join("" if x is None else str(x) for x in value)
    raise TemplateError(
        f"unsupported filter in stdlib engine: |{name} "
        "(run under real jinja2 for the full language)")


# --- expression mini-language ------------------------------------------------

_EXPR_TOKEN_RE = re.compile(
    r"""\s*(?:
        (?P<string>"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')
      | (?P<number>-?\d+(?:\.\d+)?)
      | (?P<name>[A-Za-z_][A-Za-z0-9_]*)
      | (?P<op>\|\||&&|==|!=|<=|>=|[-|.\[\](){}:,<>])
    )""",
    re.X,
)


def _lex(source: str) -> list[tuple]:
    tokens: list[tuple] = []
    pos = 0
    while pos < len(source):
        m = _EXPR_TOKEN_RE.match(source, pos)
        if not m or m.end() == pos:
            raise TemplateError(f"cannot parse expression: {source!r}")
        pos = m.end()
        kind = m.lastgroup
        if kind == "name":
            tokens.append(("name", m.group("name")))
        elif kind == "string":
            raw = m.group("string")[1:-1]
            tokens.append(("lit", raw.encode().decode("unicode_escape")))
        elif kind == "number":
            v = float(m.group("number"))
            tokens.append(("lit", int(v) if v.is_integer() else v))
        else:
            tokens.append(("op", m.group("op")))
    tokens.append(("end", ""))
    return tokens


class _Expr:
    """Recursive-descent evaluator for the supported expression subset.

    Grammar (lowest to highest precedence):
      ternary := or [("if" or "else" ternary)]
      or      := and ("or" and)*
      and     := not ("and" not)*
      not     := ["not"] test
      test    := cmp ["is" ["not"] ("defined"|"undefined")]
      cmp     := pipe [(==|!=|<|>|<=|>=) pipe]*
      pipe    := atom ("|" name ["(" args ")"])*
      atom    := literal | name ("." attr | "[" ternary "]")* | "(" ternary ")"
    """

    def __init__(self, source: str) -> None:
        self.source = source
        self.tokens = _lex(source)
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos]

    def _next(self):
        tok = self.tokens[self.pos]
        self.pos += 1
        return tok

    def _expect(self, value: str) -> None:
        kind, got = self._next()
        if got != value:
            raise TemplateError(f"expected {value!r} but got {got!r} in: {self.source!r}")

    def evaluate(self, ctx: dict):
        self.pos = 0  # expressions re-parse per evaluation (loop iterations reuse them)
        node = self._ternary()
        if self.peek() != ("end", ""):
            raise TemplateError(f"trailing tokens in expression: {self.source!r}")
        return node(ctx)

    def _ternary(self):
        conseq = self._or()
        if self.peek() == ("name", "if"):
            self._next()
            cond = self._or()
            self._expect("else")
            alt = self._ternary()
            return (lambda ctx, c=conseq, d=cond, a=alt:
                    c(ctx) if _truthy(d(ctx)) else a(ctx))
        return conseq

    def _or(self):
        node = self._and()
        while self.peek() == ("name", "or"):
            self._next()
            node = (lambda ctx, l=node, r=self._and():
                    l(ctx) if _truthy(l(ctx)) else r(ctx))
        return node

    def _and(self):
        node = self._not()
        while self.peek() == ("name", "and"):
            self._next()
            node = (lambda ctx, l=node, r=self._not():
                    r(ctx) if _truthy(l(ctx)) else l(ctx))
        return node

    def _not(self):
        if self.peek() == ("name", "not"):
            self._next()
            inner = self._not()
            return lambda ctx, i=inner: not _truthy(i(ctx))
        return self._test()

    def _test(self):
        node = self._cmp()
        if self.peek() == ("name", "is"):
            self._next()
            negate = self.peek() == ("name", "not")
            if negate:
                self._next()
            kind, name = self._next()
            if name not in ("defined", "undefined"):
                raise TemplateError(f"unsupported test {name!r} in stdlib engine")
            want_defined = (name == "defined") != negate
            return lambda ctx, n=node: (not isinstance(n(ctx), _Undefined)) == want_defined
        return node

    def _cmp(self):
        node = self._pipe()

        def cmp_op(l, op, r):
            if op == "==":
                return l == r
            if op == "!=":
                return l != r
            if op == "<":
                return l < r
            if op == ">":
                return l > r
            if op == "<=":
                return l <= r
            return l >= r

        while self.peek()[0] == "op" and self.peek()[1] in ("==", "!=", "<", ">", "<=", ">="):
            op = self._next()[1]
            right = self._pipe()
            node = (lambda ctx, l=node, r=right, o=op: cmp_op(l(ctx), o, r(ctx)))
        return node

    def _pipe(self):
        node = self._atom()
        while self.peek() == ("op", "|"):
            self._next()
            kind, fname = self._next()
            if kind != "name":
                raise TemplateError(f"expected filter name in: {self.source!r}")
            args: list = []
            if self.peek() == ("op", "("):
                self._next()
                if self.peek() == ("op", ")"):
                    self._next()
                else:
                    while True:
                        arg = self._ternary()
                        args.append(arg({}))  # filter args are literal values here
                        if self.peek() == ("op", ","):
                            self._next()
                            continue
                        self._expect(")")
                        break
            node = (lambda ctx, n=node, f=fname, a=args:
                    _apply_filter(f, n(ctx), a))
        return node

    def _atom(self):
        kind, value = self._next()
        if kind == "lit":
            return lambda ctx, v=value: v
        if kind == "op" and value == "(":
            inner = self._ternary()
            self._expect(")")
            return inner
        if kind == "name":
            if value in ("true", "True"):
                return lambda ctx: True
            if value in ("false", "False"):
                return lambda ctx: False
            if value in ("none", "None", "null"):
                return lambda ctx: None
            return self._path(value)
        raise TemplateError(f"unexpected token {value!r} in: {self.source!r}")

    def _path(self, root: str):
        accesses: list[tuple] = []
        while True:
            kind, value = self.peek()
            if (kind, value) == ("op", "."):
                self._next()
                attr = self._next()
                if attr[0] not in ("name", "lit"):
                    raise TemplateError(f"bad attribute access in: {self.source!r}")
                accesses.append(("attr", str(attr[1])))
            elif (kind, value) == ("op", "["):
                self._next()
                idx = self._ternary()
                self._expect("]")
                accesses.append(("item", idx))
            else:
                break

        def resolve(ctx, root=root, acc=accesses):
            value = ctx.get(root, _Undefined(root))
            for kind, key in acc:
                if isinstance(value, _Undefined):
                    return value
                if kind == "attr":
                    if isinstance(value, dict):
                        value = value.get(key, _Undefined(f"{root}.{key}"))
                    else:
                        value = getattr(value, key, _Undefined(f"{root}.{key}"))
                else:
                    try:
                        value = value[key({}) if callable(key) else key]
                    except (KeyError, IndexError, TypeError):
                        return _Undefined(f"{root}[item]")
            return value

        return resolve


# --- template tokenizer / parser ----------------------------------------------

_TAG_RE = re.compile(r"{%-?.*?-?%}|{{-?.*?-?}}|{#-?.*?-?#}", re.S)


def _strip_ctrl(tag: str) -> tuple[str, bool, bool]:
    """Return (inner, strip_left, strip_right) for a tag."""
    strip_l = tag[2] == "-" if len(tag) > 2 else False
    strip_r = tag[-3] == "-" if len(tag) > 3 and tag[-3] != "{" and tag[-3] != "%" else False
    if tag.startswith("{#"):
        strip_r = tag[-3] == "-" and tag[-2:] == "#}"
        strip_l = tag[2] == "-"
    if tag.startswith("{{"):
        strip_r = tag[-3] == "-" and tag[-2:] == "}}"
    inner = tag[2:-2]
    if strip_l:
        inner = inner[1:]
    if strip_r:
        inner = inner[:-1]
    return inner.strip(), strip_l, strip_r


def _tokenize(source: str) -> list[tuple]:
    """Tokens with trim_blocks/lstrip_blocks applied the way render() configures jinja2."""
    raw: list[list] = []
    pos = 0
    for m in _TAG_RE.finditer(source):
        if m.start() > pos:
            raw.append(["text", source[pos:m.start()], False, False])
        tag = m.group(0)
        if tag.startswith("{#"):
            raw.append(["comment", *_strip_ctrl(tag)])
        elif tag.startswith("{{"):
            raw.append(["output", *_strip_ctrl(tag)])
        else:
            raw.append(["block", *_strip_ctrl(tag)])
        pos = m.end()
    after = source[pos:]
    if after:
        raw.append(["text", after, False, False])

    final: list[tuple] = []
    i = 0
    while i < len(raw):
        kind, value, strip_l, strip_r = raw[i]
        if kind == "text":
            final.append(("text", value))
            i += 1
            continue
        # lstrip_blocks: whitespace before a lone block/comment tag collapses.
        # {{ output }} is unaffected unless it opted in with {{-.
        ls = strip_l if kind == "output" else True
        if ls and final and final[-1][0] == "text":
            head = final[-1][1]
            nl = head.rfind("\n")
            seg = head[nl + 1:] if nl != -1 else head
            if seg.strip() == "":
                final[-1] = ("text", head if nl == -1 and seg == "" else head[:nl + 1])
            elif seg == "" or seg.strip() == "":
                pass
        # trim_blocks: the newline after a block/comment tag is swallowed.
        # {{ output }} is unaffected unless it opted in with -}}.
        ts = strip_r if kind == "output" else True
        if ts and i + 1 < len(raw) and raw[i + 1][0] == "text":
            nxt = raw[i + 1][1]
            if nxt.startswith("\r\n"):
                raw[i + 1][1] = nxt[2:]
            elif nxt.startswith("\n"):
                raw[i + 1][1] = nxt[1:]
        if kind != "comment":
            final.append((kind, value))
        i += 1
    return final


def _run(nodes: list, out: list, ctx: dict) -> None:
    for node in nodes:
        node(out, ctx)


def _output_node(expr: _Expr):
    def emit(out, ctx):
        out.append(_escape(expr.evaluate(ctx)))
    return emit


class _Branch:
    def __init__(self, cond: _Expr | None) -> None:
        self.cond = cond
        self.body: list = []


class _IfNode:
    def __init__(self, branches: list) -> None:
        self.branches = branches

    def emit(self, out, ctx):
        for br in self.branches:
            if br.cond is None or _truthy(br.cond.evaluate(ctx)):
                _run(br.body, out, ctx)
                return


class _ForNode:
    def __init__(self, spec: str, body: list) -> None:
        m = re.fullmatch(r"([A-Za-z_]\w*)\s+in\s+(.+)", spec)
        if not m:
            raise TemplateError(f"cannot parse for-loop: {spec!r}")
        self.var = m.group(1)
        self.iterable = _Expr(m.group(2))
        self.body = body

    def emit(self, out, ctx):
        items = self.iterable.evaluate(ctx)
        if isinstance(items, _Undefined):
            raise TemplateError(f"undefined variable: for-loop over {self.var}")
        for item in items:
            _run(self.body, out, {**ctx, self.var: item})


def _parse(tokens: list[tuple]) -> list:
    root: list = []
    # frame: (kind, body, if_node)
    stack: list[tuple] = [("root", root, None)]
    for kind, value in tokens:
        _, body, ifnode = stack[-1]
        if kind == "text":
            body.append(lambda out, ctx, t=value: out.append(t))
        elif kind == "output":
            body.append(_output_node(_Expr(value)))
        elif kind == "block":
            words = value.split(None, 1)
            kw, rest = words[0], words[1] if len(words) > 1 else ""
            if kw == "if":
                branches: list = []
                branches.append(_Branch(_Expr(rest)))
                node = _IfNode(branches)
                body.append(node.emit)
                stack.append(("if", branches[0].body, node))
            elif kw == "elif":
                if ifnode is None:
                    raise TemplateError("elif without if")
                ifnode.branches.append(_Branch(_Expr(rest)))
                stack[-1] = ("if", ifnode.branches[-1].body, ifnode)
            elif kw == "else":
                if ifnode is None:
                    raise TemplateError("else without if")
                ifnode.branches.append(_Branch(None))
                stack[-1] = ("if", ifnode.branches[-1].body, ifnode)
            elif kw == "endif":
                if ifnode is None:
                    raise TemplateError("endif without if")
                stack.pop()
            elif kw == "for":
                node_body: list = []
                body.append(_ForNode(rest, node_body).emit)
                stack.append(("for", node_body, None))
            elif kw == "endfor":
                if stack[-1][0] != "for":
                    raise TemplateError("endfor without for")
                stack.pop()
            elif kw in ("extends", "macro", "call", "raw", "filter", "set", "block"):
                raise TemplateError(
                    "unsupported construct in stdlib engine: " + kw + "; "
                    "run under real jinja2 for the full language")
            else:
                raise TemplateError(f"unknown template tag: {kw}")
    if len(stack) != 1:
        raise TemplateError(f"unclosed {stack[-1][0]} at end of template")
    return root


class StdlibTemplate:
    def __init__(self, source: str) -> None:
        self.nodes = _parse(_tokenize(source))

    def render(self, context: dict) -> str:
        out: list[str] = []
        _run(self.nodes, out, dict(context))
        return "".join(out)


# ---------------------------------------------------------------------------
#  main (CLI unchanged from the original)
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--template",
        required=True,
        type=Path,
        help="Path to the Jinja2 template (e.g. report.html.j2)",
    )
    parser.add_argument(
        "--data", required=True, type=Path, help="Path to the JSON context file"
    )
    parser.add_argument("--out", required=True, type=Path, help="Output HTML path")
    parser.add_argument(
        "--title", default=None, help="Optional title; overrides 'title' in the context"
    )
    args = parser.parse_args(argv)

    if not args.template.is_file():
        print(f"error: template not found: {args.template}", file=sys.stderr)
        return 2
    if not args.data.is_file():
        print(f"error: data file not found: {args.data}", file=sys.stderr)
        return 2

    try:
        context = json.loads(args.data.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"error: --data is not valid JSON: {exc}", file=sys.stderr)
        return 2
    if not isinstance(context, dict):
        print(
            "error: --data must be a JSON object (the template context)",
            file=sys.stderr,
        )
        return 2

    try:
        html, engine = render(args.template, context, title=args.title)
    except Exception as exc:  # surface template errors (incl. StrictUndefined) clearly
        print(f"error: render failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html, encoding="utf-8")
    print(f"wrote {args.out} ({len(html):,} bytes, engine: {engine})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
