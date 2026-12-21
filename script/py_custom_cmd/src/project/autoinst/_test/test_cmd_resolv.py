#!/usr/bin/env python3
# --- python library ----------------------------------------------------------
import os
import sys
from pathlib import Path
from subprocess import CompletedProcess

import __main__


_envs_list = os.environ.copy()
_prog_path: Path = Path(__main__.__file__) if hasattr(__main__, "__file__") else None
if _prog_path.suffix:
    _adds_name: str = str(_prog_path.parent.parent)
    sys.path.append(_adds_name)
# ruff: noqa: E402

# --- my library --------------------------------------------------------------
from common.shared import (
    proc_comp,
    proc_init,
)
from common.utils import (
    addpath,
    debug_logger,
    delpath,
    find_serivce,
    get_caller_name,
    handle_fatal_error,
    infosystem,
    message_info,
    run_subprocess,
)


# --- import module -----------------------------------------------------------
# ruff: isort: off
from autoinst_fn_initialize import initialize
from autoinst_fn_mkdir_share import mkdir_share
from autoinst_fn_setup_resolv import setup_resolv
# ruff: isort: on

# --- import library ----------------------------------------------------------
# ruff: noqa: F403
from test_def_module import *
from test_def_mylib import *
from test_def_pylib import *
from test_fn_initialize import test_initialize, test_termination


# --- class and function ------------------------------------------------------
# --- initialize --------------------------------------------------------------
# --- main --------------------------------------------------------------------
@debug_logger
def main():
    _caller = get_caller_name()
    _info_syst = initialize()
    _info_syst.debug(debugout=bool(_info_syst.data.dout_flag or infosystem.debugout))
    _info_syst.print_info(
        debugout=not bool(_info_syst.data.dout_flag or infosystem.debugout)
    )
    try:
        # --- main ------------------------------------------------------------
        message_info(_caller, f"{'info':<10}:main", omit=True)
        _envs_dict: dict[str, str] = test_initialize(info_syst=_info_syst)
        _data = _info_syst.data
        setattr(_data, "tget_path", Path(_envs_dict["_DMRG_PATH"]))
        setattr(_data, "tget_chrt", True)
        _tget_path: Path = getattr(_data, "tget_path", None)
        _conf_path: Path = Path("common.cfg")
        message_info(_caller, f"{'_tget_path':<10}:{_tget_path}", omit=True)
        # --- function test ---------------------------------------------------
        message_info(_caller, f"{'chroot':<10}:start ({_tget_path})", omit=True)
        if False:
            mkdir_share(info_syst=_info_syst)
        _srvc_name: str = "systemd-resolved.service"
        _srvc_path: Path = find_serivce(tget_path=_tget_path, srvc_name=_srvc_name)
        _srvc_file: str = str(delpath(base=_tget_path, path=Path(_srvc_path)))
        _conf_file: str = "/etc/resolv.conf"
        _conf_path: Path = addpath(base=_tget_path, path=Path(_conf_file))
        if not _conf_path.exists() and False:
            _exec_comd: str = (
                r"/bin/bash -c 'apt-get update && apt-get -y install systemd-resolved'"
            )
            _shel_comd: str = rf'chroot "{_tget_path}" {str(_exec_comd)}'
            message_info(_caller, f"{'chroot':<10}:{_shel_comd}", omit=True)
            _result: CompletedProcess = run_subprocess(_shel_comd)
            if _result.returncode != 0 and _result.stderr:
                print(_result.stderr)
            elif _result.stdout:
                print(_result.stdout)
        message_info(_caller, f"{'chroot':<10}:complete ({_tget_path})", omit=True)
        setup_resolv(info_syst=_info_syst)
        # --- result ----------------------------------------------------------
        _diff_list: list[str] = [
            _srvc_file,
            _conf_file,
            "/etc/systemd/resolved.conf.d/default.conf",
        ]
        _envs_list: dict[str, str] = os.environ.copy()
        for _diff_file in _diff_list:
            _orig_file: str = f"{_data.orig_path}/{str(_diff_file).lstrip('/')}"
            _diff_path: Path = addpath(base=_tget_path, path=Path(_diff_file))
            _orig_path: Path = addpath(base=_tget_path, path=Path(_orig_file))
            if _orig_path.exists() and _diff_path.exists():
                _envs_list["_ORIG_PATH"] = str(_orig_path)
                _envs_list["_DIFF_PATH"] = str(_diff_path)
                _shel_comd: str = r'diff "${_ORIG_PATH:?}" "${_DIFF_PATH:?}"'
                print("*" * 80)
                print(f"diff:{_diff_file}")
                _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_list)
                if _result.returncode != 0 and _result.stderr:
                    print(_result.stderr)
                elif _result.stderr and _result.stdout:
                    print(_result.stdout)
                    print(_result.stderr)
                elif _result.stderr:
                    print(_result.stderr)
                elif _result.stdout:
                    print(_result.stdout)
        _file_list: list[str] = [
            _srvc_file,
            _conf_file,
            "/etc/systemd/resolved.conf.d/default.conf",
        ]
        for _file_name in _file_list:
            _file_path: Path = addpath(base=_tget_path, path=Path(_file_name))
            if _file_path and _file_path.exists():
                print("*" * 80)
                _envs_list["_FILE_PATH"] = str(_file_path)
                if _file_path.name != Path(_conf_file).name:
                    _shel_comd: str = r"""
                        ls -l "${_FILE_PATH:?}";
                        cat "${_FILE_PATH:?}";
                    """
                else:
                    _shel_comd: str = r"""
                        ls -l "${_FILE_PATH:?}";
                    """
                _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_list)
                if _result.returncode != 0 and _result.stderr:
                    print(_result.stderr)
                elif _result.stderr and _result.stdout:
                    print(_result.stdout)
                    print(_result.stderr)
                elif _result.stderr:
                    print(_result.stderr)
                elif _result.stdout:
                    print(_result.stdout)
        print("*" * 80)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
    finally:
        # --- unmount target directory ----------------------------------------
        test_termination(info_syst=_info_syst, env=_envs_dict)
        print("*" * 80)
        # _envs_dict: dict[str, str] = os.environ.copy()
        # _envs_dict["_TGET_PATH"] = str(_tget_path)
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
        _shel_comd: str = r'sudo tree -a --charset C "${_DUPR_PATH:?}"'
        _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_dict)
        if _result.returncode != 0 and _result.stderr:
            print(_result.stderr)
        elif _result.stdout:
            print(_result.stdout)
        print("*" * 80)


if __name__ == "__main__":
    # --- initialization ------------------------------------------------------
    _caller = get_caller_name()
    try:
        proc_init(
            description="autoinst early command",
            list_args=[],
            caller=_caller,
            is_gui=False,
        )
        # --- processing block ------------------------------------------------
        if infosystem.args:
            main()
        # --- complete --------------------------------------------------------
        proc_comp(caller=_caller)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
    finally:
        pass
# --- eof ---------------------------------------------------------------------
