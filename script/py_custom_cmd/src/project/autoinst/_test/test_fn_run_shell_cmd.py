# --- python library ----------------------------------------------------------
from subprocess import CompletedProcess

# --- my library --------------------------------------------------------------
from common.utils import (
    debug_logger,
    run_subprocess,
)


# --- class and function ------------------------------------------------------
@debug_logger
def run_shell_cmd(shel_comd: str, env:dict[str, str] | None) -> CompletedProcess:
    _result: CompletedProcess = run_subprocess(shel_comd, env=env)
    if _result.returncode != 0 and _result.stderr:
        print(_result.stderr)
    elif _result.stdout:
        print(_result.stdout)
    return _result
