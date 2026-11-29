---

description: "Task list for the documentation covering every case of the collection, held by tests"
---

# Tasks: The documentation covers every case of the collection

**Input**: Design documents from `/specs/013-documentation-covers-every-case/`

**Prerequisites**: [plan.md](plan.md), [spec.md](spec.md),
[research.md](research.md), [data-model.md](data-model.md),
[contracts/documentation-tests.md](contracts/documentation-tests.md),
[quickstart.md](quickstart.md)

**Tests**: included and written first. The spec asks for them (FR-003,
SC-002), and so does the constitution (principle IV).

**Branch**: `feature/documentation-covers-every-case`. Commit locally after
each phase. Merging, pushing and releasing happen only on the operator's
word; this spec cuts no release.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an
  unfinished task)
- **[Story]**: the user story the task belongs to (US1, US2)
- Every check runs through the `Justfile` (`just unit`, `just test`,
  `just full-test`). Wrap a long run in `/usr/local/bin/timeout`.
- **"A site reads first"** (FR-002): for a module's option, return or own
  failure, that module's `DOCUMENTATION`. For the shared Spack runner's
  failures, `README.md`. For the role, its filter's refusals and its
  variables, `roles/setup/README.md`.

---

## Phase 1: Setup

- [X] T001 On `feature/documentation-covers-every-case`, run `just test` at the repository root and see it pass, so that later failures are the new tests' (2026-11-28: passed, 370 tests; ticked late, at converge, 2026-11-29)

---

## Phase 2: Foundational — the inventory (FR-001)

**Purpose**: every case of the collection, listed from the code, with where
it is documented and what holds it. Both stories work from it.

- [X] T002 Write `specs/013-documentation-covers-every-case/inventory.md`, in the form of [data-model.md](data-model.md), "The inventory".
  - **Columns:** Case | Kind | Where documented | Held by | State.
  - **Tables 1–4:** options, return values, role variables, step kinds. Build them from the code: each module's `argument_spec` and `RETURN`, `roles/setup/defaults/main.yml`, and the filter's `KINDS` in `plugins/filter/setup_problems.py`, plus the filters `setup_label` and `setup_executable` (`plugins/filter/*.yml`).
  - **Table 5, failures:** every `fail_json`, `raise SpackError`, `raise CheckoutError` and filter problem, by file and line, and the role's `ansible.builtin.fail` tasks. A failure that passes Spack's or git's message on (`msg=str(error)`, "git %s failed") is one row per module, "passes the message on".
  - **Table 6, check mode and repeat runs:** one row per module.
  - **Table 7, version differences:** the four keys of `BEHAVIOUR` in `plugins/module_utils/spack.py`, with `config_json` and `gpg_colons` marked **internal** (research R4).
  - **Table 8, kinds of site:** with their examples (research R5).
  - **Table 9, including the role:** under `--tags`, and with `apply: become`.
  - **State:** mark each row **documented** only after finding it in the document "a site reads first"; otherwise **gap**. Copy research R6's six gaps in, with their state.

  Commit.

**Checkpoint**: the inventory names every case, and its **gap** rows are the work of Phases 3 and 4.

---

## Phase 3: User Story 1 — A site finds every case it can meet in the documentation (Priority: P1) 🎯 MVP

**Goal**: every option, return, step kind, role variable, failure, check-mode
and repeat-run behaviour, and version difference is documented where a site
reads first, and `just test` fails for one added without it (FR-002,
FR-003(a)(c), SC-001, SC-002).

**Independent Test**: `just unit tests/unit/test_documentation.py` passes.
Each trial case of [quickstart.md](quickstart.md) makes it fail, naming the
case.

### Tests for User Story 1 (written first)

- [X] T003 [US1] Create `tests/unit/test_documentation.py`: a module docstring saying it holds spec 013's FR-003, and helpers.
  - The helpers parse each module's `DOCUMENTATION` and `RETURN` (the `r"""` blocks, as `tests/unit/test_metadata.py` reads them) with PyYAML.
  - They parse its source with `ast`.
  - They `normalize(text)`: lowercase, Ansible's markup `C(…)`, `I(…)`, `O(…)` and `V(…)` reduced to its content, every character other than a letter, a digit or a space dropped, and runs of spaces made one.
- [X] T004 [US1] In `tests/unit/test_documentation.py`, a test whose name contains `options`, parametrized over `plugins/modules/*.py`. The keywords of the `argument_spec=dict(...)` call (found with `ast`) equal the keys of `DOCUMENTATION`'s `options`. The failure message names the option and the module. A second test, its name containing `filter_options`, holds that each filter documented in `plugins/filter/*.yml` (`setup_label`, `setup_executable`) documents every argument the filter's function in `plugins/filter/setup_problems.py` takes after its input, and no other
- [X] T005 [US1] In the same file, a test whose name contains `returns`, parametrized over the modules.
  - **The keys a module sets:** the keys of its `result` literal (`result = dict(...)` or `{...}`), each `result["<key>"] =`, and each keyword of `module.exit_json(...)` other than `**result`.
  - **Not counted:** `changed`, `failed`, `msg` and `diff`.
  - **It fails** for a key the module sets that `RETURN` lacks, and for a `RETURN` key the module never sets (the spec's third edge case).
- [X] T006 [US1] In the same file, a test whose name contains `step_kinds`. It fails unless three sets are the same: the keys of `KINDS` in `plugins/filter/setup_problems.py` (imported, as `tests/unit/test_setup_filter.py` does), the stems of `roles/setup/tasks/kinds/*.yml`, and the kinds in the first column of `roles/setup/README.md`'s table of kinds (rows starting `` | `<kind>` | ``)
- [X] T007 [US1] In the same file, a test whose name contains `role_variables`. It checks both directions (the spec's third edge case):
  - every top-level key of `roles/setup/defaults/main.yml`, `spack_setup_spack` (its old name, which the defaults read) and `spack_setup_results` (what the role records, spec US1 scenario 2) appears in backticks in `roles/setup/README.md`;
  - every backticked `spack_setup_*` name in that README's "## Variables" section is one of those.
- [X] T008 [US1] In the same file, a test whose name contains `failures`, parametrized over each failure found in the code.
  - **What counts as a failure:**
    - in `plugins/modules/*.py`, the `msg` of each `fail_json` call and the first argument of each `raise CheckoutError(...)`;
    - in `plugins/module_utils/spack.py`, the first argument of each `raise SpackError(...)`;
    - in `plugins/filter/setup_problems.py`, each string the problem list is given;
    - in `roles/setup/tasks/**/*.yml`, the `msg` of each `ansible.builtin.fail`.
  - **Its words:** the longest run of constant words between placeholders, read from a string `Constant`, the left side of a `%` `BinOp`, or the `Constant` parts of a `JoinedStr`. In the role's YAML, the placeholders are `{{ … }}`. Ties go to the earlier run.
  - **A run shorter than three words** (for example `"git %s failed: %s"`): the test fails unless `inventory.md`'s failures table lists the message with "held by review". The review list (T028) then holds that it is described.
  - **Not counted:** a message that is only `str(error)`, which passes Spack's message on; T020 documents those once per module.
  - **What it checks:** `normalize(words)` is in `normalize(<the document a site reads first>)` (the Format note above).
  - **Its failure message** names the file, the line and the words.
- [X] T009 [US1] Run `just unit tests/unit/test_documentation.py`.
  - The options, returns, step-kinds and role-variables tests pass (research R1). Seen to fail on each of quickstart's first two trial cases, then undone, and `git diff` is empty for the trial files.
  - The failures test fails, listing the undocumented failures. Record their number against this task, and mark each one a **gap** in `inventory.md`.
  - Do not commit the test file until T022.
  - (2026-11-28. The options, filter-options, returns, step-kinds and role-variables tests passed, 23 in all. The first two trial cases each failed, naming the option and the words, and were undone, with `git diff` empty for `plugins/modules/spack_command.py`. The failures test failed for **53** messages, each marked **gap** in `inventory.md`. Three messages with no three-word run are held by review there: `git … failed:`, `--version failed:` and `: … is required`. The inventory is built by a generator kept outside the repository, from the same helpers as the test, so the two cannot disagree. T002 was written after T003's helpers for that reason.)

### Implementation for User Story 1

- [X] T010 [P] [US1] In `README.md`, add a section "## When a task fails" after "## What it holds". It says that a task fails with Spack's or git's own message when Spack or git fails, and that the end of what Spack printed is in the message. Then it names, in their own words, each `SpackError` of `plugins/module_utils/spack.py`:
  - Spack older than 1.0;
  - a configuration scope with no directory on Spack 1.1, with the directory to make;
  - a command that failed, with its exit code;
  - and any others T008 finds there.

  Say, for each, what a site does.
- [X] T011 [P] [US1] In `plugins/modules/shell_environment.py`'s `DOCUMENTATION`, a note naming each of its own failures in their words, with what a site does
- [X] T012 [P] [US1] The same for `plugins/modules/spack_buildcache_push.py`, and the note that a failure of Spack's is passed on with its message (`README.md`, "When a task fails")
- [X] T013 [P] [US1] The same for `plugins/modules/spack_checkout.py`: each `CheckoutError` and `fail_json` not yet in its notes, and the note that git's message is passed on
- [X] T014 [P] [US1] The same for `plugins/modules/spack_command.py`
- [X] T015 [P] [US1] The same for `plugins/modules/spack_config.py`, and a note for Spack 1.1's scope directory (research R4): on Spack 1.1, a scope whose directory does not exist is left out, so the task fails and says which directory to make; Spack 1.0 and 1.2 make it on the first write
- [X] T016 [P] [US1] The same for `plugins/modules/spack_detect.py`
- [X] T017 [P] [US1] The same for `plugins/modules/spack_env.py`
- [X] T018 [P] [US1] The same for `plugins/modules/spack_gpg_key.py`
- [X] T019 [P] [US1] The same for `plugins/modules/spack_mirror.py`
- [X] T020 [US1] In `roles/setup/README.md`, "What it does with the list": each refusal of `plugins/filter/setup_problems.py` in its own words, with what to do, and each `ansible.builtin.fail` of the role's tasks. In every module that runs Spack, check that T011–T019 left a note saying Spack's message is passed on
- [X] T021 [US1] (after T010, the same file) In `README.md`, "Building an environment": add a missing module root to the reasons `spack_env` regenerates module files (research R6, gap 5), in the words of `refresh_modules`' own documentation
- [X] T022 [US1] Close every row of `inventory.md`'s tables 1–7 that is still **gap** after T010–T021, in the document a site reads first: check mode and repeat runs (table 6) and version differences (table 7) included. Then run `just unit tests/unit/test_documentation.py`: every test passes. (2026-11-28. No table 1–7 row was left a gap after T010–T021: table 6's one suspected gap, `shell_environment`, already says it "never reports a change". The 79 tests pass. Each module's notes quote its own failures, written from the test's own words so the two match. `spack_checkout` and every module that runs Spack say the other program's message is passed on, and `spack_config` has Spack 1.1's scope directory. The README has "When a task fails", and the role's README lists each refusal.) In `inventory.md`, set each row closed by T010–T021 to **documented**, naming the section. Commit, with `tests/unit/test_documentation.py`

**Checkpoint**: User Story 1 works: every case of tables 1–7 is documented, and held by a test or the review list.

---

## Phase 4: User Story 2 — A site finds a complete example for each kind of site (Priority: P2)

**Goal**: each kind of site has an example, every example is carried out,
and every example is held to the `async` form and to no site's names (FR-003(b),
FR-005, SC-003).

**Independent Test**: `just unit tests/unit/test_examples.py tests/unit/test_async_and_check_mode.py tests/unit/test_no_site_knowledge.py`
passes, with the new example among those carried out.

### Tests for User Story 2 (written first)

- [X] T023 [P] [US2] In `tests/unit/test_async_and_check_mode.py`, widen `test_no_example_gives_async_as_a_plain_number`. It now reads every module's `EXAMPLES`, every file under `docs/examples/`, `README.md` and `roles/setup/README.md`, and names the text in its failure message. See it pass. Then see it fail on quickstart's third trial case (`async: 3600` in an example), and undo the trial
- [X] T024 [P] [US2] In `tests/unit/test_no_site_knowledge.py`, widen `test_nothing_the_site_names_is_in_the_plugins_or_the_role` (or add a test beside it, its name containing `readme`) to read `README.md` as well. Every module's `EXAMPLES` is already under `plugins/`. See it pass, or fail naming a name, which T027 then closes. (2026-11-28: it named `rhel`. The README uses it once, to say the tested ansible-core series is the one RHEL 10 ships. That is the collection's own requirement, in the constitution's Technical Constraints, not a site's choice. So the README's test sets that one word aside, with the reason in a comment; the plugins and the role are still held to it.)
- [X] T025 [US2] In `tests/unit/test_examples.py`:
  - add `"spack-moved-to-a-new-version"` to `test_there_is_an_example_for_each_situation_the_plan_names`;
  - add a test carrying the example out against the stand-in `spack`, as `spack-installed-by-the-role.yml`'s test does. Its first application installs at the example's first version, and its second, with the example's next version and `move: true`, moves to it.

  Run `just unit tests/unit/test_examples.py`, and see both fail, because the file does not exist.

### Implementation for User Story 2

- [X] T026 [US2] Create `docs/examples/spack-moved-to-a-new-version.yml`, in the form of `docs/examples/spack-installed-by-the-role.yml`:
  - a comment saying what kind of site it is for (one moving its nodes to a new Spack), and that the move keeps the site's own files and refuses to overwrite one (spec 005);
  - a `spack` step with `version`, `path` and `move: true`, followed by the steps that set Spack up.

  Run T025's tests: they pass.
- [X] T027 [US2] In `docs/examples/cloud-sandbox.yml`, add to the comment above the `scope: user` step why the sandbox itself chose `site` for its own settings (research R6, gap 4). Close any name T024 found in `README.md`. Run `just unit tests/unit/test_examples.py tests/unit/test_async_and_check_mode.py tests/unit/test_no_site_knowledge.py`. In `inventory.md`, set table 8's rows to **documented**. Commit

**Checkpoint**: both stories work.

---

## Phase 5: Polish & Cross-Cutting Concerns

- [X] T028 Create `specs/013-documentation-covers-every-case/checklists/documentation-review.md`: the five items of [data-model.md](data-model.md), "The review list", each a checkbox. Go through each against the documentation as it now is, fix what fails, and tick it with the date
- [X] T029 [P] In `README.md`, "Publishing a release": a step before the release, going through `specs/013-documentation-covers-every-case/checklists/documentation-review.md` again, under a heading for that release
- [X] T030 [P] In `CHANGELOG.md`, the Unreleased section, "Documented": each gap closed by T010–T027, one line each (FR-004). Add `specs/013-documentation-covers-every-case` to the section's opening line
- [X] T031 Check `inventory.md`: no row is **gap** (SC-001). Set its state line to **complete** with the date. Record research R6's gap 6 (`ansible-doc`) as held by galaxy-importer in `just full-test` (the operator's decision 2)
- [X] T032 Run `just test`
- [X] T033 Run `/usr/local/bin/timeout 4800 just full-test` (about 60 minutes). Fix what it finds, and run it again until it passes. (2026-11-28: the first run stopped at the type check, on two keys in `tests/unit/test_documentation.py` not narrowed to `str`. They were narrowed, and the second run passed: 452 unit and 36 integration tests, sanity and the import check.)
- [X] T034 Check every FR-001–FR-005 and SC-001–SC-003 of [spec.md](spec.md), the spec's three edge cases, and the scenarios of [quickstart.md](quickstart.md), against a test or a task above; add any that are missing. (Done 2026-11-28.
  - **Functional requirements:** FR-001 by `inventory.md` (complete); FR-002 by T010–T021 and T026–T027; FR-003 (a) and (c) by `tests/unit/test_documentation.py` and (b) by T023–T025, with the prose on the review list; FR-004 by T030; FR-005 by T023–T024.
  - **Success criteria:** SC-001 by the inventory; SC-002 by T009's and T023's trials; SC-003 by `test_every_example_is_a_list_that_can_be_carried_out` and T025.
  - **Edge cases:** internal cases by inventory table 7; Spack's or git's message passed on, in each module's notes and the README; documentation of a case the code no longer has, by T004–T007 in both directions.)
- [X] T035 Set the Status line of `specs/013-documentation-covers-every-case/spec.md` (done, the date, `just full-test` passing, not merged, not released) and spec 013's row in `specs/README.md` (State, Tasks: 35). Commit

---

## Dependencies & Execution Order

- Phase 1, then Phase 2 (the inventory), then the stories.
- US1:
  1. T003, then T004–T008, which are in one file, in order;
  2. T009;
  3. T010–T019 together (different files), then T021 (README.md, after T010);
  4. T020, then T022.
- US2 needs nothing of US1 and could follow Phase 2 directly. T023 and T024 can run together; then T025, T026, T027.
- Polish:
  1. T028;
  2. T029 and T030 together;
  3. T031, T032, T033, T034, T035, in order.

## Parallel Example: User Story 1

```text
T011 plugins/modules/shell_environment.py
T012 plugins/modules/spack_buildcache_push.py
T013 plugins/modules/spack_checkout.py
T014 plugins/modules/spack_command.py
T015 plugins/modules/spack_config.py
T016 plugins/modules/spack_detect.py
T017 plugins/modules/spack_env.py
T018 plugins/modules/spack_gpg_key.py
T019 plugins/modules/spack_mirror.py
T010, T021 README.md (one after the other)
```

## Implementation Strategy

- **MVP**: Phases 1–3. The inventory, and the interface and failures documented and held by tests.
- **Then** Phase 4: the examples.
- **Done** when T033 passes and T035 is committed. Merging into `develop` waits for the operator's word, then `/speckit-converge`.

---

## Phase 6: Convergence

- [X] T036 In `tests/unit/test_documentation.py`, find a failure message held in a variable, per FR-003(c) and SC-002 (partial).
  - **The gap:** `plugins/module_utils/spack.py:386` raises `SpackError(message)`, where `message` is Spack's "… failed (exit …):" or, in its place, Spack 1.1's "has no configuration scope … until its directory exists". The test skips both, as if passed on.
  - **The fix:** resolve a `Name` to the string expressions assigned to it in the same function, each counted as a failure of its own. Then quote the scope message's words in `README.md`'s "When a task fails".
  - **The role:** have `role_failures` walk the tasks inside `block`, `rescue` and `always` too.
  - **Check:** run `just unit tests/unit/test_documentation.py`, and see it fail before the README quotes the words and pass after. (2026-11-28: it failed for `spack.py:376` and `spack.py:380`. The scope message's words are now quoted in the README. "failed (exit …):" is held by review in the inventory, which is complete again. 91 tests pass.)
- [X] T037 In `tests/unit/test_documentation.py`, a test that each message quoted after `fails with "` in a module's `DOCUMENTATION` holds the words of one of that module's own failures (or the shared runner's), so documentation of a failure the code no longer has fails the tests, per the spec's edge case "Documentation that describes a case the code no longer has" (partial). Seen to fail on a trial note naming a message no module raises, then undone (2026-11-28: failed on a trial note in `spack_mirror`, then undone.)

---

## Phase 7: Convergence

- [X] T038 In `tests/unit/test_documentation.py`, extend `test_every_failure_the_documentation_quotes_is_one_the_code_has` to `roles/setup/README.md`. Each refusal it quotes in "What it does with the list" (the list items `- "…": …`) must hold, once normalized, the words of one of `plugins/filter/setup_problems.py`'s or the role's own failures. Seen to fail on a trial item quoting a refusal the filter does not have, then undone. Per the spec's edge case "Documentation that describes a case the code no longer has" (partial). (2026-11-29: the test reads the 11 refusals the role's README quotes. It failed on a trial refusal the filter does not have, then undone. `just full-test` then passed: 465 unit and 36 integration tests.)
