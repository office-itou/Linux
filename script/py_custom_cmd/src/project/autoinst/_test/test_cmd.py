#!/usr/bin/env python3
# --- python library ----------------------------------------------------------
from pathlib import Path

# --- my library --------------------------------------------------------------
# --- import library ----------------------------------------------------------
# pyright: reportUndefinedVariable=false
# ruff: noqa: F403, F405
from test_def_module import *
from test_def_mylib import *
from test_def_pylib import *
from test_fn_print_infosys import print_infosys

# --- import module -----------------------------------------------------------
from test_fn_print_path import print_path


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
    _data = _info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    _tget_path: Path = Path(f"{_data.user_home}/target")
    _conf_path: Path = Path("common.cfg")
    try:
        message_info(_caller, f"{'info':<10}:main", omit=True)
        message_info(_caller, f"{'_tget_path':<10}:{_tget_path}", omit=True)
        print_path(info_syst=_info_syst)
        print_infosys()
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
