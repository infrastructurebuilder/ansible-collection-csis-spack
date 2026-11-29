# Research: `spack_env` finds a module root written with `$env`

**Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

Tried on 2026-11-28 on the operator's local machine, against the real Spack
1.0.0, 1.1.0 and 1.2.0 in `.tmp/`, each with the integration tests' own user
configuration and caches. The environment used:

```yaml
spack:
  specs: [zlib]
  view: false
  config:
    install_tree:
      root: $env/install
  modules:
    default:
      enable: [tcl]
      roots:
        tcl: $env/modules
```

## R1. How the module finds a root today

`Spack.module_roots` in `plugins/module_utils/spack.py` takes
`modules:default:roots` from the environment's configuration, or its own
`DEFAULT_MODULE_ROOTS`. It replaces `$spack` and `${spack}` with
`spack location -r`, and expands `~`. Nothing else is replaced, so
`$env/modules` stays the literal path `$env/modules`. That path never
exists, so every run's reason is `missing_root`, and the files are
regenerated (spec, "What happened").

`apply()` measures a refresh by the digest of the tree at that same root,
before and after `spack module <system> refresh`. At a literal root, both
digests are of nothing, so the refresh is not reported: `modules_refreshed`
is empty, and there is no change. One wrong root makes both bugs: User
Story 1's and User Story 2's.

## R2. How Spack resolves a root

Asked inside the environment, with
`spack -e <env> python -c "import spack.modules.common as c; …"`:

| Written | Spack 1.0.0, 1.1.0 and 1.2.0 give |
| --- | --- |
| `c.root_path('tcl', 'default')` with the root `$env/modules` | `<env>/modules` |
| `$env/modules` | `<env>/modules` |
| `${env}/modules` | `<env>/modules` |
| `~/m` | the home directory's `m` |
| `$spack/share/m` | `<spack prefix>/share/m` |
| `/abs/m` | `/abs/m` |
| `rel/m` | the current directory's `rel/m` |

All three versions give the same answers, and `root_path(name,
module_set_name)` has the same signature in each. Without `-e`, `$env` is
not resolved: `$env/modules` comes back as `<cwd>/$env/modules`. So the
root must be asked inside the environment, as `spack module … refresh` runs
inside it. A variable Spack does not know is left as it is, with its `$`,
which is how the module can tell it cannot resolve the root (FR-002).

`spack python -c` takes no arguments (spec 003's research), but several
statements joined by `;` ran on all three versions, so one line can print
every root as JSON.

**Decision:** the module asks Spack for each root:
`spack -e <env> python -c "<one line printing {system: root_path(system, 'default')} as JSON>"`.
It drops its own replacement of `$spack`, and its `DEFAULT_MODULE_ROOTS`:
Spack gives its own default when no root is configured. A root still holding
a `$` fails the task before anything is regenerated, naming the root
(FR-002). This is FR-001's "Spack's own" resolution, in place of the
module's copy of Spack's rules.

## R2b. Lmod, the default roots, other store roots, and a linked environment

Tried the same day, on the same three versions, with one line printing
`root_path('tcl', 'default')`, `root_path('lmod', 'default')` and
`spack.store.STORE.root` inside each environment (analysis C1):

| Environment | Tcl root | Lmod root | Store root |
| --- | --- | --- | --- |
| nothing configured | `<spack>/share/spack/modules` | `<spack>/share/spack/lmod` | `<spack>/opt/spack` |
| roots `$env/modules`, `$env/lmod`; install tree `$env/install` | `<env>/modules` | `<env>/lmod` | `<env>/install` |
| install tree `/tmp/csis-abs-store` | the defaults | the defaults | `/tmp/csis-abs-store` |
| the second, given by a symbolic link `link` to it | `<…>/link/modules` | `<…>/link/lmod` | `<…>/link/install` |

The answers are the same on 1.0.0, 1.1.0 and 1.2.0:
- Lmod resolves exactly as Tcl does.
- With nothing configured, Spack gives its own defaults, which are the
  module's `DEFAULT_MODULE_ROOTS` today, so removing them changes nothing.
- An absolute install tree comes back as written, so giving it to the copy
  with `-c` is the value the copy would have had (decision 2).
- Spack keeps the spelling it was given: an environment named through a link
  has its roots under the link, not under the real directory.

So for the spec's edge case ("the module compares the same tree whichever
spelling it is given"), the stamp records each tree's root with
`os.path.realpath`, and compares real paths.

## R3. Check mode, and `$env` in the install tree (FR-007)

The environment was concretized and installed with `install --fake` (4
specs). Then it was copied, as check mode copies it (without `.spack-env/`,
and here without `install/` and `modules/`), and the copy was concretized:

| | The copy's lock | Installed, as the copy sees it |
| --- | --- | --- |
| concretized as check mode does today | the same as the real one | **0 of 4**: `$env/install` is the copy's own, empty, directory |
| concretized with `-c config:install_tree:root:<the real store root>` | the same | **4 of 4** |

The real store root was asked of the real environment with
`spack -e <env> python -c "import spack.store; print(spack.store.STORE.root)"`.
The `-c` option, Spack's command-line configuration scope, is above every
other scope. It was given before `-e`, on each of the copy's commands
(`concretize` and `find`).

**Decision:** in check mode, `spack_env` asks the real environment for its
store root and gives it with `-c` to the copy's `concretize` and `find`. It
does so always, not only when the configuration names `$env`: spack-stack
writes `$env` in included files too, which the module does not read. When
the root is not `$env`'s, the value given is the one the copy would have
had anyway.

## R3b. The copy also copied the store (found while implementing, 2026-11-28)

Check mode copies the whole environment directory, all but `.spack-env/` and
`log.*`. An install tree written `$env/install` lies inside that directory,
so the copy carried a copy of the whole store. On the real Spack, T008's
check-mode run therefore passed before the fix: the copy's `$env/install`
held the copied installs. On a spack-stack site that store is the whole
build, gigabytes, copied on every preview.

**Decision:** with the real store root given to the copy by `-c` (R3), the
copy needs no store of its own. So the copy leaves out the store root when
it lies inside the environment's directory, compared by real path. It then
reads the real store, and the test's pass no longer depends on the copy.

## R3c. A store with no database (found by `/speckit-converge`, 2026-11-28)

Given `-c config:install_tree:root:<store>` for a store with no database,
the copy's `find` creates `<store>/.spack-db/lock` on Spack 1.0, 1.1 and
1.2. That store is an environment never installed with `$env/install`, or
Spack's own `opt/spack` before any install. With a database already there,
nothing new is written. So check mode gives the copy the real store only
when `<store>/.spack-db/lock` exists. Otherwise it gives it an empty store
in the preview's own temporary directory, where nothing is installed, as in
the real one (principle II: a preview touches nothing).

## R4. A stamp written before the fix

The stamp (`.spack-env/csis_spack.modules.json`) records each tree with its
root. One written by 0.0.4 or earlier records the literal `$env/modules`.
After the fix, the recorded root differs from the resolved one, so
`refresh_reason` gives `files_changed`. The files are regenerated once and
reported, and a correct stamp is written (the spec's edge case). No
migration is needed.

## R5. What a regeneration does to files a tool added

`spack module tcl refresh --delete-tree` removes the whole root before
writing (spec 008's research). Files another tool wrote there are gone after
a refresh. Under `when_needed`, files changed under the root make the next
run's reason `files_changed`. This is the behaviour User Story 3 asks to be
documented. It is unchanged.

## Decisions

| # | Decision | Alternatives considered |
| --- | --- | --- |
| 1 | Ask Spack for each root, with `root_path` inside the environment (R2) | Extend the module's own replacements with `$env`: a second copy of Spack's rules, which would miss whatever Spack adds next |
| 2 | Fail on a root that still holds a `$` (R2) | Use it as written: the bug of today |
| 3 | In check mode, give the copy the real store root with `-c`, always (R3) | Only when `spack.yaml` names `$env`: misses `$env` in included files |
| 4 | No stamp migration (R4) | Rewrite old stamps: one regeneration, reported, does the same |
