#!/usr/bin/env python3
# pyright: reportUndefinedVariable=false
# ruff: noqa: F403, F405
from test_module import *
from test_mylib import *
from test_pylib import *


# --- class and function ------------------------------------------------------
# --- initialize --------------------------------------------------------------
# --- main --------------------------------------------------------------------
@debug_logger
def main(info_syst):
    _caller = get_caller_name()
    _data = info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    _tget_path: Path = Path("/home/master/target")
    try:
        message_info(_caller, f"{'info':<10}:main", omit=True)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


if __name__ == "__main__":
    # --- initialization ------------------------------------------------------
    _caller = get_caller_name()
    try:
        proc_init(
            description="test program",
            list_args=[],
            caller=_caller,
            is_gui=False,
        )
        # --- processing block ------------------------------------------------
        if infosystem.args:
            _info_syst = initialize()
            # _data = _info_syst.data
            # print(_data.shar_path)
            # print(_data.expo_path)
            # print(_data.hgfs_path)
            # print(_data.html_path)
            # print(_data.samb_path)
            # print(_data.tftp_path)
            # print(_data.user_path)
            # print(_data.pvat_path)
            # print(_data.orig_path)
            main(info_syst=_info_syst)
        # --- complete --------------------------------------------------------
        proc_comp(caller=_caller)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
# --- eof ---------------------------------------------------------------------
