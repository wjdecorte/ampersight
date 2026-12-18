#!/bin/sh
# App-only deployment must use the sealed NAS worker, including on-demand mode.
set -eu
if [ "$(id -u)" != 0 ]; then
  echo 'Run through the reviewed root DSM task. Do not use a plain Compose update.' >&2
  exit 1
fi
exec /usr/local/sbin/nas-app-update ampersight
