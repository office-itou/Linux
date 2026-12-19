# --- python library ----------------------------------------------------------
import os
import shutil
from pathlib import Path
from subprocess import CompletedProcess

# --- my library --------------------------------------------------------------
from common.utils import (
    addpath,
    debug_logger,
    fwrite,
    get_caller_name,
    handle_fatal_error,
    message_info,
    run_subprocess,
)

# --- import module -----------------------------------------------------------
from autoinst_fn_file_backup import file_backup
from autoinst_fn_file_backup import file_origin


# --- class and function ------------------------------------------------------
@debug_logger
def setup_hostname(info_syst) -> None:
    _caller = get_caller_name()
    _data = info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    # --- check parameter -----------------------------------------------------
    if not _data.nwrk_fqdn:
        message_info(_caller, f"{'skip':<10}:hostname", omit=True)
        return
    try:
        message_info(_caller, f"{'setup':<10}:hostname", omit=True)
        # --- hostname --------------------------------------------------------
        _conf_path: Path = addpath(base=_tget_path, path=Path("/etc/hostname"))
        file_backup(info_syst=info_syst, orig_path=_conf_path)
        file_origin(info_syst=info_syst, orig_path=_conf_path)
        _envs_list = os.environ.copy()
        _envs_list["_HOST_NAME"] = _data.nwrk_fqdn
        # --- setup -----------------------------------------------------------
        _shel_comd: str = ""
        if shutil.which("hostnamectl") and not info_syst.data.tget_chrt:
            _shel_comd: str = r'/bin/hostnamectl hostname "${_HOST_NAME:?}"'
        else:
            if shutil.which("hostname"):
                _shel_comd: str = r'/bin/hostname -b "${_HOST_NAME:?}"'
            fwrite(
                dest_path=_conf_path,
                data=_data.nwrk_fqdn + "\n",
                text=True,
                backup=False,
            )
        if _shel_comd:
            _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_list)
            if _result.returncode != 0 and _result.stderr:
                print(_result.stderr)
        # --- print -----------------------------------------------------------
        _shel_comd: str = ""
        if shutil.which("hostnamectl") and not info_syst.data.tget_chrt:
            _shel_comd: str = r"/bin/hostnamectl status"
        elif shutil.which("hostname"):
            _shel_comd: str = r"/bin/hostname -f"
        if _shel_comd:
            _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_list)
            if _result.returncode != 0 and _result.stderr:
                print(_result.stderr)
        file_backup(info_syst=info_syst, orig_path=_conf_path, mode="init")
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


# --- eof ---------------------------------------------------------------------
