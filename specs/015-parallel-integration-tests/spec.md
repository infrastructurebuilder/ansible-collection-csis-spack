# Feature Specification: The integration tests run in parallel, one Spack version beside another

**Feature Branch**: `feature/parallel-integration-tests`

**Created**: 2026-11-29

**Status**: Done 2026-11-29: `just full-test` passing three times in a row (39, 41 and 32 minutes, against about 70 before); the integration stage in 37% of its serial time when measured alone (T007), 34–46% in the three full runs. With converge's T015, `just full-test` passed again in 34 minutes (471 unit, 36 integration). Merged into `develop` and converged 2026-11-29, not released.

**Input**: The operator, 2026-11-29, after asking why `just full-test` takes
so long and whether some of it can run in parallel: "parallelize the
integration tests by Spack version".

## Clarifications

### Session 2026-11-29

- Q: When an integration test hangs, should that test alone fail, by name,
  after a time limit of its own, rather than the whole run being killed
  when its overall limit runs out? → A: Yes. Each integration test gets its
  own time limit, 20 minutes, several times the longest test seen (about 4
  minutes on 2026-11-28). A test that passes it fails by name and version,
  and the run goes on.
- Recorded on the operator's yes to the plan, 2026-11-29: the three tests
  that take no Spack version use the pin's Spack, caches and user
  configuration, so they run in the pin's group, in order with its tests
  (plan, "Decision to confirm"; research R3).

## Context

`just full-test` takes about 70 minutes. Almost all of it is the
integration tests:
- The unit tests already run in parallel and take about 6 minutes.
- The 36 integration tests, which run the modules and the `setup` role
  against the real Spack 1.0.0, 1.1.0 and 1.2.0, run one at a time. They
  took 54 to 68 minutes on the last runs (2026-11-28), and the time grows
  with every spec, because most new tests run once for each version.

Each version has its own clone of Spack and its own configuration and
caches under `.tmp/`, so tests on different versions share nothing.
Tests on the same version do share that version's configuration, and some
write to it. They can run beside another version's tests, but not beside
each other.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - The operator's acceptance tests finish in a fraction of the time (Priority: P1)

The operator runs `just full-test` before every spec is called done and
before every release, as the constitution asks. Today that is an hour and
more of waiting, several times a day. After this spec, the tests on each
Spack version run beside those on the others, and the whole run takes a
fraction of the time, with the same tests and the same verdict.

**Why this priority**: it is the whole of the feature. A shorter run means
less waiting per spec, and less pressure to skip the full run.

**Independent Test**: run `just full-test` before and after the change on
the same tree. Both pass with the same number of tests; the second is much
shorter.

**Acceptance Scenarios**:

1. **Given** the same tree, **When** `just full-test` runs, **Then** the
   integration stage takes well under half the time it took running the
   tests one at a time, and every test that ran before runs now.
2. **Given** a test that fails, **When** the run ends, **Then** it is
   reported by name, with its version, as today, and the run fails.
3. **Given** `just integration -k <words>`, as used to see one test fail
   while working, **When** it runs, **Then** it runs the tests named, as
   today.

---

### User Story 2 - The tests do not get in each other's way (Priority: P1)

Tests on the same Spack version change that version's configuration. Run
side by side, they could see each other's changes and pass or fail by
chance. The operator needs a run's verdict to be the same as when the
tests ran one at a time.

**Why this priority**: a fast run that is sometimes wrong is worse than a
slow run that is right.

**Independent Test**: run `just full-test` three times in a row on an
unchanged tree; it passes each time, with the same tests.

**Acceptance Scenarios**:

1. **Given** the tests of one Spack version, **When** the run is in
   parallel, **Then** they still run one after another, never two at once.
2. **Given** a test that takes no Spack version (the move tests, and the
   `spack` step's install test), **When** the run is in parallel, **Then**
   it runs in the group of the version whose Spack it uses, the pin's, in
   order with that version's tests.

---

### User Story 3 - The operator can still run them one at a time (Priority: P3)

When a test fails in a way that looks like interference, or output from
two tests at once is hard to read, the operator wants to run the
integration tests one at a time, as today.

**Why this priority**: it is a fallback for diagnosing, not the usual run.

**Independent Test**: run the integration tests one at a time by the means
this spec documents; they run in order, as today.

**Acceptance Scenarios**:

1. **Given** the documented way to run them one at a time, **When** it is
   used, **Then** the tests run in order, one after another.

---

### Edge Cases

- **A machine with fewer cores**: the run uses no more parallel workers
  than there are groups of tests (three versions, plus the tests that take
  none), and still passes on a machine with fewer cores, only more slowly.
- **The first run on a machine**: each version's Spack is cloned, and its
  solver bootstrapped, the first time. Doing that for three versions at
  once must not make them fight over a shared cache.
- **A hang** (seen once on 2026-11-28, a test that did not finish): the
  test fails after its own time limit (FR-008), named with its version, and
  the other tests carry on. The run's overall limit stays as a last resort.
- **The integration tests' own count**: a version added or removed later
  changes the number of groups, not the way they are formed.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `just integration`, and therefore `just full-test`, MUST run
  the tests of different Spack versions at the same time.
- **FR-002**: The tests of one Spack version MUST run one after another,
  never two at once, because they share that version's configuration.
- **FR-003**: The tests that take no Spack version MUST run in the group of
  the version whose Spack, caches and configuration they use (the pin's),
  in order with that version's tests.
- **FR-004**: The same tests MUST run as before, with the same verdict. A
  failure MUST be reported by name and version, as today.
- **FR-005**: `just integration` MUST still take pytest's arguments
  (`-k <words>`), as the tasks of every spec use it.
- **FR-006**: There MUST be a documented way to run the integration tests
  one at a time.
- **FR-007**: The `Justfile`'s comments and the README's "Working on it"
  MUST say how long the run takes, that it runs in parallel by version,
  how to run it one at a time, and each test's time limit.
- **FR-008**: Each integration test MUST have a time limit of its own, 20
  minutes. A test that passes it MUST fail, named with its version, and the
  other tests MUST go on.

### Key Entities

- **A group of tests**: the tests that must not run beside each other: all
  those of one Spack version, with the pin's group also holding those that
  take none.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: On the operator's local machine, the integration stage of
  `just full-test` takes at most 45% of the time the same tests took run
  one at a time, measured on the same tree.
- **SC-002**: `just full-test` passes three times in a row on an unchanged
  tree, with the same number of tests each time as run one at a time.
- **SC-003**: Every test that ran before runs after the change: zero tests
  lost.

## Assumptions

- The machine has cores and memory to spare for three or four Spack
  solvers at once: the operator's local machine has 12 cores and 64 GB.
- The unit tests, the build, the import check and `ansible-test sanity`
  are unchanged. Running them beside the integration tests would save a
  few minutes, and is out of scope.
- No module, role or behaviour of the collection changes; this is how its
  tests are run. No release is needed.
- The tool that already runs the unit tests in parallel can run these too.
  Which tool, and how the groups are formed, is the plan's to decide.
