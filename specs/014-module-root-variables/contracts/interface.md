# Interface contract: what `spack_env` runs, and what it says

**Spec**: [../spec.md](../spec.md) | **Plan**: [../plan.md](../plan.md)

No option or return value is added or removed.

## The commands

| When | Command, as an argument list | Before |
| --- | --- | --- |
| finding the module roots | `spack -e <path> python -c "<one line: {system: spack.modules.common.root_path(system, 'default')} as JSON>"` | `spack location -r`, and the module's own replacement of `$spack` |
| check mode: the real store root | `spack -e <path> python -c "import spack.store; print(spack.store.STORE.root)"` | not run |
| check mode: the copy | `spack -c config:install_tree:root:<real store root> -e <copy> concretize --force -q [--fresh]`, and the same `-c` on its `find` | without `-c` |

## The results

| Case | Before | After |
| --- | --- | --- |
| a root `$env/modules`, a change to the environment | `modules_reason: missing_root`, `modules_refreshed: []`, `changed: false`, the files regenerated | `modules_reason: concretized` (or `installed`), `modules_refreshed: [tcl]`, `changed: true` |
| the same, run again with nothing changed | the same as above, every run | `modules_reason: not_needed`, `modules_refreshed: []`, `changed: false`, nothing regenerated |
| a root with a variable Spack does not know | regenerated at a literal path | the task fails before anything is regenerated: "the module root of tcl is `<root>` as Spack resolves it: `<the part with $>` is not a variable Spack knows" |
| check mode, an installed environment whose install tree is `$env/install` | `installed` lists every spec | `installed: []`, `changed: false` |
| the first run after a stamp written with the literal root | — | regenerated once, `modules_reason: files_changed`, reported |

## Documentation

- `refresh_modules`: files changed or added under the root after a refresh
  make the next run regenerate them (`files_changed`). With `delete_tree`,
  the root is emptied first, so what another tool added is removed. A site
  whose tool writes there leaves `modules` empty and makes the module files
  itself, or keeps that tool's files outside the root (User Story 3).
- `modules`: the root is the one Spack uses, with Spack's variables (`$env`,
  `$spack`, `~`) as Spack resolves them inside the environment. A root Spack
  cannot resolve fails the task.
- Check mode: the copy sees what the real environment has installed, also
  when its install tree is written with `$env`.
