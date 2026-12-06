#!/usr/bin/env python3
# pyright: reportUndefinedVariable=false
# ruff: noqa: F403, F405
import os
import sys
from pathlib import Path

from common.shared import (
    proc_comp,
    proc_init,
)

# from common.shared.my_func_init_comp import *
from common.utils import (
    debug_logger,
    get_caller_name,
    handle_fatal_error,
    infosystem,
    message_info,
)

# from common.utils.my_argument import *
# from common.utils.my_cmdline import *
# from common.utils.my_colors import *
# from common.utils.my_config import *
# from common.utils.my_debug import *
# from common.utils.my_distribution import *
# from common.utils.my_error import *
# from common.utils.my_file_api import *
# from common.utils.my_hypervisor import *
# from common.utils.my_infonet import *
# from common.utils.my_language import *
# from common.utils.my_mem_usage import *
# from common.utils.my_message import *
# from common.utils.my_path import *
# from common.utils.my_process import *
# from common.utils.my_string import *
# from common.utils.my_time import *
import __main__


_envs_list = os.environ.copy()
_prog_path: Path = Path(__main__.__file__) if hasattr(__main__, "__file__") else None
if _prog_path.suffix:
    _adds_name: str = str(_prog_path.parent.parent)
    _caller = get_caller_name()
    message_info(_caller, f"{'addpath':<10}:{_adds_name}", omit=True)
    sys.path.append(_adds_name)
from autoinst_fn_initialize import initialize  # noqa: E402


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
    _tget_path: Path = Path("/home/master/target")
    _conf_path: Path = Path("common.cfg")
    try:
        message_info(_caller, f"{'info':<10}:main", omit=True)
        print("*" * 80)
        for _nics_info in _data.nics_info:
            print(f"path:{_nics_info.path}")
            print(f"name:{_nics_info.name}")
            print(f"madr:{_nics_info.madr}")
            print(f"gway:{_nics_info.gway}")
            print(f"nsvr:{_nics_info.nsvr}")
            print(f"fqdn:{_nics_info.fqdn}")
            print(f"host:{_nics_info.host}")
            print(f"wgrp:{_nics_info.wgrp}")
            print(f"stat:{_nics_info.stat}")
            print(f"ipv4.auto:{_nics_info.ipv4.auto}")
            print(f"ipv4.addr:{_nics_info.ipv4.addr}")
            print(f"ipv4.prfx:{_nics_info.ipv4.prfx}")
            print(f"ipv4.cidr:{_nics_info.ipv4.cidr}")
            print(f"ipv4.mask:{_nics_info.ipv4.mask}")
            print(f"ipv4.fadr:{_nics_info.ipv4.fadr}")
            print(f"ipv4.uadr:{_nics_info.ipv4.uadr}")
            print(f"ipv4.ladr:{_nics_info.ipv4.ladr}")
            print(f"ipv4.radr:{_nics_info.ipv4.radr}")
            print(f"ipv6.auto:{_nics_info.ipv6.auto}")
            print(f"ipv6.addr:{_nics_info.ipv6.addr}")
            print(f"ipv6.prfx:{_nics_info.ipv6.prfx}")
            print(f"ipv6.cidr:{_nics_info.ipv6.cidr}")
            print(f"ipv6.mask:{_nics_info.ipv6.mask}")
            print(f"ipv6.fadr:{_nics_info.ipv6.fadr}")
            print(f"ipv6.uadr:{_nics_info.ipv6.uadr}")
            print(f"ipv6.ladr:{_nics_info.ipv6.ladr}")
            print(f"ipv6.radr:{_nics_info.ipv6.radr}")
            print(f"link.auto:{_nics_info.link.auto}")
            print(f"link.addr:{_nics_info.link.addr}")
            print(f"link.prfx:{_nics_info.link.prfx}")
            print(f"link.cidr:{_nics_info.link.cidr}")
            print(f"link.mask:{_nics_info.link.mask}")
            print(f"link.fadr:{_nics_info.link.fadr}")
            print(f"link.uadr:{_nics_info.link.uadr}")
            print(f"link.ladr:{_nics_info.link.ladr}")
            print(f"link.radr:{_nics_info.link.radr}")
            print("*" * 80)
        _nics_tget = _data.nics_tget
        print(f"path:{_nics_tget.path}")
        print(f"name:{_nics_tget.name}")
        print(f"madr:{_nics_tget.madr}")
        print(f"gway:{_nics_tget.gway}")
        print(f"nsvr:{_nics_tget.nsvr}")
        print(f"fqdn:{_nics_tget.fqdn}")
        print(f"host:{_nics_tget.host}")
        print(f"wgrp:{_nics_tget.wgrp}")
        print(f"stat:{_nics_tget.stat}")
        print(f"ipv4.auto:{_nics_tget.ipv4.auto}")
        print(f"ipv4.addr:{_nics_tget.ipv4.addr}")
        print(f"ipv4.prfx:{_nics_tget.ipv4.prfx}")
        print(f"ipv4.cidr:{_nics_tget.ipv4.cidr}")
        print(f"ipv4.mask:{_nics_tget.ipv4.mask}")
        print(f"ipv4.fadr:{_nics_tget.ipv4.fadr}")
        print(f"ipv4.uadr:{_nics_tget.ipv4.uadr}")
        print(f"ipv4.ladr:{_nics_tget.ipv4.ladr}")
        print(f"ipv4.radr:{_nics_tget.ipv4.radr}")
        print(f"ipv6.auto:{_nics_tget.ipv6.auto}")
        print(f"ipv6.addr:{_nics_tget.ipv6.addr}")
        print(f"ipv6.prfx:{_nics_tget.ipv6.prfx}")
        print(f"ipv6.cidr:{_nics_tget.ipv6.cidr}")
        print(f"ipv6.mask:{_nics_tget.ipv6.mask}")
        print(f"ipv6.fadr:{_nics_tget.ipv6.fadr}")
        print(f"ipv6.uadr:{_nics_tget.ipv6.uadr}")
        print(f"ipv6.ladr:{_nics_tget.ipv6.ladr}")
        print(f"ipv6.radr:{_nics_tget.ipv6.radr}")
        print(f"link.auto:{_nics_tget.link.auto}")
        print(f"link.addr:{_nics_tget.link.addr}")
        print(f"link.prfx:{_nics_tget.link.prfx}")
        print(f"link.cidr:{_nics_tget.link.cidr}")
        print(f"link.mask:{_nics_tget.link.mask}")
        print(f"link.fadr:{_nics_tget.link.fadr}")
        print(f"link.uadr:{_nics_tget.link.uadr}")
        print(f"link.ladr:{_nics_tget.link.ladr}")
        print(f"link.radr:{_nics_tget.link.radr}")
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
