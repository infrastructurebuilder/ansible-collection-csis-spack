# Implementation Plan: The documentation covers every case of the collection

**Branch**: `feature/documentation-covers-every-case` | **Date**: 2026-11-28 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/013-documentation-covers-every-case/spec.md`

## Summary

A survey of the collection as it is after specs 006 and 012
([research.md](research.md)) found:

- **The interface is documented (R1).** Every option and return value of the
  nine modules, the role's four variables, and its seven step kinds already
  have documentation. But nothing in `just test` would fail if one were
  added without it.
- **The failures are documented unevenly (R2).** About fifty failure sites:
  - the modules' own (about 35);
  - the shared Spack runner's (5);
  - the filter's refusals of a list (10);
  - the role's (2).

  Some are in the modules' notes, the filter's are in prose, and many are
  nowhere.
- **The examples are carried out, but held only in part (R3).** Every file
  under `docs/examples/` is run. But the `async` form is checked in three
  texts only, and the README is not checked for a site's names.
- **One version difference a site meets is not where it would look (R4):**
  Spack 1.1's scope directory is not in `spack_config`'s `ansible-doc`.
- **One kind of site has no example (R5):** a Spack moved to a new version.
- Of the six gaps the spec lists, one is closed (including the role), one is
  partly closed (the sandbox's scope), and four are open (R6).

The work:

1. Write the inventory, with every case, where it is documented and what
   holds it.
2. Add the tests that fail for an undocumented case (FR-003).
3. Close each gap they and the inventory find, in the document a site reads
   first.
4. Add the missing example.
5. Write the review list for the prose, and go through it.

No module's behaviour changes, and no release is cut.

## Technical Context

**Language/Version**: Python 3.12 (the tests); YAML (`DOCUMENTATION`,
`EXAMPLES`, `RETURN`, examples); Markdown (the READMEs)

**Primary Dependencies**: ansible-core 2.16; PyYAML and Python's `ast` in
the tests

**Storage**: N/A

**Testing**:

- `just test`: a new `tests/unit/test_documentation.py`; the `async` and
  site-name tests widened; one example more in `test_examples.py`.
- `just full-test`: galaxy-importer's `ansible-doc` on every plugin, and
  validate-modules.

**Target Platform**: the documentation a site reads: `ansible-doc`, the
READMEs, `docs/examples/`

**Project Type**: an Ansible collection; this changes its documentation and
its tests, not its behaviour

**Performance Goals**: the new tests read files only, in a few seconds; no
Spack is run except by the new example's test against the stand-in

**Constraints**:

- Documentation in the place a site reads first (FR-002).
- `CHANGELOG.md` and the specs do not count.
- Every gap closed is recorded in `CHANGELOG.md` (FR-004).
- Principles I and II for every example (FR-005).
- "A little more explanation over a little less" (Technical Constraints).

**Scale/Scope**:

- 9 modules and 3 filters;
- the role's README and the README;
- the 8 examples, plus 1 new;
- about 50 failure messages;
- 1 new test file, 3 widened.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Result |
| --- | --- | --- |
| I. A Site's Choices Are Configuration, Not Code | The site-name test is widened to the README and every `EXAMPLES` (FR-005). The new example names no real site. | Pass |
| II. A Repeat Run Changes Nothing, and Says So | The `async` test is widened to every example (FR-005). The inventory has a row per module for check mode and a repeat run. | Pass |
| III. Written to What Spack Does | No behaviour changes. Each version difference is documented from `BEHAVIOUR`, which was tried against the real Spack (spec 003). | Pass |
| IV. Acceptance Tests Run Through the Justfile | New and widened unit tests in `just test`; each is seen to fail on a trial case first (quickstart). `just full-test` before done. What the documentation promises is held by a test where it can be (this whole spec). | Pass |
| V. The Operator Decides | Two design choices are put to the operator below. Commits are local; no release. | Pass |
| Technical Constraints: documentation is part of a change | This spec makes that hold for all the work so far, and keeps it so. | Pass |

No violations, so Complexity Tracking is not needed. Re-checked after the
design, and unchanged.

## Decisions to confirm (confirmed 2026-11-28)

The operator answered "yes" to both, as proposed, on 2026-11-28.

1. **How a failure counts as documented** (R2). A test finds every failure
   message in the code with Python's `ast`: the modules' `fail_json` and
   raised errors, `module_utils/spack.py`'s `SpackError`, the filter's
   problems, and the role's `fail` tasks. It takes the message's constant
   words before its first placeholder, at least three, and looks for them
   (case and spacing aside) in the documentation a site reads first:
   - for a module's own failure: that module's `DOCUMENTATION`;
   - for the shared Spack runner's: a new README section on failures, with
     each module saying it passes Spack's message on;
   - for the filter's and the role's: the role's README.

   So each failure is quoted, by its words, where a site would search for
   it. **Proposed: yes.** The alternative is a list of failures kept beside
   each module, which is a second record to keep in step.
2. **No unit test runs `ansible-doc`** (R6, gap 6). galaxy-importer already
   runs it on every plugin in `just full-test`, and the unit tests parse
   each `DOCUMENTATION`. A unit test would need the collection installed,
   and would only repeat that. **Proposed: no new test; the inventory says
   where it is held.**

## Design

### The inventory (FR-001, SC-001)

`inventory.md`, in the form of [data-model.md](data-model.md): one table per
kind of case, each row with where it is documented, what holds it, and its
state. It is built from the code (R1, R2, R4), the examples (R5) and the
role's README, not from memory. Every **gap** row is closed before the spec
is done.

### The tests (FR-003, SC-002)

As in [contracts/documentation-tests.md](contracts/documentation-tests.md):

- **(a)** `tests/unit/test_documentation.py`: options, returns, step kinds,
  role variables.
- **(c)** the same file: failures, as in decision 1.
- **(b)** `test_async_and_check_mode.py` reads every `EXAMPLES`,
  `docs/examples/`, the README and the role's README. `test_no_site_knowledge.py`
  also reads the README and every `EXAMPLES`. `test_examples.py` carries out
  the new example.

Each new test is first seen to fail on a trial case, then on the real gaps
where there are any, before the documentation is changed.

### The documentation (FR-002, FR-004)

What the tests and the inventory find, closed where a site reads first. At
least:

- the README's section on failures;
- the modules' notes for their own failures, and for passing Spack's
  message on;
- `spack_config`'s Spack 1.1 scope directory;
- the role's README quoting each refusal of the filter;
- "Building an environment" naming a missing module root;
- `cloud-sandbox.yml` saying why the sandbox chose `site`;
- `docs/examples/spack-moved-to-a-new-version.yml`.

Each closed gap gets a line in `CHANGELOG.md`'s Unreleased section,
"Documented".

### The review list (FR-003)

`checklists/documentation-review.md`, as in
[data-model.md](data-model.md), gone through before the spec is done. Its
use at each release is said in the README's section on releasing.

### Spec 014

Spec 014 changes what `spack_env` does with a module root written with
`$env`. If it merges first, the inventory is taken with it. If it merges
after, this spec's tests hold its documentation as they do every other
change's.

## Project Structure

### Documentation (this feature)

```text
specs/013-documentation-covers-every-case/
├── spec.md
├── plan.md              # This file
├── research.md          # Phase 0: what is documented, what holds it
├── data-model.md        # Phase 1: the inventory and the review list
├── quickstart.md        # Phase 1
├── contracts/
│   └── documentation-tests.md
├── inventory.md         # made by the tasks: every case
├── checklists/
│   ├── requirements.md
│   └── documentation-review.md   # made by the tasks
└── tasks.md             # Phase 2 (/speckit-tasks)
```

### Source Code (repository root)

```text
plugins/modules/*.py                    # DOCUMENTATION notes for failures; spack_config's 1.1 note
README.md                               # failures; "Building an environment"; the review list at release
roles/setup/README.md                   # each refusal of the filter
docs/examples/spack-moved-to-a-new-version.yml   # new
docs/examples/cloud-sandbox.yml         # why site
tests/unit/test_documentation.py        # new
tests/unit/test_async_and_check_mode.py # widened
tests/unit/test_no_site_knowledge.py    # widened
tests/unit/test_examples.py             # the new example
CHANGELOG.md                            # Unreleased, "Documented"
```

**Structure Decision**: the collection's existing layout; the inventory and
the review list stay in this spec.
