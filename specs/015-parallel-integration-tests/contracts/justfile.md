# Contract: how the integration tests are run

**Spec**: [../spec.md](../spec.md) | **Plan**: [../plan.md](../plan.md)

| Command | Before | After |
| --- | --- | --- |
| `just integration` | every integration test, one at a time | every integration test, in three groups at once, each group in order; each test limited to 20 minutes |
| `just integration -k <words>` | the tests named, one at a time | the tests named, in their groups |
| `just integration -n 0` | (not documented) | every integration test, one at a time, as before; still with each test's 20-minute limit |
| `just full-test` | runs `just integration` | the same, so it runs in parallel too |
| `just test`, `just unit` | unchanged | unchanged: no time limit per test |

A failure is reported as before, by its node id, which names the version
(`test_…[v1.1.0]`). A test that passes its limit fails with pytest-timeout's
"Timeout", and the others go on.

## Documentation

- The `Justfile` comment above `integration`: that it runs in three groups
  by Spack version, about how long it takes, `-n 0` to run one at a time,
  and the 20-minute limit per test.
- `README.md`, "Working on it": the same, in a sentence or two, and
  `full-test`'s time.
