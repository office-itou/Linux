"""Common Function Package: _test [generated: 2026/12/16 00:01:23 JST (+0900)]"""

# --- Python library -----------------------------------------------------------
import importlib  # noqa: E402


# --- my library ---------------------------------------------------------------
__all__ = [
    "print_infosys",
    "print_network_information",
    "print_path",
    "run_shell_cmd",
]

_MODULE_MAP = {
    "print_infosys": ".test_fn_print_infosys",
    "print_network_information": ".test_fn_print_network_information",
    "print_path": ".test_fn_print_path",
    "run_shell_cmd": ".test_fn_run_shell_cmd",
}


def __getattr__(name):
    try:
        if name in _MODULE_MAP:
            module = importlib.import_module(_MODULE_MAP[name], __name__)
            return getattr(module, name)
    except (OSError, Exception) as e:  # noqa: BLE001
        pass
    raise AttributeError(f"module {__name__} has no attribute {name}")
