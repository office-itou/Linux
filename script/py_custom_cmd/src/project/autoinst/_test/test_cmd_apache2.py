#!/usr/bin/env python3
# --- python library ----------------------------------------------------------
import os
import sys
from pathlib import Path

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
    fcopy,
    find_serivce,
    get_caller_name,
    handle_fatal_error,
    infosystem,
    message_info,
)


# --- import module -----------------------------------------------------------
# ruff: isort: off
from autoinst_fn_initialize import initialize
from autoinst_fn_system_parameter import InfoSystemParameter
from autoinst_fn_setup_apache import setup_apache
# ruff: isort: on

# --- import library ----------------------------------------------------------
# ruff: noqa: F403
from test_def_module import *
from test_def_mylib import *
from test_def_pylib import *
from test_fn_run_shell_cmd import run_shell_cmd


# --- class and function ------------------------------------------------------
# --- initialize --------------------------------------------------------------
# --- main --------------------------------------------------------------------
@debug_logger
def main():
    _caller = get_caller_name()
    _info_syst: InfoSystemParameter = initialize()
    _info_syst.debug(debugout=bool(_info_syst.data.dout_flag or infosystem.debugout))
    _info_syst.print_info(
        debugout=not bool(_info_syst.data.dout_flag or infosystem.debugout)
    )
    _data = _info_syst.data
    setattr(_data, "tget_path", Path(f"{_data.user_home}/target"))
    _tget_path: Path = getattr(_data, "tget_path", None)
    _conf_path: Path = Path("common.cfg")
    try:
        message_info(_caller, f"{'info':<10}:main", omit=True)
        message_info(_caller, f"{'_tget_path':<10}:{_tget_path}", omit=True)
        _envs_list: dict[str, str] = os.environ.copy()
        _envs_list["_TGET_PATH"] = str(_tget_path)
        _shel_comd: str = r'rm -rf "${_TGET_PATH:?}"'
        run_shell_cmd(_shel_comd, env=_envs_list)
        _tget_path.mkdir(parents=True, exist_ok=True)
        # --- test block ------------------------------------------------------
        print("*" * 80)
        _srvc_list: list[str] = ["apache2.service", "httpd.service"]
        _srvc_path: Path = find_serivce(tget_path=None, srvc_list=_srvc_list)
        _srvc_name = _srvc_path.name
        _srvc_type: str = _srvc_name.split(".")[0]
        _dflt_file: Path = Path(f"/etc/{_srvc_type}/sites-available/000-default.conf")
        _dflt_path: Path = addpath(base=_tget_path, path=_dflt_file)
        _site_file: Path = Path(f"/etc/{_srvc_type}/sites-available/999-site.conf")
        _site_path: Path = addpath(base=_tget_path, path=_site_file)
        _srcs_list: list[Path] = [_srvc_path, _dflt_file]
        for _srcs_path in _srcs_list:
            if _srcs_path and _srcs_path.exists():
                _dest_path: Path = addpath(base=_tget_path, path=_srcs_path)
                fcopy(src_path=_srcs_path, dest_path=_dest_path)
        if not _srvc_path:
            _srvc_file: Path = Path(f"/usr/lib/systemd/system/{_srvc_name}")
            _srvc_path: Path = addpath(base=_tget_path, path=_srvc_file)
            _srvc_path.parent.mkdir(parents=True, exist_ok=True)
            _srvc_path.write_text("", encoding="utf-8", newline="\n")
        setup_apache(info_syst=_info_syst)
        _envs_list: dict[str, str] = os.environ.copy()
        _envs_list["_TGET_PATH"] = str(_tget_path)
        _shel_comd: str = r'sudo tree -a --charset C "${_TGET_PATH:?}";'
        print("*" * 80)
        run_shell_cmd(_shel_comd, env=_envs_list)
        if _dflt_path.exists() and _site_path.exists():
            _envs_list: dict[str, str] = os.environ.copy()
            _envs_list["_DFLT_PATH"] = str(_dflt_path)
            _envs_list["_SITE_PATH"] = str(_site_path)
            _shel_comd: str = r'diff "${_DFLT_PATH:?}" "${_SITE_PATH:?}"'
            print("*" * 80)
            run_shell_cmd(_shel_comd, env=_envs_list)
        print("*" * 80)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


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
# --- eof ---------------------------------------------------------------------
