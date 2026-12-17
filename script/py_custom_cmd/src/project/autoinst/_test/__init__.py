"""Common Function Package: _test [generated: 2026/12/17 22:14:52 JST (+0900)]"""

# --- Python library -----------------------------------------------------------
import importlib  # noqa: E402


# --- my library ---------------------------------------------------------------
__all__ = [
    "merged_mount",
    "merged_unmount",
    "print_infosys",
    "print_network_information",
    "print_path",
    "run_shell_cmd",
    "test_initialize",
    "test_termination",
]

_MODULE_MAP = {
    "merged_mount": ".test_fn_initialize",
    "merged_unmount": ".test_fn_initialize",
    "print_infosys": ".test_fn_print_infosys",
    "print_network_information": ".test_fn_print_network_information",
    "print_path": ".test_fn_print_path",
    "run_shell_cmd": ".test_fn_run_shell_cmd",
    "test_initialize": ".test_fn_initialize",
    "test_termination": ".test_fn_initialize",
}


def __getattr__(name):
    try:
        if name in _MODULE_MAP:
            module = importlib.import_module(_MODULE_MAP[name], __name__)
            return getattr(module, name)
    except (OSError, Exception) as e:  # noqa: BLE001
        pass
    raise AttributeError(f"module {__name__} has no attribute {name}")
