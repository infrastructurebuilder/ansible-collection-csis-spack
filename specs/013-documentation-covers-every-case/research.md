# Research: The documentation covers every case of the collection

**Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

Done on 2026-11-28 on `feature/documentation-covers-every-case`, with
`develop` (3894085) merged in: specs 006 and 012 are done, so the inventory
is taken of the collection as it now is (spec, Assumptions).

## R1. The interface is documented already, name by name

A survey read each module's `argument_spec` and its `DOCUMENTATION` and
`RETURN`, and the keys each module puts in its result:

| Module | Options (spec = documented) | Returns documented | Result keys not in `RETURN` |
| --- | ---: | ---: | --- |
| `shell_environment` | 2 | 2 | none |
| `spack_buildcache_push` | 9 | 3 | none |
| `spack_checkout` | 4 | 8 | none |
| `spack_command` | 8 | 3 | none |
| `spack_config` | 6 | 3 | none (`diff` is Ansible's own diff output) |
| `spack_detect` | 9 | 4 | none |
| `spack_env` | 10 | 7 | none |
| `spack_gpg_key` | 5 | 3 | none |
| `spack_mirror` | 8 | 3 | none |

Every option and every return value is documented today. The role's four
variables (`spack_setup`, `spack_setup_executable`, `spack_setup_scope`,
`spack_setup_yes_to_all`) and its old name `spack_setup_spack` are in the
role's README, Variables. The seven step kinds of the filter's `KINDS`
(`config`, `mirror`, `gpg_key`, `detect`, `command`, `environment`,
`spack`) are the seven files of `roles/setup/tasks/kinds/`, each described in
the role's README.

What holds this today:

- `ansible-test sanity`'s validate-modules compares `DOCUMENTATION` with
  `argument_spec`, in `just full-test` only.
- `tests/unit/test_setup_filter.py` holds that each kind's options are its
  module's options.
- `tests/unit/test_metadata.py` holds that each module has the three blocks,
  not what is in them.

Nothing in `just test` fails for an option, a return value, a step kind or a
role variable added without documentation. FR-003(a) needs those tests.

## R2. The failures: about fifty, documented unevenly

Counted from the code:

| Where | Failure sites | Documented today |
| --- | ---: | --- |
| the modules' own `fail_json` and `CheckoutError` | about 35 | some in the modules' notes (`spack_checkout`'s refusals; `spack_detect`'s "not registered"), most not |
| `plugins/module_utils/spack.py` (`SpackError`: Spack too old, a scope with no directory on Spack 1.1, a command that failed) | 5 | the version floor in every module ("Needs Spack 1.0 or later"); the scope directory in the role's README and the README, not in `spack_config`'s `ansible-doc` |
| `plugins/filter/setup_problems.py` (a list refused before any step runs) | 10 | the role's README, "What it does with the list", in prose, not each one |
| the role's `fail` tasks | 2 | the role's README |

Many messages are built with `%`: the constant words before the first
placeholder ("the section %s must be a mapping", "force must be true, false
or once") are what a site sees and searches for. A module that fails with
Spack's or git's own message (`msg=str(error)`, "git %s failed: …") passes
that message on. The spec's second edge case asks the documentation to say
so, and where to look.

**Decision (to confirm):** see the plan, "Decisions to confirm", 1. Each
failure's constant words appear in the documentation a site reads first:

- for a module's own failure, that module's `DOCUMENTATION`;
- for a failure of the shared Spack runner, the README's new section on
  failures, and each module says it passes Spack's message on;
- for the filter's and the role's, the role's README.

A unit test finds each message in the code (with Python's `ast`) and looks
for its words.

## R3. The examples: carried out, but held only in part

- `docs/examples/` has eight files. `tests/unit/test_examples.py` carries out
  every one against the stand-in `spack`, and lists them by name.
- `tests/unit/test_async_and_check_mode.py` reads `spack_env`'s `EXAMPLES`,
  `README.md` and the role's README for the `async` form. It does not read
  `docs/examples/` or the other modules' `EXAMPLES` (gap 1 of the spec).
- `tests/unit/test_no_site_knowledge.py` reads `plugins/` and `roles/` for
  the Cloud Sandbox's names. It does not read `README.md` (gap 2).
  `docs/examples/` is exempt by principle I.

## R4. The differences by Spack version

`BEHAVIOUR` in `plugins/module_utils/spack.py` has four rows:

| Key | What differs | A site sees it? | Documented |
| --- | --- | --- | --- |
| `config_json` | how the module reads configuration (Spack 1.0 has no `config get --json`) | no: same result | internal (the spec's first edge case) |
| `gpg_colons` | how the module reads the trusted keys | no | internal |
| `trust_answers` | Spack 1.2 asks before it trusts a mirror's key; the module answers | only in what Spack prints | `spack_gpg_key`'s documentation names 1.2 |
| `scope_needs_directory` | Spack 1.1 leaves out a scope whose directory does not exist; the step fails and says which directory to make | yes: a failure | the role's README and the README; **not** `spack_config`'s `ansible-doc`, where a site meeting the failure in a `spack_config` task would look first |

## R5. The kinds of site, and their examples

The spec's User Story 2 names six kinds; `docs/examples/` has these:

| Kind of site | Example |
| --- | --- |
| a system compiler | `system-compiler.yml` |
| a compiler behind environment modules | `compiler-in-environment-modules.yml` |
| a compiler Spack builds | `compiler-built-by-spack.yml` |
| a site mirror with a key | `site-mirror-with-key.yml` |
| Spack installed by the role | `spack-installed-by-the-role.yml` |
| **a Spack moved to a new version** | **none**: `move` is documented in `spack_checkout` and the role's README (spec 005), but no example carries it out |

The other three (`compiler-toolset.yml`, `unwanted-compilers.yml`,
`cloud-sandbox.yml`) are kinds the spec does not name, and they stay.

## R6. The gaps the spec already lists, as of today

| # | Gap (spec, "Gaps already found") | State on 2026-11-28 |
| ---: | --- | --- |
| 1 | `async` held only in three texts | open (R3) |
| 2 | the README's examples not held free of a site's names | open (R3) |
| 3 | how to include the role | **closed** by spec 010's T030 |
| 4 | `cloud-sandbox.yml`'s user scope not explained | partly: the example now says the script's settings were in the user scope, not why the sandbox itself chose `site` |
| 5 | the README's "Building an environment" leaves out a missing module root | open: the README lists a deleted or changed file, not a missing root |
| 6 | no test runs `ansible-doc` by name | open: galaxy-importer runs `ansible-doc` on every plugin in `just full-test`, and the unit tests parse each `DOCUMENTATION` as YAML |

## Decisions

| # | Decision | Alternatives considered |
| --- | --- | --- |
| 1 | Unit tests, in one new file, for FR-003(a): options against `argument_spec`, returns against the result keys, step kinds against `KINDS`, role variables against `defaults/main.yml` (R1) | Leave it to validate-modules: only in `just full-test`, and it does not check `RETURN` against the code, or the role |
| 2 | Failures held by their constant words, found with `ast`, in the documentation a site reads first (R2); to confirm | A registry of failures per module: a second list to keep in step, and the messages would still need finding; an exact match of whole messages: `%` placeholders make that impossible |
| 3 | Widen the `async` and site-name tests to every example and every `EXAMPLES` (R3) | A new test beside them: two tests for one rule |
| 4 | A new example for moving Spack (R5) | Extend `spack-installed-by-the-role.yml`: one example would then carry two kinds |
| 5 | No unit test runs `ansible-doc` (R6, gap 6); the inventory says galaxy-importer does it in `just full-test` | A unit test running `ansible-doc` on each plugin: needs the collection installed, and duplicates galaxy-importer; to confirm |
