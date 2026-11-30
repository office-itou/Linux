#!/usr/bin/env python3
import grp
import os
import pwd
import re
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from ipaddress import IPv4Interface, IPv6Interface
from pathlib import Path
from re import Pattern
from subprocess import CompletedProcess

from common.utils import (
    InfoNetworkIF,
    addpath,
    daemon_reload,
    debug_logger,
    delpath,
    find_serivce,
    fread,
    fwrite,
    get_caller_name,
    handle_fatal_error,
    ipv4_lower,
    ipv4_mask,
    ipv4_reverse,
    ipv4_upper,
    ipv6_full,
    ipv6_lower,
    ipv6_mask,
    ipv6_reverse,
    ipv6_upper,
    message_info,
    message_warn,
    run_subprocess,
)

from autoinst_fn_setup_network import (
    get_range_ipv4,
    get_range_ipv6,
    get_range_link,
)

from autoinst_def_mkdir_share import InfoSrvDir
from autoinst_fn_file_backup import file_backup, file_origin
from autoinst_fn_initialize import initialize


_info_syst = initialize()
_data = _info_syst.data


print(_data.shar_path)
print(_data.expo_path)
print(_data.hgfs_path)
print(_data.html_path)
print(_data.samb_path)
print(_data.tftp_path)
print(_data.user_path)
print(_data.pvat_path)
print(_data.orig_path)


def main(info_syst):
    _caller = get_caller_name()
    _data = info_syst.data
    _tget_path: Path = getattr(_data, "tget_path", None)
    _tget_path: Path = Path("/home/master/target")
    if _tget_path.exists():
        for _rmov_path in sorted(_tget_path.rglob("*"), reverse=True):
            if _rmov_path.is_file(follow_symlinks=False) or _rmov_path.is_symlink():
                os.remove(_rmov_path)
            elif _rmov_path.is_dir(follow_symlinks=False):
                os.removedirs(_rmov_path)
    _tget_path.mkdir(parents=True, exist_ok=True)
    try:
        message_info(_caller, f"{'info':<10}:create symbolic link", omit=True)
        _info_dirs: InfoSrvDir = InfoSrvDir(info_syst)
        for _line in _info_dirs.data.slnk:
            _srcs_path: Path = Path(_line["tget"])
            _link_path: Path = addpath(base=_tget_path, path=Path(_line["link"]))
            if _line["link"].endswith("/"):
                _link_path: Path = addpath(
                    base=_tget_path, path=Path(f"{_line['link']}/{_srcs_path.name}")
                )
            _link_path.parent.mkdir(parents=True, exist_ok=True)
            if not _link_path.exists():
                message_info(_caller, f"{'info':<10}:{_link_path}", omit=True)
                _link_path.symlink_to(
                    target=_srcs_path, target_is_directory=bool(_srcs_path.is_dir())
                )
                if not _link_path.exists():
                    message_info(_caller, f"{'info':<10}:{_link_path}", omit=True)
                    fwrite(dest_path=_link_path, data="", text=True, backup=False)
    except (OSError, Exception) as e:  # noqa: BLE001
        handle_fatal_error(_caller, e)


# boot/grub/grub.cfg
# boot/grub2/grub.cfg
# EFI/BOOT/grub.cfg
main(info_syst=_info_syst)
