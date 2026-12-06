#!/usr/bin/env python3
# --- python library ----------------------------------------------------------
import re
from builtins import str
from datetime import datetime
from pathlib import Path
from re import Pattern
from typing import Any

# --- my library --------------------------------------------------------------
from common.shared import (
    proc_comp,
    proc_init,
)
from common.utils import (
    debug_logger,
    fread,
    fwrite,
    get_caller_name,
    handle_fatal_error,
    infosystem,
    message_info,
    message_warn,
)


# --- import module -----------------------------------------------------------


# --- class and function ------------------------------------------------------
# ::: directory :::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
_tops_dirs: str = r"/srv/user/private/src/git/linux/script/py_custom_cmd"
_tops_path: Path = Path(_tops_dirs).resolve()
_bins_path: Path = _tops_path / "bin"
_docs_path: Path = _tops_path / "doc"
_srcs_path: Path = _tops_path / "src"
_libs_path: Path = _srcs_path / "common"
_prjs_path: Path = _srcs_path / "project"
_util_path: Path = _libs_path / "utils"
_shre_path: Path = _libs_path / "shared"
_proj_path: Path = None
# ::: early-import package ::::::::::::::::::::::::::::::::::::::::::::::::::::
_eary_fast: list[str] = ["check_root"]
_eary_pkgs: list[str] = ["infosystem", "gui_log_windows"]
# ::: regular expression ::::::::::::::::::::::::::::::::::::::::::::::::::::::
_file_ptrn: Pattern = re.compile(r"^[^_][a-z_]+.py")
_func_ptrn: Pattern = re.compile(
    r"^(?:async\s+def|def)\s+([^_][a-zA-Z_][a-zA-Z0-9_]*)"
    r"|"
    r"^(?:class)\s+([^_][a-zA-Z_][a-zA-Z0-9_]*)",
    re.MULTILINE,
)
_pkgs_ptrn: Pattern = re.compile(rf"^({'|'.join(_eary_pkgs)})[ ]*=.+$")


# ::: load data :::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
@debug_logger
def get_data_list(dirs_path: Path) -> list[dict[str, Any]] | None:
    _caller = get_caller_name()
    try:
        _data_list: list[dict[str, Any]] = []
        for _tget_path in dirs_path.glob("*.py"):
            _tget_path = _tget_path.resolve()
            _match = _file_ptrn.search(_tget_path.name)
            if not _match:
                message_info(_caller, f"{'skip':<10}:{_tget_path}", omit=True)
                continue
            message_info(_caller, f"{'read':<10}:{_tget_path}", omit=True)
            _read_text: str = (
                fread(src_path=_tget_path, text=True) + "\n"
                if _tget_path.exists()
                else ""
            )
            _data_list.append({"path": _tget_path, "function": ""})
            for _data_line in _read_text.splitlines():
                _func_name = ""
                if _match := _func_ptrn.search(_data_line):
                    if _match.group(1):
                        _func_name = _match.group(1)
                    elif _match.group(2):
                        _func_name = _match.group(2)
                elif _match := _pkgs_ptrn.search(_data_line):
                    _func_name = _match.group(1)
                if (
                    not _func_name
                    or _func_name.startswith("_")
                    or _func_name == "main"
                    or (_func_name == "initialize" and "main" in _data_line)
                ):
                    continue
                _data_list.append(
                    {
                        "path": _tget_path,
                        "function": _func_name,
                    }
                )
        _data_list.sort(key=lambda d: d["function"])
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
    return _data_list


# ::: generate data :::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
@debug_logger
def generate_data(tget_dirs: Path, data_list: list[dict[str, Any]]) -> list[str]:
    _caller = get_caller_name()
    try:
        if not data_list:
            return
        # --- generate data ---------------------------------------------------
        _date_time = datetime.now().astimezone().strftime("%Y/%m/%d %H:%M:%S %Z (%z)")
        _text_list: list[str] = []
        # --- title -----------------------------------------------------------
        _text_list.append(
            f'"""Common Function Package: {tget_dirs.name} [generated: {_date_time}]"""'
        )
        _text_list.append("")
        # --- early import ----------------------------------------------------
        _impt_list: list[dict[str, str]] = []
        for _data_dict in data_list:
            _func_name: str = _data_dict["function"]
            _tget_path: Path = _data_dict["path"]
            _dirs_name: str = _tget_path.parent.name
            _stem_name: str = _tget_path.stem
            _from_path: str = (
                f".{_stem_name}"
                if _dirs_name == tget_dirs.name
                else f"..{_dirs_name}.{_stem_name}"
            )
            if _func_name in _eary_fast:
                _impt_list.append(
                    {
                        "from": f"from {_from_path} import {_func_name}",
                        "del": f"del {_func_name}",
                    }
                )
        if _impt_list:
            _text_list.append("# ruff: isort: off")
            for _impt_line in _impt_list:
                _text_list.append(_impt_line["from"])
            _text_list.append("")
            for _impt_line in _impt_list:
                _text_list.append(_impt_line["del"])
            _text_list.append("# ruff: isort: on")
            _text_list.append("")
        # --- python library --------------------------------------------------
        _titl_fmat: str = r"{} {} {}"
        _titl_frnt: str = r"# ---"
        _titl_text: str = r"Python library"
        _titl_back: str = f"{'-' * (80 - 2 - len(_titl_frnt) - len(_titl_text))}"
        _text_list.append(_titl_fmat.format(_titl_frnt, _titl_text, _titl_back))
        _text_list.append("import importlib  # noqa: E402")
        _text_list.append("")
        _text_list.append("")
        # --- my library ------------------------------------------------------
        _titl_text = "my library"
        _titl_back: str = f"{'-' * (80 - 2 - len(_titl_frnt) - len(_titl_text))}"
        _text_list.append(_titl_fmat.format(_titl_frnt, _titl_text, _titl_back))
        _fund_func = set()
        _pakg_dict = {}
        for _data_dict in data_list:
            _func_name: str = _data_dict["function"]
            if not _func_name:
                continue
            if _func_name in _eary_pkgs:
                _func_name: str = _data_dict["function"]
                _tget_path: Path = _data_dict["path"]
                _dirs_name: str = _tget_path.parent.name
                _stem_name: str = _tget_path.stem
                if _dirs_name == tget_dirs.name:
                    _pakg_dict[_func_name] = f".{_stem_name}"
                else:
                    _pakg_dict[_func_name] = f"..{_dirs_name}.{_stem_name}"
            else:
                _fund_func.add(_func_name)
        _pakg_list: list = [
            _pakg_name for _pakg_name in _eary_pkgs if _pakg_name not in _pakg_dict
        ]
        # --- __all__ -----------------------------------------------------
        _text_list.append("__all__ = [")
        for _pakg_name in _pakg_dict:
            _text_list.append(f'    "{_pakg_name}",')
        if tget_dirs in (_util_path, _shre_path):
            for _pakg_name in _pakg_list:
                _text_list.append(f'    "{_pakg_name}",')
        for _data_dict in data_list:
            _func_name: str = _data_dict["function"]
            if _func_name and _func_name not in _eary_pkgs:
                _text_list.append(f'    "{_func_name}",')
        _text_list.append("]")
        _text_list.append("")
        # --- _MODULE_MAP -------------------------------------------------
        _text_list.append("_MODULE_MAP = {")
        for _pakg_name, _pakg_path in _pakg_dict.items():
            _text_list.append(f'    "{_pakg_name}": "{_pakg_path}",')
        if tget_dirs in (_util_path, _shre_path):
            for _pakg_name in _pakg_list:
                _text_list.append(f'    "{_pakg_name}": "..utils.my_config",')
        for _data_dict in data_list:
            _func = _data_dict["function"]
            if _func and _func not in _eary_pkgs:
                _module = _data_dict["path"].stem
                _text_list.append(f'    "{_func}": ".{_module}",')
        _text_list.append("}")
        _text_list.append("")
        _text_list.append("")
        # -----------------------------------------------------------------
        _text_list.append("def __getattr__(name):")
        _text_list.append("    try:")
        _text_list.append("        if name in _MODULE_MAP:")
        _text_list.append(
            "            module = importlib.import_module(_MODULE_MAP[name], __name__)"
        )
        _text_list.append("            return getattr(module, name)")
        _text_list.append("    except (OSError, Exception) as e:  # noqa: BLE001")
        _text_list.append("        pass")
        _text_list.append(
            '    raise AttributeError(f"module {__name__} has no attribute {name}")'
        )
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
    return _text_list


# ::: process directory :::::::::::::::::::::::::::::::::::::::::::::::::::::::
@debug_logger
def process_directory(tget_dirs: Path) -> None:
    _caller = get_caller_name()
    if not tget_dirs or not tget_dirs.exists():
        message_warn(
            _caller, f"Warning: Directory does not exist: {tget_dirs}", omit=True
        )
        return
    message_info(_caller, f"{'processing':<10}:{tget_dirs}", omit=True)
    _dest_path = Path(tget_dirs / "__init__.py").resolve()
    _data_list: list[dict[str, Any]] = get_data_list(dirs_path=tget_dirs)
    _text_list: list[str] = generate_data(tget_dirs=tget_dirs, data_list=_data_list)
    _writ_text: str = "\n".join(_text_list) + "\n"
    fwrite(dest_path=_dest_path, data=_writ_text, text=True, backup=True, append=False)
    message_info(_caller, f"{'complete':<10}:{_dest_path}", omit=True)


# --- initialize --------------------------------------------------------------
# --- main --------------------------------------------------------------------
@debug_logger
def main() -> None:
    _caller = get_caller_name()
    _proj_path: Path = (
        Path(infosystem.args.project_dir).resolve()
        if infosystem.args.project_dir and Path(infosystem.args.project_dir).exists()
        else None
    )
    if not _proj_path:
        for _tget_dirs in (_util_path, _shre_path):
            process_directory(tget_dirs=_tget_dirs)
    else:
        process_directory(tget_dirs=_proj_path)


if __name__ == "__main__":
    # --- initialization ------------------------------------------------------
    _caller = get_caller_name()
    try:
        list_args: list[dict[str, str]] = [
            {
                "arg": ("-p", "--project-dir"),
                "help": "Path to the custom project directory (default: src/tools)",
                "default": str(_srcs_path / "tools"),
                "type": "str",
            }
        ]
        proc_init(
            description="Generate __init__.py for specific directories.",
            list_args=list_args,
            caller=_caller,
            is_gui=False,
        )
        # --- processing block ------------------------------------------------
        if infosystem.args:
            main()
        # --- complete --------------------------------------------------------
        proc_comp(caller=_caller)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
# --- eof ---------------------------------------------------------------------
