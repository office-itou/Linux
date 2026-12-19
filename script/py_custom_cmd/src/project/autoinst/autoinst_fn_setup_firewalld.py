# --- python library ----------------------------------------------------------
import os
from pathlib import Path
from subprocess import CompletedProcess

# --- my library --------------------------------------------------------------
from common.utils import (
    addpath,
    debug_logger,
    find_serivce,
    get_caller_name,
    handle_fatal_error,
    message_info,
    restart_service,
    run_subprocess,
)

# --- import module -----------------------------------------------------------
from autoinst_fn_file_backup import file_backup, file_origin
from autoinst_fn_setup_network import get_range_ipv4, get_range_ipv6, get_range_link


# --- class and function ------------------------------------------------------
@debug_logger
def setup_firewalld(info_syst) -> None:
    _caller = get_caller_name()
    _data = info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    # --- check service -------------------------------------------------------
    _srvc_name: str = "firewalld.service"
    _srvc_path: Path = find_serivce(tget_path=_tget_path, srvc_name=_srvc_name)
    if not _srvc_path or not _srvc_path.exists():
        message_info(_caller, f"{'skip':<10}:firewalld:{_srvc_name}", omit=True)
        return
    try:
        message_info(_caller, f"{'setup':<10}:firewalld", omit=True)
        # --- service ---------------------------------------------------------
        file_backup(info_syst=info_syst, orig_path=_srvc_path)
        file_origin(info_syst=info_syst, orig_path=_srvc_path)
        _envs_list = os.environ.copy()
        _envs_list["_SRVC_PATH"] = str(_srvc_path)
        _shel_comd = r"""
            /bin/sed -e '/\[Unit\]/,/\[.*\]/                {' \
                     -e '/^Before=network-pre.target$/ s/^/#/' \
                     -e '/^Wants=network-pre.target$/  s/^/#/' \
                     -e '                                   }' \
                     -i "${_SRVC_PATH:?}"
        """
        _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_list)
        if _result.returncode != 0 and _result.stderr:
            print(_result.stderr)
        file_backup(info_syst=info_syst, orig_path=_srvc_path, mode="init")
        # --- ip address range ------------------------------------------------
        _ipv4_rang: str = get_range_ipv4(info_syst)
        _ipv6_rang: str = get_range_ipv6(info_syst, ipv6raw=False)
        _link_rang: str = get_range_link(info_syst, ipv6raw=False)
        # --- firewalld -------------------------------------------------------
        _fwal_path: Path = addpath(base=_tget_path, path=Path("/etc/firewalld"))
        message_info(_caller, f"{'_fwal_path':<10}:{_fwal_path}", omit=True)
        for _nics_info in _data.nics_info:
            message_info(_caller, f"{'nic name':<10}:{_nics_info.name}", omit=True)
            if _nics_info.name == _data.nwrk_devs:
                _shel_comd = rf'''
                    /bin/firewall-offline-cmd
                        --quiet
                        --system-config="{_fwal_path}"
                        --new-zone="{_data.fwal_zone}" &&
                    /bin/firewall-offline-cmd
                        --quiet
                        --system-config="{_fwal_path}"
                        --zone="{_data.fwal_zone}"
                        --change-interface="{_nics_info.name}"
                '''
                # --- set firewall rule ---------------------------------------
                for _addr in [
                    {"group": "ipv4", "range": _ipv4_rang},
                    {"group": "ipv6", "range": _link_rang},
                ]:
                    # --- service ---------------------------------------------
                    for _name in _data.fwal_name:
                        _shel_comd += rf''' &&
                            /bin/firewall-offline-cmd
                                --quiet
                                --system-config="{_fwal_path}"
                                --zone="{_data.fwal_zone}"
                                --add-rich-rule='rule family="{_addr["group"]}"
                                    source address="{_addr["range"]}"
                                    service name="{_name}"
                                    accept'
                        '''
                    # --- port ------------------------------------------------
                    for _port in _data.fwal_port:
                        _shel_comd += rf''' &&
                            /bin/firewall-offline-cmd
                                --quiet
                                --system-config="{_fwal_path}"
                                --zone="{_data.fwal_zone}"
                                --add-rich-rule='rule family="{_addr["group"]}"
                                    source address="{_addr["range"]}"
                                    port protocol="{_port.split("/")[1]}"
                                    port="{_port.split("/")[0]}"
                                    accept'
                        '''
                        # --- icmp ------------------------------------------------
                        _shel_comd += rf''' &&
                            /bin/firewall-offline-cmd
                                --quiet
                                --system-config="{_fwal_path}"
                                --zone="{_data.fwal_zone}"
                                --add-rich-rule='rule family="{_addr["group"]}"
                                    source address="{_addr["range"]}"
                                    protocol value="icmp"
                                    accept'
                    '''
                # --- ipv4: tftp ----------------------------------------------
                _shel_comd += rf''' &&
                    /bin/firewall-offline-cmd
                        --quiet
                        --system-config="{_fwal_path}"
                        --zone="{_data.fwal_zone}"
                        --add-rich-rule='rule family="ipv4"
                            source address="0.0.0.0"
                            service name="tftp"
                            accept'
                '''
                # --- ipv4: port ----------------------------------------------
                _shel_comd += rf''' &&
                    /bin/firewall-offline-cmd
                        --quiet
                        --system-config="{_fwal_path}"
                        --zone="{_data.fwal_zone}"
                        --add-rich-rule='rule family="ipv4"
                            source address="0.0.0.0"
                            port protocol="udp" port="67-68"
                            accept'
                '''
                # --- target --------------------------------------------------
                _shel_comd += rf''' &&
                    /bin/firewall-offline-cmd
                        --quiet
                        --system-config="{_fwal_path}"
                        --zone="{_data.fwal_zone}"
                        --set-target="{_data.drop_zone}"
                '''
            else:
                _shel_comd = f"""
                    /bin/firewall-offline-cmd
                        --system-config="{_fwal_path}"
                        --zone="{_data.drop_zone}"
                        --change-interface="{_nics_info.name}"
                """
            _result: CompletedProcess = run_subprocess(_shel_comd)
            if _result.returncode != 0 and _result.stderr:
                print(_result.stderr)
        _zone_path: Path = Path(f"{_fwal_path}/zones")
        for _file_path in _zone_path.rglob("*.xml"):
            file_backup(info_syst=info_syst, orig_path=_file_path, mode="init")
        # --- service restart -------------------------------------------------
        if not info_syst.data.tget_chrt:
            restart_service(srvc_name=_srvc_name)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


# --- eof ---------------------------------------------------------------------
