#!/usr/bin/env python3
# --- python library ----------------------------------------------------------
import re
from pathlib import Path
from re import Pattern

# --- my library --------------------------------------------------------------
from common.shared import (
    proc_comp,
    proc_init,
)
from common.utils import (
    debug_logger,
    get_caller_name,
    handle_fatal_error,
    infosystem,
    message_info,
    message_warn,
)

# --- import module -----------------------------------------------------------
# --- class and function ------------------------------------------------------
# ::: directory :::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
_init_name: str = r"__init__.py"
_tops_dirs: str = r"/srv/user/private/src/git/linux/script/py_custom_cmd"
_make_name: str = r"Makefile"
_libs_name: str = r"common"
_prjs_name: str = r"project"
_util_name: str = r"utils"
_shre_name: str = r"shared"
_make_path: Path = Path(_make_name)
_tmpl_path: Path = Path(rf"{_make_name}.tmpl")
_tops_path: Path = Path(_tops_dirs).resolve()
_bins_path: Path = _tops_path / "bin"
_docs_path: Path = _tops_path / "doc"
_srcs_path: Path = _tops_path / "src"
_libs_path: Path = _srcs_path / _libs_name
_prjs_path: Path = _srcs_path / _prjs_name
_util_path: Path = _libs_path / _util_name
_shre_path: Path = _libs_path / _shre_name
_lcal_path: Path = Path(_tmpl_path.parent).resolve()
_lcal_init: Path = _lcal_path / _init_name
_util_init: Path = _util_path / _init_name
_shre_init: Path = _shre_path / _init_name
# ::: early-import package ::::::::::::::::::::::::::::::::::::::::::::::::::::
_eary_fast: list[str] = ["check_root"]
_eary_pkgs: list[str] = ["infosystem", "gui_log_windows"]
_guis_kwrd: list[str] = [
    r"is_gui\s*=\s*True",
    r"import\s+tkinter",
    r"from\s+tkinter",
    r"\.mainloop\(",
]
# ::: regular expression ::::::::::::::::::::::::::::::::::::::::::::::::::::::
_file_ptrn: Pattern = re.compile(r"^[^_][a-z_]+.py")
_func_ptrn: Pattern = re.compile(
    r"^(?:async\s+def|def)\s+([^_][a-zA-Z_][a-zA-Z0-9_]*)"
    r"|"
    r"^(?:class)\s+([^_][a-zA-Z_][a-zA-Z0-9_]*)",
    re.MULTILINE,
)
_pkgs_ptrn: Pattern = re.compile(rf"^({'|'.join(_eary_pkgs)})[ ]*=.+$")
_from_ptrn = re.compile(
    r"from\s+\.*([a-zA-Z0-9_]+[a-zA-Z0-9_.]*)\s+import\s*\(([^\)]+)\)"
    r"|"
    r"#\s*from\s+\.*([a-zA-Z0-9_]+[a-zA-Z0-9_.]*)\s+import\s*\(([^\)]+)\)",
    re.MULTILINE,
)


# ::: load module map :::::::::::::::::::::::::::::::::::::::::::::::::::::::::
@debug_logger
def load_module_map(init_path: Path) -> dict[str, str]:
    _caller = get_caller_name()
    try:
        if init_path.exists():
            _init_text: str = init_path.read_text(encoding="utf-8")
            _match = re.search(r"_MODULE_MAP\s*=\s*\{(.*?)\}", _init_text, re.DOTALL)
            if _match:
                _maps_dict = {}
                for _data_line in _match.group(1).splitlines():
                    _data_line = _data_line.strip()
                    if not _data_line or _data_line.startswith("#"):
                        continue
                    _part_list = re.findall(r'["\']([^"\']+)["\']', _data_line)
                    if len(_part_list) >= 2:
                        _maps_dict[_part_list[0]] = _part_list[1]
                return _maps_dict
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
    return {}


# ::: check is gui ::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
@debug_logger
def check_is_gui(tget_path: Path) -> bool:
    _caller = get_caller_name()
    try:
        if tget_path.exists():
            _tget_text: str = tget_path.read_text(encoding="utf-8")
            for _kwrd_text in _guis_kwrd:
                if re.search(_kwrd_text, _tget_text):
                    return True
            for _match in _from_ptrn.finditer(_tget_text):
                _tget_path: Path = Path(tget_path.parent) / f"{_match.group(1)}.py"
                if _tget_path.exists():
                    _tget_text: str = _tget_path.read_text(encoding="utf-8")
                    for _kwrd_text in _guis_kwrd:
                        if re.search(_kwrd_text, _tget_text):
                            return True
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
    return False


# ::: parse actual imports ::::::::::::::::::::::::::::::::::::::::::::::::::::
@debug_logger
def parse_actual_imports(scrp_path: Path) -> dict[str, any]:
    _caller = get_caller_name()
    try:
        _iprt_name: dict[str, any] = {
            _util_name: set(),
            _shre_name: set(),
            "local": set(),
        }
        if not scrp_path.exists():
            return _iprt_name
        _read_text: str = scrp_path.read_text(encoding="utf-8")
        # ---------------------------------------------------------------------
        _mult_ptrn: Pattern = re.compile(
            r"from\s+"
            f"{_libs_name}"
            r"\.("
            f"{_util_name}|{_shre_name}"
            r")\s+import\s*\((.*?)\)",
            re.DOTALL,
        )
        for _match in _mult_ptrn.finditer(_read_text):
            _pkgs_type = _match.group(1)
            _iprt_text = _match.group(2)
            for _iprt_list in _iprt_text.splitlines():
                _iprt_list = (
                    re.sub(r"#.*", "", _iprt_list)
                    .strip()
                    .replace(",", "")
                    .replace(")", "")
                    .replace("(", "")
                )
                if _iprt_list:
                    _iprt_name[_pkgs_type].add(_iprt_list)
        # ---------------------------------------------------------------------
        _sngl_ptrn: Pattern = re.compile(
            r"from\s+"
            f"{_libs_name}"
            r"\.("
            f"{_util_name}|{_shre_name}"
            r")(?:\.[a-zA-Z0-9_]+)?\s+import\s+([^\n]+)"
        )
        for _match in _sngl_ptrn.finditer(_read_text):
            _pkgs_type = _match.group(1)
            _iprt_text = _match.group(2).strip()
            if not _iprt_text.startswith("("):
                _iprt_text = re.sub(r"#.*", "", _iprt_text).strip()
                names = [
                    n.strip() for n in _iprt_text.replace(",", " ").split() if n.strip()
                ]
                for name in names:
                    _iprt_name[_pkgs_type].add(name)
        # ---------------------------------------------------------------------
        _rltv_ptrn: Pattern = re.compile(
            r"^from\s+\.([a-zA-Z0-9_]+)\s+import", re.MULTILINE
        )
        for _match in _rltv_ptrn.finditer(_read_text):
            _modu_name = _match.group(1)
            if (scrp_path.parent / f"{_modu_name}.py").exists():
                _iprt_name["local"].add(_modu_name)
        # ---------------------------------------------------------------------
        _init_ptrn = re.compile(r"^from\s+\.\s+import\s+", re.MULTILINE)
        if _init_ptrn.search(_read_text) and (scrp_path.parent / _init_name).exists():
            _iprt_name["local"].add(Path(_init_name).name)
        # ---------------------------------------------------------------------
        _drct_ptrn: Pattern = re.compile(
            r"^from\s+([a-zA-Z0-9_]+)\s+import", re.MULTILINE
        )
        for _match in _drct_ptrn.finditer(_read_text):
            _modu_name = _match.group(1)
            if (
                _modu_name != _libs_name
                and (scrp_path.parent / f"{_modu_name}.py").exists()
            ):
                _iprt_name["local"].add(_modu_name)
        return _iprt_name
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


# ::: resolve dependencies recursive ::::::::::::::::::::::::::::::::::::::::::
@debug_logger
def resolve_dependencies_recursive(
    scrp_path: Path, util_maps: dict, shre_maps: dict, proj_maps: dict, _hidn_iprt: set
) -> None:
    _caller = get_caller_name()
    try:
        if not scrp_path.exists():
            return
        _actl_iprt = parse_actual_imports(scrp_path)
        _news_modu = set()
        for name in _actl_iprt[_util_name]:
            if name in util_maps:
                _news_modu.add(
                    f"{_libs_name}.{_util_name}.{util_maps[name].lstrip('.')}"
                )
        for name in _actl_iprt[_shre_name]:
            if name in shre_maps:
                _subs_modu = shre_maps[name]
                _modu_name = (
                    _subs_modu.replace(f"..{_util_name}.", f"{_util_name}.")
                    if _subs_modu.startswith(f"..{_util_name}.")
                    else f"{_shre_name}.{_subs_modu.lstrip('.')}"
                )
                _news_modu.add(f"{_libs_name}.{_modu_name}")
        _read_text: str = scrp_path.read_text(encoding="utf-8")
        _drct_ptrn: Pattern = re.compile(
            r"from\s+"
            f"{_libs_name}"
            r"\.((?:"
            f"{_util_name}|{_shre_name}"
            r")\.[a-zA-Z0-9_]+)\s+import"
        )
        for _match in _drct_ptrn.finditer(_read_text):
            _news_modu.add(f"{_libs_name}.{_match.group(1)}")
        for _lcal_modu in _actl_iprt["local"]:
            _news_modu.add(_lcal_modu)
        for mod in _news_modu:
            if mod not in _hidn_iprt:
                _hidn_iprt.add(mod)
                _next_path = (
                    _srcs_path / f"{mod.replace('.', '/')}.py"
                    if mod.startswith(f"{_libs_name}.")
                    else scrp_path.parent / f"{mod}.py"
                )
                resolve_dependencies_recursive(
                    _next_path, util_maps, shre_maps, proj_maps, _hidn_iprt
                )
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


# ::: analyze script ::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
@debug_logger
def analyze_script(
    scrp_path: Path, util_maps: dict, shre_maps: dict, proj_maps: dict
) -> list:
    _hidn_iprt = set()
    _hidn_iprt.add(scrp_path.stem)
    resolve_dependencies_recursive(
        scrp_path, util_maps, shre_maps, proj_maps, _hidn_iprt
    )
    return sorted(_hidn_iprt)


# ::: scan required resources :::::::::::::::::::::::::::::::::::::::::::::::::
@debug_logger
def scan_required_resources(scrp_path: Path) -> list:
    _caller = get_caller_name()
    if not scrp_path.exists():
        message_warn(_caller, f"{'read':<10}:not found ({scrp_path})", omit=True)
        return []

    def _search_source(file_path: Path, scan_path: set) -> None:
        _caller = get_caller_name()
        if not file_path.exists() or file_path in scan_path:
            message_warn(_caller, f"{'read':<10}:not found ({file_path})", omit=True)
            return
        scan_path.add(file_path)
        message_info(_caller, f"{'read':<10}:{file_path}", omit=True)
        _read_text: str = file_path.read_text(encoding="utf-8")
        for _rsrc_name in _rsrc_list:
            if re.search(rf'["\']{re.escape(_rsrc_name)}["\']', _read_text):
                _reqr_file.add(_rsrc_name)
        for _match in _from_ptrn.finditer(_read_text):
            _lcal_modu = _match.group(1)
            _next_path = file_path.parent / f"{_lcal_modu}.py"
            if _next_path.exists():
                message_info(_caller, f"{'info':<10}:found ({file_path})", omit=True)
                _search_source(_next_path, scan_path)

    _reqr_file = set()
    _base_dirs: str = scrp_path.parent
    _rsrc_list: list[str] = []
    for ext in ["*.json", "*.txt", "*.png", "*.cfg"]:
        _rsrc_list.extend([p.name for p in _base_dirs.glob(ext)])
    _search_source(scrp_path, set())
    return [f'--add-data="{f}:."' for f in sorted(_rsrc_list)]


# ::: generate target block :::::::::::::::::::::::::::::::::::::::::::::::::::
def generate_target_block(
    tget_name: str, iprt_list: list, file_list: list, guis_flag: bool
) -> str:
    _text_list: list[str] = []
    # --- title ---------------------------------------------------------------
    _mode_text: str = "GUI Mode" if guis_flag else "CUI Mode"
    _tget_name: str = f"{tget_name}.py"
    _titl_fmat: str = r"{} {} {}"
    _titl_frnt: str = r"# ---"
    _titl_text: str = f"{_tget_name} ({_mode_text})"
    _titl_back: str = f"{'-' * (80 - 2 - len(_titl_frnt) - len(_titl_text))}"
    _text_list.append(_titl_fmat.format(_titl_frnt, _titl_text, _titl_back))
    # --- processing ----------------------------------------------------------
    _proc_fmat: str = r"{:<39}:{:<19}={}"
    _cont_fmat: str = r"{:<43}{}"
    # --- IMPORT_PKGS ---------------------------------------------------------
    if not iprt_list:
        _text_list.append(_proc_fmat.format(tget_name, "IMPORT_PKGS", ""))
    else:
        _text_list.append(_proc_fmat.format(tget_name, "IMPORT_PKGS", "\\"))
        for _scrp_name in iprt_list[:-1]:
            _text_list.append(
                _cont_fmat.format("", f'--hidden-import="{_scrp_name}" \\')
            )
        _text_list.append(_cont_fmat.format("", f'--hidden-import="{iprt_list[-1]}"'))
    # --- ADD_DATA_FILE -------------------------------------------------------
    if not file_list:
        _text_list.append(_proc_fmat.format(tget_name, "ADD_DATA_FILE", ""))
    else:
        _text_list.append(_proc_fmat.format(tget_name, "ADD_DATA_FILE", "\\"))
        for df in file_list[:-1]:
            _text_list.append(_cont_fmat.format("", f"{df} \\"))
            _text_list.append(f"{'':<48}{df} \\")
        _text_list.append(_cont_fmat.format("", f"{file_list[-1]}"))
    # --- BUILD_WINTYPE, EXCLUDE_PKGS -----------------------------------------
    if guis_flag:
        _text_list.append(_proc_fmat.format(tget_name, "BUILD_WINTYPE", "$(CFG_GUI)"))
        _text_list.append(
            _proc_fmat.format(tget_name, "EXCLUDE_PKGS", "$(EXCLUDE_GUI)")
        )
    else:
        _text_list.append(_proc_fmat.format(tget_name, "BUILD_WINTYPE", "$(CFG_CUI)"))
        _text_list.append(
            _proc_fmat.format(tget_name, "EXCLUDE_PKGS", "$(EXCLUDE_CUI)")
        )
    # --- output --------------------------------------------------------------
    _text_list.append("")
    return "\n".join(_text_list)


# --- main --------------------------------------------------------------------
@debug_logger
def main() -> None:
    _caller = get_caller_name()
    try:
        # --- TARGET_SCRIPT ---------------------------------------------------
        if _tmpl_path.exists():
            _tmpl_text: str = _tmpl_path.read_text(encoding="utf-8")
            _match = re.search(
                r"TARGET_SCRIPT\s*=\s*(.*?)(?=\n[A-Z_]+\s*=|\n\n|\Z)",
                _tmpl_text,
                re.DOTALL,
            )
            if not _match:
                message_warn(
                    _caller, f"{'read':<10}:not match ({_tmpl_path})", omit=True
                )
                return
        else:
            message_warn(_caller, f"{'read':<10}:not found ({_tmpl_path})", omit=True)
            return
        # --- load module map -------------------------------------------------
        _util_maps: dict[str, str] = load_module_map(_util_init)
        _shre_maps: dict[str, str] = load_module_map(_shre_init)
        _proj_maps: dict[str, str] = load_module_map(_lcal_init)
        # --- target ----------------------------------------------------------
        _blck_list: list = []
        for _find_scrp in _match.group(1).splitlines():
            _scrp_clen = _find_scrp.strip().replace("\\", "")
            if not _scrp_clen or _scrp_clen.startswith("#"):
                continue
            _tget_path: Path = Path(_scrp_clen)
            _tget_name: str = _tget_path.stem
            if not _tget_path.exists():
                message_warn(
                    _caller, f"{'read':<10}:not found ({_tget_path})", omit=True
                )
                _tget_blck: str = generate_target_block(_tget_name, [], [], False)
            else:
                message_info(_caller, f"{'read':<10}:{_tget_path}", omit=True)
                _guis_flag: bool = check_is_gui(_tget_path)
                _iprt_list: list = analyze_script(
                    _tget_path, _util_maps, _shre_maps, _proj_maps
                )
                _file_list: list = scan_required_resources(_tget_path)
                _tget_blck: str = generate_target_block(
                    _tget_name, _iprt_list, _file_list, _guis_flag
                )
            _blck_list.append(_tget_blck)
        _conf_text: str = "\n".join(_blck_list)
        _finl_text: str = _tmpl_text.replace("@TARGET_SPECIFIC_CONFIGS@", _conf_text)
        _make_path.write_text(_finl_text, encoding="utf-8")
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


if __name__ == "__main__":
    # --- initialization ------------------------------------------------------
    _caller = get_caller_name()
    try:
        list_args: list[dict[str, str]] = [{}]
        proc_init(
            description=f"Generate {_init_name} for specific directories.",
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
