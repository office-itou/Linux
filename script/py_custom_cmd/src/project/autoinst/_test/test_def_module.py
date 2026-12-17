import os
import sys
from pathlib import Path

import __main__


_envs_list = os.environ.copy()
_prog_path: Path = Path(__main__.__file__) if hasattr(__main__, "__file__") else None
if _prog_path.suffix:
    _adds_name: str = str(_prog_path.parent.parent)
    sys.path.append(_adds_name)
# ruff: noqa: F401,E402
# --- import module -----------------------------------------------------------
from autoinst_def_mkdir_share import InfoSrvDir, SrvDirData
from autoinst_def_system_parameter import SystemParameterData
from autoinst_fn_common_cfg import ConfigurationData, InfoConfiguration
from autoinst_fn_file_backup import file_backup, file_origin
from autoinst_fn_get_conf_file import get_conf_file
from autoinst_fn_initialize import initialize
from autoinst_fn_mkdir_share import (
    mkdir_share,
    mkdir_share_change_file_mode,
    mkdir_share_create_directory,
    mkdir_share_create_fstab,
    mkdir_share_create_index_html,
    mkdir_share_create_ipxe_menu,
    mkdir_share_create_symlink,
    mkdir_share_create_system_user,
)
from autoinst_fn_package_install import (
    get_packages_nocloud,
    get_packages_preseed,
    package_install,
)
from autoinst_fn_package_update import package_update
from autoinst_fn_setup_apache import setup_apache
from autoinst_fn_setup_apparmor import setup_apparmor
from autoinst_fn_setup_blacklist import setup_blacklist
from autoinst_fn_setup_chronyd import setup_chronyd
from autoinst_fn_setup_clamav import setup_clamav
from autoinst_fn_setup_connman import setup_connman
from autoinst_fn_setup_dconf import setup_dconf
from autoinst_fn_setup_desktop import setup_desktop
from autoinst_fn_setup_dnsmasq import setup_dnsmasq
from autoinst_fn_setup_firewalld import setup_firewalld
from autoinst_fn_setup_grub_menu import setup_grub_menu
from autoinst_fn_setup_hostname import setup_hostname
from autoinst_fn_setup_hosts import setup_hosts
from autoinst_fn_setup_input_method import setup_input_method
from autoinst_fn_setup_ipfilter import setup_ipfilter
from autoinst_fn_setup_locale import setup_locale
from autoinst_fn_setup_module_ipxe import setup_module_ipxe
from autoinst_fn_setup_nbd import setup_nbd
from autoinst_fn_setup_netman import (
    setup_netman,
    setup_netman_devname,
    setup_netman_no_devname,
)
from autoinst_fn_setup_netplan import setup_netplan
from autoinst_fn_setup_network import (
    get_range_ipv4,
    get_range_ipv6,
    get_range_link,
    setup_network_interfaces,
)
from autoinst_fn_setup_nfs import setup_nfs
from autoinst_fn_setup_resolv import setup_resolv
from autoinst_fn_setup_samba import setup_samba
from autoinst_fn_setup_selinux import setup_selinux
from autoinst_fn_setup_service import setup_service
from autoinst_fn_setup_skel_copy import setup_skel_copy
from autoinst_fn_setup_skel_im import setup_skel_im
from autoinst_fn_setup_skel_im_ibus import setup_skel_im_ibus
from autoinst_fn_setup_skel_user import setup_skel_user
from autoinst_fn_setup_ssh import setup_ssh
from autoinst_fn_setup_sudo import setup_sudo
from autoinst_fn_setup_tcp_wrapper import setup_tcp_wrapper
from autoinst_fn_setup_timesyncd import setup_timesyncd
from autoinst_fn_setup_vmware import setup_vmware
from autoinst_fn_setup_wireplumber import setup_wireplumber
from autoinst_fn_system_parameter import InfoSystemParameter
