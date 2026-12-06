# --- python library ----------------------------------------------------------
from ipaddress import IPv4Interface, IPv6Interface

# --- my library --------------------------------------------------------------
from common.utils import (
    debug_logger,
    get_caller_name,
    handle_fatal_error,
)


# --- import module -----------------------------------------------------------
# --- class and function ------------------------------------------------------
@debug_logger
def get_range_ipv4(info_syst) -> str | None:
    _caller = get_caller_name()
    _data = info_syst.data
    try:
        if _data.ipv4_cidr:
            _interface_ipv4 = IPv4Interface(_data.ipv4_cidr)
        elif _data.nics_tget.ipv4.cidr:
            _interface_ipv4 = IPv4Interface(_data.nics_tget.ipv4.cidr)
        else:
            _interface_ipv4 = None
        _ipv4_rang: str = (
            f"{_interface_ipv4.network.network_address}/{_interface_ipv4.network.prefixlen}"
            if _interface_ipv4
            else ""
        )
        return _ipv4_rang
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
    return None


@debug_logger
def get_range_ipv6(info_syst, ipv6raw: bool = True) -> str | None:
    _caller = get_caller_name()
    _data = info_syst.data
    try:
        if _data.ipv6_cidr:
            _interface_ipv6 = IPv6Interface(_data.ipv6_cidr)
        elif _data.nics_tget.ipv6.cidr:
            _interface_ipv6 = IPv6Interface(_data.nics_tget.ipv6.cidr)
        else:
            _interface_ipv6 = None
        if ipv6raw:
            _ipv6_rang: str = (
                f"{_interface_ipv6.network.network_address}/{_interface_ipv6.network.prefixlen}"
                if _interface_ipv6
                else ""
            )
        else:
            _ipv6_rang: str = (
                f"[{_interface_ipv6.network.network_address}]/{_interface_ipv6.network.prefixlen}"
                if _interface_ipv6
                else ""
            )
        return _ipv6_rang
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
    return None


@debug_logger
def get_range_link(info_syst, ipv6raw: bool = True) -> str | None:
    _caller = get_caller_name()
    _data = info_syst.data
    try:
        if _data.link_cidr:
            _interface_link = IPv6Interface(_data.link_cidr)
        elif _data.nics_tget.link.cidr:
            _interface_link = IPv6Interface(_data.nics_tget.link.cidr)
        else:
            _interface_link = None
        if ipv6raw:
            _link_rang: str = (
                f"{_interface_link.network.network_address}/{_interface_link.network.prefixlen}"
                if _interface_link
                else ""
            )
        else:
            _link_rang: str = (
                f"[{_interface_link.network.network_address}]/{_interface_link.network.prefixlen}"
                if _interface_link
                else ""
            )
        return _link_rang
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
    return None


# --- eof ---------------------------------------------------------------------
