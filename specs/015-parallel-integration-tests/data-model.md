# Data model: groups of tests

**Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

No data of the collection changes. The one structure this spec adds is
how the integration tests are grouped.

| Group | Its tests | Runs |
| --- | --- | --- |
| `v1.0.0` | every test parametrized with `spack_version = v1.0.0` | in order, on one worker |
| `v1.1.0` | the same, `v1.1.0` | in order, on one worker |
| `v1.2.0` | the same, `v1.2.0` (the pin), and every test that takes no version (R3) | in order, on one worker |

**Rules:**

- A test's group is its `spack_version` parameter, or the pin's when it has
  none.
- The groups run at the same time.
- A version added to `SPACK_VERSIONS` later is a group more, with no other
  change.
