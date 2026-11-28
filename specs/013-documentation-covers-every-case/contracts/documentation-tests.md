# Contract: the tests that hold the documentation

**Spec**: [../spec.md](../spec.md) | **Plan**: [../plan.md](../plan.md)

No module, option or return changes. What changes is which tests run in
`just test`, and what each one fails on.

| Test (in `tests/unit/`) | Fails when | FR |
| --- | --- | --- |
| `test_documentation.py` (new): options | a module's `argument_spec` has an option its `DOCUMENTATION` lacks, or the reverse | FR-003(a) |
| `test_documentation.py`: returns | a key a module puts in its result (a `result` literal, `result["…"] =`, or `exit_json(…=)`) is not in its `RETURN`, other than `changed`, `failed`, `msg` and `diff`; or a `RETURN` key the module never sets | FR-003(a); the spec's third edge case |
| `test_documentation.py`: step kinds | a kind in the filter's `KINDS` has no `roles/setup/tasks/kinds/<kind>.yml` or no section in the role's README, or the reverse | FR-003(a) |
| `test_documentation.py`: role variables | a variable in `roles/setup/defaults/main.yml` is not in the role's README, Variables | FR-003(a) |
| `test_documentation.py`: failures | a failure message in a module, `module_utils/spack.py`, the filter or the role has constant words (before its first placeholder, at least three) that its documentation does not contain (whitespace and case aside) | FR-003(c); the spec's second edge case |
| `test_async_and_check_mode.py` (widened) | any `async` in a module's `EXAMPLES`, `docs/examples/`, the README or the role's README is a plain number | FR-003(b), FR-005 |
| `test_no_site_knowledge.py` (widened) | a name of the Cloud Sandbox's appears in the README or a module's `EXAMPLES` | FR-003(b), FR-005 |
| `test_examples.py` (one more) | the new example for moving Spack is not carried out, or does not move it | FR-003(b), SC-003 |

## Documentation added

- **README.md:** a section on failures. A task passes Spack's or git's own
  message on when Spack or git fails. The shared runner's own failures are
  listed: Spack too old, a scope with no directory on Spack 1.1, and a
  command that failed. "Building an environment" also names a missing module
  root.
- **Each module's `DOCUMENTATION`:** a note for each of its own failures not
  yet described, and the note that Spack's message is passed on.
- **`spack_config`:** the Spack 1.1 scope directory.
- **The role's README:** each refusal of the filter, by its words.
- **`docs/examples/spack-moved-to-a-new-version.yml`** (new).
- **`docs/examples/cloud-sandbox.yml`:** why the sandbox itself chose `site`.
