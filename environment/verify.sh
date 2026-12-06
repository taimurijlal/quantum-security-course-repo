#!/usr/bin/env bash
# Prints tool versions and fails if OpenSSL < 3.5 or OpenSSH < 10.0.
set -u
fail=0

ver_ge() { # ver_ge "have" "need" -> true if have >= need
  [ "$(printf '%s\n%s\n' "$2" "$1" | sort -V | head -n1)" = "$2" ]
}

ossl=$(openssl version | awk '{print $2}')
ssh_v=$(ssh -V 2>&1 | sed -E 's/^OpenSSH_([0-9]+\.[0-9]+).*/\1/')

echo "== Lab toolbox versions =="
echo "OpenSSL:   $(openssl version)"
echo "OpenSSH:   $(ssh -V 2>&1)"
echo "nmap:      $(nmap --version | head -n1)"
echo "testssl:   $(testssl --version 2>/dev/null | grep -m1 -oE 'testssl.sh(\.)? +version [^ ]+|[0-9]+\.[0-9]+\.[0-9]+' | head -n1)"
echo "csplit:    $(csplit --version | head -n1)"
echo "python3:   $(python3 --version)"
echo "cryptography: $(python3 -c 'import cryptography; print(cryptography.__version__)' 2>/dev/null || echo missing)"
echo "semgrep:   $(semgrep --version 2>/dev/null || echo missing)"
echo

if ver_ge "$ossl" "3.5.0"; then echo "PASS  OpenSSL $ossl >= 3.5"; else echo "FAIL  OpenSSL $ossl < 3.5"; fail=1; fi
if ver_ge "$ssh_v" "10.0"; then echo "PASS  OpenSSH $ssh_v >= 10.0"; else echo "FAIL  OpenSSH $ssh_v < 10.0"; fail=1; fi
if openssl list -kem-algorithms 2>/dev/null | grep -qi 'ML-KEM-768'; then echo "PASS  OpenSSL offers ML-KEM-768"; else echo "FAIL  ML-KEM-768 missing"; fail=1; fi
if openssl list -signature-algorithms 2>/dev/null | grep -qi 'ML-DSA-65'; then echo "PASS  OpenSSL offers ML-DSA-65"; else echo "FAIL  ML-DSA-65 missing"; fail=1; fi
if ssh -Q kex | grep -q '^mlkem768x25519-sha256$'; then echo "PASS  OpenSSH offers mlkem768x25519-sha256"; else echo "FAIL  mlkem768x25519-sha256 missing"; fail=1; fi

echo
if [ "$fail" -eq 0 ]; then echo "verify.sh: ALL CHECKS PASSED"; else echo "verify.sh: SOME CHECKS FAILED"; fi
exit "$fail"
