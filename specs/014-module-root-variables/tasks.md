---

description: "Task list for spack_env finding a module root written with $env, and check mode seeing an install tree written with $env"
---

# Tasks: `spack_env` finds a module root written with `$env`

**Input**: Design documents from `/specs/014-module-root-variables/`

**Prerequisites**: [plan.md](plan.md), [spec.md](spec.md),
[research.md](research.md), [contracts/interface.md](contracts/interface.md),
[quickstart.md](quickstart.md)

**Tests**: included and written first. The constitution asks for them
(principle IV), and the spec does too (FR-005).

**Branch**: `feature/module-root-variables`. Commit locally after each
phase. Merging, pushing and releasing happen only on the operator's word.
This fixes a defect in released versions (0.0.1 to 0.0.4), so once it is
merged the operator is asked whether to release it as a patch (principle V).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an
  unfinished task)
- **[Story]**: the user story the task belongs to (US1, US2, US3)
- Every check runs through the `Justfile` (`just unit`, `just integration`,
  `just test`, `just full-test`). Wrap a long run in
  `/usr/local/bin/timeout`.

---

## Phase 1: Setup

- [X] T001 On `feature/module-root-variables`, run `just test` at the repository root and see it pass, so that later failures are the new tests'

---

## Phase 2: Foundational — the stand-in answers like the real Spack

**Purpose**: the module will ask Spack for each root and for the store
root, and give the copy `-c` settings. The stand-in `spack` must answer
these as the real one does (research R2, R3), or no unit test can see the
fix.

- [X] T002 In `tests/unit/fake_spack.py`, add `expand(path, env, state)`, standing in for Spack's path resolution. It replaces `$env` and `${env}` with the `-e` directory (or leaves them as they are when there is none, as Spack does), `$spack` and `${spack}` with `state["root"]`, and a leading `~` with the home directory. Use it in `module <system> refresh` for the root it writes into, so that a root of `$env/modules` in `module_roots` is written under the environment's own `modules` directory, as the real Spack writes it
- [X] T003 In `tests/unit/fake_spack.py`, answer the two new `python -c` lines (`spack -e <env> python -c "…"`), each recognised by its code as `config_get_for` recognises the configuration lines. Leave the existing `python -c` lines as they are.
  - **The `root_path` line:** print a JSON object of each system named in the code, mapped to `expand(module_roots.get(system) or <Spack's default for it>, env, state)`.
  - **The `STORE.root` line:** print `expand(state.get("store_root", "$spack/opt/spack"), env, state)`, Spack's own default (research R2b). Tests that need `$env/install` set `store_root` themselves.
  - **Recording:** add each to `calls`.
- [X] T004 In `tests/unit/fake_spack.py`, accept one or more leading `-c <setting>` before `-e`. Record each in the state key `command_line_config`, a list of the settings in the order given, and otherwise answer the command as without them. Document T002–T004 in the stand-in's docstring (state keys `store_root`, `command_line_config`; `module_roots` may hold Spack's variables)
- [X] T005 Run `just unit tests/unit/test_spack_env.py tests/unit/test_module_utils.py` and see every existing test still pass. Commit

**Checkpoint**: the stand-in resolves roots and store roots as Spack does; the module does not ask it yet.

---

## Phase 3: User Story 1 — A root written with Spack's variables is found (Priority: P1) 🎯 MVP

**Goal**: `spack_env` asks Spack for each module root, inside the
environment, so that `$env/modules` (and `${env}`, `$spack`, `${spack}`,
`~`, an absolute path) is found where Spack writes. A first run regenerates
and reports it, and a second run with nothing changed reports `not_needed`
(FR-001, FR-005, SC-001).

**Independent Test**: an environment whose Tcl root is `$env/modules`,
applied twice with `modules: [tcl]`. The first run reports
`modules_refreshed: [tcl]` and a change; the second reports `not_needed`,
no change, and unchanged file times.

### Tests for User Story 1 (written first; they must fail)

- [X] T006 [P] [US1] In `tests/unit/test_spack_env.py`, tests whose names contain `env_root`, each run twice:
  - **`$env/modules`:** with `module_roots={"tcl": "$env/modules"}`, the first run has `modules_refreshed == ["tcl"]`, `changed` true, and files under `<env>/modules`. The second, with nothing changed, has `modules_reason == "not_needed"`, `changed` false, and no `module tcl refresh` call.
  - **`${env}/modules`:** the same.
  - **Ten runs:** after the first, ten more runs with nothing changed each give `not_needed` and no change (SC-001's "10 runs out of 10").
  - **The module asks Spack:** the module's calls include one `python -c` whose code names `root_path`, and no `location -r`.
- [X] T007 [P] [US1] In `tests/unit/test_spack_env.py`, tests whose names contain `module_root`:
  - roots of `$spack/share/spack/modules`, `~/modules` (with `HOME` set to a directory under `tmp_path`) and an absolute path are each found where the stand-in writes, and reported;
  - no root configured gives Spack's default, `<root>/share/spack/modules` for Tcl.

  The existing tests `test_a_missing_module_root_regenerates` and `test_a_configured_module_root_is_the_one_watched` still pass.
- [X] T008 [P] [US1] In `tests/integration/test_real_spack.py`, a test whose name contains `env_root`, per version (the `spack_version` and `spack_env` fixtures).
  - **The environment:** under `tmp_path`, a `spack.yaml` with `specs: [zlib]`, `view: false`, `config:install_tree:root: $env/install`, and `modules:default:enable: [tcl]`, `roots:tcl: $env/modules`.
  - **First real run** (`state: installed`, `install_args: [--fake]`, `modules: [tcl]`): `modules_refreshed == ["tcl"]`, a change, and files under `<env>/modules`.
  - **Second run:** `modules_reason == "not_needed"`, `changed` false, and each file's modification time as after the first run.
  - **Third run, in check mode:** `installed == []` and `changed` false (FR-007, checked here and implemented in US2's T014).
  - **Fourth run, by a link:** the same environment given by a symbolic link to its directory gives `not_needed` and no change (the spec's edge case; research R2b).
- [X] T009 [US1] Run `just unit -k "env_root or module_root"` and `/usr/local/bin/timeout 1800 just integration -k env_root`, and see them fail for the right reason: `modules_reason: missing_root` on every run, `modules_refreshed: []`, and the module's own `location -r`. (2026-11-28: the unit tests for `$env` and `${env}` failed so. The four for `$spack`, `~`, an absolute root and the default passed already, as they should. The integration test failed on all three versions with `modules_refreshed: []`.)

### Implementation for User Story 1

- [X] T010 [US1] In `plugins/module_utils/spack.py`, rewrite `Spack.module_roots(env_path, systems, config=None)` as the plan's Design says.
  - **The question:** run `spack -e <env_path> python -c "<one line>"` through `self.run`. The line imports `json` and `spack.modules.common`, and prints `json.dumps({s: spack.modules.common.root_path(s, 'default') for s in <the systems, as a literal list>})`. Build it as a module-level format string beside `CONFIG_MERGED`, with its own comment citing research R2.
  - **The answer:** read the JSON from the last line of the output, as `CONFIG_MERGED`'s answer is read.
  - **Removed:** `DEFAULT_MODULE_ROOTS` and the `location -r` call. Keep the `config` argument, which callers pass for `refresh_reason`.

  Run T006's and T007's tests: they pass.
- [X] T011 [US1] Run `/usr/local/bin/timeout 1800 just integration -k env_root`. The first two runs of T008 pass on the three versions; the third waits for T014. Run `just unit tests/unit/test_spack_env.py`: every earlier test passes. Commit

**Checkpoint**: User Story 1 works on the real Spack for a real run.

---

## Phase 4: User Story 2 — A refresh is never hidden (Priority: P1)

**Goal**: every regeneration is reported; a root Spack cannot resolve
fails before anything is regenerated; check mode sees the real installs
when the install tree is written with `$env` (FR-002, FR-003, FR-007,
SC-002).

**Independent Test**: a root `$nosuchvar/modules` fails with no
`module … refresh` called; an installed environment with
`install_tree: $env/install` previews with `installed: []`.

### Tests for User Story 2 (written first; they must fail)

- [X] T012 [P] [US2] In `tests/unit/test_spack_env.py`, tests whose names contain `module_root`, each failing before T013 or T014:
  - **An unknown variable:** `module_roots={"tcl": "$nosuchvar/modules"}` fails, with a message naming `tcl`, the root as resolved and `$nosuchvar`, and no `module tcl refresh` call (FR-002).
  - **A stamp from before the fix:** write `.spack-env/csis_spack.modules.json` with the tree recorded at the literal `$env/modules`, then run. The run regenerates once, with `modules_reason == "files_changed"` and `modules_refreshed == ["tcl"]`, and the next run gives `not_needed` (the spec's edge case; research R4).
  - **Every regeneration reported:** in each test above that regenerates, `modules_refreshed` names the system (SC-002).
  - **By a link:** the environment, run once by its path, then by a symbolic link to it, gives `not_needed` the second time.
- [X] T013 [P] [US2] In `tests/unit/test_spack_env.py`, tests whose names contain `env_root` for check mode:
  - with `store_root` `$env/install` and the environment installed, a preview with `state: installed` gives `installed == []` and `changed` false;
  - the stand-in's `command_line_config` holds `config:install_tree:root:<env>/install` for the copy's `concretize` and `find`;
  - a preview of an environment with nothing installed still lists every spec.

### Implementation for User Story 2

- [X] T014 [US2] Make the changes, then run T012–T013's tests (they pass) and `/usr/local/bin/timeout 1800 just integration -k env_root` (T008 passes in full on the three versions). Commit.
  - **`plugins/module_utils/spack.py`, an unresolved root:** in `module_roots`, a root still holding a `$` raises `SpackError`: "the module root of <system> is <root> as Spack resolves it: <the word with $> is not a variable Spack knows. Nothing was regenerated."
  - **`plugins/modules/spack_env.py`, the stamp:** `tree_record` and `refresh_reason` record and compare each tree's root as `os.path.realpath(root)`, so the same tree named through a link is the same tree (research R2b).
  - **`plugins/module_utils/spack.py`, the runner:** `Spack.run` and `Spack.installed` gain an optional `config` list. Each item is given as `-c <item>` before `-e`.
  - **Found while implementing (research R3b):** the copy also left out a store inside the environment's directory, which it had been copying whole. `test_check_mode_does_not_copy_a_store_inside_the_environment` holds it, and was seen to fail with the comparison broken.
  - **`plugins/modules/spack_env.py`, `check()`:** before `concretize`, ask the real environment for its store root (`spack -e <path> python -c` with a module-level line printing `spack.store.STORE.root`, citing research R3). Then give `config=["config:install_tree:root:<root>"]` to the copy's `concretize` and to `not_installed`'s `installed` call. Module roots are still resolved on the real environment.

**Checkpoint**: User Stories 1 and 2 work: found, reported, failing loudly, and previewed truly.

---

## Phase 5: User Story 3 — A site knows what happens to files it changes under the root (Priority: P2)

**Goal**: the documentation of `refresh_modules`, `delete_tree` and
`modules` says what a refresh does to files another tool wrote under the
root, and what a site does instead (FR-004).

**Independent Test**: the documentation says it, and a test holds it.

- [X] T015 [US3] In `tests/unit/test_spack_env.py`, a test whose name contains `module_root`, reading `DOCUMENTATION` (as spec 006's `test_relative_paths_are_said_in_the_check_mode_note` does). Run it and see it fail. It checks that:
  - `refresh_modules` says files changed or added under the root make the next run regenerate them;
  - `delete_tree` says the root is emptied first, so what another tool added is removed;
  - one of them says what a site does when another tool writes there;
  - `modules` says the root is Spack's own, with its variables as Spack resolves them, and that a root Spack cannot resolve fails the task;
  - the check-mode note says the copy sees what the real environment has installed, also with an install tree written with `$env`.
- [X] T016 [US3] In `plugins/modules/spack_env.py`'s `DOCUMENTATION`, write those five, as [contracts/interface.md](contracts/interface.md), "Documentation", says. Name T014's new failure in its own words ("is not a variable Spack knows") in `spack_env`'s notes. If `README.md` has a section "## When a task fails" (spec 013's, if 013 was merged first), add the failure there too, because it comes from `plugins/module_utils/spack.py`, which 013's failures test reads against the README (analysis X1). For what a site does: leave `modules` empty and make the module files itself, or keep that tool's files outside the root. Run T015's test: it passes. Commit

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T017 [P] In `CHANGELOG.md`, the Unreleased section, "Fixed" (FR-006): `spack_env` found no module root written with `$env` (or any Spack variable but `$spack`). It looked at the literal path. In 0.0.1 to 0.0.4, a site with such a root (spack-stack's `$env/modules`) saw:
  - its module files regenerated with `--delete-tree` on every run;
  - `modules_reason: missing_root`, and the run reporting no change;
  - anything else under the root lost each time.

  The module now asks Spack for the root, and fails on one Spack cannot resolve. A second line: check mode now sees what the real environment has installed when its install tree is written with `$env`. A third: a stamp from before the fix causes one regeneration, reported. Add `specs/014-module-root-variables` to the section's opening line.
- [X] T018 [P] In `README.md`, "One module tree, several environments" or "Building an environment", wherever it names a module root's variables: say that a root may use any of Spack's variables, `$env` included, and is found as Spack resolves it
- [X] T019 Run `just test`
- [X] T020 Run `/usr/local/bin/timeout 4800 just full-test` (about 60 minutes). Fix what it finds, and run it again until it passes. (2026-11-28: the first run failed only in `ansible-test sanity`, on pylint's `disallowed-name` for a loop variable `_` in T006's test, which ruff cannot check. It was renamed, and the second run passed: 369 unit and 33 integration tests, sanity and the import check.)
- [X] T021 Check every FR-001–FR-007 and SC-001–SC-003 of [spec.md](spec.md), its edge cases (the environment given by a link; check mode; `$env` in the install tree; an existing stamp; Lmod), and the scenarios of [quickstart.md](quickstart.md), against a test or a task above. Add any that are missing: Lmod's root resolved the same way is at least one unit test, its name containing `module_root`. Record SC-003 as the Cloud Sandbox's to judge, and SC-001's "10 runs out of 10" as held by T006's ten runs against the stand-in and T008's second run on each real version. (Done 2026-11-28.
  - **Functional requirements:** FR-001 by T006, T007, T008 and T010; FR-002 and FR-003 by T012; FR-004 by T015; FR-005 by T008 on three versions; FR-006 by T017; FR-007 by T008 and T013.
  - **Success criteria:** SC-001 and SC-002 as said; SC-003 is the Cloud Sandbox's to judge.
  - **Edge cases:** the link (T008, T012), check mode and `$env/install` (T008, T013), the store not copied (research R3b), the old stamp (T012), and Lmod (`test_an_lmod_module_root_with_env_is_found_as_tcls_is`, added here).
  - **The quickstart:** its scenarios are these tests.)
- [X] T022 Set the Status line of `specs/014-module-root-variables/spec.md` (done, the date, `just full-test` passing, not merged, not released) and spec 014's row in `specs/README.md` (State, Tasks: 22). Commit

---

## Dependencies & Execution Order

- Phase 1, then Phase 2 (T002, T003, T004 in order, one file; then T005).
- US1:
  1. T006, T007 and T008 together (T006 and T007 are in one file, one after the other; T008 in another);
  2. T009;
  3. T010, then T011.
- US2 needs US1's `module_roots`: T012 and T013 (one file, in order), then T014.
- US3 needs nothing of US2: T015, then T016. It touches `spack_env.py`'s `DOCUMENTATION` only, after T014's change to `check()`.
- Polish: T017 and T018 together, then T019, T020, T021, T022.

## Parallel Example: User Story 1

```text
T006, T007 tests/unit/test_spack_env.py
T008       tests/integration/test_real_spack.py
```

## Implementation Strategy

- **MVP**: Phases 1–3. The root found as Spack finds it; a repeat run quiet.
- **Then** Phase 4 (never hidden, failing loudly, check mode) and Phase 5 (the documentation).
- **Done** when T020 passes and T022 is committed. Merging into `develop` waits for the operator's word, then `/speckit-converge`. After that, the operator is asked whether to release it as 0.0.5.

---

## Phase 7: Convergence

- [X] T023 CRITICAL: make check mode write nothing into a store that has no database yet, per Constitution II (contradicts).
  - **The problem:** `/speckit-converge` tried it on 2026-11-28. On Spack 1.0, 1.1 and 1.2, the copy's `find` with `-c config:install_tree:root:<store>` creates `<store>/.spack-db/lock` when the store has no database: an environment never installed with `$env/install`, or Spack's own `opt/spack` before any install. When the database exists, nothing new is written.
  - **The fix:** in `plugins/modules/spack_env.py`'s `check()`, give the copy the real store root only when `<store>/.spack-db/lock` exists. Otherwise give it `<the preview's temporary directory>/store`, an empty store in which nothing is installed, as in the real one. Record the finding in research R3, and say it in the check-mode note.
  - **Tests, written first:**
    - in `tests/unit/test_spack_env.py`, with `store_root` `$env/install` and no `<env>/install/.spack-db/lock`, a preview's `command_line_config` names a store outside the environment's directory, and every spec is listed as to be installed;
    - in `tests/integration/test_real_spack.py`, per version, a preview of a never-installed environment with `install_tree: $env/install` leaves no `<env>/install` behind.

  Run `just test`, then `just full-test`. (Done 2026-11-28: both tests failed first, the integration test on all three versions with `<env>/install` created. After the fix, `just full-test` passed: 370 unit and 36 integration tests. Research R3c records it.)
