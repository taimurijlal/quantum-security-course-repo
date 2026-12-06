#!/usr/bin/env bash
# Usage: start-ssh.sh <pq|legacy>
set -euo pipefail
ssh-keygen -A >/dev/null
install -d -m 700 -o student -g student /home/student/.ssh
install -m 600 -o student -g student /lab-certs/id_ed25519_lab.pub /home/student/.ssh/authorized_keys
exec /usr/sbin/sshd -D -e -f "/etc/ssh/sshd_config_$1"
