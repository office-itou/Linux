# --- python library ----------------------------------------------------------
import shutil
from datetime import datetime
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
def file_copy(
    srcs_path: Path | None, dest_path: Path | None, backup: bool = False
) -> None:
    _caller = get_caller_name()
    if not srcs_path or not dest_path:
        message_info(_caller, f"{'skip':<10}:{srcs_path}", omit=True)
        message_info(_caller, f"{'skip':<10}:{dest_path}", omit=True)
        return
    # --- history processing ------------------------------------------
    if srcs_path.is_file():
        if infosystem.debug or infosystem.debugout:
            message_info(_caller, f"{'cp file':<10}:{srcs_path}", omit=True)
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        if backup and dest_path.exists():
            if infosystem.debug or infosystem.debugout:
                message_info(_caller, f"{'mk backup':<10}:{srcs_path}", omit=True)
            _timestamp: str = datetime.now().astimezone().strftime("%Y%m%d%H%M%S_%f")
            _move_path = dest_path.with_suffix(f"{dest_path.suffix}.{_timestamp}")
            shutil.move(src=dest_path, dst=_move_path)
            shutil.copy2(src=srcs_path, dst=dest_path, follow_symlinks=False)
        elif not backup and dest_path.exists():
            _srcs_bins:bin=srcs_path.read_bytes()
            _dest_bins:bin=dest_path.read_bytes()
            if _srcs_bins == _dest_bins:
                if infosystem.debug or infosystem.debugout:
                    message_info(_caller, f"{'skip bin':<10}:{srcs_path}", omit=True)
            else:
                if infosystem.debug or infosystem.debugout:
                    message_info(_caller, f"{'cp binary':<10}:{srcs_path}", omit=True)
                shutil.copy2(src=srcs_path, dst=dest_path, follow_symlinks=False)
        else:
            if infosystem.debug or infosystem.debugout:
                message_info(_caller, f"{'run copy2':<10}:{srcs_path}", omit=True)
            shutil.copy2(src=srcs_path, dst=dest_path, follow_symlinks=False)
        return
    elif srcs_path.is_symlink():
        if infosystem.debug or infosystem.debugout:
            message_info(_caller, f"{'cp symlink':<10}:{srcs_path}", omit=True)
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src=srcs_path, dst=dest_path, follow_symlinks=False)
        return
    message_info(_caller, f"{'skip':<10}:{srcs_path}", omit=True)


@debug_logger
def file_backup(info_syst, orig_path: Path | None, mode: str = None) -> None:
    _caller = get_caller_name()
    _data = info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    try:
        # --- orig -> back ----------------------------------------------------
        if not orig_path:
            message_info(_caller, f"{'skip':<10}", omit=True)
            return
        if infosystem.debug or infosystem.debugout:
            message_info(_caller, f"{'cp backup':<10}:start", omit=True)
        # --- select directory ------------------------------------------------
        match mode:
            case "samp":
                _dirs_path: Path = _data.samp_path
            case "init":
                _dirs_path: Path = _data.init_path
            case _:
                _dirs_path: Path = _data.orig_path
        _dirs_path: Path = addpath(base=_tget_path, path=_dirs_path)
        # --- cp file or symlink ----------------------------------------------
        if orig_path.is_file() or orig_path.is_symlink():
            if infosystem.debug or infosystem.debugout:
                message_info(_caller, f"{'cp normal':<10}:{orig_path}", omit=True)
            _srcs_path: Path = delpath(base=_tget_path, path=orig_path)
            _back_path: Path = _dirs_path / str(_srcs_path).lstrip("/")
            file_copy(srcs_path=orig_path, dest_path=_back_path, backup=True)
        # --- cp symlink target -----------------------------------------------
        if orig_path.is_symlink():
            _real_path: Path = orig_path.resolve()
            if infosystem.debug or infosystem.debugout:
                message_info(_caller, f"{'cp real':<10}:{_real_path}", omit=True)
            if not _real_path.exists():
                _real_path.parent.mkdir(parents=True, exist_ok=True)
                _real_path.write_text("", encoding="utf-8")
            _srcs_path: Path = delpath(base=_tget_path, path=_real_path)
            _back_path: Path = _dirs_path / str(_srcs_path).lstrip("/")
            file_copy(srcs_path=_real_path, dest_path=_back_path, backup=True)
        # --- complete --------------------------------------------------------
        if infosystem.debug or infosystem.debugout:
            message_info(_caller, f"{'cp backup':<10}:complete", omit=True)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


@debug_logger
def file_origin(info_syst, orig_path: Path | None) -> None:
    _caller = get_caller_name()
    _data = info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    try:
        # --- back -> orig ----------------------------------------------------
        if not orig_path:
            message_info(_caller, f"{'skip':<10}", omit=True)
            return
        if infosystem.debug or infosystem.debugout:
            message_info(_caller, f"{'cp restore':<10}:start", omit=True)
        # --- select directory ------------------------------------------------
        _dirs_path: Path = addpath(base=_tget_path, path=_data.orig_path)
        # --- cp file or symlink ----------------------------------------------
        _srcs_path: Path = delpath(base=_tget_path, path=orig_path)
        _back_path: Path = _dirs_path / str(_srcs_path).lstrip("/")
        if _back_path.is_file() or _back_path.is_symlink():
            file_copy(srcs_path=_back_path, dest_path=orig_path, backup=False)
        # --- cp symlink target -----------------------------------------------
        if orig_path.is_symlink():
            _real_path: Path = orig_path.resolve()
            _srcs_path: Path = delpath(base=_tget_path, path=_real_path)
            _back_path: Path = _dirs_path / str(_srcs_path).lstrip("/")
            file_copy(srcs_path=_back_path, dest_path=orig_path, backup=False)
        # --- complete --------------------------------------------------------
        if infosystem.debug or infosystem.debugout:
            message_info(_caller, f"{'cp restore':<10}:complete", omit=True)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
