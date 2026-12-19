# --- python library ----------------------------------------------------------
import os
import shutil
from pathlib import Path

# --- my library --------------------------------------------------------------
from common.utils import (
    addpath,
    debug_logger,
    delpath,
    get_caller_name,
    handle_fatal_error,
    infosystem,
    message_info,
)


# --- import module -----------------------------------------------------------
# --- class and function ------------------------------------------------------
@debug_logger
def file_backup(info_syst, orig_path: Path, mode: str = None) -> None:
    _caller = get_caller_name()
    _data = info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    try:
        if infosystem.debug or infosystem.debugout:
            message_info(_caller, f"{'info':<10}:cp backup start", omit=True)
        # --- check ---------------------------------------------------------------
        if not orig_path.exists():
            if infosystem.debug or infosystem.debugout:
                message_info(
                    _caller, f"{'caution':<10}:not exist:{orig_path}", omit=True
                )
            orig_path.parent.mkdir(parents=True, exist_ok=True)
            _real_path: Path = orig_path.resolve()
            if not _real_path.exists():
                _real_path.parent.mkdir(parents=True, exist_ok=True)
            orig_path.write_text("", encoding="utf-8")

        # --- backup ----------------------------------------------------------
        def _copy(info_syst, orig_path: Path, mode: str = None) -> None:
            _data = info_syst.data
            _tget_path: Path = getattr(_data, "tget_path", None)
            match mode:
                case "samp":
                    _dirs_path: Path = _data.samp_path
                case "init":
                    _dirs_path: Path = _data.init_path
                case _:
                    _dirs_path: Path = _data.orig_path
            _dirs_path: Path = addpath(base=_tget_path, path=_dirs_path)
            _orig_file: str = str(delpath(base=_tget_path, path=orig_path))
            _back_path: Path = _dirs_path / _orig_file.lstrip("/")
            _back_path.parent.mkdir(parents=True, exist_ok=True)
            if infosystem.debug or infosystem.debugout:
                message_info(_caller, f"{'info':<10}:{_dirs_path}", omit=True)
                message_info(_caller, f"{'info':<10}:{_back_path}", omit=True)
            os.chmod(path=_dirs_path, mode=0o600)
            if _back_path.exists() or _back_path.is_symlink():
                _move_path = _back_path.with_suffix(
                    f"{_back_path.suffix}.{_data.time_stmp}"
                )
                shutil.move(src=_back_path, dst=_move_path)
            if infosystem.debug or infosystem.debugout:
                message_info(
                    _caller,
                    f"{'cpy backup':<10}:{orig_path} -> {_back_path}",
                    omit=True,
                )
            shutil.copy2(src=orig_path, dst=_back_path, follow_symlinks=False)

        # --- no symlink ------------------------------------------------------
        _copy(info_syst, orig_path, mode)
        # --- symlink ---------------------------------------------------------
        if orig_path.is_symlink():
            _real_path: Path = orig_path.resolve()
            _real_path.parent.mkdir(parents=True, exist_ok=True)
            _copy(info_syst, _real_path, mode)
        if infosystem.debug or infosystem.debugout:
            message_info(_caller, f"{'info':<10}:cp backup complete", omit=True)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


@debug_logger
def file_origin(info_syst, orig_path: Path) -> None:
    _caller = get_caller_name()
    _data = info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    try:
        if infosystem.debug or infosystem.debugout:
            message_info(_caller, f"{'info':<10}:cp origin start", omit=True)

        def _copy(info_syst, orig_path: Path) -> None:
            _orig_file: str = str(delpath(base=_tget_path, path=orig_path))
            _back_path: Path = addpath(
                base=_tget_path, path=_data.orig_path / _orig_file.lstrip("/")
            )
            if not _back_path.exists():
                if infosystem.debug or infosystem.debugout:
                    message_info(
                        _caller, f"{'caution':<10}:not exist:{_back_path}", omit=True
                    )
                _back_path.parent.mkdir(parents=True, exist_ok=True)
                _real_path = _back_path.resolve()
                if not _real_path.exists():
                    _real_path.parent.mkdir(parents=True, exist_ok=True)
                _back_path.write_text("", encoding="utf-8")
            if infosystem.debug or infosystem.debugout:
                message_info(
                    _caller,
                    f"{'cpy origin':<10}:{_back_path} -> {orig_path}",
                    omit=True,
                )
            orig_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src=_back_path, dst=orig_path, follow_symlinks=False)

        # --- no symlink ------------------------------------------------------
        _copy(info_syst, orig_path)
        # --- symlink ---------------------------------------------------------
        if orig_path.is_symlink():
            _real_path: Path = orig_path.resolve()
            _real_path.parent.mkdir(parents=True, exist_ok=True)
            _copy(info_syst, _real_path)
        if infosystem.debug or infosystem.debugout:
            message_info(_caller, f"{'info':<10}:cp origin complete", omit=True)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
