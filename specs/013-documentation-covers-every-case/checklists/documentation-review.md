# Review list: what the documentation tests cannot judge

**Spec**: [../spec.md](../spec.md) | **Inventory**: [../inventory.md](../inventory.md)

FR-003: what a test cannot judge is gone through by hand, before spec 013
is called done and again before each release (README.md, "Publishing a
release"). An item is ticked with the date it was gone through; a release
adds a heading of its own below, and ticks them again.

## Spec 013, 2026-11-28

- [x] Each failure says what to do, or the cause is plain from its words: every note added by spec 013 says when the task fails and, where there is something to do, what (`plugins/modules/*.py` notes, `README.md` "When a task fails", `roles/setup/README.md` "What it does with the list"). The three messages too short to search for (`git … failed:`, `--version failed:`, `: … is required`) are each followed by the other program's message or the option's name. 2026-11-28
- [x] Each option that makes a repeat run do work says so (principle II): `spack_env`'s `refresh_modules: always` ("regenerates them on every run") and `spack_buildcache_push`'s `force: true` ("overwrites every package on every run, and reports a change"). 2026-11-28
- [x] Each example says what kind of site it is for: every file under `docs/examples/` opens with a comment naming it, the new `spack-moved-to-a-new-version.yml` included. 2026-11-28
- [x] Each version difference is said where a site meets it: inventory table 7. Spack 1.1's scope directory is in `spack_config`'s notes, the README's "When a task fails" and the role's README; Spack 1.2's trust question is in `spack_gpg_key`'s documentation; the other two rows are internal. 2026-11-28
- [x] The README and the role's README do not contradict a module's `ansible-doc`. Spot-checked where spec 013 changed either: `when_needed`'s reasons (the README now names a missing module root, as `refresh_modules` does); the refusals of a list (the role's README quotes the filter's own words); the shared runner's failures (quoted from `plugins/module_utils/spack.py`). 2026-11-28
