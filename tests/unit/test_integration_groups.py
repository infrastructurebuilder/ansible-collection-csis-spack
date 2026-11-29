"""The integration tests run in three groups at once, one per Spack version (spec 015).

tests/integration/conftest.py gives pytest-xdist a scheduler whose scope of
a test is its Spack version, read from the test's id, or the pin's for a
test that takes none (they use the pin's Spack, caches and configuration).
Each scope runs in order on a worker of its own. The conftest also makes
every Spack clone before the workers start, in the controlling process
only, and never for a collection, so that this test needs no network.
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from types import SimpleNamespace
from typing import Any

from runner import ROOT

INTEGRATION = ROOT / "tests" / "integration"
# The conftest imports real_spack from its own directory, as pytest lets it.
sys.path.insert(0, str(INTEGRATION))


def load(name: str) -> Any:
    spec = importlib.util.spec_from_file_location(f"integration_{name}", INTEGRATION / f"{name}.py")
    assert spec and spec.loader, f"tests/integration/{name}.py is missing"
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


real_spack = load("real_spack")

COLLECT = """
import json, sys
import pytest

class Collector:
    def pytest_collection_finish(self, session):
        self.ids = [item.nodeid for item in session.items]

collector = Collector()
arguments = ["--collect-only", "-q", "-p", "no:cacheprovider", "-m", "integration", "tests/integration"]
code = pytest.main(arguments, plugins=[collector])
print("IDS " + json.dumps(collector.ids))
sys.exit(int(code))
"""


def conftest() -> Any:
    return load("conftest")


def test_a_tests_group_is_its_spack_version_or_the_pins() -> None:
    group_of = conftest().group_of
    assert group_of("tests/integration/test_real_spack.py::test_x[v1.1.0]") == "v1.1.0"
    assert group_of("tests/integration/test_real_spack.py::test_x") == real_spack.SPACK_VERSION


def test_the_scheduler_splits_by_version() -> None:
    module = conftest()
    assert issubclass(module.ByVersion, module.LoadScopeScheduling)
    split = module.ByVersion._split_scope
    assert split(None, "tests/integration/test_real_setup.py::test_y[v1.0.0]") == "v1.0.0"
    assert split(None, "tests/integration/test_real_spack.py::test_move") == real_spack.SPACK_VERSION


def test_every_integration_test_falls_in_a_versions_group() -> None:
    found = subprocess.run(
        [sys.executable, "-c", COLLECT], cwd=ROOT, capture_output=True, text=True, check=False
    )
    line = next((row for row in found.stdout.splitlines() if row.startswith("IDS ")), None)
    assert line, found.stdout + found.stderr
    ids = json.loads(line[len("IDS ") :])
    assert len(ids) >= 30, ids
    group_of = conftest().group_of
    groups = {nodeid: group_of(nodeid) for nodeid in ids}
    assert set(groups.values()) == set(real_spack.SPACK_VERSIONS), groups
    versionless = [nodeid for nodeid in ids if "[" not in nodeid]
    assert len(versionless) == 3, versionless
    assert {groups[nodeid] for nodeid in versionless} == {real_spack.SPACK_VERSION}


def test_the_clones_are_made_on_the_controller_only_and_never_for_a_collection() -> None:
    clone_on_controller = conftest().clone_on_controller
    made: list[str] = []
    controller = SimpleNamespace(option=SimpleNamespace(collectonly=False))
    clone_on_controller(controller, made.append)
    assert made == list(real_spack.SPACK_VERSIONS)
    made.clear()
    worker = SimpleNamespace(option=SimpleNamespace(collectonly=False), workerinput={"workerid": "gw0"})
    clone_on_controller(worker, made.append)
    collecting = SimpleNamespace(option=SimpleNamespace(collectonly=True))
    clone_on_controller(collecting, made.append)
    assert made == []


def schedules_by_split_scope(scheduler: type) -> bool:
    """Whether a pytest-xdist scheduler class has _split_scope and calls it when it schedules."""
    import inspect

    return "_split_scope" in scheduler.__dict__ and "self._split_scope(" in inspect.getsource(scheduler)


def test_pytest_xdist_still_groups_by_the_method_the_grouping_overrides() -> None:
    """ByVersion overrides LoadScopeScheduling._split_scope, a method pytest-xdist calls itself.

    If a pytest-xdist upgrade renamed it or stopped calling it, the override
    would be ignored and the tests grouped by file, with every test passing:
    as --dist loadgroup stopped grouping under pytest 9 (spec 015, research
    R2b). This test fails first.
    """
    assert schedules_by_split_scope(conftest().LoadScopeScheduling)


def test_the_check_fails_for_a_scheduler_without_the_method() -> None:
    class Elsewhere:
        def _scope_of(self, nodeid: str) -> str:
            return nodeid

    assert not schedules_by_split_scope(Elsewhere)
