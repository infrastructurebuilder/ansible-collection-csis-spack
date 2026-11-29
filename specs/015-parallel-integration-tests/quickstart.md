# Quickstart: seeing it work

**Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

Everything runs on your local machine, from the repository root, on the
branch `feature/parallel-integration-tests`.

## The same tests, in a fraction of the time (SC-001, SC-003)

```sh
time just integration -n 0      # one at a time, as before: about an hour
time just integration           # in three groups: about 40% of that
```

Both report 36 passed, with the same names.

## Grouped by version

While `just integration` runs, `ps` shows three pytest workers. Each
worker's tests are of one Spack version: `-v` shows `[gw0]`, `[gw1]` and
`[gw2]` beside the test names, each worker with one version.

## A hang fails one test, not the run (FR-008)

As a trial, not committed: put `time.sleep(1300)` in one integration test
and run `just integration -k <that test>`. It fails with "Timeout" after 20
minutes, by name, and the run ends normally.

## Three passing runs (SC-002)

`just full-test` three times on an unchanged tree: each passes, with 36
integration tests.
