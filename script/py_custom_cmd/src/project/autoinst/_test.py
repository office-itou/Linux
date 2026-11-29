#!/usr/bin/env python3
# import os
import re
import shutil

# import subprocess
# import tempfile
# from dataclasses import dataclass
from pathlib import Path
from re import Pattern

# from subprocess import CompletedProcess
# from subprocess import CompletedProcess
from common.utils import (
    # InfoNetworkIF,
    addpath,
    # debug_logger,
    # delpath,
    # delpath,
    # find_serivce,
    fread,
    # fwrite,
    get_caller_name,
    handle_fatal_error,
    # ipv4_lower,
    # ipv4_mask,
    # ipv4_reverse,
    # ipv4_upper,
    # ipv6_full,
    # ipv6_lower,
    # ipv6_mask,
    # ipv6_reverse,
    # ipv6_upper,
    # run_subprocess,
)

from autoinst_fn_initialize import initialize


_info_syst = initialize()
_data = _info_syst.data


# print(_data.shar_path)
# print(_data.expo_path)
# print(_data.hgfs_path)
# print(_data.html_path)
# print(_data.samb_path)
# print(_data.tftp_path)
# print(_data.user_path)
# print(_data.pvat_path)
# print(_data.orig_path)


def main(info_syst):
    _caller = get_caller_name()
    _data = info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    try:
        _ftab_path: Path = addpath(base=_tget_path, path=Path("/etc/fstab.orig"))
        _read_text: str = fread(src_path=_ftab_path, text=True)
        if "a.host:/" not in _read_text:
            _head_list: list[str] = []
            _foot_list: list[str] = []
            _hold_list: list[str] = []
            _flag_bool: bool = False
            _hold_bool: bool = False
            # _ptrn_splt: Pattern = re.compile(
            #    "^(.+)(#[ \t]*<file[ \t]+system>.+\n#*/srv.+)$"
            # )
            # _match = _ptrn_splt.match(_read_text)
            # if _match:
            #    _head_list: list[str] = str(_match.group(1)).splitlines()
            #    _foot_list: list[str] = str(_match.group(2)).splitlines()
            _fsys_type: str = (
                "fuse.vmhgfs-fuse" if shutil.which("vmhgfs-fuse") else "vmhgfs"
            )
            _fmat_parm: str = "{:<27} {:<35} {:<7} {:<27} {:<7} {}"
            _fmat_list: list[str] = [
                _fmat_parm.format(
                    "# <file system>",
                    "<mount point>",
                    "<type>",
                    "<options>",
                    "<dump>",
                    "<pass>",
                ),
                _fmat_parm.format(
                    ".host:/",
                    str(_data.hgfs_path),
                    _fsys_type,
                    "allow_other,defaults",
                    "0",
                    "0",
                ),
            ]
            _ptrn_hold: Pattern = re.compile(r"#\s*<file\s+system>")
            _ptrn_foot: Pattern = re.compile(r"^#*/srv")
            for _read_line in _read_text.splitlines():
                if not _hold_bool and _ptrn_hold.match(_read_line):
                    _hold_bool = True
                    _hold_list.append(_read_line)
                    continue
                if not _flag_bool and _ptrn_foot.match(_read_line):
                    _flag_bool = True
                if not _flag_bool:
                    if _hold_list:
                        _head_list += _hold_list
                        _hold_list = []
                        _hold_bool = False
                    _head_list.append(_read_line)
                else:
                    if _hold_list:
                        _foot_list += _hold_list
                        _hold_list = []
                        _hold_bool = False
                    _foot_list.append(_read_line)

            print("*" * 80)
            print(_read_text)
            print("*" * 80)
            print("\n".join(_head_list))
            print("*" * 80)
            print("\n".join(_hold_list))
            print("*" * 80)
            print("\n".join(_foot_list))
            print("*" * 80)
            print("\n".join(_head_list))
            print("\n".join(_fmat_list))
            print("\n".join(_foot_list))
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


# boot/grub/grub.cfg
# boot/grub2/grub.cfg
# EFI/BOOT/grub.cfg
main(info_syst=_info_syst)
