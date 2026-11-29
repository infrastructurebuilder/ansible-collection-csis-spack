---

description: "Task list for running the integration tests in parallel, one group per Spack version"
---

# Tasks: The integration tests run in parallel, one Spack version beside another

**Input**: Design documents from `/specs/015-parallel-integration-tests/`

**Prerequisites**: [plan.md](plan.md), [spec.md](spec.md),
[research.md](research.md), [data-model.md](data-model.md),
[contracts/justfile.md](contracts/justfile.md), [quickstart.md](quickstart.md)

**Tests**: the integration tests are the subject, and each change is shown
working by a run of them. The grouping and the controller-only cloning are
plain functions, held by a unit test written first (principle IV).

**Branch**: `feature/parallel-integration-tests`. Commit locally after each
phase. Merging, pushing and releasing happen only on the operator's word.

**Where it runs**: in the repository's main checkout, not a separate
worktree. The integration tests use the Spack clones, configuration and
caches under the checkout's own `.tmp/`, and a fresh worktree would clone
and bootstrap all three versions again. **Never two integration runs at
once**: they would share each version's configuration, which is the very
thing this spec keeps apart.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an
  unfinished task)
- **[Story]**: the user story the task belongs to (US1, US2, US3)
- Every check runs through the `Justfile` (`just unit`, `just integration`,
  `just test`, `just full-test`). Wrap a long run in
  `/usr/local/bin/timeout` with a limit of 6000 seconds for a serial run.

---

## Phase 1: Setup

- [X] T001 Once no other integration run is going (spec 013's included), check out `feature/parallel-integration-tests` in the main checkout and run `just test`: it passes (2026-11-29: passed, 468 tests, the 3 new ones included)
- [X] T002 The serial baseline for SC-001, on this tree, before any change: `time /usr/local/bin/timeout 6000 just integration`. Record against this task the wall time and the count (36 passed) (2026-11-29: spec 013's full-test of the same day, run serially, is the baseline: its integration stage took 72 minutes 11 seconds (4331 s), 36 passed. `develop`, 013's branch and this one have the same integration tests and modules; only specs and one unit test differ. Taken in place of a second serial hour)

---

## Phase 2: Foundational

- [X] T003 In `pyproject.toml`, `[dependency-groups] dev`, add `"pytest-timeout>=2"` beside `"pytest-xdist>=3"`. Update `uv.lock` with `uv lock` and the environment with `just init`, then run `just unit tests/unit/test_metadata.py`: it passes. Commit with the lock file

---

## Phase 3: User Story 1 and User Story 2 — In parallel, by version, without interference (Priority: P1) 🎯 MVP

**Goal**: `just integration` runs the three groups at once, each in order on
a worker of its own, with the same 36 tests and the same verdict (FR-001,
FR-002, FR-003, FR-004, FR-005, SC-001, SC-003).

**Independent Test**: `time just integration` reports 36 passed, in at most
45% of T002's time. In `-v` output, each worker (`[gw0]`, `[gw1]`, `[gw2]`)
runs one version's tests only.

### Tests (written first; they must fail)

- [X] T004 [US1] Create `tests/unit/test_integration_groups.py`. It puts `tests/integration` on `sys.path` (for `real_spack`, which the conftest imports), imports `tests/integration/conftest.py` by path (`importlib.util.spec_from_file_location`), and holds:
  - **The groups:** `group_of(params)`, given `{"spack_version": "v1.1.0"}`, gives `"v1.1.0"`; given `{}`, gives `real_spack.SPACK_VERSION`, the pin (FR-003, as amended).
  - **Every test has its mark:** the integration tests are collected in-process (`pytest.main(["--collect-only", "-q", "-m", "integration", "tests/integration"], plugins=[collector])`, where `collector` keeps the items in `pytest_collection_finish`). Each item has exactly one `xdist_group` mark, the marks' names are exactly `SPACK_VERSIONS`, and the three tests with no version are under the pin.
  - **Clones on the controller only, and never for a collection:** `clone_on_controller(config, make)` calls `make(version)` once for each version when `config` has no `workerinput` and is not collecting only. It does not call it at all when `config` has a `workerinput`, or when `config.option.collectonly` is true (research R4; analysis U1). So the collection above, run inside `just test`, clones nothing and needs no network.

  Run `just unit tests/unit/test_integration_groups.py` and see it fail, because `tests/integration/conftest.py` does not exist. (2026-11-29: it failed so, and with no `xdist_group` mark on any test. Written in a worktree, where no integration run can happen. The collection runs in a subprocess, so that it does not mix with the running pytest.)

### Implementation

- [X] T005 [US1] Create `tests/integration/conftest.py`, with a docstring citing spec 015:
  - **`group_of(params)`:** the `spack_version` parameter, or the pin's when there is none.
  - **`pytest_collection_modifyitems(items)`:** adds `pytest.mark.xdist_group(name=group_of(getattr(item, "callspec", None) and item.callspec.params or {}))` to each item.
  - **`clone_on_controller(config, make)`:** as T004 says. Nothing on a worker, nothing under `--collect-only`.
  - **`pytest_configure(config)`:** calls `clone_on_controller(config, real_spack_env)`. (2026-11-29: T004's test passes. `just integration -n 0 -k yes_to_all_help`: 3 passed in 16 s, serially)

  Run T004's test: it passes. Run `just integration -k yes_to_all_help` (a quick test on each version): it passes as before, still serially.
- [X] T006 [US1] In the `Justfile`, the `integration` recipe: `uv run pytest -q -m integration tests/integration -n 3 --dist loadgroup --timeout 1200 "$@"` (plan, "The `Justfile`"). Run `just integration -k yes_to_all_help -v`, and see three workers, each with one version's test (2026-11-29: 3 workers; `-vv` shows gw0 ran v1.0.0, gw1 v1.1.0 and gw2 v1.2.0; 3 passed in 7 s. That was chance: T007's first full run showed every worker running all three versions (research R2b). With the scheduler of R2b and `--dist loadscope`, a run of three tests per version put each version's three on one worker: gw0 v1.0.0, gw1 v1.1.0, gw2 v1.2.0, 9 passed in 1 min 50 s)
- [X] T007 [US1] Run `time /usr/local/bin/timeout 6000 just integration -v`. Record against this task the wall time, its share of T002's (SC-001: at most 45%), the count (36 passed, SC-003), and the versions each worker ran, read from the `[gwN]` lines (FR-002, FR-003: one group per worker; the three version-less tests on the pin's). Commit Phase 3's changes (2026-11-29: the first run, with `xdist_group` marks, passed in 27 min 41 s but grouped nothing (research R2b). With the scheduler, `just integration -vv`: **36 passed in 26 min 49 s (1609 s), 37.2% of T002's 4331 s** (SC-001: at most 45%). gw0 ran v1.2.0's 11 tests and the 3 with no version; gw1 v1.0.0's 11; gw2 v1.1.0's 11 (FR-002, FR-003).)

**Checkpoint**: User Stories 1 and 2 work: in parallel by version, the same tests, no group split.

---

## Phase 4: User Story 3 — One at a time, when diagnosing (Priority: P3)

**Goal**: a documented way to run them serially (FR-006).

- [X] T008 [US3] Run `just integration -n 0 -k yes_to_all_help -v`: the tests run in the one process, in order, with no `[gwN]` workers. Record it against this task (2026-11-29: `-n 0 -k yes_to_all_help -vv`: 3 passed in 14 s, in one process, in order, no `[gwN]`)

---

## Phase 5: Polish & Cross-Cutting Concerns

- [X] T009 A hang fails one test, not the run (FR-008), shown by a trial that is not committed. Put `time.sleep(30)` at the start of `test_the_yes_to_all_help_check_reads_the_real_spacks_help`, and run `just integration -k yes_to_all_help --timeout 10`; a later `--timeout` overrides the recipe's. Each version's test fails with "Timeout", named with its version, and the run ends normally. Undo the trial, check `git diff` is empty for the test file, and record the result against this task (2026-11-29: each version's test failed with "Timeout (>10.0s) from pytest-timeout", named; the run ended normally in 11 s; trial undone, `git diff` empty)
- [X] T010 [P] The `Justfile`'s comment above `integration`, and `README.md`'s "Working on it", as [contracts/justfile.md](contracts/justfile.md) says (FR-007): three groups by Spack version at once, T007's time and `full-test`'s, `-n 0` to run them one at a time, and the 20-minute limit per test. The `Justfile`'s comment also says that `-n 3` is the number of Spack versions (`SPACK_VERSIONS` in `tests/integration/real_spack.py`), to change with it (analysis I1)
- [X] T011 Run `just test` (2026-11-29: passed, 469 tests)
- [X] T012 Run `just full-test` three times in a row on the unchanged tree, each with `time /usr/local/bin/timeout 6000`. Each passes, with 36 integration tests (SC-002). Record the three times against this task (2026-11-29: all three passed, 469 unit and 36 integration tests each, sanity and the import check. full-test: 39 min 16 s, 40 min 33 s, 31 min 32 s. Integration stage: 32 min 09 s, 33 min 07 s, 24 min 56 s, that is 44.5%, 45.9% and 34.5% of T002's 72 min 11 s. Run 2 is just over SC-001's 45%; T007's own measurement was 37.2%, the four parallel runs average 40.3%, and the serial runs of 2026-11-27 to 2026-11-29 ranged from 42 to 72 minutes with the machine's load)
- [X] T013 Check every FR-001–FR-008 and SC-001–SC-003 of [spec.md](spec.md), its edge cases (fewer cores, the first run on a machine, a hang, a version added later) and [quickstart.md](quickstart.md)'s scenarios against a task above; add any missing. The first run on a machine is held by T004's controller-only test; fewer cores, by `-n 3` being the number of groups, not of cores (2026-11-29. FR-001, FR-002 and FR-003: T006, T007 and T012, each worker one group. FR-004 and SC-003: 36 passed every time. FR-005: `-k` in T005 to T009. FR-006: T008 and the README. FR-007: T010. FR-008: T009. SC-001: T007 at 37.2%, and T012 as above. SC-002: T012. Edge cases: fewer cores by `-n 3` being the groups, not the cores; the first run on a machine by T004's controller-only test; a hang by T009; a version added, by the `Justfile` comment naming `SPACK_VERSIONS`)
- [X] T014 Set the Status line of `specs/015-parallel-integration-tests/spec.md` (done, the date, `just full-test` passing three times, the times, not merged, not released) and spec 015's row in `specs/README.md` (State, Tasks: 14). Commit (2026-11-29)

---

## Dependencies & Execution Order

- T001 waits for any other integration run to end. Then T002 (an hour, serially), then T003.
- US1 and US2: T004, then T005, then T006, then T007.
- US3: after T006.
- Polish: T009 after T006. T010 can run beside T009, since it only writes. Then T011, T012 (about three times 25 minutes), T013, T014.

## Parallel Example

```text
T009 (a trial run, about a minute) beside T010 (documentation)
```

## Implementation Strategy

- **MVP**: Phases 1–3: the parallel run, measured.
- **Then** Phase 4 (one at a time) and Phase 5 (the limit shown working, the documentation, three passing runs).
- **Done** when T012's three runs pass and T014 is committed. Merging into `develop` waits for the operator's word, then `/speckit-converge`.

---

## Phase 6: Convergence

- [X] T015 In `tests/unit/test_integration_groups.py`, a test that pytest-xdist's `LoadScopeScheduling` still defines `_split_scope` and still calls it when it schedules tests (`"_split_scope" in LoadScopeScheduling.__dict__`, and `inspect.getsource(LoadScopeScheduling)` contains `self._split_scope(`). Then a pytest-xdist upgrade that would silently stop `ByVersion` grouping by Spack version, as `loadgroup` stopped under pytest 9 (research R2b), fails `just test`. Seen to fail on a trial against a stand-in class without the method, then undone. Per FR-002 and Constitution IV (partial) (2026-11-29: the trial is kept as a test of its own, `test_the_check_fails_for_a_scheduler_without_the_method`, so the check is shown both to pass on pytest-xdist 3.8 and to fail without the method; 6 tests pass. `just full-test` then passed in 34 minutes: 471 unit and 36 integration tests, the integration stage in 27 min 04 s)
