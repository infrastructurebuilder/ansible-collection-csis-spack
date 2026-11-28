# Implementation Plan: `spack_env` finds a module root written with `$env`

**Branch**: `feature/module-root-variables` | **Date**: 2026-11-28 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/014-module-root-variables/spec.md`

## Summary

Tried against the real Spack 1.0.0, 1.1.0 and 1.2.0 first
([research.md](research.md)):

- **One wrong root makes both P1 bugs (R1).** The module replaces only
  `$spack` and `~` in a module root, so `$env/modules` stays literal. Every
  run finds no such directory and regenerates. The digest of the same
  literal tree is empty before and after, so the refresh is never reported.
- **Spack resolves the root itself (R2).** Asked inside the environment,
  `spack.modules.common.root_path(system, 'default')` gives `<env>/modules`
  for `$env/modules`, the same on all three versions, and `${env}`, `~` and
  `$spack` likewise. A variable Spack does not know keeps its `$`.
- **Check mode (R3).** A copy concretized with
  `-c config:install_tree:root:<the real store root>` sees all 4 of the real
  environment's installed specs. Without it, the copy sees 0.

So `spack_env` asks Spack for each root, inside the environment, and fails
on a root that still holds a `$`. In check mode it gives the copy the real
store root. Its documentation says what a refresh does to files another tool
wrote under the root (User Story 3). A stamp written before the fix needs no
migration: it causes one reported regeneration (R4).

## Technical Context

**Language/Version**: Python 3.12 (the module, the tests)

**Primary Dependencies**: ansible-core 2.16; Spack 1.0 or later on the node
(`spack python`, `spack.modules.common.root_path`, `spack.store`, and the
`-c` command-line scope)

**Storage**: the existing stamp, `.spack-env/csis_spack.modules.json`,
unchanged in form

**Testing**:

- `just test`: unit tests against the stand-in `spack`. The stand-in learns
  the two new `spack python -c` lines, and a leading `-c <setting>`.
- `just full-test`: integration tests on the three versions, with an
  environment whose roots and install tree are written with `$env`.

**Target Platform**: the managed node, as today

**Project Type**: an Ansible collection; one module and the shared runner
change

**Performance Goals**: one `spack python` run replaces `spack location -r`
in every run that has `modules`; check mode adds one `spack python` run

**Constraints**:

- A real run's results are unchanged for a root without `$env`.
- A site's module files are regenerated at most once because of the fix (R4).
- Nothing outside the environment is written in check mode.

**Scale/Scope**:

- `plugins/module_utils/spack.py`: `module_roots`, and the runner learning
  `-c`;
- `plugins/modules/spack_env.py`: `check()`, the documentation;
- the stand-in `spack`;
- unit and integration tests;
- `CHANGELOG.md`.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Result |
| --- | --- | --- |
| I. A Site's Choices Are Configuration, Not Code | Nothing of spack-stack or the sandbox is built in. The root comes from the site's own configuration, as Spack reads it. | Pass |
| II. A Repeat Run Changes Nothing, and Says So | The fix restores this for every root Spack can resolve. A refresh is always reported (User Story 2). Check mode reports what a real run would, with `$env` in the install tree (FR-007). | Pass |
| III. Written to What Spack Does | Tried against the real 1.0.0, 1.1.0 and 1.2.0 before design (R2, R3). The module uses Spack's own resolution, not a copy of its rules. | Pass |
| IV. Acceptance Tests Run Through the Justfile | Unit tests first, seen to fail; integration tests on the three versions (FR-005); `just test`, then `just full-test`. | Pass |
| V. The Operator Decides | Two decisions are put to the operator below. Committed locally; a patch release only on the operator's word, which the spec's Assumptions say. This fixes a defect in released versions, so the operator is asked whether to release it as a patch (principle V). | Pass |

No violations, so Complexity Tracking is not needed. Re-checked after the
design, and unchanged.

## Decisions to confirm (confirmed 2026-11-28)

The operator answered "yes" to both, as proposed, on 2026-11-28.

1. **Ask Spack for the roots** (R2; FR-001 leaves this to the plan). The
   module runs one `spack -e <path> python -c` that prints each module
   system's root as Spack's `root_path` resolves it. This replaces the
   module's own replacement of `$spack` and its table of default roots. Any
   variable Spack knows, now or later, then works. **Proposed: yes.**
2. **In check mode, always give the copy the real store root** (R3), with
   `-c config:install_tree:root:<root>`, and not only when `spack.yaml`
   names `$env`. spack-stack writes `$env` in files the environment
   includes, which the module does not read. **Proposed: yes.**

## Design

### Finding the roots (FR-001, FR-002, FR-003; User Stories 1 and 2)

`Spack.module_roots(env_path, systems, config)`:

1. Run `spack -e <env_path> python -c "<one line>"`. The line imports
   `json` and `spack.modules.common`, and prints a JSON object of each named
   system's `root_path(system, 'default')`.
2. Read the JSON. For a root that still holds a `$`, raise `SpackError`
   naming the system, the root as Spack resolved it, and the part not
   understood. Nothing is regenerated, because `module_roots` runs before
   `refresh_reason`.
3. Return `{system: root}`.

`DEFAULT_MODULE_ROOTS` and the `location -r` call are removed. `apply()`
already measures the refresh at `roots[system]`. With the right root, a
regeneration changes the tree's digest (every file is stamped with the time
it was written), so it is reported (User Story 2, scenario 1).

### Check mode (FR-007; the spec's edge cases)

`check()`:

1. Before concretizing the copy, ask the real environment for its store
   root (`spack -e <path> python -c "…STORE.root…"`).
2. Run the copy's `concretize` and `find` with
   `-c config:install_tree:root:<root>` before `-e`.
3. Resolve the module roots on the real environment, as today, so that
   `refresh_reason` sees the real tree.

`Spack.run` and `Spack.installed` gain an optional list of settings, each
given as `-c <setting>` before `-e`.

### The stand-in `spack`

`tests/unit/fake_spack.py` learns:

- the `root_path` line: it answers each system's root from
  `module_roots` in its state, or Spack's default, with `$env` and `${env}`
  replaced by the `-e` directory, `$spack` by its root, and `~` expanded;
- the `STORE.root` line: its state's `store_root`, or `<env>/install`;
- a leading `-c <setting>`, which it records in its state as
  `command_line_config` and otherwise ignores.

### Documentation (FR-004)

As in [contracts/interface.md](contracts/interface.md):

- `refresh_modules` and `delete_tree` say what a refresh does to files
  another tool wrote under the root;
- `modules` says the root is Spack's own;
- the check-mode note covers `$env` in the install tree.

`CHANGELOG.md`, Unreleased, "Fixed" (FR-006): the bug, in 0.0.1 to 0.0.4,
and what a site saw.

### Tests

- **Unit** (`tests/unit/test_spack_env.py`), each named with `env_root` or
  `module_root`:
  - a root `$env/modules`: regenerated and reported, then `not_needed`;
  - `${env}`, `$spack`, `~` and an absolute root;
  - a root with an unknown variable: fails before any `module … refresh`;
  - a stamp with a literal root: one regeneration, reported;
  - check mode with a store root under `$env`: `installed: []`;
  - the copy's commands carry `-c config:install_tree:root:…`.
- **Integration** (`tests/integration/test_real_spack.py`), per version,
  named with `env_root`: an environment with `tcl: $env/modules` and
  `install_tree: $env/install`, `install_args: [--fake]`.
  1. A real run regenerates and reports it.
  2. A second run reports `not_needed` and no change, with the files'
     modification times unchanged (SC-001).
  3. Check mode reports `installed: []` and no change (FR-007).

### Spec 013

Spec 013 adds a test that every failure message of
`plugins/module_utils/spack.py` is in the README's "When a task fails".
This spec adds one such message, so whichever of the two merges second
writes it there (tasks T016). After 013, the inventory has a row for it.

## Project Structure

### Documentation (this feature)

```text
specs/014-module-root-variables/
├── spec.md
├── plan.md              # This file
├── research.md          # Phase 0: what Spack does with $env, tried on 1.0, 1.1, 1.2
├── quickstart.md        # Phase 1
├── contracts/
│   └── interface.md     # Phase 1: the commands, the results, the docs
├── checklists/
│   └── requirements.md
└── tasks.md             # Phase 2 (/speckit-tasks)
```

No `data-model.md`: the module root and the stamp are the spec's Key
Entities, and neither changes form (R4).

### Source Code (repository root)

```text
plugins/module_utils/spack.py           # module_roots asks Spack; the runner's -c
plugins/modules/spack_env.py            # check(): the store root; DOCUMENTATION
tests/unit/fake_spack.py                # the two python lines; -c
tests/unit/test_spack_env.py
tests/integration/test_real_spack.py
CHANGELOG.md
```

**Structure Decision**: the collection's existing layout.
