"""Common Function Package: tool_make [generated: 2026/12/05 15:52:19 JST (+0900)]"""

# --- Python library ----------------------------------------------------------
import importlib  # noqa: E402


# --- my library --------------------------------------------------------------
__all__ = [
    "analyze_script",
    "check_is_gui",
    "generate_target_block",
    "load_module_map",
    "parse_actual_imports",
    "resolve_dependencies_recursive",
    "scan_required_resources",
]

_MODULE_MAP = {
    "analyze_script": ".generate_hidden_imports",
    "check_is_gui": ".generate_hidden_imports",
    "generate_target_block": ".generate_hidden_imports",
    "load_module_map": ".generate_hidden_imports",
    "parse_actual_imports": ".generate_hidden_imports",
    "resolve_dependencies_recursive": ".generate_hidden_imports",
    "scan_required_resources": ".generate_hidden_imports",
}


def __getattr__(name):
    if name in _MODULE_MAP:
        module = importlib.import_module(_MODULE_MAP[name], __name__)
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")
