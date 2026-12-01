r"""Shared builder for the watch apps' menu trees (Calc3Tutor, DiffEqTutor).

Each node is one watch screen:
  title    short heading (plain words)
  tag      section label; also picks the screen's colour (see each app's Theme.swift)
  formula  list of lines shown on the Equations card
  body     list of lines of explanation
  steps    list of process steps (numbered on screen)
  warn     the one mistake to avoid (plain text)
  choices  list of (label, next_id) -> buttons
  icon     SF Symbol shown on buttons that lead here

Math markup (rendered as textbook math by Shared/Math.swift)
  Text outside $...$ is ordinary words. Inside $...$:
    x^2  x^{n+1}     superscript        x_1  f_{xx}      subscript
    \frac{a}{b}      stacked fraction   \sqrt{x}         square root
    ∫_0^1  ∬_D  ∭_E  ∮_C                integral with limits above/below
    \bar{x}  \bf{F}  \text{Area}        x̄, bold vector, upright words
    \mat{1, 2; 3, 4}                    matrix (rows split by ;) — \mat{a; b} is a column vector
  Letters are italic; sin cos tan sec csc arcsin arctan ln are upright.
  A space is a place the line may wrap. Unicode (θ φ ρ ∂ ∇ ≤ → ⟨⟩ λ) is used directly.
  A line starting with two spaces continues the line above.
"""
import json
import os
import re
import sys

COMMANDS = {"frac": 2, "sqrt": 1, "bar": 1, "bf": 1, "text": 1, "mat": 1, ",": 0}


def check_math(text):
    """Return a list of problems with the $...$ markup in one string."""
    problems = []
    for line in text.split("\n"):
        if line.count("$") % 2:
            problems.append(f"unbalanced $ in: {line}")
            continue
        for k, seg in enumerate(line.split("$")):
            if k % 2 == 0:
                if "\\" in seg or "_{" in seg or "^{" in seg:
                    problems.append(f"markup outside $...$: {seg!r}")
                continue
            depth = 0
            for ch in seg:
                depth += ch == "{"
                depth -= ch == "}"
                if depth < 0:
                    problems.append(f"extra }} in: {seg}")
                    break
            if depth > 0:
                problems.append(f"unclosed {{ in: {seg}")
            for m in re.finditer(r"\\([A-Za-z]+|.)", seg):
                name = m.group(1)
                if name not in COMMANDS:
                    problems.append(f"unknown command \\{name} in: {seg}")
                elif COMMANDS[name] and not seg[m.end():].startswith("{"):
                    problems.append(f"\\{name} needs {{...}} in: {seg}")
            for m in re.finditer(r"\\mat\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", seg):
                rows = [r.split(",") for r in m.group(1).split(";")]
                if len({len(r) for r in rows}) != 1:
                    problems.append(f"matrix rows have different lengths in: {seg}")
            if re.search(r"[_^](\s|$)", seg):
                problems.append(f"dangling _ or ^ in: {seg}")
    return problems


def _lines(v):
    if v is None:
        return None
    return v if isinstance(v, list) else [v]


class Tree:
    def __init__(self):
        self.nodes = {}
        self.order = []

    def N(self, id, title, tag="", formula=None, body=None, steps=None, warn=None, choices=None):
        if id in self.nodes:
            raise SystemExit(f"duplicate node id: {id}")
        node = {"id": id, "title": title, "tag": tag}
        if formula:
            node["formula"] = "\n".join(_lines(formula))
        if body:
            node["body"] = "\n".join(_lines(body))
        if steps:
            node["steps"] = list(steps)
        if warn:
            node["warn"] = warn
        if choices:
            node["choices"] = [{"label": l, "next": n} for l, n in choices]
        self.nodes[id] = node
        self.order.append(id)

    def icons(self, mapping):
        for nid, icon in mapping.items():
            if nid in self.nodes:
                self.nodes[nid]["icon"] = icon

    def validate(self, root="root"):
        errors = []
        for nid, n in self.nodes.items():
            for c in n.get("choices", []):
                if c["next"] not in self.nodes:
                    errors.append(f"{nid}: links to missing node '{c['next']}'")
            if not any(n.get(k) for k in ("body", "steps", "formula", "choices")):
                errors.append(f"{nid}: empty screen")
            if "icon" in n and not re.fullmatch(r"[a-z0-9.]+", n["icon"]):
                errors.append(f"{nid}: icon must be an SF Symbol name")
            for t in filter(None, [n.get("formula"), n.get("body"), *(n.get("steps") or [])]):
                errors += [f"{nid}: {p}" for p in check_math(t)]
            for t in filter(None, [n.get("warn"), n["title"]] + [c["label"] for c in n.get("choices", [])]):
                if "$" in t or "\\" in t:
                    errors.append(f"{nid}: titles, labels and warnings are plain text: {t}")
        seen, stack = set(), [root]
        while stack:
            cur = stack.pop()
            if cur not in seen and cur in self.nodes:
                seen.add(cur)
                stack += [c["next"] for c in self.nodes[cur].get("choices", [])]
        errors += [f"{nid}: unreachable from root" for nid in self.nodes if nid not in seen]
        return errors

    def main(self, out_path, root="root"):
        errs = self.validate(root)
        if errs:
            print("\n".join(errs))
            sys.exit(1)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump({"root": root, "nodes": [self.nodes[i] for i in self.order]}, f,
                      ensure_ascii=False, indent=1)
            f.write("\n")
        print(f"OK: {len(self.nodes)} screens → {os.path.relpath(out_path)}")
