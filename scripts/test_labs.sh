#!/usr/bin/env bash
# Runs every command-line lab (5-11) end to end inside the toolbox and checks
# that the key strings appear in the output.
#
# Usage (from the repository root):
#   scripts/test_labs.sh            # starts the environment if needed, runs the tests
#   KEEP_RUNNING=0 scripts/test_labs.sh   # also stops the environment afterwards
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
COMPOSE=(docker compose -f "$ROOT/environment/docker-compose.yml")

echo "== Starting lab environment"
"${COMPOSE[@]}" up -d --build --wait --wait-timeout 300 \
  tls-pq tls-legacy tls-good ssh-pq ssh-legacy toolbox

# The toolbox copies the lab SSH key when it starts; give it a moment.
for _ in $(seq 1 30); do
  if "${COMPOSE[@]}" exec -T toolbox test -f /home/student/lab-keys/id_ed25519_lab; then break; fi
  sleep 1
done

echo "== Running labs inside the toolbox"
"${COMPOSE[@]}" exec -T toolbox bash -s <<'INNER'
set -uo pipefail
PASS=0; FAIL=0
check() { # check "description" "needle" "haystack"
  if grep -qF -- "$2" <<<"$3"; then echo "  PASS  $1"; PASS=$((PASS+1));
  else echo "  FAIL  $1  (expected: $2)"; FAIL=$((FAIL+1)); fi
}
W=$(mktemp -d /tmp/labtest.XXXX)   # not ~/work: on CI the bind-mounted folder belongs to another user
trap 'rm -rf "$W"' EXIT

echo "-- verify.sh"
out=$(verify.sh 2>&1); check "verify.sh passes" "ALL CHECKS PASSED" "$out"

echo "-- Lab 2 part A: post-quantum TLS"
cd "$W"
out=$(openssl s_client -connect tls-pq:443 -CAfile /lab-certs/lab-roots.crt </dev/null 2>&1)
check "tls-pq peer signature mldsa65" "Peer signature type: mldsa65" "$out"
check "tls-pq negotiates X25519MLKEM768" "Negotiated TLS1.3 group: X25519MLKEM768" "$out"
check "tls-pq verifies" "Verify return code: 0 (ok)" "$out"
out=$(openssl s_client -connect tls-legacy:443 -CAfile /lab-certs/lab-roots.crt </dev/null 2>&1)
check "legacy uses classical X25519" "Peer Temp Key: X25519" "$out"
check "legacy signature ecdsa_secp256r1_sha256" "Peer signature type: ecdsa_secp256r1_sha256" "$out"
out=$(openssl s_client -connect tls-pq:443 -groups X25519MLKEM768 -CAfile /lab-certs/lab-roots.crt -trace </dev/null 2>/dev/null | grep -A2 "extension_type=key_share")
check "client key share 1216 bytes" "len=1216" "$out"
out=$(openssl s_client -connect tls-legacy:443 -groups X25519 -trace </dev/null 2>/dev/null | grep -A2 "extension_type=key_share")
check "classical key share 32 bytes" "len=32" "$out"

echo "-- Lab 2 part B: SSH"
out=$(ssh -Q kex | grep -iE "mlkem|sntrup"); check "client offers mlkem768x25519-sha256" "mlkem768x25519-sha256" "$out"
out=$(ssh -v student@ssh-pq exit </dev/null 2>&1 | grep "kex: algorithm"); check "ssh-pq negotiates mlkem768x25519-sha256" "kex: algorithm: mlkem768x25519-sha256" "$out"
out=$(ssh -v student@ssh-legacy exit </dev/null 2>&1 | grep -iE "kex: algorithm|post-quantum")
check "ssh-legacy negotiates curve25519-sha256" "kex: algorithm: curve25519-sha256" "$out"
check "client warns about non-PQ kex" "not using a post-quantum key exchange" "$out"

echo "-- Lab 4: find P-256 CA certificates"
for t in tls-legacy tls-good; do
  mkdir -p "$W/lab04/$t" && cd "$W/lab04/$t"
  openssl s_client -connect $t:443 -showcerts </dev/null > chain.txt 2>/dev/null
  csplit -s -z -f cert- chain.txt '/BEGIN CERTIFICATE/' '{*}'
  loop=$(for c in cert-*; do openssl x509 -in "$c" -noout -subject -text 2>/dev/null | grep -E "subject=|Public Key Algorithm|NIST CURVE"; done)
  summary=$(grep -E " s:| a:PKEY" chain.txt)
  root=$(grep " i:" chain.txt | tail -1)
  if [ $t = tls-legacy ]; then
    check "tls-legacy intermediate is P-256" "NIST CURVE: P-256" "$(grep -A2 'Intermediate' <<<"$loop")"
    check "tls-legacy a:PKEY prime256v1 on CA" "a:PKEY: EC, (prime256v1)" "$(sed -n '3,4p' <<<"$summary")"
  else
    check "tls-good intermediate is P-384" "NIST CURVE: P-384" "$loop"
    check "tls-good a:PKEY secp384r1" "(secp384r1)" "$summary"
  fi
  check "$t root name found" "Lab P-384 Root CA" "$root"
done
out=$(openssl x509 -in /lab-certs/p384-root.crt -noout -subject -text | grep -E "NIST CURVE")
check "lab root is P-384" "NIST CURVE: P-384" "$out"

echo "-- Lab 5: mini crypto inventory"
out=$(testssl --quiet --color 0 -f tls-pq:443 2>&1); check "testssl: tls-pq offers X25519MLKEM768" "KEMs offered                 X25519MLKEM768" "$out"
out=$(testssl --quiet --color 0 -f tls-legacy:443 2>&1)
check "testssl: tls-legacy curves listed" "Elliptic curves offered:     prime256v1 secp384r1 X25519" "$out"
if grep -q "KEMs offered" <<<"$out"; then echo "  FAIL  tls-legacy should offer no KEMs"; FAIL=$((FAIL+1)); else echo "  PASS  tls-legacy offers no KEMs"; PASS=$((PASS+1)); fi
out=$(nmap -Pn -p 22,443 tls-pq ssh-pq 2>&1); check "nmap sees 443 open" "443/tcp open" "$out"

echo "== Bonus labs"
echo "-- Lab B2: post-quantum key and certificate"
mkdir -p "$W/labB2" && cd "$W/labB2"
out=$(openssl list -signature-algorithms | grep -i ml-dsa); check "ML-DSA-65 listed" "ML-DSA-65" "$out"
openssl genpkey -algorithm ML-DSA-65 -out pq.key
openssl req -x509 -new -key pq.key -subj "/CN=pq-test" -days 30 -out pq.crt
openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out ec.key
openssl req -x509 -new -key ec.key -subj "/CN=ec-test" -days 30 -out ec.crt
out=$(openssl x509 -in pq.crt -noout -text | head -30); check "certificate signed with ML-DSA-65" "Signature Algorithm: ML-DSA-65" "$out"
out=$(openssl pkey -in pq.key -pubout -outform DER | wc -c); check "ML-DSA-65 public key is 1974 bytes (SPKI)" "1974" "$out"
echo "hello quantum" > message.txt
openssl pkeyutl -sign -rawin -inkey pq.key -in message.txt -out message.pq.sig
out=$(wc -c < message.pq.sig); check "ML-DSA-65 signature is 3309 bytes" "3309" "$out"

echo "-- Lab B3: ML-KEM in code"
out=$(python3 ~/bonus/B3-ml-kem-in-code/mlkem_wrap.py 2>&1)
check "ML-KEM-768 public key 1184 bytes" "public key bytes: 1184" "$out"
check "ciphertext 1088 bytes" "ciphertext bytes:        1088" "$out"
check "secrets match" "Secrets match:               True" "$out"
check "data key recovered" "Data key recovered:          True" "$out"

echo "-- Lab B4: find hard-coded crypto"
cd ~/bonus/B4-find-hardcoded-crypto
n=$(semgrep scan --metrics=off --disable-version-check --config quantum-vulnerable-crypto.yml sample-app --json 2>/dev/null \
    | python3 -c 'import json,sys; print(len(json.load(sys.stdin)["results"]))')
check "semgrep finds 12 findings" "12" "$n"
out=$(grep -rliE "rsa|ecdsa|ecdh|secp256r1|prime256v1|diffiehellman" sample-app | sort | tr '\n' ' ')
check "grep finds 4 files" "sample-app/config/tls.conf sample-app/src/Signer.java sample-app/src/keyexchange.js sample-app/src/tokens.py" "$out"

echo
echo "== Result: $PASS passed, $FAIL failed"
[ "$FAIL" -eq 0 ]
INNER
status=$?

if [ "${KEEP_RUNNING:-1}" = "0" ]; then "${COMPOSE[@]}" down -v; fi
exit $status
