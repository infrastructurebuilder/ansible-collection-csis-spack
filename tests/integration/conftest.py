"""Run the integration tests in three groups at once, one per Spack version (spec 015).

Each Spack version has its own clone, user configuration and caches under
.tmp/, so the tests of different versions share nothing and can run at the
same time. The tests of one version share that version's configuration,
and some write to it, so they run in order on one worker. A test that
takes no version uses the pin's Spack, caches and configuration, so it is
in the pin's group (spec 015, FR-003).

`just integration` runs them with pytest-xdist's --dist loadgroup, which
sends each xdist_group to a worker of its own.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest
from real_spack import SPACK_VERSION, SPACK_VERSIONS, real_spack_env


def group_of(params: dict[str, Any]) -> str:
    """A test's group: its Spack version, or the pin's when it takes none."""
    return str(params.get("spack_version", SPACK_VERSION))


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    for item in items:
        callspec = getattr(item, "callspec", None)
        item.add_marker(pytest.mark.xdist_group(name=group_of(callspec.params if callspec else {})))


def clone_on_controller(config: Any, make: Callable[[str], Any]) -> None:
    """Make every Spack clone before the workers start, so that no two make one at once.

    Only in the controlling process (a worker has a workerinput), and never
    for a collection alone, which needs no Spack (and no network).
    """
    if hasattr(config, "workerinput") or getattr(config.option, "collectonly", False):
        return
    for version in SPACK_VERSIONS:
        make(version)


def pytest_configure(config: pytest.Config) -> None:
    clone_on_controller(config, real_spack_env)
