# --- python library ----------------------------------------------------------
# --- my library --------------------------------------------------------------
from common.utils import (
    debug_logger,
    infosystem,
)


# --- class and function ------------------------------------------------------
@debug_logger
def print_infosys() -> None:
    _data = infosystem.data
    def _print_sub(object: object, name: str) -> None:
        for _fild_name in object.__dir__():
            _fild_data = getattr(object, _fild_name, "")
            if _fild_name.startswith("__"):
                continue
            if name:
                _fild_name: str = f"{name}.{_fild_name}"
            print(f"{_fild_name:<19}:{_fild_data}")

    print("*" * 80)
    _print_sub(object=_data, name="")
    print("*" * 80)
