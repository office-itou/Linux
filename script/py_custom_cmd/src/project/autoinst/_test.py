#!/usr/bin/env python3
# --- python library ----------------------------------------------------------
import os
from pathlib import Path
from subprocess import CompletedProcess

# --- my library --------------------------------------------------------------
from common.utils import (
    addpath,
    is_service_active,
    run_subprocess,
)

# --- import module -----------------------------------------------------------
from autoinst_fn_initialize import initialize


_info_syst = initialize()
_data = _info_syst.data
_srvc_name: str = "NetworkManager.service"
_tget_path: Path = None
_nman_path: Path = addpath(base=_tget_path, path=Path("/etc/NetworkManager"))
_runs_path: Path = addpath(base=_tget_path, path=Path("/run/NetworkManager"))
_conf_sufx: str = ""
for _dirs_path in [_nman_path, _runs_path]:
    _scon_path: Path = _dirs_path / "system-connections"
    for _find_path in _scon_path.glob("*.nmconnection"):
        if _find_path.name != "lo.nmconnection":
            _conf_sufx: str = "nmconnection"
            break
_conf_name: str = (
    f"{_data.nwrk_devs}.nmconnection" if _conf_sufx else "Wired connection 1"
)
_conf_path: Path = _nman_path / f"system-connections/{_conf_name}"
_parm_list: list[str] = ["type", "ethernet"]
if _conf_name:
    _parm_list += ["connection.id", f'"{_conf_name}"']
if _data.nwrk_devs:
    _parm_list += ["connection.interface-name", _data.nwrk_devs]
_parm_list += ["connection.autoconnect", "true"]
if _data.fwal_zone:
    _parm_list += ["connection.zone", _data.fwal_zone]
_parm_list += ["ethernet.wake-on-lan", "0"]
if _data.nwrk_madr:
    _parm_list += ["ethernet.mac-address", _data.nwrk_madr.upper()]
if _data.ipv4_auto:
    _parm_list += [
        "ipv4.method",
        "auto",
        "ipv6.method",
        "auto",
        "ipv6.addr-gen-mode",
        "default",
    ]
else:
    _parm_list += ["ipv4.method", "manual"]
    if _data.ipv4_cidr:
        _parm_list += ["ipv4.address", _data.ipv4_cidr]
    if _data.ipv4_gway:
        _parm_list += ["ipv4.gateway", _data.ipv4_gway]
    if _data.ipv4_gway:
        _parm_list += ["ipv4.dns", _data.ipv4_nsvr]
    _parm_list += ["ipv6.method", "auto"]
    _parm_list += ["ipv6.addr-gen-mode", "default"]
# --- uuid --------------------------------------------------------
_conf_uuid: str = ""
if not _data.tget_chrt and is_service_active(_srvc_name):
    _envs_list = os.environ.copy()
    _envs_list["_NWRK_DEVS"] = str(_data.nwrk_devs)
    _shel_comd: str = r"""
        nmcli --terse --fields DEVICE,UUID,NAME connection show | \
        grep "${_NWRK_DEVS:?}"
    """
    _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_list)
    if _result.returncode != 0 and _result.stderr:
        print(_result.stderr)
    elif _result.stdout:
        _uuid_list: list[str] = _result.stdout.rstrip("\n").split(":")
        _conf_uuid: str = str(_uuid_list[1])
# --- output ------------------------------------------------------
if _conf_uuid:
    _shel_comd: str = rf"nmcli connection modify uuid {_conf_uuid}"
else:
    _shel_comd: str = r"nmcli --offline connection add"
_shel_comd += " " + " ".join(_parm_list)
_result: CompletedProcess = run_subprocess(rf"{_shel_comd}")
if _result.returncode != 0 and _result.stderr:
    print(_result.stderr)

print(" ".join(_result.stdout.splitlines()) if _result.returncode == 0 else "")
