# Implementation Plan: The integration tests run in parallel, one Spack version beside another

**Branch**: `feature/parallel-integration-tests` | **Date**: 2026-11-29 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/015-parallel-integration-tests/spec.md`

## Summary

The 36 integration tests run one at a time and take most of `just
full-test`'s 70 minutes. Research ([research.md](research.md)) found:

- **They fall into three groups that share nothing with each other (R1):**
  11 tests per Spack version, each version with its own clone,
  configuration and caches under `.tmp/`.
- **The three tests that take no version use the pin's environment, so
  they belong with `[v1.2.0]` (R3).**
- **The tool is there already (R2).** pytest-xdist, which runs the unit
  tests, can send each group to a worker of its own (a scheduler of its own through its `pytest_xdist_make_scheduler` hook; research R2b).

The work:

1. A new `tests/integration/conftest.py` tags each test with its group, and
   makes the three clones before the workers start (R4).
2. `just integration` runs three workers, `--dist loadscope`, with a
   20-minute limit per test through `pytest-timeout` (R5), a new
   development dependency.
3. `-n 0` runs them one at a time, as before.
4. The `Justfile` and the README say so.

Expected: the integration stage in about 40% of its serial time (R6).

## Technical Context

**Language/Version**: Python 3.12 (the tests); the `Justfile`

**Primary Dependencies**: pytest 9.2, pytest-xdist 3.8 (already there),
pytest-timeout (new, development only, through `uv`)

**Storage**: N/A

**Testing**: the integration tests themselves are the subject. Each change
is seen at work with `just integration -k …`, and the whole is measured
serially and in parallel on the same tree (quickstart). `just test`, then
`just full-test` three times (SC-002).

**Target Platform**: the operator's local machine (12 cores, 64 GB), and
any machine that runs `just full-test`

**Project Type**: an Ansible collection; this changes how its tests run,
not what it ships

**Performance Goals**: the integration stage in at most 45% of its serial
time (SC-001)

**Constraints**:

- The tests of one version stay in order on one worker (FR-002).
- No test lost (SC-003).
- `just integration`'s arguments still pass through (FR-005).
- The tarball is unchanged: `tests/integration/conftest.py` is part of the
  tests, which the tarball carries, as today.

**Scale/Scope**:

- `tests/integration/conftest.py` (new);
- the `Justfile`'s `integration` target and its comment;
- `pyproject.toml` (one development dependency), and `uv.lock`;
- the README's "Working on it".

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Result |
| --- | --- | --- |
| I. A Site's Choices Are Configuration, Not Code | Nothing of a site; no plugin or role changes. | Pass |
| II. A Repeat Run Changes Nothing, and Says So | No module changes. | Pass |
| III. Written to What Spack Does | No Spack behaviour is relied on beyond what the tests already do. The groups follow where each test's Spack state lives (R1). | Pass |
| IV. Acceptance Tests Run Through the Justfile | The change is to `just integration` itself, and it stays the one way to run them. `-n 0` is a documented argument to it, not a second tool. `just full-test` passes three times (SC-002). | Pass |
| V. The Operator Decides | One choice is put to the operator below. Commits are local. No release. | Pass |
| Technical Constraints: tools behind `just` | pytest-timeout is installed by `uv` with the rest (`just init`). | Pass |

No violations, so Complexity Tracking is not needed. Re-checked after the
design, and unchanged.

## Decision to confirm (confirmed 2026-11-29)

The operator answered "yes" on 2026-11-29: the version-less tests go in the pin's group, and FR-003 is amended so.

**The three tests that take no Spack version go in the pin's group,
`[v1.2.0]`** (R3). They use the pin's Spack, caches and, for two of them,
its user configuration already, so running them beside `[v1.2.0]` could
interfere. Their own group would need their caches made private, and then
a test that concretizes would bootstrap Spack's solver from the network on
every run.

So they run in order with `[v1.2.0]`, which then has 14 tests. FR-003
would change from "run beside the others, and MUST NOT share a version's
configuration with them" to "run in the group of the version whose Spack
they use". **Proposed: yes, and the spec amended so.**

## Design

### `tests/integration/conftest.py` (new)

- **The groups** (changed while implementing, research R2b): a scheduler,
  `ByVersion`, returned from pytest-xdist's `pytest_xdist_make_scheduler`
  hook, whose scope of a test is the Spack version in its id, or the pin's.
  (The plan first used `xdist_group` marks with `--dist loadgroup`, which
  pytest 9 breaks.)
- **`pytest_configure`:** in the controlling process only (no `workerinput`
  on `config`), call `real_spack_env(version)` for each of
  `SPACK_VERSIONS`, so every clone exists before a worker asks for one
  (R4). On a machine that has them, it does nothing.

### The `Justfile`

```text
integration *args: tree
    uv run pytest -q -m integration tests/integration -n 3 --dist loadscope --timeout 1200 "$@"
```

A later `-n 0` in `"$@"` overrides `-n 3`. The comment above it says what
[contracts/justfile.md](contracts/justfile.md) says.

### `pyproject.toml`

`pytest-timeout` beside `pytest-xdist` in the development dependencies, and
`uv.lock` updated by `uv`, through the project's own way of adding one.

### Documentation

The `Justfile`'s comment, and the README's "Working on it", as
[contracts/justfile.md](contracts/justfile.md) says.

## Project Structure

### Documentation (this feature)

```text
specs/015-parallel-integration-tests/
├── spec.md
├── plan.md              # This file
├── research.md          # Phase 0: what the tests share, the tool, the groups
├── data-model.md        # Phase 1: the groups
├── quickstart.md        # Phase 1
├── contracts/
│   └── justfile.md      # Phase 1: how the tests are run
├── checklists/
│   └── requirements.md
└── tasks.md             # Phase 2 (/speckit-tasks)
```

### Source Code (repository root)

```text
tests/integration/conftest.py   # new: the groups, the clones first
Justfile                        # integration: -n 3 --dist loadscope --timeout 1200
pyproject.toml, uv.lock         # pytest-timeout
README.md                       # Working on it
```

**Structure Decision**: the repository's existing layout.
