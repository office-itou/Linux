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
	declare -r    _TGET_DIRS="/target"
	declare -r    _TGET_ARCH="amd64"
	declare -r    _CSTM_HOOK=""
	declare -r -a _DIST_LIST=(
		"debian-11.0    oldoldstable"
		"debian-12.0    oldstable"
		"debian-13.0    stable"
		"debian-testing testing"
		"ubuntu-14.04   trusty"
		"ubuntu-16.04   xenial"
		"ubuntu-18.04   bionic"
		"ubuntu-20.04   focal"
		"ubuntu-22.04   jammy"
		"ubuntu-24.04   noble"
		"ubuntu-25.10   questing"
		"ubuntu-26.04   resolute"
		"ubuntu-26.10   stonking"
		"ubuntu-27.04   tenacious"
	)

	declare       _TGET_DIST=""
	declare       _TGET_SUIT=""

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
			if [[ "${__DIST:-}" ==  "${__PROC}" ]]; then
				_TGET_DIST="${__DIST%%-*}"
				_TGET_SUIT="${__SUIT:-}"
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
			printf "%s(%s)\n" "${__DIST:-}" "${__SUIT:-}"
		done
		exit 1
	fi
	readonly      _TGET_DIST
	readonly      _TGET_SUIT
	declare -r    _TGET_FILE="${_TGET_DIRS:?}/${_TGET_DIST:?}.ext4"

	# --- create os image -----------------------------------------------------
	if [[ ! -d "${_TGET_DIRS:?}"/. ]]; then
		if [[ "${_TGET_DIST:-}" == "debian" ]]; then
			declare -r    _TGET_COMP="main contrib non-free non-free-firmware"
			declare -r    _TGET_MIRR="http://deb.debian.org/debian/"
			declare -r    _TGET_PKGS="
				apparmor
				apparmor-utils
				sudo
				firewalld
				traceroute
				network-manager
				bash-completion
				build-essential
				wget
				curl
				vim
				bc
				rsync
				eject
				tree
				shellcheck
				xxd
				xorriso
				gawk
				jq
				git
				clamav
				openssh-server
				systemd-resolved
				systemd-timesyncd
				dnsmasq
				bind9-dnsutils
				apache2
				samba
				smbclient
				cifs-utils
				libnss-winbind
				lvm2
				nfs-common
				nfs-kernel-server
				nbdkit
				libnbd0
				libnbd-bin
				nbd-client
				open-vm-tools
				open-vm-tools-desktop
			"
		elif [[ "${_TGET_DIST:-}" == "ubuntu" ]]; then
			declare -r    _TGET_COMP="main restricted universe multiverse"
			declare -r    _TGET_MIRR="http://archive.ubuntu.com/ubuntu/"
			declare -r    _TGET_PKGS="
				apparmor
				apparmor-utils
				sudo
				firewalld
				traceroute
				network-manager
				bash-completion
				build-essential
				wget
				curl
				vim
				bc
				rsync
				eject
				tree
				shellcheck
				xxd
				xorriso
				gawk
				jq
				git
				tasksel
				clamav
				openssh-server
				systemd-resolved
				systemd-timesyncd
				dnsmasq
				bind9-dnsutils
				apache2
				samba
				smbclient
				cifs-utils
				libnss-winbind
				lvm2
				nfs-common
				nfs-kernel-server
				nbdkit
				libnbd0
				libnbd-bin
				nbd-client
				open-vm-tools
				open-vm-tools-desktop
				ubuntu-server
				ubuntu-server-minimal
			"
		else
			printf "error: %s\n" "${_TGET_DIST}"
			exit 1
		fi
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
			${_TGET_MIRR:-}
	fi

	# --- test block ----------------------------------------------------------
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

	exit 0