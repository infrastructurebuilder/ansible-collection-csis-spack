# Inventory: every case of the collection, and where it is documented

**Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

FR-001's record of every case, built from the code, in the form of
[data-model.md](data-model.md). Each row names where a site reads first for
the case (FR-002) and what holds it (FR-003): a test in
[tests/unit/test_documentation.py](../../tests/unit/test_documentation.py)
or the review list,
[checklists/documentation-review.md](checklists/documentation-review.md).

**State: complete** (2026-11-28).

## 1. Options, per module

| Case | Kind | Where documented | Held by | State |
| --- | --- | --- | --- | --- |
| `shell_environment`: `executable` | interface | [shell_environment](../../plugins/modules/shell_environment.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `shell_environment`: `shell` | interface | [shell_environment](../../plugins/modules/shell_environment.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_buildcache_push`: `env` | interface | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_buildcache_push`: `force` | interface | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_buildcache_push`: `key` | interface | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_buildcache_push`: `mirror` | interface | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_buildcache_push`: `only` | interface | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_buildcache_push`: `spack` | interface | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_buildcache_push`: `unsigned` | interface | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_buildcache_push`: `update_index` | interface | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_buildcache_push`: `yes_to_all` | interface | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_checkout`: `move` | interface | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_checkout`: `path` | interface | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_checkout`: `source` | interface | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_checkout`: `version` | interface | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_command`: `args` | interface | [spack_command](../../plugins/modules/spack_command.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_command`: `changes` | interface | [spack_command](../../plugins/modules/spack_command.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_command`: `creates` | interface | [spack_command](../../plugins/modules/spack_command.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_command`: `env` | interface | [spack_command](../../plugins/modules/spack_command.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_command`: `scope` | interface | [spack_command](../../plugins/modules/spack_command.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_command`: `sections` | interface | [spack_command](../../plugins/modules/spack_command.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_command`: `spack` | interface | [spack_command](../../plugins/modules/spack_command.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_command`: `yes_to_all` | interface | [spack_command](../../plugins/modules/spack_command.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_config`: `mode` | interface | [spack_config](../../plugins/modules/spack_config.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_config`: `scope` | interface | [spack_config](../../plugins/modules/spack_config.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_config`: `settings` | interface | [spack_config](../../plugins/modules/spack_config.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_config`: `spack` | interface | [spack_config](../../plugins/modules/spack_config.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_config`: `state` | interface | [spack_config](../../plugins/modules/spack_config.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_config`: `yes_to_all` | interface | [spack_config](../../plugins/modules/spack_config.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_detect`: `compilers` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_detect`: `exclude` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_detect`: `externals` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_detect`: `not_buildable` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_detect`: `paths` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_detect`: `require` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_detect`: `scope` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_detect`: `spack` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_detect`: `yes_to_all` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_env`: `delete_tree` | interface | [spack_env](../../plugins/modules/spack_env.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_env`: `fresh` | interface | [spack_env](../../plugins/modules/spack_env.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_env`: `install_args` | interface | [spack_env](../../plugins/modules/spack_env.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_env`: `log_file` | interface | [spack_env](../../plugins/modules/spack_env.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_env`: `modules` | interface | [spack_env](../../plugins/modules/spack_env.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_env`: `path` | interface | [spack_env](../../plugins/modules/spack_env.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_env`: `refresh_modules` | interface | [spack_env](../../plugins/modules/spack_env.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_env`: `spack` | interface | [spack_env](../../plugins/modules/spack_env.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_env`: `state` | interface | [spack_env](../../plugins/modules/spack_env.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_env`: `yes_to_all` | interface | [spack_env](../../plugins/modules/spack_env.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_gpg_key`: `fingerprint` | interface | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_gpg_key`: `from_mirrors` | interface | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_gpg_key`: `key` | interface | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_gpg_key`: `spack` | interface | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_gpg_key`: `yes_to_all` | interface | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_mirror`: `name` | interface | [spack_mirror](../../plugins/modules/spack_mirror.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_mirror`: `scope` | interface | [spack_mirror](../../plugins/modules/spack_mirror.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_mirror`: `signed` | interface | [spack_mirror](../../plugins/modules/spack_mirror.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_mirror`: `spack` | interface | [spack_mirror](../../plugins/modules/spack_mirror.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_mirror`: `state` | interface | [spack_mirror](../../plugins/modules/spack_mirror.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_mirror`: `type` | interface | [spack_mirror](../../plugins/modules/spack_mirror.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_mirror`: `url` | interface | [spack_mirror](../../plugins/modules/spack_mirror.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| `spack_mirror`: `yes_to_all` | interface | [spack_mirror](../../plugins/modules/spack_mirror.py), `DOCUMENTATION`, `options` | `test_every_option_is_documented_and_no_other` | documented |
| filter `setup_label`: `_input` | interface | [plugins/filter/setup_label.yml](../../plugins/filter/setup_label.yml) | `test_every_filter_options_argument_is_documented_and_no_other` | documented |
| filter `setup_executable`: `_input` | interface | [plugins/filter/setup_executable.yml](../../plugins/filter/setup_executable.yml) | `test_every_filter_options_argument_is_documented_and_no_other` | documented |
| filter `setup_executable`: `executable` | interface | [plugins/filter/setup_executable.yml](../../plugins/filter/setup_executable.yml) | `test_every_filter_options_argument_is_documented_and_no_other` | documented |

## 2. Return values, per module

| Case | Kind | Where documented | Held by | State |
| --- | --- | --- | --- | --- |
| `shell_environment`: `environment` | interface | [shell_environment](../../plugins/modules/shell_environment.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `shell_environment`: `unset` | interface | [shell_environment](../../plugins/modules/shell_environment.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_buildcache_push`: `mirror_url` | interface | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_buildcache_push`: `pushed` | interface | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_buildcache_push`: `spack_version` | interface | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_checkout`: `edited` | interface | [spack_checkout](../../plugins/modules/spack_checkout.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_checkout`: `found` | interface | [spack_checkout](../../plugins/modules/spack_checkout.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_checkout`: `moved_from` | interface | [spack_checkout](../../plugins/modules/spack_checkout.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_checkout`: `path` | interface | [spack_checkout](../../plugins/modules/spack_checkout.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_checkout`: `source` | interface | [spack_checkout](../../plugins/modules/spack_checkout.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_checkout`: `spack` | interface | [spack_checkout](../../plugins/modules/spack_checkout.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_checkout`: `spack_version` | interface | [spack_checkout](../../plugins/modules/spack_checkout.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_checkout`: `version` | interface | [spack_checkout](../../plugins/modules/spack_checkout.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_command`: `ran` | interface | [spack_command](../../plugins/modules/spack_command.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_command`: `spack_version` | interface | [spack_command](../../plugins/modules/spack_command.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_command`: `stdout` | interface | [spack_command](../../plugins/modules/spack_command.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_config`: `paths` | interface | [spack_config](../../plugins/modules/spack_config.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_config`: `scope` | interface | [spack_config](../../plugins/modules/spack_config.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_config`: `spack_version` | interface | [spack_config](../../plugins/modules/spack_config.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_detect`: `added` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_detect`: `previewed` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_detect`: `removed` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_detect`: `spack_version` | interface | [spack_detect](../../plugins/modules/spack_detect.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_env`: `concretized` | interface | [spack_env](../../plugins/modules/spack_env.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_env`: `installed` | interface | [spack_env](../../plugins/modules/spack_env.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_env`: `log_file` | interface | [spack_env](../../plugins/modules/spack_env.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_env`: `modules_reason` | interface | [spack_env](../../plugins/modules/spack_env.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_env`: `modules_refreshed` | interface | [spack_env](../../plugins/modules/spack_env.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_env`: `roots` | interface | [spack_env](../../plugins/modules/spack_env.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_env`: `spack_version` | interface | [spack_env](../../plugins/modules/spack_env.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_gpg_key`: `previewed` | interface | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_gpg_key`: `spack_version` | interface | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_gpg_key`: `trusted` | interface | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_mirror`: `action` | interface | [spack_mirror](../../plugins/modules/spack_mirror.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_mirror`: `mirror` | interface | [spack_mirror](../../plugins/modules/spack_mirror.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |
| `spack_mirror`: `spack_version` | interface | [spack_mirror](../../plugins/modules/spack_mirror.py), `RETURN` | `test_every_returned_key_is_in_returns_and_no_other` | documented |

## 3. Role variables

| Case | Kind | Where documented | Held by | State |
| --- | --- | --- | --- | --- |
| `spack_setup` | interface | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_role_variable_is_in_the_readme_and_no_other` | documented |
| `spack_setup_executable` | interface | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_role_variable_is_in_the_readme_and_no_other` | documented |
| `spack_setup_results` | interface | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_role_variable_is_in_the_readme_and_no_other` | documented |
| `spack_setup_scope` | interface | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_role_variable_is_in_the_readme_and_no_other` | documented |
| `spack_setup_spack` | interface | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_role_variable_is_in_the_readme_and_no_other` | documented |
| `spack_setup_yes_to_all` | interface | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_role_variable_is_in_the_readme_and_no_other` | documented |

## 4. Step kinds

| Case | Kind | Where documented | Held by | State |
| --- | --- | --- | --- | --- |
| `command` | interface | [roles/setup/README.md](../../roles/setup/README.md), the table of kinds; `roles/setup/tasks/kinds/command.yml` | `test_every_step_kind_has_its_tasks_and_its_row_in_the_readme` | documented |
| `config` | interface | [roles/setup/README.md](../../roles/setup/README.md), the table of kinds; `roles/setup/tasks/kinds/config.yml` | `test_every_step_kind_has_its_tasks_and_its_row_in_the_readme` | documented |
| `detect` | interface | [roles/setup/README.md](../../roles/setup/README.md), the table of kinds; `roles/setup/tasks/kinds/detect.yml` | `test_every_step_kind_has_its_tasks_and_its_row_in_the_readme` | documented |
| `environment` | interface | [roles/setup/README.md](../../roles/setup/README.md), the table of kinds; `roles/setup/tasks/kinds/environment.yml` | `test_every_step_kind_has_its_tasks_and_its_row_in_the_readme` | documented |
| `gpg_key` | interface | [roles/setup/README.md](../../roles/setup/README.md), the table of kinds; `roles/setup/tasks/kinds/gpg_key.yml` | `test_every_step_kind_has_its_tasks_and_its_row_in_the_readme` | documented |
| `mirror` | interface | [roles/setup/README.md](../../roles/setup/README.md), the table of kinds; `roles/setup/tasks/kinds/mirror.yml` | `test_every_step_kind_has_its_tasks_and_its_row_in_the_readme` | documented |
| `spack` | interface | [roles/setup/README.md](../../roles/setup/README.md), the table of kinds; `roles/setup/tasks/kinds/spack.yml` | `test_every_step_kind_has_its_tasks_and_its_row_in_the_readme` | documented |

## 5. Failures and refusals

A failure whose message is another program's (`msg=str(error)`, Spack's or git's) is passed on, and each module says so in its notes; such sites are not listed one by one.

| Case | Kind | Where documented | Held by | State |
| --- | --- | --- | --- | --- |
| `plugins/filter/setup_problems.py:129`: `: a spack step must be the first step, so that every step runs the Spack it installs` | behaviour | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/filter/setup_problems.py:133`: `: path must be an absolute path, not` | behaviour | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/filter/setup_problems.py:138`: `: it installs …, but spack_setup_executable is …; leave spack_setup_executable unset, or set it to` | behaviour | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/filter/setup_problems.py:147`: `spack_setup must be a list of steps, not` | behaviour | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/filter/setup_problems.py:152`: `step … is not a mapping` | behaviour | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/filter/setup_problems.py:157`: `step …: kind is …; it must be one of` | behaviour | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/filter/setup_problems.py:166`: `: … is not an option of this kind` | behaviour | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/filter/setup_problems.py:169`: `: … is required` | behaviour | [roles/setup/README.md](../../roles/setup/README.md) | held by review (names the option; the role's README lists each kind's required options) | documented |
| `plugins/filter/setup_problems.py:172`: `: no earlier step captures an environment named` | behaviour | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/filter/setup_problems.py:174`: `: environment must be a name or a mapping of variables` | behaviour | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/filter/setup_problems.py:179`: `: an earlier step already captures` | behaviour | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/module_utils/spack.py:83`: `cannot read a version from 'spack --version':` | behaviour | [README.md](../../README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/module_utils/spack.py:136`: `no mirror named …; Spack knows` | behaviour | [README.md](../../README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/module_utils/spack.py:376`: `failed (exit …):` | behaviour | [README.md](../../README.md) | held by review (Spack's own message: the command, its exit code and the end of what it printed; README.md, "When a task fails", says so) | documented |
| `plugins/module_utils/spack.py:380`: `Spack … has no configuration scope … until its directory exists: the user and system scopes are optional, and Spack 1.1 leaves one out while its directory (~/.spack or SPACK_USER_CONFIG_PATH for user, /etc/spack or SPACK_SYSTEM_CONFIG_PATH for system) is missing. Make the directory, then run again.` | behaviour | [README.md](../../README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/module_utils/spack.py:397`: `Spack … is too old: this collection needs Spack …. … or later` | behaviour | [README.md](../../README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/module_utils/spack.py:429`: `could not read the module roots Spack gave:` | behaviour | [README.md](../../README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/module_utils/spack.py:434`: `the module root of … is … as Spack resolves it: … is not a variable Spack knows. Nothing was regenerated.` | behaviour | [README.md](../../README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/module_utils/spack.py:447`: `Spack gave no store root for the environment` | behaviour | [README.md](../../README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/module_utils/spack.py:475`: `a configuration key cannot contain a colon:` | behaviour | [README.md](../../README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/shell_environment.py:103`: `the shell lines failed (exit …)` | behaviour | [shell_environment](../../plugins/modules/shell_environment.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/shell_environment.py:107`: `could not read the environment the shell lines left` | behaviour | [shell_environment](../../plugins/modules/shell_environment.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_buildcache_push.py:188`: `force must be true, false or once; got` | behaviour | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_buildcache_push.py:267`: `is not a Spack environment: it has no spack.yaml` | behaviour | [spack_buildcache_push](../../plugins/modules/spack_buildcache_push.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:288`: `git … failed:` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | held by review (git's own message follows; the module passes it on) | documented |
| `plugins/modules/spack_checkout.py:295`: `could not read git's version from` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:355`: `git status failed at …:` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:366`: `git ls-tree failed at …:` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:426`: `--version failed:` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | held by review (the installed Spack's own message follows; the module passes it on) | documented |
| `plugins/modules/spack_checkout.py:430`: `--version did not print a version:` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:433`: `is Spack …; this collection needs Spack 1.0 or later` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:445`: `could not make a directory for Spack beside …:` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:458`: `could not move Spack into place at …:` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:475`: `could not make a directory beside … to move Spack:` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:483`: `moving the Spack at … to … would overwrite these files of the site's, which … has files of its own at: …. Nothing was changed: move them aside and run again` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:539`: `the source holds a credential (a user name or password in its address), which would be shown and kept in the Spack's own git configuration; nothing was run. Use a git credential helper or an SSH key instead` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:546`: `version … looks like a short commit hash; give the commit's full hash (40 hexadecimal digits), since git cannot fetch a commit by a short one. A tag or branch so named is refused too; nothing was run` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:552`: `path must be an absolute path, not` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:557`: `git … is older than 2.18, the oldest this module needs` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:573`: `: it is not a Spack. Nothing was changed` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:583`: `holds Spack at another version: it is at …, and spack --version prints …; … was asked for. Nothing was changed: without move, this module does not move a Spack to another version` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_checkout.py:591`: `the Spack at …, at …, has these of its own files edited: …. Nothing was changed: a move would overwrite them` | behaviour | [spack_checkout](../../plugins/modules/spack_checkout.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_command.py:169`: `args is empty: there is no command to run` | behaviour | [spack_command](../../plugins/modules/spack_command.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_config.py:219`: `to remove a whole section, name its keys: … has none` | behaviour | [spack_config](../../plugins/modules/spack_config.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_config.py:221`: `the section … must be a mapping, not` | behaviour | [spack_config](../../plugins/modules/spack_config.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_config.py:239`: `Spack did not take the settings of … as given; the scope now holds …, not` | behaviour | [spack_config](../../plugins/modules/spack_config.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_detect.py:174`: `externals must be true, false or a list of package names; got` | behaviour | [spack_detect](../../plugins/modules/spack_detect.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_detect.py:197`: `nothing to look for: set compilers, externals, or both` | behaviour | [spack_detect](../../plugins/modules/spack_detect.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_detect.py:228`: `not registered after detection: …. Spack looks on PATH and in the environment the task runs in; if these are only visible with something loaded, give the task that environment` | behaviour | [spack_detect](../../plugins/modules/spack_detect.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_env.py:490`: `is not a Spack environment: it has no spack.yaml` | behaviour | [spack_env](../../plugins/modules/spack_env.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_gpg_key.py:146`: `there is no key file` | behaviour | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_gpg_key.py:178`: `give key, or from_mirrors=true, or both` | behaviour | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_gpg_key.py:183`: `fingerprint must be 40 hexadecimal digits` | behaviour | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_gpg_key.py:198`: `holds no OpenPGP public key` | behaviour | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_gpg_key.py:201`: `holds the key …, not` | behaviour | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_gpg_key.py:225`: `Spack does not trust … afterwards` | behaviour | [spack_gpg_key](../../plugins/modules/spack_gpg_key.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `plugins/modules/spack_mirror.py:204`: `Spack did not record the mirror as given:` | behaviour | [spack_mirror](../../plugins/modules/spack_mirror.py), `DOCUMENTATION` | `test_every_failure_is_described_where_a_site_reads_first` | documented |
| `roles/setup/tasks/main.yml:9`: `spack_setup cannot be carried out, and nothing was changed:` | behaviour | [roles/setup/README.md](../../roles/setup/README.md) | `test_every_failure_is_described_where_a_site_reads_first` | documented |

## 6. Check mode and repeat runs, per module

| Case | Kind | Where documented | Held by | State |
| --- | --- | --- | --- | --- |
| `shell_environment` | behaviour | its `DOCUMENTATION`: never reports a change, runs in check mode | review | documented |
| `spack_buildcache_push` | behaviour | its `DOCUMENTATION`: a change only when the mirror gained or `force` overwrote; check mode | review | documented |
| `spack_checkout` | behaviour | its `DOCUMENTATION`: a Spack at the version is left alone; check mode changes nothing | review | documented |
| `spack_command` | behaviour | its `DOCUMENTATION`: the change is told by `changes`, `creates` or `sections`; check mode | review | documented |
| `spack_config` | behaviour | its `DOCUMENTATION`: compared with what is there; check mode | review | documented |
| `spack_detect` | behaviour | its `DOCUMENTATION`: a change only when something was added or removed; check mode | review | documented |
| `spack_env` | behaviour | its `DOCUMENTATION`: each kind of change on its own; check mode's copy | review | documented |
| `spack_gpg_key` | behaviour | its `DOCUMENTATION`: a key already trusted is a no-change; check mode | review | documented |
| `spack_mirror` | behaviour | its `DOCUMENTATION`: a mirror as declared is left alone; check mode | review | documented |

## 7. Differences by Spack version (`BEHAVIOUR` in `plugins/module_utils/spack.py`)

| Case | Kind | Where documented | Held by | State |
| --- | --- | --- | --- | --- |
| `config_json`: how configuration is read (Spack 1.0 has no `config get --json`) | behaviour | **internal**: the same result on every version | review | documented |
| `gpg_colons`: how the trusted keys are read | behaviour | **internal**: the same result on every version | review | documented |
| `trust_answers`: Spack 1.2 asks before it trusts a mirror's key | behaviour | `spack_gpg_key`'s `DOCUMENTATION` | review | documented |
| `scope_needs_directory`: Spack 1.1 leaves out a scope with no directory | behaviour | `README.md`, `roles/setup/README.md`, and `spack_config`'s `DOCUMENTATION` (T015) | review | documented |

## 8. Kinds of site, with their example

| Case | Kind | Where documented | Held by | State |
| --- | --- | --- | --- | --- |
| a system compiler | site | `docs/examples/system-compiler.yml` | `tests/unit/test_examples.py` | documented |
| a compiler behind environment modules | site | `docs/examples/compiler-in-environment-modules.yml` | `tests/unit/test_examples.py` | documented |
| a compiler Spack builds | site | `docs/examples/compiler-built-by-spack.yml` | `tests/unit/test_examples.py` | documented |
| a toolset beside the system's compiler | site | `docs/examples/compiler-toolset.yml` | `tests/unit/test_examples.py` | documented |
| compilers that are not wanted | site | `docs/examples/unwanted-compilers.yml` | `tests/unit/test_examples.py` | documented |
| a site mirror with a key | site | `docs/examples/site-mirror-with-key.yml` | `tests/unit/test_examples.py` | documented |
| Spack installed by the role | site | `docs/examples/spack-installed-by-the-role.yml` | `tests/unit/test_examples.py` | documented |
| a Spack moved to a new version | site | `docs/examples/spack-moved-to-a-new-version.yml` (T026) | `tests/unit/test_examples.py` | documented |
| the Cloud Sandbox, a real site | site | `docs/examples/cloud-sandbox.yml` | `tests/unit/test_examples.py`, `tests/unit/test_no_site_knowledge.py` | documented |

## 9. Including the role, and the gaps found before

| Case | Kind | Where documented | Held by | State |
| --- | --- | --- | --- | --- |
| under `--tags`: `include_role` with `apply`, or `import_role` | behaviour | `roles/setup/README.md`, "Including it from a play" | `tests/unit/test_setup_role.py` (`test_under_tags_*`) | documented |
| with `apply: become` | behaviour | `roles/setup/README.md`, "Including it from a play" | `test_included_with_apply_what_apply_gives_reaches_every_step` | documented |
| every example in the `async` form (spec, gap 1) | behaviour | every `EXAMPLES`, `docs/examples/`, both READMEs | `tests/unit/test_async_and_check_mode.py` (T023) | documented |
| no site's names in the README (gap 2) | behaviour | `README.md` | `tests/unit/test_no_site_knowledge.py` (T024) | documented |
| a missing module root regenerates (gap 5) | behaviour | `README.md`, "Building an environment" (T021) | review | documented |
| `ansible-doc` on every plugin (gap 6) | interface | every module's and filter's documentation | galaxy-importer, in `just full-test` (the operator's decision 2) | documented |

