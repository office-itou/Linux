# --- python library ----------------------------------------------------------
import os
import sys
from pathlib import Path
from subprocess import CompletedProcess

# --- my library --------------------------------------------------------------
from common.utils import (
    debug_logger,
    get_caller_name,
    handle_fatal_error,
    message_info,
    run_subprocess,
)


# --- import library ----------------------------------------------------------
# pyright: reportUndefinedVariable=false
# ruff: noqa: F403, F405
#from test_def_module import *
#from test_def_mylib import *
#from test_def_pylib import *


# --- class and function ------------------------------------------------------
@debug_logger
def merged_mount(env: dict[str, str]) -> CompletedProcess:
    _caller = get_caller_name()
    try:
        _shel_comd: str = r"""
            echo "${_DMRG_PATH:?}";
            mkdir -p "${_TGET_PATH:?}" "${_DLOW_PATH:?}" "${_DUPR_PATH:?}" "${_DWRK_PATH:?}" "${_DMRG_PATH:?}" &&
            mount --verbose --read-only --bind / "${_DLOW_PATH:?}" &&
            mount --verbose --types overlay overlay --options lowerdir="${_DLOW_PATH:?}",upperdir="${_DUPR_PATH:?}",workdir="${_DWRK_PATH:?}" "${_DMRG_PATH}"
        """  # noqa: E501
        _result: CompletedProcess = run_subprocess(_shel_comd, env=env)
        return _result
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


@debug_logger
def merged_unmount(env: dict[str, str]) -> CompletedProcess:
    _caller = get_caller_name()
    try:
        _shel_comd: str = r"""
            for _DIRS_PATH in "${_DMRG_PATH:?}" "${_DLOW_PATH:?}";
            do
                if mountpoint "${_DIRS_PATH:?}"; then
                    echo "${_DIRS_PATH:?}";
                    umount         --recursive "${_DIRS_PATH:?}" > /dev/null 2>&1 ||
                    umount --force --recursive "${_DIRS_PATH:?}" > /dev/null 2>&1 ||
                    umount --lazy  --recursive "${_DIRS_PATH:?}";
                fi;
            done
        """
        _result: CompletedProcess = run_subprocess(_shel_comd, env=env)
        return _result
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


@debug_logger
def test_initialize(info_syst) -> dict[str, str] | None:
    _caller = get_caller_name()
    _data = info_syst.data
    try:
        # --- target directory ------------------------------------------------
        _tops_path: Path = Path(f"{_data.user_home}/overlay")
        _tget_path: Path = _tops_path / "target"
        _dlow_path: Path = _tops_path / "lower"
        _dupr_path: Path = _tops_path / "upper"
        _dwrk_path: Path = _tops_path / "work"
        _dmrg_path: Path = _tops_path / "merged"
        _envs_dict: dict[str, str] = os.environ.copy()
        _envs_dict["_TOPS_PATH"] = str(_tops_path)
        _envs_dict["_TGET_PATH"] = str(_tget_path)
        _envs_dict["_DLOW_PATH"] = str(_dlow_path)
        _envs_dict["_DUPR_PATH"] = str(_dupr_path)
        _envs_dict["_DWRK_PATH"] = str(_dwrk_path)
        _envs_dict["_DMRG_PATH"] = str(_dmrg_path)
        # --- unmount ---------------------------------------------------------
        _result: CompletedProcess = merged_unmount(env=_envs_dict)
        if _result.returncode != 0 and _result.stderr:
            print(_result.stderr)
            sys.exit(1)
        for _mesg_text in _result.stdout.splitlines():
            message_info(_caller, f"{'umount':<10}:{_mesg_text}", omit=True)
        # --- initialize ------------------------------------------------------
        _shel_comd: str = r"""
            echo "rm -rf ${_TOPS_PATH:?}";
            rm -rf "${_TOPS_PATH:?}"
        """  # noqa: E501
        _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_dict)
        if _result.returncode != 0 and _result.stderr:
            print(_result.stderr)
            sys.exit(1)
        # --- mount -----------------------------------------------------------
        _result: CompletedProcess = merged_mount(env=_envs_dict)
        if _result.returncode != 0 and _result.stderr:
            print(_result.stderr)
            sys.exit(1)
        for _mesg_text in _result.stdout.splitlines():
            message_info(_caller, f"{'mount':<10}:{_mesg_text}", omit=True)
        return _envs_dict
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
    return None


@debug_logger
def test_termination(info_syst, env: dict[str, str]) -> None:
    _caller = get_caller_name()
    _data = info_syst.data
    try:
        # --- unmount ---------------------------------------------------------
        _result: CompletedProcess = merged_unmount(env=env)
        if _result.returncode != 0 and _result.stderr:
            print(_result.stderr)
            sys.exit(1)
        for _mesg_text in _result.stdout.splitlines():
            message_info(_caller, f"{'umount':<10}:{_mesg_text}", omit=True)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
