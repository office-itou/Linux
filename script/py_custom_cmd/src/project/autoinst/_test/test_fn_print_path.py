# --- python library ----------------------------------------------------------
from pathlib import Path

# --- my library --------------------------------------------------------------
from common.utils import (
    IpAddressData,
    NetworkIFData,
    debug_logger,
)


# --- class and function ------------------------------------------------------
@debug_logger
def print_path(info_syst) -> None:
    _data = info_syst.data
    # print(f"shar:{_data.shar_path}")
    # print(f"expo:{_data.expo_path}")
    # print(f"hgfs:{_data.hgfs_path}")
    # print(f"html:{_data.html_path}")
    # print(f"samb:{_data.samb_path}")
    # print(f"tftp:{_data.tftp_path}")
    # print(f"user:{_data.user_path}")
    # print(f"pvat:{_data.pvat_path}")
    # print(f"orig:{_data.orig_path}")

    def _print_sub(object: object, name: str) -> None:
        for _fild_name in object.__dir__():
            _fild_data = getattr(object, _fild_name, "")
            if _fild_name.startswith("__"):
                continue
            if isinstance(_fild_data, (NetworkIFData, IpAddressData)):
                _print_sub(object=_fild_data, name=_fild_name)
            elif isinstance(_fild_data, list):
                for _data_line in _fild_data:
                    if isinstance(_data_line, (str, list, dict, tuple, Path)):
                        continue
                    _print_sub(object=_data_line, name=_fild_name)
            else:
                if name:
                    _fild_name: str = f"{name}.{_fild_name}"
                print(f"{_fild_name:<19}:{_fild_data}")

    print("*" * 80)
    _print_sub(object=_data, name="")
    print("*" * 80)
