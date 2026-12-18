#!/bin/sh
# Online logical export. The updater separately requires stopped-writer restore proof.
set -eu
if [ "$(id -u)" != 0 ]; then echo 'Reviewed root task required.' >&2; exit 1; fi
exec /usr/bin/python3 /usr/local/libexec/ampersight-updater/ampersight-backup.py
