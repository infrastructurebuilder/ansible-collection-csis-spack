# Research: The integration tests run in parallel, one Spack version beside another

**Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

Done on 2026-11-29, reading `tests/integration/`, `pyproject.toml` and the
`Justfile` as they are on `develop` (f1d807b), and the tool environment
(`uv run`).

## R1. What runs today, and what it shares

`just integration` runs `uv run pytest -q -m integration tests/integration`,
with no parallel workers. Collected, there are 36 tests:

| Group | Tests | What it uses |
| --- | ---: | --- |
| `[v1.0.0]` | 11 | `.tmp/spack-v1.0.0`, `.tmp/spack-user-v1.0.0`, `.tmp/spack-cache-v1.0.0` |
| `[v1.1.0]` | 11 | the same, for v1.1.0 |
| `[v1.2.0]` | 11 | `.tmp/spack`, `.tmp/spack-user`, `.tmp/spack-cache` (the pin) |
| no version | 3 | the pin's environment (`real_spack_env()`): its user configuration and caches. `test_move_the_real_spack_forward_and_back` and `…_is_refused_over_a_sites_file_it_would_overwrite` also clone every version, if missing; `test_a_spack_step_installs_the_real_spack_and_the_next_step_runs_it` points the user and system scopes at its own directories, but keeps the pin's caches |

Each version's tests get their environment from the module-scoped,
parametrized fixtures `spack_version` and `spack_env`
(`tests/integration/real_spack.py`). Their stores, mirrors and environments
are under `tmp_path`, and each GPG home is a temporary directory of its own
(`keyring()`), so those are not shared. What is shared within a version is
its user configuration and caches. Some of the `setup` role's tests write to
the user scope there (`spack_setup_scope: user`).

**So:** the three versions share nothing with each other. The three tests
that take no version use the pin's caches and, for two of them, its user
configuration: they share with `[v1.2.0]`.

## R2. The tool

`pytest-xdist` 3.8.0 is a dependency already (`pyproject.toml`), and the
unit tests run under it (`pytest -n auto`). Its `--dist loadgroup` sends
every test with the same `xdist_group` mark to the same worker, in order,
and different groups to different workers. A test's group can be set at
collection, from `item.callspec.params["spack_version"]`, in a
`pytest_collection_modifyitems` hook. Run with `-n 0`, pytest-xdist runs
in the one process, in order, as today. A later `-n` on the command line
overrides an earlier one, so `just integration -n 0` is the way to run them
one at a time (FR-006).

**Decision:** `just integration` runs `pytest -m integration -n 3`, each
test's group its Spack version. Three workers for three groups, since no
group can be split. (How the groups reach pytest-xdist: R2b.)

## R2b. `--dist loadgroup` does not group with pytest 9 (found on 2026-11-29)

The first full run with `-n 3 --dist loadgroup` passed, 36 tests in 27
minutes 41 seconds, but each worker ran tests of all three versions. The
`xdist_group` marks were on every test, as the unit test showed. But
pytest-xdist 3.8.0, the latest, adds a test's group to its id by setting
`item._nodeid` (`xdist/remote.py`). pytest 9.2 builds `nodeid` from
`item._id` and no longer reads `_nodeid`, so no test's id carried its group,
and `loadgroup` dealt them out freely, as `load` does. Neither `tryfirst`
nor a hook wrapper on the conftest's hook changed that.

**Decision:** give pytest-xdist the groups another way, through its own
supported hook, `pytest_xdist_make_scheduler`. The conftest returns a
scheduler, `ByVersion`, that subclasses pytest-xdist's
`LoadScopeScheduling` and overrides `_split_scope` (as pytest-xdist's own
`loadgroup` and `loadfile` schedulers do), so that a test's scope is the
Spack version in its id (`…[v1.1.0]`), or the pin's for a test with none.
The `Justfile` runs `--dist loadscope`, the kind of scheduling it is. Run
on the real Spack with three tests per version, each worker ran one
version's three tests. The alternative, pytest 8, would put the project's
pytest back a major version to keep a pytest-xdist mechanism pytest 9 dropped.

## R3. Where the version-less tests go

Two ways meet FR-003:

- **(a) Their own group, with private configuration and caches.** This
  means changing the three tests to point the user scope and the caches
  at directories of their own. A fresh cache has no bootstrapped solver,
  so a test that concretizes would bootstrap it again, which needs the
  network, on every run.
- **(b) The pin's group.** They use the pin's Spack and caches already, so
  they join `[v1.2.0]` and run in order with it. Nothing about them
  changes; that group has 14 tests, not 11.

**Decision (to confirm):** (b). It is the smaller change and the one that
cannot interfere. It does change what FR-003 says, from "run beside the
others" to "run with the version whose Spack they use".

## R4. The first run on a machine

A version's Spack is cloned into `.tmp/` the first time a test asks for it
(`real_spack_env()`). Each worker asks for its own version, and the
version-less tests (R3, in the pin's group) also clone the other two. Two
workers could then clone the same version at once. A worker's first
concretize also bootstraps that version's solver into that version's own
cache, which no other worker uses.

**Decision:** clone all three before the workers start. A
`pytest_configure` hook in `tests/integration/conftest.py` runs only in the
controlling process (pytest-xdist marks a worker with `workerinput`), and
calls `real_spack_env(version)` for each version.

## R5. A time limit per test (FR-008)

`pytest-timeout` is not installed. With its signal method, the default on
the operator's local machine, a test that passes the limit fails with
"Timeout", named, and the worker goes on to the next test.

**Decision:** add `pytest-timeout` to the development dependencies, through
`uv`. `just integration` passes `--timeout 1200` (20 minutes, the
operator's answer), so that the unit tests are unaffected. The outer
`/usr/local/bin/timeout` used when running full-test stays as a last
resort.

## R6. What to measure

The integration stage took from 42 to 68 minutes in the nine full runs of
2026-11-27 to 2026-11-28 (42, 43, 54, 56, 50, 55, 55, 54, 68), on trees that
grew a few tests each time. With three groups of 11, 11 and 14, the run should take about as long
as the longest group: about 40% of the serial time, under SC-001's 45%. The
same tree is measured both ways for SC-001: `just integration -n 0`, then
`just integration`.

## Decisions

| # | Decision | Alternatives considered |
| --- | --- | --- |
| 1 | pytest-xdist, `--dist loadgroup`, a group per Spack version, `-n 3` (R2) | One worker per test: tests of one version would share its configuration at once; `-n auto`: workers beyond three would sit idle |
| 2 | The version-less tests in the pin's group (R3); to confirm | Their own group with private caches: a solver bootstrapped from the network each run |
| 3 | The clones made before the workers start, in a `pytest_configure` hook (R4) | A `Justfile` step: a second place that knows the versions |
| 4 | `pytest-timeout`, `--timeout 1200` in `just integration` only (R5) | A limit of our own with `signal.alarm`: the plugin already does it, and names the test |
