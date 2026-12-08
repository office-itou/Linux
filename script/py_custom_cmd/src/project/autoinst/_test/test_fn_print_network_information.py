# --- python library ----------------------------------------------------------
# --- my library --------------------------------------------------------------
from common.utils import (
    IpAddressData,
    debug_logger,
)


# --- class and function ------------------------------------------------------
@debug_logger
def print_network_information(info_syst) -> None:
    _data = info_syst.data

    def _print_sub(object: object, name: str) -> None:
        for _fild_name in object.__dir__():
            _fild_data = getattr(object, _fild_name, "")
            if _fild_name.startswith("__"):
                continue
            if isinstance(_fild_data, IpAddressData):
                _print_sub(object=_fild_data, name=_fild_name)
            else:
                if name:
                    _fild_name: str = f"{name}.{_fild_name}"
                print(f"{_fild_name:<19}:{_fild_data}")

    print("*" * 80)
    for _nics_info in _data.nics_info:
        _print_sub(object=_nics_info, name="")
        print("*" * 80)
    _nics_tget = _data.nics_tget
    _print_sub(object=_nics_tget, name="")
    print("*" * 80)
