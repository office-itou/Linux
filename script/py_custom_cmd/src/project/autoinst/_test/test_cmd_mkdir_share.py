#!/usr/bin/env python3
# --- python library ----------------------------------------------------------
from pathlib import Path

# --- my library --------------------------------------------------------------
# --- import library ----------------------------------------------------------
# pyright: reportUndefinedVariable=false
# ruff: noqa: F403, F405
from test_def_module import *
from test_def_mylib import *
from test_def_pylib import *


# --- import module -----------------------------------------------------------
# --- class and function ------------------------------------------------------
# --- initialize --------------------------------------------------------------
# --- main --------------------------------------------------------------------
@debug_logger
def main():
    _caller = get_caller_name()
    _info_syst = initialize()
    _info_syst.debug(debugout=bool(_info_syst.data.dout_flag or infosystem.debugout))
    _info_syst.print_info(
        debugout=not bool(_info_syst.data.dout_flag or infosystem.debugout)
    )
    _data = _info_syst.data
    _tops_path: Path = Path(f"{_data.user_home}/overlay")
    _tget_path: Path = _tops_path / "target"
    _dlow_path: Path = _tops_path / "lower"
    _dupr_path: Path = _tops_path / "upper"
    _dwrk_path: Path = _tops_path / "work"
    _dmrg_path: Path = _tops_path / "merged"
    try:
        # --- unmount target directory ----------------------------------------
        def _unmount(envs_list: list[str]) -> CompletedProcess:
            _shel_comd: str = r"""
                if mountpoint "${_DMRG_PATH:?}"; then
                    echo "umount ${_DMRG_PATH:?}";
                    umount         --recursive "${_DMRG_PATH:?}" > /dev/null 2>&1 ||
                    umount --force --recursive "${_DMRG_PATH:?}" > /dev/null 2>&1 ||
                    umount --lazy  --recursive "${_DMRG_PATH:?}";
                fi;
                if mountpoint "${_TGET_PATH:?}"; then
                    echo "umount ${_TGET_PATH:?}";
                    umount         --recursive "${_TGET_PATH:?}" > /dev/null 2>&1 ||
                    umount --force --recursive "${_TGET_PATH:?}" > /dev/null 2>&1 ||
                    umount --lazy  --recursive "${_TGET_PATH:?}";
                fi;
                if mountpoint "${_DLOW_PATH:?}"; then
                    echo "umount ${_DLOW_PATH:?}";
                    umount         --recursive "${_DLOW_PATH:?}" > /dev/null 2>&1 ||
                    umount --force --recursive "${_DLOW_PATH:?}" > /dev/null 2>&1 ||
                    umount --lazy  --recursive "${_DLOW_PATH:?}";
                fi;
            """
            _result: CompletedProcess = run_subprocess(_shel_comd, env=envs_list)
            if _result.returncode != 0 and _result.stderr:
                print(_result.stderr)
                sys.exit(1)
            for _mesg_text in _result.stdout.splitlines():
                message_info(_caller, f"{'umount':<10}:{_mesg_text}", omit=True)

        # --- main ------------------------------------------------------------
        message_info(_caller, f"{'info':<10}:main", omit=True)
        # --- target directory ------------------------------------------------
        _envs_list = os.environ.copy()
        _envs_list["_TOPS_PATH"] = str(_tops_path)
        _envs_list["_TGET_PATH"] = str(_tget_path)
        _envs_list["_DLOW_PATH"] = str(_dlow_path)
        _envs_list["_DUPR_PATH"] = str(_dupr_path)
        _envs_list["_DWRK_PATH"] = str(_dwrk_path)
        _envs_list["_DMRG_PATH"] = str(_dmrg_path)
        # --- unmount target directory ----------------------------------------
        _unmount(_envs_list)
        # --- delete target directory -----------------------------------------
        _shel_comd: str = r'rm -rf "${_TOPS_PATH}"'
        _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_list)
        if _result.returncode != 0 and _result.stderr:
            print(_result.stderr)
        # --- create target directory -----------------------------------------
        for _dirs_path in [
            _tops_path,
            _tget_path,
            _dlow_path,
            _dupr_path,
            _dwrk_path,
            _dmrg_path,
        ]:
            _dirs_path.mkdir(parents=True, exist_ok=True)
        _data.tget_path = _tget_path
        # --- mount target directory ------------------------------------------
        _shel_comd: str = r"""
            mount --verbose --read-only --bind / "${_DLOW_PATH:?}" &&
            mount --verbose --types overlay overlay --options lowerdir="${_DLOW_PATH:?}",upperdir="${_DUPR_PATH:?}",workdir="${_DWRK_PATH:?}" "${_DMRG_PATH}" &&
            mount --verbose --bind "${_DMRG_PATH:?}" "${_TGET_PATH:?}" &&
            rm -rf "${_TGET_PATH:?}"/{srv,tmp} &&
            mkdir -p "${_TGET_PATH:?}"/{srv,tmp}
        """  # noqa: E501
        _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_list)
        if _result.returncode != 0 and _result.stderr:
            print(_result.stderr)
            sys.exit(1)
        for _mesg_text in _result.stdout.splitlines():
            message_info(_caller, f"{'mount':<10}:{_mesg_text}", omit=True)
        # --- function test ---------------------------------------------------
        _tget_path: Path = getattr(_data, "tget_path", None)
        _conf_path: Path = Path("common.cfg")
        mkdir_share(info_syst=_info_syst)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)
    finally:
        # --- unmount target directory ----------------------------------------
        _unmount(_envs_list)
        _shel_comd: str = r'tree -a -x --charset C "${_TOPS_PATH:?}"'
        _result: CompletedProcess = run_subprocess(_shel_comd, env=_envs_list)
        if _result.returncode != 0 and _result.stderr:
            print(_result.stderr)
            sys.exit(1)
        print(_result.stdout)


if __name__ == "__main__":
    # --- initialization ------------------------------------------------------
    _caller = get_caller_name()
    try:
        proc_init(
            description="autoinst early command",
            list_args=[],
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
    finally:
        pass
# --- eof ---------------------------------------------------------------------
