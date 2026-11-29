# Quickstart: seeing it done

**Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

Everything runs on your local machine, from the repository root, on the
branch `feature/documentation-covers-every-case`.

## The inventory has no gaps

Open [inventory.md](inventory.md). No row's state is **gap**, and every row
names where a site reads the case and which test holds it.

## A case added without documentation fails the tests

```sh
just unit tests/unit/test_documentation.py   # passes
```

Then, as a trial, not committed:

1. Add an option to a module's `argument_spec` without documenting it. Run
   the line above, and see the options test fail, naming the option.
2. Add a `module.fail_json(msg="a new refusal of mine")` to a module. See the
   failures test fail, naming the words.
3. Put `async: 3600` in an example under `docs/examples/`, and run
   `just unit tests/unit/test_async_and_check_mode.py`. See it fail.

Undo each one.

## Every example is carried out

```sh
just unit tests/unit/test_examples.py
```

Each file under `docs/examples/` is carried out, the new example for moving
Spack included.

## The review list

[checklists/documentation-review.md](checklists/documentation-review.md):
every item ticked, with the date.

## The acceptance tests

`just test`, then `just full-test`: both pass.
