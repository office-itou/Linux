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
from autoinst_fn_setup_selinux import setup_selinux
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
        _conf_path: Path = addpath(
            base=_tget_path, path=Path("/etc/selinux/config")
        )
        if not _conf_path.exists():
            _inst_pakg:str="selinux-basics selinux-policy-default auditd rpm"
            _exec_comd: str = (
                rf"/bin/bash -c 'apt-get update && apt-get -y install {_inst_pakg}'"
            )
            _shel_comd: str = rf'/sbin/chroot "{_tget_path}" {str(_exec_comd)}'
            message_info(_caller, f"{'chroot':<10}:{_shel_comd}", omit=True)
            _result: CompletedProcess = run_subprocess(_shel_comd)
            if _result.returncode != 0 and _result.stderr:
                print(_result.stderr)
            elif _result.stdout:
                print(_result.stdout)
        message_info(_caller, f"{'chroot':<10}:complete ({_tget_path})", omit=True)
        if _tget_path and _tget_path.exists():
            print(f"fcontext clean:{_tget_path}")
            _shel_comd: str = rf'''
                /sbin/semanage fcontext -l |
                grep '{_tget_path}/' |
                while read -r -a _DIRS;
                do
                    echo "${{_DIRS[0]}}";
                    semanage fcontext -d "${{_DIRS[0]}}";
                done;
                /sbin/semanage fcontext -l | grep '{_tget_path}';
            '''
            _result: CompletedProcess = run_subprocess(_shel_comd)
            if _result.returncode != 0 and _result.stderr:
                print(_result.stderr)
            elif _result.stdout:
                print(_result.stdout)
        setup_selinux(info_syst=_info_syst)
        # --- result ----------------------------------------------------------
        _envs_list: dict[str, str] = os.environ.copy()
        _dirs_path: Path = addpath(base=_tget_path, path=Path(_data.tops_path))
        _envs_list["_DIRS_PATH"] = str(_dirs_path)
        _shel_comd: str = r'/sbin/restorecon -R "${_DIRS_PATH:?}"'
        _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_list)
        if _result.returncode != 0 and _result.stderr:
            print(_result.stderr)
        elif _result.stdout:
            print(_result.stdout)
        #_shel_comd: str = r'semanage fcontext -l | grep "${_DIRS_PATH:?}"'
        #_result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_list)
        #if _result.returncode != 0 and _result.stderr:
        #    print(_result.stderr)
        #elif _result.stdout:
        #    print(_result.stdout)
        _dirs_list: list[str] = [
            _data.tops_path,
            _data.expo_path,
            _data.expo_path / "nbd",
            _data.expo_path / "nfs",
            _data.expo_path / "smb",
            _data.hgfs_path,
            _data.html_path,
            _data.samb_path,
            _data.tftp_path,
            _data.user_path,
            _data.pvat_path,
            _data.shar_path,
            _data.shar_path / "cache",
            _data.shar_path / "containers",
        ]
        for _dirs_line in _dirs_list:
            _dirs_path: Path = addpath(base=_tget_path, path=Path(_dirs_line))
            _envs_list["_DIRS_PATH"] = str(_dirs_path)
            _shel_comd: str = r'ls -lahZ "${_DIRS_PATH:?}"'
            print("*" * 80)
            print(f"ls -lahZ:{_dirs_path}")
            _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_list)
            if _result.returncode != 0 and _result.stderr:
                print(_result.stderr)
            elif _result.stdout:
                print(_result.stdout)
        print("*" * 80)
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
