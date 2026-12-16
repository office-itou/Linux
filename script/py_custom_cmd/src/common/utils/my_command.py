# --- python library ----------------------------------------------------------
from pathlib import Path

# --- my library --------------------------------------------------------------
from common.utils import (
    addpath,
    debug_logger,
)


# --- import module -----------------------------------------------------------
# --- class and function ------------------------------------------------------
@debug_logger
def find_command(tget_path: Path, comd_name: str) -> Path | None:
    for _find_dir in [
        "/usr/local/bin",
        "/usr/local/sbin",
        "/usr/bin",
        "/usr/sbin",
        "/bin",
        "/sbin",
    ]:
        _find_path: Path = Path(_find_dir) / comd_name
        _conf_path: Path = addpath(base=tget_path, path=_find_path)
        if _conf_path.exists():
            return _conf_path
    return None
