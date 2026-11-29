#!/bin/bash
_SEED_URLS="http://192.168.1.11/conf/preseed/ps_debian_14_server.cfg"
_COMD_URLS="http://192.168.1.11/conf/script/autoinst_cmd_early"
_COMD_MNTP=/proc/cmdline
cd /var/admin || exit
rm -rf /var/admin/autoinst
mkdir -p /var/admin/autoinst
pushd /var/admin/autoinst || exit
echo "url=${_SEED_URLS:?}" > comdline.txt
wget "${_SEED_URLS:?}" "${_COMD_URLS:?}"
chmod +x autoinst_cmd_early 
if ! mountpoint -q "${_COMD_MNTP:?}"; then
    mount --bind ./comdline.txt "${_COMD_MNTP:?}"
fi
./autoinst_cmd_early 
./autoinst_cmd_late
umount "${_COMD_MNTP:?}"
popd || true
