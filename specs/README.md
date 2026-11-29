# Specs

The work on the collection `infrastructurebuilder.csis_spack` is planned
here, with Spec Kit, one directory per spec: `spec.md` (what and why),
`plan.md` (how) and `tasks.md` (the steps, ticked as they are done). The
rules every spec is held to are in the
[constitution](../.specify/memory/constitution.md). A spec is done when its
tasks are ticked, `just full-test` passes, and its `spec.md` says so in its
Status line.

**Converged** is the result of the last `/speckit-converge` run on a spec:
✅ when it found the code matching the spec, its plan and its tasks; ❌ when
it appended tasks, or when converge has never been run on that spec. **Last
converge check** is the date of that run.

## In the order they were built

| # | Spec | Converged | Serves | Ends in | State | Needs first | Branch | Tasks | Released in | Last converge check |
| ---: | --- | --- | --- | --- | --- | --- | --- | ---: | --- | --- |
| 1 | [007 The first modules: an environment, and a build cache (retrospective)](007-first-modules/spec.md) | ✅ | a site that builds a Spack environment from a playbook and pushes it to a build cache | `spack_env` and `spack_buildcache_push` against the real Spack: a second run changing nothing, check mode touching nothing | complete 2026-11-13, retrospective written 2026-11-27, merged (`0c2dbb0`); released as 0.1.0 (withdrawn), its work in 0.0.1; converged ([tasks](007-first-modules/tasks.md)) | nothing | `feature/first-modules` | 22 | 0.0.1 | 2026-11-27 |
| 2 | [008 Repeat runs that do nothing and say so (retrospective)](008-repeat-runs-say-so/spec.md) | ✅ | a site that runs its build playbook again and again; a site that pushes to a mirror | a repeat run leaving every module file alone, and a push reporting exactly what the mirror gained | complete 2026-11-14, retrospective written 2026-11-27, merged (`7a48607`); released as 0.2.0 (withdrawn), its work in 0.0.1; converged ([tasks](008-repeat-runs-say-so/tasks.md)) | 007 | `feature/repeat-runs-say-so` | 22 | 0.0.1 | 2026-11-27 |
| 3 | [009 Setting Spack up from one piece of configuration: the `setup` role (retrospective)](009-setup-role/spec.md) | ✅ | a site whose Spack set-up is a shell script; any site, whose choices are configuration | a site's script as one list of steps, applied twice with no change the second time, and no site's names in the collection | complete 2026-11-14, retrospective written 2026-11-27, merged (`06bf139`); released as 0.3.0 (withdrawn), its work in 0.0.1; converged ([tasks](009-setup-role/tasks.md)) | 008 | `feature/setup-role` | 52 | 0.0.1 | 2026-11-27 |
| 4 | [010 The Cloud Sandbox moves to the `setup` role (retrospective)](010-sandbox-adopts-setup/spec.md) | ✅ | the Cloud Sandbox; a site that adopts the role in place of its shell | the sandbox's container test, with the real oneAPI, applying the role twice with no change the second time; the collection unchanged | complete 2026-11-14, retrospective written 2026-11-27, merged (`b290cce`); the work was the Cloud Sandbox's stage 11; T029 and T030 (FR-005 tested and documented) done after converge; converged ([tasks](010-sandbox-adopts-setup/tasks.md)) | 009 | `feature/sandbox-adopts-setup` | 30 |  | 2026-11-27 |
| 5 | [011 Previewing a long build: `async` and check mode (retrospective)](011-preview-long-builds/spec.md) | ✅ | a site that previews a long build in check mode | every example of `async` in the form that previews, held by a test | complete 2026-11-14, retrospective written 2026-11-27, merged (`e16159d`); released as 0.3.1 (withdrawn), its work in 0.0.1; converged ([tasks](011-preview-long-builds/tasks.md)) | 010 | `feature/preview-long-builds` | 19 | 0.0.1 | 2026-11-27 |
| 6 | [002 The setup role's Spack executable is named `spack_setup_executable`](002-setup-executable-rename/spec.md) | ✅ | whoever reads or writes a site's configuration for the `setup` role | a playbook written for 0.3.1 running unchanged, and each of the three cases (new name, old name, both) held by a test | complete 2026-11-17, released in 0.0.1 ([tasks](002-setup-executable-rename/tasks.md)) | nothing | `feature/setup-executable-rename` (until the history reset of 2026-11-18) | 14 | 0.0.1 | 2026-11-25 |
| 7 | [001 The collection is published to Ansible Galaxy](001-galaxy-publish/spec.md) | ✅ | someone writing a playbook; the operator who releases; the Cloud Sandbox | one command installing the collection by name on a clean machine, and a release reaching Galaxy by one action of the operator's | complete 2026-11-19: 0.0.1 published, and the Cloud Sandbox installs it from Galaxy; 0.0.2 proved the last two checks ([tasks](001-galaxy-publish/tasks.md)) | nothing | `feature/galaxy-publish` (until the history reset of 2026-11-18) | 22 | 0.0.1, 0.0.2 | 2026-11-25 |
| 8 | [003 `spack_gpg_key` trusts the mirrors' keys without a prompt](003-mirror-keys-yes-to-all/spec.md) | ✅ | a site whose play trusts its mirrors' keys; a site on Spack 1.0 or 1.1; a site whose Spack commands ask before acting | a `from_mirrors` step finishing with no prompt and reporting no change the second time, and the integration tests passing against the real Spack 1.0.0, 1.1.0 and 1.2.0 | complete 2026-11-25: merged (`058744b`), released in 0.0.3 on Ansible Galaxy, converged; also the version table for Spack 1.0 and 1.1, and `yes_to_all` ([tasks](003-mirror-keys-yes-to-all/tasks.md)) | nothing | `feature/mirror-keys-yes-to-all` | 45 | 0.0.3 | 2026-11-25 |
| 9 | [004 A `setup` step that installs Spack](004-install-spack/spec.md) | ✅ | a site whose nodes have no Spack yet; a site whose nodes already have one; a site whose nodes cannot reach the internet | one application of the role, with an install step first, leaving a working Spack at the version named and every later step applied, and a second application reporting no change | complete 2026-11-26: merged (`83c76d3`), released in 0.0.4 on Ansible Galaxy, converged ([tasks](004-install-spack/tasks.md)) | nothing | `feature/install-spack` | 34 | 0.0.4 | 2026-11-26 |
| 10 | [005 The install step moves a Spack to another version, when a site asks](005-move-spack-version/spec.md) | ✅ | a site moving its nodes to a new Spack | one changed version, with the move allowed, moving a node's Spack in one application, a second reporting no change, and nothing a site added or edited lost | complete 2026-11-27: merged (`0b7babe`), released in 0.0.4 on Ansible Galaxy, converged ([tasks](005-move-spack-version/tasks.md)) | 004 | `feature/move-spack-version` | 24 | 0.0.4 | 2026-11-27 |
| 11 | [006 Two known limits, said where a site reads them, or removed](006-known-limits/spec.md) | ✅ | a site that rebuilds a mirror's index; a site that previews an environment with files beside it | each limit documented where a site reads it, or removed, and held by a test | merged (`fa647f5`) 2026-11-27, not released; converge's T020–T022 merged (`d783deb`) and T023 merged (`b4625de`), 23 of 23 tasks, converged: the preview's relative paths rewritten; the index limit found not to be one, documented and tested ([tasks](006-known-limits/tasks.md)) | nothing | `feature/known-limits` | 23 |  | 2026-11-27 |
| 12 | [012 Remove the ATTIC, because the specs hold everything in it](012-remove-attic/spec.md) | ✅ | a reader or a new session that wants to know why the collection is as it is | every paragraph of the ATTIC carried by a spec, `ATTIC/` removed, and `just full-test` passing without it | merged (`b161d9b`) 2026-11-28, 24 of 24 tasks, converged, nothing to release: the coverage record completed with stage 5, `ATTIC/` removed on the operator's word, the constitution amended to 1.1.0 on their instruction, the live files changed, `just full-test` passing ([tasks](012-remove-attic/tasks.md)) | 001, 006, 007–011 | `feature/remove-attic` | 24 |  | 2026-11-28 |
| 13 | [013 The documentation covers every case of the collection](013-documentation-covers-every-case/spec.md) | ✅ | someone writing a playbook | every case in the inventory found in the documentation, and a test failing for one added without it | merged (`8c85bc5`) 2026-11-28, not released; converge's T036–T037 done and merged (`f1d807b`); T036–T037 merged (`f1d807b`) and T038 merged (`256512d`), 38 of 38 tasks, converged: an inventory of every case, tests that fail for an undocumented option, return, kind, variable or failure, the gaps closed, an example for moving Spack ([tasks](013-documentation-covers-every-case/tasks.md)) | 006, 012 | `feature/documentation-covers-every-case` | 38 |  | 2026-11-29 |
| 14 | [014 `spack_env` finds a module root written with `$env`](014-module-root-variables/spec.md) | ✅ | a site whose environment sets its module root with Spack's variables (spack-stack's `$env/modules`); a site that relies on a run reporting what it changed | an environment whose root is `$env/modules` applied twice: regenerated and reported once, the second run reporting no change, on each supported Spack | merged (`42af698`, T023 `8a9ee5c`) 2026-11-28, 23 of 23 tasks, converged; not released (a patch is the operator's call); from the Cloud Sandbox's spec 004 (T020): Spack resolves each root (`root_path`, tried on 1.0–1.2), a root it cannot resolve fails, check mode gives the copy the real store root ([tasks](014-module-root-variables/tasks.md)) | nothing | `feature/module-root-variables` | 23 |  | 2026-11-28 |
| 15 | [015 The integration tests run in parallel, one Spack version beside another](015-parallel-integration-tests/spec.md) | ❌ | the operator, who runs `just full-test` before every spec is done and every release | `just full-test` passing three times in a row, the integration stage in at most 45% of its time run one at a time, no test lost | merged (`1d3712a`) 2026-11-29; converge appended T015 (a test that pytest-xdist still calls the method the grouping overrides), 14 of 15 done; full-test about 40 minutes, from 70: three groups by Spack version through pytest-xdist, the version-less tests with the pin's, a 20-minute limit per test ([tasks](015-parallel-integration-tests/tasks.md)) | nothing | `feature/parallel-integration-tests` | 15 |  | 2026-11-29 |

Specs 007 to 011 are retrospectives: the work they record was done between
2026-11-13 and 2026-11-14, before this repository adopted Spec Kit. It was
planned then in files kept in a directory called the ATTIC, with stage 5 of
those plans carried on as spec 001. The retrospectives were written from
those files on 2026-11-27, so that every piece of the collection's work has
a spec, and checked against the code with `/speckit-converge` the same day.
Specs 001 and 002 were finished before `/speckit-converge` was used here,
and were first checked with it on 2026-11-25, after the fact.

The work before Spec Kit (2026-11-13 to 2026-11-17) is therefore recorded
in specs 007 to 011 and 001. Spec 012 removed the ATTIC on 2026-11-28, after
its [coverage record](012-remove-attic/coverage/README.md) showed where
every part of it went. The retired plans can still be read in git, for
example at the release tag 0.0.4, which holds them unchanged since the
history reset of 2026-11-18 (as does `1747261`, the last commit of
`feature/remove-attic` before their removal):

```sh
git show 0.0.4:ATTIC/PLAN.md
git show 0.0.4:ATTIC/COLL-INPROGRESS/COLL-STAGE-1.md
```

## Standing beside them

- The Cloud Sandbox (`Cloud-Sandbox`, its own workspace) installs the
  collection from Ansible Galaxy and plans its own work in its own `specs/`.
  Its move to 0.0.3 and back to `from_mirrors` is its work, not a spec here.
- Spec 005 changes spec 004's step, which is merged. Pinning Spack's package
  recipes is to be a spec of its own, not yet written.
- Spec 013 is on `develop` as a draft, so that it can be read here; its
  planning and work go on from its own branch.
- New work starts with `/speckit-specify`.
