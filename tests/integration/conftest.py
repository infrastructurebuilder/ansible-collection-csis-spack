"""Run the integration tests in three groups at once, one per Spack version (spec 015).

Each Spack version has its own clone, user configuration and caches under
.tmp/, so the tests of different versions share nothing and can run at the
same time. The tests of one version share that version's configuration,
and some write to it, so they run in order on one worker. A test that
takes no version uses the pin's Spack, caches and configuration, so it is
in the pin's group (spec 015, FR-003).

`just integration` runs them with pytest-xdist (-n 3). The groups are given
to pytest-xdist by a scheduler of its own, through pytest-xdist's
pytest_xdist_make_scheduler hook: its scope of a test is the test's Spack
version. (pytest-xdist's xdist_group marks do not work with pytest 9:
--dist loadgroup adds the group to a test's id by setting item._nodeid,
which pytest 9 no longer reads; spec 015, research R2b.)
"""

from __future__ import annotations

import re
from collections.abc import Callable
from typing import Any

import pytest
from real_spack import SPACK_VERSION, SPACK_VERSIONS, real_spack_env
from xdist.scheduler import LoadScopeScheduling

# The Spack version in a test's id, as the spack_version fixture's parameter puts it there.
VERSION = re.compile(r"\[(v\d+\.\d+\.\d+)\]")


def group_of(nodeid: str) -> str:
    """A test's group: the Spack version in its id, or the pin's when it takes none."""
    found = VERSION.search(nodeid)
    return found.group(1) if found else SPACK_VERSION


class ByVersion(LoadScopeScheduling):
    """pytest-xdist's scope scheduling, a scope being one Spack version's tests.

    LoadScopeScheduling sends each scope to one worker, in order; it splits
    a test's id into its scope with _split_scope, which pytest-xdist's own
    schedulers override in the same way.
    """

    def _split_scope(self, nodeid: str) -> str:
        return group_of(nodeid)


def pytest_xdist_make_scheduler(config: pytest.Config, log: Any) -> ByVersion:
    return ByVersion(config, log)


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
