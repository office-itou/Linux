"""Common Function Package: tool_make [generated: 2026/12/08 22:39:47 JST (+0900)]"""

# --- Python library -----------------------------------------------------------
import importlib  # noqa: E402


# --- my library ---------------------------------------------------------------
__all__ = [
    "analyze_script",
    "check_is_gui",
    "generate_data",
    "generate_target_block",
    "get_data_list",
    "load_module_map",
    "parse_actual_imports",
    "process_directory",
    "resolve_dependencies_recursive",
    "scan_required_resources",
]

_MODULE_MAP = {
    "analyze_script": ".generate_hidden_imports",
    "check_is_gui": ".generate_hidden_imports",
    "generate_data": ".create_fn_init_file",
    "generate_target_block": ".generate_hidden_imports",
    "get_data_list": ".create_fn_init_file",
    "load_module_map": ".generate_hidden_imports",
    "parse_actual_imports": ".generate_hidden_imports",
    "process_directory": ".create_fn_init_file",
    "resolve_dependencies_recursive": ".generate_hidden_imports",
    "scan_required_resources": ".generate_hidden_imports",
}


def __getattr__(name):
    try:
        if name in _MODULE_MAP:
            module = importlib.import_module(_MODULE_MAP[name], __name__)
            return getattr(module, name)
    except (OSError, Exception) as e:  # noqa: BLE001
        pass
    raise AttributeError(f"module {__name__} has no attribute {name}")
