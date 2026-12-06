#!/usr/bin/env bash
# Usage: start-tls.sh <tls-pq|tls-legacy|tls-good>
set -euo pipefail
C=/lab-certs
case "$1" in
  tls-pq)     exec openssl s_server -accept 443 -www -cert $C/tls-pq.crt -key $C/tls-pq.key \
                -groups X25519MLKEM768:X25519 ;;
  tls-legacy) exec openssl s_server -accept 443 -www -cert $C/tls-legacy.crt -key $C/tls-legacy.key \
                -cert_chain $C/p256-intermediate.crt -groups X25519:P-256:P-384 ;;
  tls-good)   exec openssl s_server -accept 443 -www -cert $C/tls-good.crt -key $C/tls-good.key \
                -cert_chain $C/p384-intermediate.crt -groups X25519:P-256:P-384 ;;
  *) echo "unknown target $1" >&2; exit 1 ;;
esac
