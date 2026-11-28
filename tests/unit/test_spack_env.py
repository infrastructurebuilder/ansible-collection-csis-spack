"""spack_env against the fake Spack: what it runs, and what it reports."""

from __future__ import annotations

import json
import shutil
from typing import Any

from conftest import CLANG, GMAKE, ONE_PACKAGE, ZLIB, Spack, lock, spec


def test_a_first_run_concretizes_and_installs(spack: Spack) -> None:
    result = spack.module("spack_env", path=str(spack.env))
    assert result["changed"] is True
    assert result["concretized"] is True
    assert sorted(item["spec"] for item in result["installed"]) == ["gmake", "zlib"]
    assert result["roots"] == [{"spec": "zlib", "hash": ZLIB["hash"]}]
    assert result["spack_version"] == "1.2.0"
    assert spack.calls("concretize") == [["concretize", "--force", "-q", "--fresh"]]
    assert spack.calls("install") == [["install"]]


def test_a_second_run_changes_nothing(spack: Spack) -> None:
    spack.module("spack_env", path=str(spack.env))
    again = spack.module("spack_env", path=str(spack.env))
    assert again["changed"] is False
    assert again["concretized"] is False
    assert again["installed"] == []


def test_externals_are_never_reported_as_installed(spack: Spack) -> None:
    result = spack.module("spack_env", path=str(spack.env))
    assert CLANG["hash"] not in [item["hash"] for item in result["installed"]]


def test_a_new_lock_is_a_change_even_with_nothing_to_install(spack: Spack) -> None:
    spack.module("spack_env", path=str(spack.env))
    spack.update(lock=lock(ZLIB, GMAKE, CLANG, roots=["zlib", "gmake"]))
    result = spack.module("spack_env", path=str(spack.env))
    assert result["changed"] is True
    assert result["concretized"] is True
    assert result["installed"] == []


def test_state_concretized_does_not_install(spack: Spack) -> None:
    result = spack.module("spack_env", path=str(spack.env), state="concretized")
    assert result["concretized"] is True
    assert result["installed"] == []
    assert spack.calls("install") == []
    assert "log_file" not in result


def test_fresh_false_leaves_out_fresh(spack: Spack) -> None:
    spack.module("spack_env", path=str(spack.env), fresh=False)
    assert spack.calls("concretize") == [["concretize", "--force", "-q"]]


def test_install_args_are_passed_as_they_are_and_the_log_is_kept(spack: Spack) -> None:
    result = spack.module("spack_env", path=str(spack.env), install_args=["--cache-only", "-j", "8"])
    assert spack.calls("install") == [["install", "--cache-only", "-j", "8"]]
    log = spack.env / "log.install"
    assert result["log_file"] == str(log)
    assert "zlib" in log.read_text()


def test_a_log_file_can_be_named(spack: Spack) -> None:
    elsewhere = spack.env.parent / "build.log"
    result = spack.module("spack_env", path=str(spack.env), log_file=str(elsewhere))
    assert result["log_file"] == str(elsewhere)
    assert elsewhere.is_file()


def test_spack_is_found_on_the_path_by_default(spack: Spack) -> None:
    result = spack.module("spack_env", path=str(spack.env))
    assert result.get("failed") is not True
    assert spack.calls("--version")


def test_module_files_are_regenerated_and_a_change_is_reported_once(spack: Spack) -> None:
    first = spack.module("spack_env", path=str(spack.env), modules=["tcl"])
    assert first["modules_refreshed"] == ["tcl"]
    assert spack.calls("module") == [["module", "tcl", "refresh", "-y", "--delete-tree"]]
    tree = spack.root / "share" / "spack" / "modules"
    assert sorted(path.name for path in tree.iterdir()) == ["gmake-77tetl5", "zlib-u7p436i"]
    again = spack.module("spack_env", path=str(spack.env), modules=["tcl"], refresh_modules="always")
    assert again["modules_refreshed"] == []
    assert again["changed"] is False
    assert len(spack.calls("module")) == 2


def test_module_files_changing_alone_is_a_change(spack: Spack) -> None:
    spack.module("spack_env", path=str(spack.env), modules=["tcl"])
    spack.update(module_text="#%Module1.0\n# changed\n")
    result = spack.module("spack_env", path=str(spack.env), modules=["tcl"], refresh_modules="always")
    assert result["changed"] is True
    assert result["modules_refreshed"] == ["tcl"]
    assert result["modules_reason"] == "always"


TREE = ("share", "spack", "modules")


def built_with_modules(spack: Spack) -> dict:
    """Run once with modules=[tcl]; give the result."""
    return spack.module("spack_env", path=str(spack.env), modules=["tcl"])


def again(spack: Spack, *, check: bool = False, **options: Any) -> dict:
    return spack.module("spack_env", path=str(spack.env), modules=["tcl"], check=check, **options)


def mtimes(spack: Spack) -> dict[str, int]:
    return {path.name: path.stat().st_mtime_ns for path in spack.root.joinpath(*TREE).iterdir()}


def test_by_default_a_repeat_run_does_not_touch_the_module_files(spack: Spack) -> None:
    first = built_with_modules(spack)
    assert first["modules_reason"] == "concretized"
    before = mtimes(spack)
    second = again(spack)
    assert second["modules_reason"] == "not_needed"
    assert (second["changed"], second["modules_refreshed"]) == (False, [])
    assert len(spack.calls("module")) == 1
    assert mtimes(spack) == before


def test_installing_alone_is_a_reason_to_regenerate(spack: Spack) -> None:
    spack.module("spack_env", path=str(spack.env), state="concretized")
    assert built_with_modules(spack)["modules_reason"] == "installed"


def test_the_stamp_records_what_the_module_files_were_made_from(spack: Spack) -> None:
    built_with_modules(spack)
    stamp = json.loads((spack.env / ".spack-env" / "csis_spack.modules.json").read_text())
    assert stamp["version"] == 1
    assert set(stamp) == {"version", "lock", "config", "trees"}
    assert stamp["trees"]["tcl"]["root"] == str(spack.root.joinpath(*TREE))


def test_a_module_file_deleted_by_hand_is_put_back(spack: Spack) -> None:
    built_with_modules(spack)
    spack.root.joinpath(*TREE, "zlib-u7p436i").unlink()
    result = again(spack)
    assert result["modules_reason"] == "files_changed"
    assert (result["changed"], result["modules_refreshed"]) == (True, ["tcl"])
    assert spack.root.joinpath(*TREE, "zlib-u7p436i").is_file()
    assert again(spack)["modules_reason"] == "not_needed"


def test_a_module_file_edited_by_hand_is_put_back(spack: Spack) -> None:
    built_with_modules(spack)
    module = spack.root.joinpath(*TREE, "zlib-u7p436i")
    module.write_text(module.read_text() + "setenv EDITED 1\n")
    result = again(spack)
    assert result["modules_reason"] == "files_changed"
    assert "EDITED" not in module.read_text()


def test_the_time_spack_writes_into_a_module_file_is_not_a_change(spack: Spack) -> None:
    built_with_modules(spack)
    module = spack.root.joinpath(*TREE, "zlib-u7p436i")
    lines = module.read_text().splitlines()
    assert "Module file created by spack" in lines[-1]
    lines[-1] = (
        "## Module file created by spack (https://github.com/spack/spack) on 2001-01-01 00:00:00.000000"
    )
    module.write_text("\n".join(lines) + "\n")
    assert again(spack)["modules_reason"] == "not_needed"


def test_a_changed_modules_configuration_regenerates(spack: Spack) -> None:
    built_with_modules(spack)
    spack.update(modules_config={"suffix": "-new"})
    result = again(spack)
    assert result["modules_reason"] == "config_changed"
    assert result["modules_refreshed"] == ["tcl"]
    assert spack.root.joinpath(*TREE, "zlib-u7p436i-new").is_file()


def test_a_missing_module_root_regenerates(spack: Spack) -> None:
    built_with_modules(spack)
    shutil.rmtree(spack.root.joinpath(*TREE))
    result = again(spack)
    assert result["modules_reason"] == "missing_root"
    assert result["modules_refreshed"] == ["tcl"]


def test_without_its_stamp_the_module_regenerates_and_writes_one(spack: Spack) -> None:
    built_with_modules(spack)
    stamp = spack.env / ".spack-env" / "csis_spack.modules.json"
    stamp.unlink()
    result = again(spack)
    assert result["modules_reason"] == "no_stamp"
    assert (result["changed"], result["modules_refreshed"]) == (False, [])
    assert stamp.is_file()


def test_a_lock_that_changed_behind_the_stamp_regenerates(spack: Spack) -> None:
    built_with_modules(spack)
    stamp = spack.env / ".spack-env" / "csis_spack.modules.json"
    stamp.write_text(json.dumps(json.loads(stamp.read_text()) | {"lock": "0" * 64}))
    assert again(spack)["modules_reason"] == "lock_changed"


def test_a_module_system_the_stamp_does_not_know_regenerates(spack: Spack) -> None:
    built_with_modules(spack)
    (spack.root / "share" / "spack" / "lmod").mkdir()
    result = spack.module("spack_env", path=str(spack.env), modules=["tcl", "lmod"])
    assert result["modules_reason"] == "no_stamp"
    assert result["modules_refreshed"] == ["lmod"]


def test_no_modules_asked_for_says_so(spack: Spack) -> None:
    assert spack.module("spack_env", path=str(spack.env))["modules_reason"] == "not_requested"


def test_check_mode_knows_a_hand_change_will_be_put_right(spack: Spack) -> None:
    built_with_modules(spack)
    spack.root.joinpath(*TREE, "zlib-u7p436i").unlink()
    result = again(spack, check=True)
    assert result["modules_reason"] == "files_changed"
    assert (result["changed"], result["modules_refreshed"]) == (True, ["tcl"])
    assert not spack.root.joinpath(*TREE, "zlib-u7p436i").exists()
    assert len(spack.calls("module")) == 1


def test_check_mode_after_a_run_with_modules_reports_no_change(spack: Spack) -> None:
    built_with_modules(spack)
    result = again(spack, check=True)
    assert (result["changed"], result["modules_reason"]) == (False, "not_needed")


def test_an_unknown_refresh_modules_is_refused(spack: Spack) -> None:
    result = again(spack, refresh_modules="sometimes")
    assert result["failed"] is True
    assert "sometimes" in result["msg"]


def test_a_configured_module_root_is_the_one_watched(spack: Spack) -> None:
    root = spack.env.parent / "modules"
    spack.update(module_roots={"tcl": str(root)})
    result = spack.module("spack_env", path=str(spack.env), modules=["tcl"], delete_tree=False)
    assert result["modules_refreshed"] == ["tcl"]
    assert spack.calls("module") == [["module", "tcl", "refresh", "-y"]]
    assert sorted(path.name for path in root.iterdir()) == ["gmake-77tetl5", "zlib-u7p436i"]


def test_check_mode_says_what_would_change_and_touches_nothing(spack: Spack) -> None:
    result = spack.module("spack_env", path=str(spack.env), modules=["tcl"], check=True)
    assert result["changed"] is True
    assert result["concretized"] is True
    assert sorted(item["spec"] for item in result["installed"]) == ["gmake", "zlib"]
    assert not (spack.env / "spack.lock").exists()
    assert spack.calls("install") == []
    assert spack.calls("module") == []
    assert spack.state["installed"] == []


def test_check_mode_after_a_run_reports_no_change(spack: Spack) -> None:
    spack.module("spack_env", path=str(spack.env))
    result = spack.module("spack_env", path=str(spack.env), check=True)
    assert result["changed"] is False
    assert result["installed"] == []


def test_check_mode_sees_a_new_spec_to_install(spack: Spack) -> None:
    spack.module("spack_env", path=str(spack.env))
    bzip2 = spec("bzip2", "cswnif75ihvlnxagiqxgulyyqfunqn4b")
    spack.update(lock=lock(ZLIB, GMAKE, CLANG, bzip2, roots=["zlib", "bzip2"]))
    result = spack.module("spack_env", path=str(spack.env), check=True)
    assert result["concretized"] is True
    assert result["installed"] == [{"spec": "bzip2", "hash": bzip2["hash"]}]
    assert json.loads((spack.env / "spack.lock").read_text()) == ONE_PACKAGE


def test_a_failed_build_fails_with_the_end_of_its_output(spack: Spack) -> None:
    spack.update(fail={"install": True})
    result = spack.module("spack_env", path=str(spack.env))
    assert result["failed"] is True
    assert "install failed on purpose" in result["msg"]
    assert "exit 1" in result["msg"]


def test_a_directory_without_spack_yaml_is_refused(spack: Spack) -> None:
    (spack.env / "spack.yaml").unlink()
    result = spack.module("spack_env", path=str(spack.env))
    assert result["failed"] is True
    assert "not a Spack environment" in result["msg"]
    assert spack.calls() == []


def test_spack_before_1_0_is_refused(spack: Spack) -> None:
    spack.update(version="0.22.5 (abcdef)")
    result = spack.module("spack_env", path=str(spack.env))
    assert result["failed"] is True
    assert "Spack 0.22.5 is too old" in result["msg"]
    assert spack.calls("concretize") == []


def test_an_unknown_option_is_refused(spack: Spack) -> None:
    result = spack.module("spack_env", path=str(spack.env), modules=["dotkit"])
    assert result["failed"] is True
    assert "dotkit" in result["msg"]


def helps(spack: Spack) -> list[list[str]]:
    """The help calls the stand-in saw, as the command words each was for."""
    return [call[:-1] for call in spack.calls() if call[-1:] == ["--help"]]


def test_yes_to_all_answers_install_and_leaves_the_rest_as_they_are(spack: Spack) -> None:
    spack.update(module_roots={"tcl": str(spack.root / "modules")})
    result = spack.module(
        "spack_env", path=str(spack.env), install_args=["--fake"], modules=["tcl"], yes_to_all=True
    )
    assert result["failed"] is False, result.get("msg")
    assert spack.calls("install") == [["install", "--help"], ["install", "--yes-to-all", "--fake"]]
    assert [call for call in spack.calls("concretize") if call[-1] != "--help"] == [
        ["concretize", "--force", "-q", "--fresh"]
    ]
    # It answers with its own -y already, and is run as before.
    (refresh,) = spack.calls("module", "tcl", "refresh")
    assert refresh[:4] == ["module", "tcl", "refresh", "-y"]
    assert "--yes-to-all" not in refresh


def test_without_yes_to_all_spack_env_runs_what_it_did_and_reads_no_help(spack: Spack) -> None:
    spack.module("spack_env", path=str(spack.env), install_args=["--fake"])
    assert spack.calls("install") == [["install", "--fake"]]
    assert helps(spack) == []


# Spec 006: the preview's copy reads relative include and develop paths where they are.
RELATIVE = """spack:
  specs: [zlib]
  include:
  - ./extra.yaml
  - ../shared.yaml
  - path: ../opt.yaml
    optional: true
  - /abs/x.yaml
  - $env/y.yaml
  - ~/site.yaml
  - path: https://example.org/c.yaml
    sha256: abababababababababababababababababababababababababababababababab
  - git: https://git.example.org/c.git
    branch: main
    paths: [c.yaml]
  develop:
    zlib:
      spec: zlib@=1.3.1
      path: ../zlib-src
    gmake:
      spec: gmake@=4.4.1
      path: /abs/gmake
    cmake:
      spec: cmake@=3.30.0
"""


def test_relative_paths_are_rewritten_in_the_copy_only(spack: Spack) -> None:
    import yaml

    (spack.env / "spack.yaml").write_text(RELATIVE)
    result = spack.module("spack_env", path=str(spack.env), check=True)
    assert result["failed"] is False, result.get("msg")
    above = str(spack.env.parent)
    previewed = yaml.safe_load(spack.state["concretized_manifest"])["spack"]
    assert previewed["include"] == [
        f"{spack.env}/extra.yaml",
        f"{above}/shared.yaml",
        {"path": f"{above}/opt.yaml", "optional": True},
        "/abs/x.yaml",
        "$env/y.yaml",
        "~/site.yaml",
        {
            "path": "https://example.org/c.yaml",
            "sha256": "abababababababababababababababababababababababababababababababab",
        },
        {"git": "https://git.example.org/c.git", "branch": "main", "paths": ["c.yaml"]},
    ]
    assert previewed["develop"]["zlib"]["path"] == f"{above}/zlib-src"
    assert previewed["develop"]["gmake"]["path"] == "/abs/gmake"
    # Spack's default for a develop entry with no path is its name, in the environment's directory.
    assert previewed["develop"]["cmake"] == {"spec": "cmake@=3.30.0", "path": f"{spack.env}/cmake"}
    assert (spack.env / "spack.yaml").read_text() == RELATIVE
    calls = spack.state["calls"]
    rewrite = next(i for i, call in enumerate(calls) if any(arg.endswith("rewrite.py") for arg in call))
    concretize = next(i for i, call in enumerate(calls) if "concretize" in call)
    assert rewrite < concretize, calls


def test_relative_paths_are_not_looked_for_where_there_are_none(spack: Spack) -> None:
    result = spack.module("spack_env", path=str(spack.env), check=True)
    assert result["failed"] is False, result.get("msg")
    assert [call for call in spack.calls("python") if call[1:2] != ["-c"]] == []


def test_relative_paths_are_said_in_the_check_mode_note() -> None:
    """Spec 006, FR-003: the documentation says what a preview reads of relative paths."""
    import yaml
    from runner import ROOT

    source = (ROOT / "plugins" / "modules" / "spack_env.py").read_text()
    documentation = source.split('DOCUMENTATION = r"""', 1)[1].split('"""', 1)[0]
    description = " ".join(" ".join(yaml.safe_load(documentation)["description"]).split())
    assert "are read where they are, also above the environment's directory" in description
    assert "records the same develop paths a real run would" in description


# Spec 014: a module root written with Spack's variables is found where Spack writes.
def rooted(spack: Spack, root: str, **options: Any) -> dict:
    spack.update(module_roots={"tcl": root})
    return spack.module("spack_env", path=str(spack.env), modules=["tcl"], **options)


def files_under(path: Any) -> list[str]:
    return sorted(item.name for item in path.iterdir()) if path.is_dir() else []


def test_an_env_root_is_found_regenerated_once_and_then_left_alone(spack: Spack) -> None:
    first = rooted(spack, "$env/modules")
    assert (first["changed"], first["modules_refreshed"]) == (True, ["tcl"]), first
    assert files_under(spack.env / "modules") == ["gmake-77tetl5", "zlib-u7p436i"]
    calls = len(spack.calls("module"))
    for run in range(1, 11):
        repeat = rooted(spack, "$env/modules")
        assert (repeat["changed"], repeat["modules_reason"]) == (False, "not_needed"), (run, repeat)
    assert len(spack.calls("module")) == calls


def test_an_env_root_in_braces_is_found(spack: Spack) -> None:
    rooted(spack, "${env}/modules")
    assert files_under(spack.env / "modules") == ["gmake-77tetl5", "zlib-u7p436i"]
    assert rooted(spack, "${env}/modules")["modules_reason"] == "not_needed"


def test_an_env_root_is_asked_of_spack(spack: Spack) -> None:
    rooted(spack, "$env/modules")
    pythons = [call for call in spack.calls("python", "-c") if "root_path" in call[2]]
    assert len(pythons) == 1, spack.state["calls"]
    assert spack.calls("location", "-r") == []


def test_a_module_root_under_spack_or_home_or_absolute_is_found(spack: Spack, tmp_path: Any) -> None:
    home = tmp_path / "home"
    home.mkdir()
    for root, where in [
        ("$spack/share/elsewhere", spack.root / "share" / "elsewhere"),
        ("${spack}/share/braced", spack.root / "share" / "braced"),
        ("~/modules", home / "modules"),
        (str(tmp_path / "absolute"), tmp_path / "absolute"),
    ]:
        spack.update(module_roots={"tcl": root})
        result = spack.module("spack_env", path=str(spack.env), modules=["tcl"], task_env={"HOME": str(home)})
        assert result["modules_refreshed"] == ["tcl"], (root, result)
        assert files_under(where) == ["gmake-77tetl5", "zlib-u7p436i"], root


def test_no_module_root_configured_is_spacks_default(spack: Spack) -> None:
    result = built_with_modules(spack)
    assert result["modules_refreshed"] == ["tcl"]
    assert files_under(spack.root.joinpath(*TREE)) == ["gmake-77tetl5", "zlib-u7p436i"]


def test_a_module_root_spack_cannot_resolve_fails_before_regenerating(spack: Spack) -> None:
    result = rooted(spack, "$nosuchvar/modules")
    assert result["failed"] is True
    assert "tcl" in result["msg"] and "$nosuchvar" in result["msg"], result["msg"]
    assert spack.calls("module") == []


def test_a_module_root_stamped_before_the_fix_is_regenerated_once(spack: Spack) -> None:
    rooted(spack, "$env/modules")
    stamp = spack.env / ".spack-env" / "csis_spack.modules.json"
    old = json.loads(stamp.read_text())
    old["trees"]["tcl"] = {"root": "$env/modules", "digest": old["trees"]["tcl"]["digest"]}
    stamp.write_text(json.dumps(old))
    refreshes = len(spack.calls("module"))
    result = rooted(spack, "$env/modules")
    assert result["modules_reason"] == "files_changed", result
    assert len(spack.calls("module")) == refreshes + 1
    assert json.loads(stamp.read_text())["trees"]["tcl"]["root"] == str((spack.env / "modules").resolve())
    assert rooted(spack, "$env/modules")["modules_reason"] == "not_needed"


def test_a_module_root_is_the_same_tree_by_a_link(spack: Spack, tmp_path: Any) -> None:
    rooted(spack, "$env/modules")
    link = tmp_path / "link"
    link.symlink_to(spack.env)
    result = spack.module("spack_env", path=str(link), modules=["tcl"])
    assert (result["changed"], result["modules_reason"]) == (False, "not_needed"), result


def installed_store(spack: Spack) -> None:
    """A store under the environment with its database, as Spack leaves it after installing."""
    spack.update(store_root="$env/install")
    (spack.env / "install" / ".spack-db").mkdir(parents=True)
    (spack.env / "install" / ".spack-db" / "lock").write_text("")


def test_check_mode_gives_the_copy_the_env_root_store(spack: Spack) -> None:
    installed_store(spack)
    spack.module("spack_env", path=str(spack.env))
    preview = spack.module("spack_env", path=str(spack.env), check=True)
    assert (preview["changed"], preview["installed"]) == (False, []), preview
    given = spack.state.get("command_line_config", [])
    assert given and set(given) == {f"config:install_tree:root:{spack.env}/install"}, given
    assert len(given) == 2  # the copy's concretize and its find


def test_check_mode_with_an_env_root_store_and_nothing_installed_lists_every_spec(spack: Spack) -> None:
    spack.update(store_root="$env/install")
    preview = spack.module("spack_env", path=str(spack.env), check=True)
    assert sorted(item["spec"] for item in preview["installed"]) == ["gmake", "zlib"]


def test_check_mode_does_not_copy_a_store_inside_the_environment(spack: Spack) -> None:
    installed_store(spack)
    spack.module("spack_env", path=str(spack.env), check=True)
    assert "install" not in spack.state["concretized_entries"], spack.state["concretized_entries"]
    assert "spack.yaml" in spack.state["concretized_entries"]


def test_the_module_root_and_what_a_refresh_does_under_it_are_documented() -> None:
    """Spec 014, FR-004 and User Story 3: what a site reads about the root and a refresh."""
    import yaml
    from runner import ROOT

    source = (ROOT / "plugins" / "modules" / "spack_env.py").read_text()
    documentation = yaml.safe_load(source.split('DOCUMENTATION = r"""', 1)[1].split('"""', 1)[0])

    def said(*keys: str) -> str:
        node: Any = documentation
        for key in keys:
            node = node[key]
        return " ".join(" ".join(node).split()).lower()

    refresh = said("options", "refresh_modules", "description")
    delete = said("options", "delete_tree", "description")
    modules = said("options", "modules", "description")
    description = said("description")
    assert "files changed or added under the root" in refresh
    assert "removes what another tool added" in delete
    assert "another tool writes" in refresh + delete
    assert "as spack resolves it" in modules and "cannot resolve fails the task" in modules
    assert "also when its install tree is written with c($env)" in description


def test_an_lmod_module_root_with_env_is_found_as_tcls_is(spack: Spack) -> None:
    """Spec 014: Lmod's root is resolved by the same rules (research R2b)."""
    spack.update(module_roots={"lmod": "$env/lmod"})
    first = spack.module("spack_env", path=str(spack.env), modules=["lmod"])
    assert (first["changed"], first["modules_refreshed"]) == (True, ["lmod"]), first
    assert files_under(spack.env / "lmod") == ["gmake-77tetl5", "zlib-u7p436i"]
    again_ = spack.module("spack_env", path=str(spack.env), modules=["lmod"])
    assert again_["modules_reason"] == "not_needed"


def test_check_mode_writes_nothing_into_a_store_with_no_database(spack: Spack) -> None:
    """Spec 014, T023: Spack would create <store>/.spack-db/lock in a store it is pointed at."""
    spack.update(store_root="$env/install")
    preview = spack.module("spack_env", path=str(spack.env), check=True)
    given = spack.state.get("command_line_config", [])
    assert given, spack.state["calls"]
    for setting in given:
        store = setting.split("config:install_tree:root:", 1)[1]
        assert not store.startswith(str(spack.env)), given
    assert sorted(item["spec"] for item in preview["installed"]) == ["gmake", "zlib"]
    assert not (spack.env / "install").exists()
