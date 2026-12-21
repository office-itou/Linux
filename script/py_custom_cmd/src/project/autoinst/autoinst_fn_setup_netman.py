# --- python library ----------------------------------------------------------
import os
import shutil
from pathlib import Path
from subprocess import CompletedProcess

# --- my library --------------------------------------------------------------
from common.utils import (
    addpath,
    debug_logger,
    find_command,
    find_serivce,
    fwrite,
    get_caller_name,
    handle_fatal_error,
    message_alert,
    message_info,
    netman_connection_name,
    netman_connection_uuid,
    netman_version,
    restart_service,
    run_subprocess,
    service_mask,
)

from autoinst_def_system_parameter import SystemParameterData

# --- import module -----------------------------------------------------------
from autoinst_fn_file_backup import file_backup, file_origin
from autoinst_fn_setup_network import setup_network_interfaces
from autoinst_fn_system_parameter import InfoSystemParameter


# --- class and function ------------------------------------------------------
@debug_logger
def setup_netman_no_devname(
    info_syst, nman_path: Path, runs_path: Path, conf_uuid: str
) -> None:
    _caller = get_caller_name()
    _data = info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    try:
        _scon_path: Path = nman_path / "system-connections"
        for _conf_name in ("zz-all-en", "zz-all-eth"):
            _conf_path: Path = Path(_scon_path / f"{_conf_name}.nmconnection")
            file_backup(info_syst=info_syst, orig_path=_conf_path)
            file_origin(info_syst=info_syst, orig_path=_conf_path)
            _fwal_parm: list[str] = (
                ["connection.zone", _data.fwal_zone] if _data.fwal_zone else []
            )
            message_info(_caller, f"{'setup':<10}:{_conf_path}", omit=True)
            _shel_comd: str = rf'''
                /bin/nmcli --offline connection add
                    type ethernet
                    match.interface-name "{_conf_name.replace("zz-all-", "")}*"
                    connection.id "{_conf_name}"
                    connection.autoconnect true
                    connection.autoconnect-priority 999
                    {" ".join(_fwal_parm)}
                    ethernet.wake-on-lan 0
                    ipv4.method auto
                    ipv6.method auto
                    ipv6.addr-gen-mode default

            '''
            # --- output ------------------------------------------------------
            _result: CompletedProcess = run_subprocess(_shel_comd)
            if _result.returncode != 0 and _result.stderr:
                print(_result.stderr)
            elif _result.stdout:
                fwrite(
                    dest_path=_conf_path,
                    data="\n".join(_result.stdout.splitlines()),
                    text=True,
                    backup=False,
                )
                shutil.chown(path=_conf_path, user="root", group="root")
                os.chmod(_conf_path, mode=0o600)
                file_backup(info_syst=info_syst, orig_path=_conf_path, mode="init")
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


@debug_logger
def setup_netman_devname(
    info_syst: InfoSystemParameter, nman_path: Path, runs_path: Path, conf_uuid: str
) -> None:
    _caller = get_caller_name()
    _data: SystemParameterData = info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    try:
        _scon_path: Path = nman_path / "system-connections"
        for _find_path in _scon_path.glob("*"):
            if _find_path.name == "lo.nmconnection":
                continue
            file_backup(info_syst=info_syst, orig_path=_find_path)
            message_info(_caller, f"{'remove':<10}:{_find_path}", omit=True)
            os.remove(_find_path)
        _cnct_base: str = "Wired connection"
        _cnct_cont: int = 1
        for _nics_info in _data.nics_info:
            message_info(_caller, f"{'nic name':<10}:{_nics_info.name}", omit=True)
            _cnct_name: str = f"{_cnct_base} {_cnct_cont}"
            _cnct_path: Path = Path(_scon_path / f"{_cnct_name}.nmconnection")
            _cnct_cont += 1
            if _nics_info.name == _data.nwrk_devs:
                _shel_comd: str = f'''
                    /bin/nmcli --offline connection add
                        type ethernet
                        connection.id "{_cnct_name}"
                        connection.interface-name "{_nics_info.name}"
                        connection.autoconnect true
                        connection.zone "{_data.fwal_zone}"
                        ethernet.wake-on-lan 0
                        ethernet.mac-address "{_nics_info.madr}"
                '''
                if _data.ipv4_auto:
                    _shel_comd += """
                        ipv4.method auto
                        ipv6.method auto
                        ipv6.addr-gen-mode default
                    """
                else:
                    _shel_comd += f"""
                        ipv4.method manual
                        ipv4.addresses {_data.ipv4_cidr}
                        ipv4.gateway {_data.ipv4_gway}
                        ipv4.dns {_data.ipv4_nsvr}
                        ipv6.method auto
                        ipv6.addr-gen-mode default
                    """
            else:
                _shel_comd: str = f'''
                    /bin/nmcli --offline connection add
                        type ethernet
                        connection.id "{_cnct_name}"
                        connection.interface-name "{_nics_info.name}"
                        connection.autoconnect false
                        connection.zone "{_data.drop_zone}"
                        ethernet.wake-on-lan 0
                        ethernet.mac-address "{_nics_info.madr}"
                '''
            # --- output ------------------------------------------------------
            _result: CompletedProcess = run_subprocess(_shel_comd)
            if _result.returncode != 0 and _result.stderr:
                print(_result.stderr)
            elif _result.stdout:
                fwrite(
                    dest_path=_cnct_path,
                    data="\n".join(_result.stdout.splitlines()),
                    text=True,
                    backup=False,
                )
                shutil.chown(path=_cnct_path, user="root", group="root")
                os.chmod(_cnct_path, mode=0o600)
                file_backup(info_syst=info_syst, orig_path=_cnct_path, mode="init")
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


@debug_logger
def setup_netman(info_syst) -> None:
    _caller = get_caller_name()
    _data = info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    # --- check service -------------------------------------------------------
    _srvc_name: str = "NetworkManager.service"
    _srvc_path: Path = find_serivce(tget_path=_tget_path, srvc_name=_srvc_name)
    if not _srvc_path or not _srvc_path.exists():
        message_info(_caller, f"{'skip':<10}:netman", omit=True)
        return
    try:
        message_info(_caller, f"{'setup':<10}:netman", omit=True)
        _tags_text: str = "# Generated by user script"
        # --- nmcli version ---------------------------------------------------
        _comd_vers: str = netman_version()
        message_info(_caller, f"{'nmcli ver.':<10}:{_comd_vers}", omit=True)
        # --- uuid ------------------------------------------------------------
        _cnct_name: str = (
            netman_connection_name(_data.nwrk_devs) if not _tget_path else ""
        )
        _conf_uuid: str = netman_connection_uuid(_cnct_name) if not _tget_path else ""
        # --- configures ------------------------------------------------------
        _nman_path: Path = addpath(base=_tget_path, path=Path("/etc/NetworkManager"))
        _runs_path: Path = addpath(base=_tget_path, path=Path("/run/NetworkManager"))
        for _line_path in [_nman_path, _runs_path]:
            _dirs_path: Path = _line_path / "system-connections"
            _dirs_path.mkdir(parents=True, exist_ok=True)
        if not _data.nwrk_devs:
            setup_netman_no_devname(info_syst, _nman_path, _runs_path, _conf_uuid)
        else:
            setup_netman_devname(info_syst, _nman_path, _runs_path, _conf_uuid)
        # --- dns.conf --------------------------------------------------------
        _conf_path: Path = Path(f"{_nman_path}/conf.d/dns.conf")
        file_backup(info_syst=info_syst, orig_path=_conf_path)
        file_origin(info_syst=info_syst, orig_path=_conf_path)
        _writ_text: str = ""
        if find_command(tget_path=_tget_path, comd_name="resolvectl"):
            _writ_text: str = "[main]\ndns=systemd-resolved\n"
        elif find_command(tget_path=_tget_path, comd_name="dnsmasq"):
            _writ_text: str = "[main]\ndns=dnsmasq\n"
        if _writ_text:
            fwrite(dest_path=_conf_path, data=_writ_text, text=True, backup=False)
            file_backup(info_syst=info_syst, orig_path=_conf_path, mode="init")
        # --- mdns.conf -------------------------------------------------------
        _conf_path: Path = Path(f"{_nman_path}/conf.d/mdns.conf")
        file_backup(info_syst=info_syst, orig_path=_conf_path)
        file_origin(info_syst=info_syst, orig_path=_conf_path)
        if find_command(tget_path=_tget_path, comd_name="resolvectl"):
            _writ_text: str = "[connection]\nconnection.mdns=2\n"
            fwrite(dest_path=_conf_path, data=_writ_text, text=True, backup=False)
            file_backup(info_syst=info_syst, orig_path=_conf_path, mode="init")
        # --- /etc/network/interfaces -----------------------------------------
        setup_network_interfaces(info_syst)
        # --- service restart -------------------------------------------------
        if not info_syst.data.tget_chrt:
            _svex_name: str = "systemd-networkd.service"
            _svex_path: Path = find_serivce(tget_path=_tget_path, srvc_name=_svex_name)
            if _svex_path and _svex_path.exists():
                service_mask([_svex_path.name, f"{_svex_path.stem}.socket"])
            if restart_service(srvc_name=_srvc_name):
                _shel_comd: str = "/bin/nmcli connection reload"
                _result: CompletedProcess = run_subprocess(_shel_comd)
                if _result.returncode != 0 and _result.stderr:
                    print(_result.stderr)
                    message_alert(_caller, f"{'failed':<10}:{_shel_comd}", omit=True)
                else:
                    message_info(_caller, f"{'success':<10}:{_shel_comd}", omit=True)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


# --- eof ---------------------------------------------------------------------
