"""Common Function Package: tools [generated: 2026/12/08 22:39:56 JST (+0900)]"""

# --- Python library -----------------------------------------------------------
import importlib  # noqa: E402


# --- my library ---------------------------------------------------------------
__all__ = [
    "data_save",
    "debugdump",
    "generate_data",
    "generate_file",
    "get_data",
    "initialize",
    "initialize",
    "initialize",
    "main_cui",
    "main_gui",
    "process_directory",
]

_MODULE_MAP = {
    "data_save": ".test_get_web_file_info",
    "debugdump": ".management_of_shared_data",
    "generate_data": ".creation_of_functions_init_file",
    "generate_file": ".creation_of_functions_init_file",
    "get_data": ".creation_of_functions_init_file",
    "initialize": ".creation_of_the_ipxe_menu",
    "initialize": ".management_of_shared_data",
    "initialize": ".test_get_web_file_info",
    "main_cui": ".management_of_shared_data",
    "main_gui": ".management_of_shared_data",
    "process_directory": ".creation_of_functions_init_file",
}


def __getattr__(name):
    try:
        if name in _MODULE_MAP:
            module = importlib.import_module(_MODULE_MAP[name], __name__)
            return getattr(module, name)
    except (OSError, Exception) as e:  # noqa: BLE001
        pass
    raise AttributeError(f"module {__name__} has no attribute {name}")
