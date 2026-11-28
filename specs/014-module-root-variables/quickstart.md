# Quickstart: seeing it work

**Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

Everything runs on your local machine, from the repository root, on the
branch `feature/module-root-variables`.

```sh
just unit -k "env_root or module_root"            # the new unit tests
just integration -k "env_root"                    # the same against the real Spack 1.0.0, 1.1.0, 1.2.0
just test
just full-test
```

## A root written with `$env`

An environment whose `spack.yaml` sets `modules:default:roots:tcl:
$env/modules`, applied with `spack_env` and `modules: [tcl]`:

1. **First run:** `modules_refreshed: [tcl]` and a change. The files are
   under `<env>/modules`.
2. **Second run, nothing changed:** `modules_reason: not_needed`, no change,
   and the files' modification times are as before.

## Check mode with `$env/install`

The same environment, with `config:install_tree:root: $env/install`,
installed. `spack_env` in check mode with `state: installed` gives
`installed: []` and no change.

## A root Spack cannot resolve

A root `$nosuchvar/modules`: the task fails, naming the root, and nothing
is regenerated.
