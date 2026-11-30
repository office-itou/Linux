#!/bin/bash

find . -type f | while read -r P
do
    P1="$(realpath "$P")"
    P2="${P1#"${PWD}"}"
    echo "*** ${P2} ***"
    diff "${P1}" "${P2}"
done
