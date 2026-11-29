"""Every case of the collection is documented where a site reads first for it.

Spec 013, FR-003: these tests fail when an option, a return value, a step
kind, a role variable or a failure message is added without documentation,
or when documentation names one the code no longer has. What a test cannot
judge (that a failure says what to do, that the prose is right) is held by
specs/013-documentation-covers-every-case/checklists/documentation-review.md.

"Where a site reads first" (FR-002): for a module's option, return value or
own failure, that module's DOCUMENTATION; for a failure of the shared Spack
runner (plugins/module_utils/spack.py), README.md; for the setup role, its
filter's refusals and its variables, roles/setup/README.md.
"""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest
import yaml
from ansible_collections.infrastructurebuilder.csis_spack.plugins.filter.setup_problems import KINDS
from runner import ROOT

MODULES = sorted((ROOT / "plugins" / "modules").glob("*.py"))
FILTERS = ROOT / "plugins" / "filter"
ROLE = ROOT / "roles" / "setup"
INVENTORY = ROOT / "specs" / "013-documentation-covers-every-case" / "inventory.md"
# Keys every module's result has, that RETURN does not list.
ANSIBLES_OWN = {"changed", "failed", "msg", "diff"}
# A %-placeholder, as Python's "%" formatting reads it.
PERCENT = re.compile(r"%(?:\([^)]*\))?[-#0 +]*\d*(?:\.\d+)?[sdrifxXeEgGc%]")
JINJA = re.compile(r"\{\{.*?\}\}", re.S)
MARKUP = re.compile(r"\b[CIOVMBU]\(([^)]*)\)")


def block(source: str, name: str) -> str:
    """The text of a module's ``NAME = r\"\"\"...\"\"\"`` block."""
    return source.split(f'{name} = r"""', 1)[1].split('"""', 1)[0]


def normalize(text: str) -> str:
    """Lowercase words only: Ansible's markup reduced to its content, punctuation dropped."""
    text = MARKUP.sub(r"\1", text).lower()
    text = re.sub(r"[^a-z0-9 ]+", " ", text.replace("\n", " "))
    return " ".join(text.split())


def argument_spec(source: str) -> set[str]:
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.keyword) and node.arg == "argument_spec" and isinstance(node.value, ast.Call):
            return {keyword.arg for keyword in node.value.keywords if keyword.arg}
    raise AssertionError("no argument_spec=dict(...) found")


def result_keys(source: str) -> set[str]:
    """The keys a module puts in its result: its result literal, result["..."] =, exit_json(...=)."""
    keys: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "result" for t in node.targets
        ):
            value = node.value
            if isinstance(value, ast.Call) and getattr(value.func, "id", "") == "dict":
                keys |= {keyword.arg for keyword in value.keywords if keyword.arg}
            elif isinstance(value, ast.Dict):
                keys |= {
                    key.value
                    for key in value.keys
                    if isinstance(key, ast.Constant) and isinstance(key.value, str)
                }
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if (
                    isinstance(target, ast.Subscript)
                    and isinstance(target.value, ast.Name)
                    and target.value.id == "result"
                    and isinstance(target.slice, ast.Constant)
                    and isinstance(target.slice.value, str)
                ):
                    keys.add(target.slice.value)
        if isinstance(node, ast.Call) and getattr(node.func, "attr", "") == "exit_json":
            keys |= {keyword.arg for keyword in node.keywords if keyword.arg}
    return keys - ANSIBLES_OWN


def constant_parts(node: ast.AST) -> list[str] | None:
    """The constant text of a message, split at its placeholders; None when it is passed on."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return PERCENT.split(node.value)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
        return constant_parts(node.left)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return (constant_parts(node.left) or [""]) + (constant_parts(node.right) or [""])
    if isinstance(node, ast.JoinedStr):
        parts, current = [], ""
        for value in node.values:
            if isinstance(value, ast.Constant):
                current += str(value.value)
            else:
                parts.append(current)
                current = ""
        return [*parts, current]
    return None  # str(error), a name: another program's message, passed on


@dataclass(frozen=True)
class Failure:
    path: Path
    line: int
    parts: tuple[str, ...]
    reads_first: Path

    @property
    def words(self) -> str:
        """The longest run of constant words between placeholders; ties go to the earlier."""
        runs = [normalize(part) for part in self.parts]
        return max(runs, key=lambda run: len(run.split()), default="")

    @property
    def key(self) -> str:
        """How the inventory names a message: its constant parts, with "…" for each placeholder."""
        joined = " … ".join(" ".join(part.split()) for part in self.parts).strip(" …")
        return re.sub(r"… ([,.;:)])", r"…\1", joined)

    @property
    def where(self) -> str:
        return f"{self.path.relative_to(ROOT)}:{self.line}"


def assignments(tree: ast.AST) -> dict[int, dict[str, list[ast.AST]]]:
    """For each function (by the line of its def), the values assigned to each plain name in it."""
    found: dict[int, dict[str, list[ast.AST]]] = {}
    for function in ast.walk(tree):
        if isinstance(function, (ast.FunctionDef, ast.AsyncFunctionDef)):
            names: dict[str, list[ast.AST]] = {}
            for node in ast.walk(function):
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            names.setdefault(target.id, []).append(node.value)
            found[function.lineno] = names
    return found


def enclosing_function(tree: ast.AST, line: int) -> int | None:
    """The line of the innermost def that holds ``line``."""
    best = None
    for function in ast.walk(tree):
        if isinstance(function, (ast.FunctionDef, ast.AsyncFunctionDef)):
            end = getattr(function, "end_lineno", None) or function.lineno
            if function.lineno <= line <= end and (best is None or function.lineno > best):
                best = function.lineno
    return best


def python_failures(path: Path, reads_first: Path) -> list[Failure]:
    found = []
    tree = ast.parse(path.read_text())
    assigned = assignments(tree)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        name = getattr(node.func, "attr", None) or getattr(node.func, "id", None)
        message: ast.AST | None = None
        if name == "fail_json":
            message = next((keyword.value for keyword in node.keywords if keyword.arg == "msg"), None)
        elif name in ("SpackError", "CheckoutError") and node.args:
            message = node.args[0]
        elif (
            name in ("append",)
            and isinstance(node.func, ast.Attribute)
            and getattr(node.func.value, "id", "") == "problems"
        ):
            message = node.args[0] if node.args else None
        if message is None:
            continue
        messages = [message]
        if isinstance(message, ast.Name):
            # A message held in a variable: each string assigned to it in the same function (spec 013, T036).
            function = enclosing_function(tree, node.lineno)
            messages = assigned.get(function, {}).get(message.id, []) if function is not None else []
        for each in messages:
            parts = constant_parts(each)
            if parts is not None and any(part.strip() for part in parts):
                found.append(Failure(path, getattr(each, "lineno", node.lineno), tuple(parts), reads_first))
    if path.name == "setup_problems.py":
        # A list that is not a list: returned at once, not appended.
        for node in ast.walk(ast.parse(path.read_text())):
            if isinstance(node, ast.Return) and isinstance(node.value, ast.List) and node.value.elts:
                parts = constant_parts(node.value.elts[0])
                if parts:
                    found.append(Failure(path, node.lineno, tuple(parts), reads_first))
    return found


def role_tasks(tasks: list[Any]) -> list[dict[str, Any]]:
    """Every task, also those inside a block, its rescue and its always (spec 013, T036)."""
    found = []
    for task in tasks or []:
        if isinstance(task, dict):
            found.append(task)
            for section in ("block", "rescue", "always"):
                found += role_tasks(task.get(section) or [])
    return found


def role_failures() -> list[Failure]:
    found = []
    for path in sorted((ROLE / "tasks").rglob("*.yml")):
        text = path.read_text()
        for task in role_tasks(yaml.safe_load(text) or []):
            for action, field in (("ansible.builtin.fail", "msg"), ("ansible.builtin.assert", "fail_msg")):
                message = (task.get(action) or {}).get(field) if isinstance(task, dict) else None
                if isinstance(message, str):
                    first = message.strip().splitlines()[0][:40]
                    line = next(
                        (number for number, row in enumerate(text.splitlines(), 1) if first in row), 1
                    )
                    found.append(Failure(path, line, tuple(JINJA.split(message)), ROLE / "README.md"))
    return found


def all_failures() -> list[Failure]:
    found = []
    for path in MODULES:
        found += python_failures(path, path)
    found += python_failures(ROOT / "plugins" / "module_utils" / "spack.py", ROOT / "README.md")
    found += python_failures(FILTERS / "setup_problems.py", ROLE / "README.md")
    found += role_failures()
    return found


def documentation_of(path: Path) -> str:
    """The text a site reads first: a module's DOCUMENTATION, or the whole of a README."""
    if path.suffix == ".py":
        return normalize(block(path.read_text(), "DOCUMENTATION"))
    return normalize(path.read_text())


def held_by_review() -> str:
    """The inventory's rows held by the review list, for messages too short to search for."""
    if not INVENTORY.is_file():
        return ""
    return "\n".join(row for row in INVENTORY.read_text().splitlines() if "held by review" in row.lower())


@pytest.mark.parametrize("path", MODULES, ids=lambda path: path.stem)
def test_every_option_is_documented_and_no_other(path: Path) -> None:
    source = path.read_text()
    documented = set((yaml.safe_load(block(source, "DOCUMENTATION")).get("options") or {}).keys())
    spec = argument_spec(source)
    assert spec - documented == set(), f"{path.stem}: options with no documentation"
    assert documented - spec == set(), f"{path.stem}: documented options the module does not take"


def filter_documentation(name: str) -> dict[str, Any]:
    return yaml.safe_load((FILTERS / f"{name}.yml").read_text())["DOCUMENTATION"]


@pytest.mark.parametrize("name", ["setup_label", "setup_executable"])
def test_every_filter_options_argument_is_documented_and_no_other(name: str) -> None:
    function = next(
        node
        for node in ast.walk(ast.parse((FILTERS / "setup_problems.py").read_text()))
        if isinstance(node, ast.FunctionDef) and node.name == name
    )
    arguments = {argument.arg for argument in function.args.args[1:]}
    documented = set(filter_documentation(name).get("options") or {}) - {"_input"}
    assert arguments == documented, name


@pytest.mark.parametrize("path", MODULES, ids=lambda path: path.stem)
def test_every_returned_key_is_in_returns_and_no_other(path: Path) -> None:
    source = path.read_text()
    returned = set(yaml.safe_load(block(source, "RETURN")) or {})
    set_by_module = result_keys(source)
    assert set_by_module - returned == set(), f"{path.stem}: returned keys not in RETURN"
    assert returned - set_by_module == set(), f"{path.stem}: RETURN keys the module never sets"


def test_every_step_kind_has_its_tasks_and_its_row_in_the_readme() -> None:
    readme = (ROLE / "README.md").read_text()
    table = readme.split("| `kind` | Module |", 1)[1].split("\n\n", 1)[0]
    in_readme = set(re.findall(r"^\| `([a-z_]+)` \|", table, re.M))
    tasks = {path.stem for path in (ROLE / "tasks" / "kinds").glob("*.yml")}
    assert set(KINDS) == tasks == in_readme, (sorted(KINDS), sorted(tasks), sorted(in_readme))


def test_every_role_variable_is_in_the_readme_and_no_other() -> None:
    readme = (ROLE / "README.md").read_text()
    defaults = set(yaml.safe_load((ROLE / "defaults" / "main.yml").read_text()))
    names = defaults | {"spack_setup_spack", "spack_setup_results"}
    missing = sorted(name for name in names if f"`{name}`" not in readme)
    assert missing == [], f"role variables not in roles/setup/README.md: {missing}"
    variables = readme.split("## Variables", 1)[1].split("\n## ", 1)[0]
    named = set(re.findall(r"`(spack_setup(?:_[a-z]+)*)`", variables))
    assert named - names == set(), (
        f"the README's Variables names what the role does not have: {named - names}"
    )


FAILURES = all_failures()


@pytest.mark.parametrize("failure", FAILURES, ids=lambda failure: failure.where)
def test_every_failure_is_described_where_a_site_reads_first(failure: Failure) -> None:
    if len(failure.words.split()) < 3:
        assert failure.key in held_by_review(), (
            f"{failure.where}: {failure.key!r} has no run of three words to search for; "
            "list it in the inventory, held by review"
        )
        return
    target = failure.reads_first.relative_to(ROOT)
    assert failure.words in documentation_of(failure.reads_first), (
        f"{failure.where}: {failure.words!r} is not in {target}"
    )


def test_the_failures_are_found() -> None:
    """The search itself works: each place that can fail gives at least one message."""
    places = {failure.path.name for failure in FAILURES}
    assert {"spack.py", "setup_problems.py", "main.yml", "spack_checkout.py", "spack_config.py"} <= places


QUOTED = re.compile(r'fails with "([^"]+)"')


@pytest.mark.parametrize(
    "path", [*MODULES, ROOT / "README.md", ROLE / "README.md"], ids=lambda path: str(path.relative_to(ROOT))
)
def test_every_failure_the_documentation_quotes_is_one_the_code_has(path: Path) -> None:
    """Spec 013, T037: documentation of a failure the code no longer raises fails the tests too."""
    runner = [failure for failure in FAILURES if failure.path.name == "spack.py"]
    if path.suffix == ".py":
        text = " ".join(yaml.safe_load(block(path.read_text(), "DOCUMENTATION")).get("notes") or [])
        own = [failure for failure in FAILURES if failure.path == path]
        quoted = QUOTED.findall(" ".join(text.split()))
    elif path == ROLE / "README.md":
        # The refusals of a list, one per item of "What it does with the list" (spec 013, T038).
        section = path.read_text().split("## What it does with the list", 1)[1].split("\n## ", 1)[0]
        own = [
            failure
            for failure in FAILURES
            if failure.path.name == "setup_problems.py" or failure.path.suffix == ".yml"
        ]
        runner = []
        quoted = re.findall(r'^\s*- "([^"]+)"', section, re.M)
        assert len(quoted) >= 10, quoted
    else:
        text = path.read_text()
        own = []
        quoted = QUOTED.findall(" ".join(text.split()))
    unknown = [
        quote
        for quote in quoted
        if not any(failure.words and failure.words in normalize(quote) for failure in own + runner)
    ]
    assert unknown == [], f"{path.relative_to(ROOT)} quotes failures the code does not have: {unknown}"
