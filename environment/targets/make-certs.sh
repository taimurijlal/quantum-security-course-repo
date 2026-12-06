#!/usr/bin/env bash
# Generates every certificate and key used by the practice targets.
#
#   TEST ONLY. These are throwaway lab CAs and keys, created fresh in a Docker
#   volume each time the lab environment starts. They are never committed to git
#   and must never be trusted outside these containers.
#
#   Chain for tls-legacy  (the "affected" example):  p384-root -> p256-intermediate -> tls-legacy leaf (P-256)
#   Chain for tls-good    (the "not affected" one):   p384-root -> p384-intermediate -> tls-good leaf (P-256)
#   Chain for tls-pq      (post-quantum):             mldsa65-root -> tls-pq leaf (ML-DSA-65)
set -euo pipefail
OUT=${1:-/lab-certs}
mkdir -p "$OUT"
cd "$OUT"
if [ -f .done ]; then echo "make-certs: certificates already exist in $OUT"; exit 0; fi

ORG="/O=Quantum Security Labs TEST ONLY"
DAYS=825

ext_ca='basicConstraints=critical,CA:TRUE,pathlen:0
keyUsage=critical,keyCertSign,cRLSign
subjectKeyIdentifier=hash
authorityKeyIdentifier=keyid'
ext_root='basicConstraints=critical,CA:TRUE
keyUsage=critical,keyCertSign,cRLSign
subjectKeyIdentifier=hash'
ext_leaf() { printf 'basicConstraints=critical,CA:FALSE\nkeyUsage=critical,digitalSignature\nextendedKeyUsage=serverAuth\nsubjectAltName=DNS:%s,DNS:localhost\nauthorityKeyIdentifier=keyid\n' "$1"; }

ec_key() { openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:"$2" -out "$1.key"; }
sign() { # name issuer days extfile subject
  openssl req -new -key "$1.key" -subj "$5" -out "$1.csr"
  openssl x509 -req -in "$1.csr" -CA "$2.crt" -CAkey "$2.key" -CAcreateserial \
    -days "$3" -extfile "$4" -out "$1.crt"
  rm -f "$1.csr"
}

# --- classical CAs
ec_key p384-root P-384
printf '%s\n' "$ext_root" > root.ext
openssl req -x509 -new -key p384-root.key -subj "/CN=Lab P-384 Root CA (TEST ONLY)$ORG" \
  -days $DAYS -addext "basicConstraints=critical,CA:TRUE" -addext "keyUsage=critical,keyCertSign,cRLSign" \
  -out p384-root.crt

printf '%s\n' "$ext_ca" > ca.ext
ec_key p256-intermediate P-256
sign p256-intermediate p384-root $DAYS ca.ext "/CN=Lab P-256 Intermediate CA (TEST ONLY)$ORG"
ec_key p384-intermediate P-384
sign p384-intermediate p384-root $DAYS ca.ext "/CN=Lab P-384 Intermediate CA (TEST ONLY)$ORG"

# --- tls-legacy leaf (issued by the P-256 intermediate)
ec_key tls-legacy P-256
ext_leaf tls-legacy > leaf-legacy.ext
sign tls-legacy p256-intermediate 90 leaf-legacy.ext "/CN=tls-legacy$ORG"
cat tls-legacy.crt p256-intermediate.crt > tls-legacy-chain.crt

# --- tls-good leaf (issued by the P-384 intermediate)
ec_key tls-good P-256
ext_leaf tls-good > leaf-good.ext
sign tls-good p384-intermediate 90 leaf-good.ext "/CN=tls-good$ORG"
cat tls-good.crt p384-intermediate.crt > tls-good-chain.crt

# --- post-quantum: ML-DSA-65 root and leaf
openssl genpkey -algorithm ML-DSA-65 -out mldsa65-root.key
openssl req -x509 -new -key mldsa65-root.key -subj "/CN=Lab ML-DSA-65 Root CA (TEST ONLY)$ORG" \
  -days $DAYS -addext "basicConstraints=critical,CA:TRUE" -addext "keyUsage=critical,keyCertSign,cRLSign" \
  -out mldsa65-root.crt
openssl genpkey -algorithm ML-DSA-65 -out tls-pq.key
ext_leaf tls-pq > leaf-pq.ext
sign tls-pq mldsa65-root 90 leaf-pq.ext "/CN=tls-pq$ORG"

# --- one bundle the toolbox can trust for all practice targets
cat p384-root.crt mldsa65-root.crt > lab-roots.crt

# --- SSH key for the lab user (TEST ONLY)
ssh-keygen -q -t ed25519 -N '' -C 'lab-only key (TEST ONLY)' -f id_ed25519_lab

rm -f ./*.ext ./*.srl
chmod 644 ./*.crt id_ed25519_lab.pub
chmod 640 ./*.key
chmod 600 id_ed25519_lab
chown 1000:1000 id_ed25519_lab id_ed25519_lab.pub
touch .done
echo "make-certs: wrote $(ls | wc -l) files to $OUT (TEST ONLY)"
