#!/bin/bash

	export LANG=C
	trap 'exit 1' SIGHUP SIGINT SIGQUIT SIGTERM

#	set -n								# Check for syntax errors
#	set -x								# Show command and argument expansion
	set -o ignoreeof					# Do not exit with Ctrl+D
	set +m								# Disable job control
	set -e								# End with status other than 0
	set -u								# End with undefined variable reference
	set -o pipefail						# End with in pipe error

	# --- working directory ---------------------------------------------------
	declare -r    _PROG_PATH="$0"
	declare -a    _PROG_PARM=()
	IFS= mapfile -d $'\n' -t _PROG_PARM < <(printf "%s\n" "${@:-}" || true)
	readonly      _PROG_PARM
	declare       _PROG_DIRS="${_PROG_PATH%/*}"
	              _PROG_DIRS="$(realpath "${_PROG_DIRS%/}")"
	readonly      _PROG_DIRS
	declare -r    _PROG_NAME="${_PROG_PATH##*/}"
#	declare -r    _PROG_PROC="${_PROG_NAME}.$$"

	# --- user data -----------------------------------------------------------
	declare -r    _USER_NAME="${USER:-"${LOGNAME:-"$(whoami || true)"}"}"		# execution user name
	declare -r    _SUDO_USER="${SUDO_USER:-"${_USER_NAME}"}"					# real user name
																				# "         home directory
	declare -r    _SUDO_HOME="${SUDO_HOME:-"$(eval echo "~${SUDO_USER:-"${USER:?}"}")"}"

	# --- select distribution -------------------------------------------------
	declare -r    _DIRS_MKOS="/srv/user/share/conf/_mkosi"	# mkosi configuration files
	declare -r    _TGET_DIRS="${_SUDO_HOME}/target"
	declare -r    _TGET_ARCH="amd64"
	declare -r    _CSTM_HOOK=""
	declare -r -a _DIST_LIST=(
		"distribution   code_name       mirror                              component                                   iso_file"
		"debian-11.0    bullseye        http://deb.debian.org/debian/       main,contrib,non-free                       /srv/user/share/isos/linux/debian/mini-bullseye-amd64.iso"
		"debian-12.0    bookworm        http://deb.debian.org/debian/       main,contrib,non-free,non-free-firmware     /srv/user/share/isos/linux/debian/mini-bookworm-amd64.iso"
		"debian-13.0    trixie          http://deb.debian.org/debian/       main,contrib,non-free,non-free-firmware     /srv/user/share/isos/linux/debian/mini-trixie-amd64.iso"
		"debian-14.0    forky           http://deb.debian.org/debian/       main,contrib,non-free,non-free-firmware     /srv/user/share/isos/linux/debian/mini-forky-amd64.iso"
		"debian-15.0    duke            http://deb.debian.org/debian/       main,contrib,non-free,non-free-firmware     /srv/user/share/isos/linux/debian/mini-duke-amd64.iso"
		"debian-testing testing         http://deb.debian.org/debian/       main,contrib,non-free,non-free-firmware     /srv/user/share/isos/linux/debian/mini-testing-daily-amd64.iso"
		"ubuntu-14.04   trusty          http://archive.ubuntu.com/ubuntu/   main,restricted,universe,multiverse         /srv/user/share/isos/linux/ubuntu/ubuntu-14.04.6-server-amd64.iso"
		"ubuntu-16.04   xenial          http://archive.ubuntu.com/ubuntu/   main,restricted,universe,multiverse         /srv/user/share/isos/linux/ubuntu/ubuntu-16.04.7-server-amd64.iso"
		"ubuntu-18.04   bionic          http://archive.ubuntu.com/ubuntu/   main,restricted,universe,multiverse         /srv/user/share/isos/linux/ubuntu/ubuntu-18.04.6-live-server-amd64.iso"
		"ubuntu-20.04   focal           http://archive.ubuntu.com/ubuntu/   main,restricted,universe,multiverse         /srv/user/share/isos/linux/ubuntu/ubuntu-20.04.6-live-server-amd64.iso"
		"ubuntu-22.04   jammy           http://archive.ubuntu.com/ubuntu/   main,restricted,universe,multiverse         /srv/user/share/isos/linux/ubuntu/ubuntu-22.04.5-live-server-amd64.iso"
		"ubuntu-24.04   noble           http://archive.ubuntu.com/ubuntu/   main,restricted,universe,multiverse         /srv/user/share/isos/linux/ubuntu/ubuntu-24.04.5-live-server-amd64.iso"
		"ubuntu-25.10   questing        http://archive.ubuntu.com/ubuntu/   main,restricted,universe,multiverse         /srv/user/share/isos/linux/ubuntu/ubuntu-25.10-live-server-amd64.iso"
		"ubuntu-26.04   resolute        http://archive.ubuntu.com/ubuntu/   main,restricted,universe,multiverse         /srv/user/share/isos/linux/ubuntu/ubuntu-26.04.1-live-server-amd64.iso"
		"ubuntu-26.10   stonking        http://archive.ubuntu.com/ubuntu/   main,restricted,universe,multiverse         /srv/user/share/isos/linux/ubuntu/ubuntu-26.10-live-server-amd64.iso"
		"ubuntu-27.04   tenacious       http://archive.ubuntu.com/ubuntu/   main,restricted,universe,multiverse         /srv/user/share/isos/linux/ubuntu/ubuntu-27.04-live-server-amd64.iso"
	)
	declare       _TGET_DIST=""
	declare       _TGET_VERS=""
	declare       _TGET_SUIT=""
	declare       _TGET_MIRR=""
	declare       _TGET_COMP=""
	declare       _TGET_CDRM=""

	set -f -- "${_PROG_PARM[@]:-}"
	set +f
	while [[ -n "${1:-}" ]]
	do
		__PROC="${1:-}"
		shift
		__OPTN=("${@:-}")
		for I in "${!_DIST_LIST[@]}"
		do
			read -r -a __ARRY < <(echo "${_DIST_LIST[I]}")
			__DIST="${__ARRY[0]:-}"		# distribution
			__SUIT="${__ARRY[1]:-}"		# suite
			__MIRR="${__ARRY[2]:-}"		# mirror
			__COMP="${__ARRY[3]:-}"		# component
			__CDRM="${__ARRY[4]:-}"		# iso file image
			if [[ "${__DIST:-}" ==  "${__PROC}" ]]; then
				_TGET_DIST="${__DIST%%-*}"
				_TGET_VERS="${__DIST#"${_TGET_DIST:?}-"}"
				_TGET_SUIT="${__SUIT:-}"
				_TGET_MIRR="${__MIRR:-}"
				_TGET_COMP="${__COMP:-}"
				if [[ -n "${__CDRM:-}" ]] && [[ -e "${__CDRM}" ]]; then
					_TGET_CDRM="${__CDRM:-}"
				fi
				break
			fi
		done
		set -f -- "${__OPTN[@]}"
		set +f
		if [[ -n "${_TGET_SUIT:-}" ]] && [[ -n "${_TGET_SUIT}" ]]; then
			break
		fi
	done
	unset __PROC __OPTN __DIST __DIST

	if [[ -z "${_TGET_SUIT:-}" ]] || [[ -z "${_TGET_SUIT}" ]]; then
		printf "distribution(code name)\n"
		for I in "${!_DIST_LIST[@]}"
		do
			read -r -a __ARRY < <(echo "${_DIST_LIST[I]}")
			__DIST="${__ARRY[0]:-}"		# distribution
			__SUIT="${__ARRY[1]:-}"		# suite
			__MIRR="${__ARRY[2]:-}"		# mirror
			__COMP="${__ARRY[3]:-}"		# component
			printf "%s(%s)\n" "${__DIST:-}" "${__SUIT:-}"
		done
		exit 1
	fi
	readonly      _TGET_DIST
	readonly      _TGET_VERS
	readonly      _TGET_SUIT
	readonly      _TGET_MIRR
	readonly      _TGET_COMP
	readonly      _TGET_CDRM

	printf "%s(%s:%s)[%s][%s]\n" "${_TGET_DIST:-}" "${_TGET_VERS:-}" "${_TGET_SUIT:-}" "${_TGET_MIRR:-}" "${_TGET_COMP[*]:-}"

	declare -r    _TGET_IMGS="${_TGET_DIRS:?}/${_TGET_DIST:?}${_TGET_VERS:+"-${_TGET_VERS}"}"
	declare -r    _TGET_FILE="${_TGET_IMGS:?}/rootfs.raw"

	# --- create os image -----------------------------------------------------
	declare -a    _TGET_PKGS=()
	declare -r -a _PKGS_ARMR=("apparmor" "apparmor-utils")
	declare -r -a _PKGS_SLNX=("selinux-basics" "selinux-policy-default" "auditd" "rpm")
	declare -r -a _PKGS_COMM=(
		"sudo"
		"acl"
		"firewalld"
		"traceroute"
		"network-manager"
		"bash-completion"
		"build-essential" "wget" "curl" "vim" "bc" "rsync" "eject"
		"tree" "shellcheck" "xxd" "xorriso" "gawk" "jq"
		"git"
		"tasksel"
		"clamav"
		"openssh-server"
		"systemd-resolved"
		"systemd-timesyncd"
		"dnsmasq" "bind9-dnsutils"
		"apache2"
		"samba" "smbclient" "cifs-utils" "libnss-winbind"
		"lvm2"
		"nfs-common" "nfs-kernel-server"
		"nbdkit" "libnbd0" "libnbd-bin" "nbd-client"
		"open-vm-tools" "open-vm-tools-desktop"
	)
	declare -r -a _PKGS_DESK=(
		"task-desktop" "task-gnome-desktop" "task-cinnamon-desktop" "task-laptop"
		"task-japanese" "task-japanese-desktop"
		"adwaita-icon-theme-legacy"
		"fonts-noto" "fonts-noto-cjk" "fonts-noto-cjk-extra" "fonts-noto-extra"
		"fonts-noto-color-emoji" "fonts-noto-mono"
		"fonts-noto-ui-core" "fonts-noto-ui-extra" "fonts-noto-unhinted"
		"gnome-initial-setup" "gnome-packagekit" "gnome-tweaks"
		"gnome-shell-extensions" "gnome-shell-extension-manager"
		"gnome-classic" "gnome-classic-xsession"
		"im-config" "x11-common" "zenity"
		"fcitx5"
		"fcitx5-anthy"
		"fcitx5-mozc" "mozc-utils-gui"
		"libreoffice-l10n-ja" "libreoffice-help-ja"
		"firefox-esr-l10n-ja" "thunderbird" "thunderbird-l10n-ja"
		"chromium" "chromium-sandbox" "chromium-l10n" "chromium-driver" "chromium-shell"
		"rhythmbox" "libavcodec-extra" "pipewire-audio-client-libraries"
		"vlc" "vlc-l10n" "vlc-plugin-pipewire"
		"bluetooth" "bluez" "bluez-firmware" "firmware-realtek" "blueman"
		"printer-driver-escpr"
	)
	declare -r -a _PKGS_UBNT=("ubuntu-server" "ubuntu-server-minimal")
	case "${_TGET_SUIT:-}" in
		"bullseye"  ) _TGET_PKGS=("${_PKGS_ARMR[@]:-} ${_PKGS_COMM[@]:-}");;
		"bookworm"  ) _TGET_PKGS=("${_PKGS_ARMR[@]:-} ${_PKGS_COMM[@]:-}");;
		"trixie"    ) _TGET_PKGS=("${_PKGS_ARMR[@]:-} ${_PKGS_COMM[@]:-}");;
		"forky"     ) _TGET_PKGS=("${_PKGS_SLNX[@]:-} ${_PKGS_COMM[@]:-}");;
		"testing"   ) _TGET_PKGS=("${_PKGS_SLNX[@]:-} ${_PKGS_COMM[@]:-}");;
		"trusty"    ) _TGET_PKGS=("${_PKGS_ARMR[@]:-} ${_PKGS_COMM[@]:-}" "${_PKGS_UBNT[@]:-}");;
		"xenial"    ) _TGET_PKGS=("${_PKGS_ARMR[@]:-} ${_PKGS_COMM[@]:-}" "${_PKGS_UBNT[@]:-}");;
		"bionic"    ) _TGET_PKGS=("${_PKGS_ARMR[@]:-} ${_PKGS_COMM[@]:-}" "${_PKGS_UBNT[@]:-}");;
		"focal"     ) _TGET_PKGS=("${_PKGS_ARMR[@]:-} ${_PKGS_COMM[@]:-}" "${_PKGS_UBNT[@]:-}");;
		"jammy"     ) _TGET_PKGS=("${_PKGS_ARMR[@]:-} ${_PKGS_COMM[@]:-}" "${_PKGS_UBNT[@]:-}");;
		"noble"     ) _TGET_PKGS=("${_PKGS_ARMR[@]:-} ${_PKGS_COMM[@]:-}" "${_PKGS_UBNT[@]:-}");;
		"questing"  ) _TGET_PKGS=("${_PKGS_ARMR[@]:-} ${_PKGS_COMM[@]:-}" "${_PKGS_UBNT[@]:-}");;
		"resolute"  ) _TGET_PKGS=("${_PKGS_ARMR[@]:-} ${_PKGS_COMM[@]:-}" "${_PKGS_UBNT[@]:-}");;
		"stonking"  ) _TGET_PKGS=("${_PKGS_ARMR[@]:-} ${_PKGS_COMM[@]:-}" "${_PKGS_UBNT[@]:-}");;
		"tenacious" ) _TGET_PKGS=("${_PKGS_SLNX[@]:-} ${_PKGS_COMM[@]:-}" "${_PKGS_UBNT[@]:-}");;
		*           ) exit 1;;
	esac
	readonly      _TGET_PKGS
	if [[ -z "${_TGET_PKGS:-}" ]]; then
		printf "error: %s\n" "${_TGET_DIST}"
		exit 1
	fi
	mkdir -p "${_TGET_IMGS:?}"

function fnMkosi() {
	declare -r    __MKOS="${_DIRS_MKOS:?}"										# --directory
	declare -r    __FRCE="yes"													# --force
	declare -r    __WIPE="yes"													# --wipe-build-dir
	declare -r    __DIST="${_TGET_DIST:?}"										# --distribution, --tools-tree-distribution
	declare -r    __RELS="${_TGET_SUIT:-"${_TGET_VERS:?}"}"						# --release, --tools-tree-release
	declare -r    __ARCH="x86-64"												# --architecture
	declare -r    __RCHK=""														# --repository-key-check
	declare -r    __RKEY=""														# --repository-key-fetch
	declare -r    __REPO=""														# --repositories
	declare -r    __FMAT="disk"													# --format
	declare -r    __OUTP=""														# --output
	declare -r    __COMP=""														# --compress-output
	declare -r    __OUTD="${_TGET_IMGS:?}"										# --output-directory
	declare -r    __PKGS=""														# --package
	declare -r    __RECM=""														# --with-recommends
	declare -r    __BOOT="yes"													# --bootable
	declare -r    __BLDR="grub"													# --bootloader
	declare -r    __BIOS="grub"													# --bios-bootloader
	declare -r    __TOOL=""														# --tools-tree
	declare -r    __WRKD=""														# --workspace-directory
	declare -r    __CACH=""														# --package-cache-dir
	declare -r    __BSRC=""														# --build-sources
	declare -r    __NWRK=""														# --with-network
	declare -r    __EDTN="server"												# --environment=EDITION
	declare -r    __LANG=""														# --locale, --locale-messages
	declare -r    __KMAP=""														# --keymap
	declare -r    __TZON=""														# --timezone
	declare -r    __HOST=""														# --hostname
	declare -r    __RTPW=""														# --root-password
	declare -r    __KRNL="console=ttyS0,115200 console=tty0"					# --kernel-command-line
	declare -r -a __OPTN=(
		--force
		${__MKOS:+--directory="${__MKOS}"}
		${__FRCE:+--force}
		${__WIPE:+--wipe-build-dir}
		${__DIST:+--distribution="${__DIST}"}
		${__RELS:+--release="${__RELS}"}
		${__ARCH:+--architecture="${__ARCH//_/-}"}
		${__RCHK:+--repository-key-check="${__RCHK}"}
		${__RKEY:+--repository-key-fetch="${__RKEY}"}
		${__REPO:+--repositories="${__REPO}"}
		${__FMAT:+--format="${__FMAT}"}
		${__OUTP:+--output="${__OUTP}"}
		${__COMP:+--compress-output="${__COMP}"}
		${__OUTD:+--output-directory="${__OUTD}"}
		${__PKGS:+--package="${__PKGS}"}
		${__RECM:+--with-recommends="${__RECM}"}
		${__BOOT:+--bootable="${__BOOT}"}
		${__BLDR:+--bootloader="${__BLDR}"}
		${__BIOS:+--bios-bootloader="${__BIOS}"}
		${__TOOL:+--tools-tree="${__TOOL}"}
		${__WRKD:+--workspace-directory="${__WRKD}"}
		${__CACH:+--package-cache-dir="${__CACH}"}
		${__BSRC:+--build-sources="${__BSRC}"}
		${__NWRK:+--with-network="${__NWRK}"}
		${__EDTN:+--environment=EDITION="${__EDTN}"}
		${__LANG:+--locale="${__LANG}"}
		${__LANG:+--locale-messages="${__LANG}"}
		${__KMAP:+--keymap="${__KMAP}"}
		${__TZON:+--timezone="${__TZON}"}
		${__HOST:+--hostname="${__HOST}"}
		${__RTPW:+--root-password="${__RTPW}"}
		${__KRNL:+--kernel-command-line="${__KRNL}"}
		--wipe-build-dir
		build
	)
	if ! /usr/local/bin/mkosi "${__OPTN[@]}"; then
		_RETN_CODE="${?:-}"
		printf "%s %s\n" "mkosi" "${__OPTN[*]}"
		exit "${_RETN_CODE:-}"
	fi
}

function fnMkdisk() {
	truncate --size=20G "${_TGET_FILE:?}"
	if false; then
		__LOOP="$(losetup --find --show "${_TGET_FILE}")"
		partprobe "${__LOOP:?}"
		sfdisk --force --wipe always "${__LOOP}" <<- _EOT_
			,100MiB,U
			,,L
_EOT_
		partprobe "${__LOOP}"
		mkfs.vfat -F 32 "${__LOOP}"p1
		mkfs.ext4 -F "${__LOOP}"p2
		partprobe "${__LOOP:?}"
		sleep 1
		__UUID="$(lsblk --noheadings --output=UUID "${__LOOP}"p2)"

		losetup --detach "${__LOOP}" || true
	fi
	unset __UUID, __LOOP
}

function fnQemu() {
	# ctrl + a x
	declare -r -a __OPTN=(
		-machine "pc"
		-m "size=2G"
		-boot "menu=on"
		${_TGET_CDRM:+-cdrom "${_TGET_CDRM}"}
		-device "nvme,id=nvme-ctrl-0,serial=deadbeef"
		${_TGET_FILE:+-drive "file=${_TGET_FILE},format=raw,if=none,id=nvm-1"}
		-device "nvme-ns,drive=nvm-1"
		-audiodev "alsa,id=snd0"
		-device "ich9-intel-hda"
		-device "hda-output,audiodev=snd0"
		-nic "bridge"
		-vga "std"
		-full-screen
		-display "curses,charset=CP932"
		-k "ja"
		-monitor "stdio"
		-vnc ":0"
	)
	if ! qemu-system-x86_64 "${__OPTN[@]:-}"; then
		_RETN_CODE="${?:-}"
		printf "%s %s\n" "qemu-system-x86_64" "${__OPTN[*]}"
		exit "${_RETN_CODE:-}"
	fi
	echo -e "\x12\x1bc"
}

function fnMmdebstrap() {
	rm -f "${_TGET_FILE:?}"
	mmdebstrap \
		${_TGET_COMP:+"--components=${_TGET_COMP}"} \
		--variant=standard \
		--mode=sudo \
		--aptopt='Apt::Install-Recommends "true"' \
		${_TGET_PKGS:+"--include=${_TGET_PKGS}"} \
		${_TGET_ARCH:+"--architectures=${_TGET_ARCH}"} \
		${_CSTM_HOOK:+"--customize-hook=${_CSTM_HOOK}"} \
		"${_TGET_SUIT:?}" \
		"${_TGET_FILE:?}" \
		"${_TGET_MIRR:?}"
}

function fnTest() {
	mkdir -p "${_TGET_DIRS:?}"/var/admin/autoinst
	scp master@192.168.1.11:/srv/user/share/conf/script/* "${_TGET_DIRS:?}"/var/admin/autoinst

	mount --bind /run/  "${_TGET_DIRS:?}"/run/
	mount --bind /proc/ "${_TGET_DIRS:?}"/proc/
	mount --bind /sys/  "${_TGET_DIRS:?}"/sys/
	mount --bind /dev/  "${_TGET_DIRS:?}"/dev/

	chroot "${_TGET_DIRS:?}" || true

	for _MNTP in "${_TGET_DIRS:?}"/{dev,sys,proc,run}/
	do
		umount    "${_MNTP:?}" || \
		umount -f "${_MNTP:?}" || \
		umount -l "${_MNTP:?}"
	done

	mount | grep "${_TGET_DIRS}"

#	rm -rf ${_TGET_DIRS:?}
}

	fnMkdisk
	#fnMkosi
	fnQemu
	if false; then
		fnMmdebstrap
		fnTest
	fi

	exit 0