# Lab B2 – Generate a post-quantum key and certificate

> Last verified: 6 December 2026 · Tested with OpenSSL 3.5.10 in the lab toolbox

> ⚠️ This lab creates test keys on your own machine only. See [SAFETY.md](../../SAFETY.md).

## Track and time

Bonus (optional) · command line · 15 minutes

## Goal

Create an **ML-DSA-65** (post-quantum) key and certificate next to a classic **ECDSA P-256** one. Then compare their sizes.

## Why this matters

ML-DSA (FIPS 204) is NIST's main post-quantum signature standard. It's secure against quantum attacks but much **bigger** than ECDSA. That affects certificate chains, handshake sizes, embedded devices and smart cards. Seeing the numbers yourself helps you ask vendors the right questions. This lab links to the course module *NIST PQC Standards*.

## Before you start

```bash
cd environment
docker compose exec toolbox bash
mkdir -p ~/work/labB2 && cd ~/work/labB2
```

In Lab 2 the `tls-pq` server used an ML-DSA-65 certificate. Here you make one yourself and compare it with a classical one.

## Steps

1. Check that your OpenSSL knows ML-DSA:
   ```bash
   openssl list -signature-algorithms | grep -i ml-dsa
   ```
2. Create an ML-DSA-65 private key:
   ```bash
   openssl genpkey -algorithm ML-DSA-65 -out pq.key
   ```
3. Create a self-signed ML-DSA certificate, valid for 30 days:
   ```bash
   openssl req -x509 -new -key pq.key -subj "/CN=pq-test" -days 30 -out pq.crt
   ```
4. Create a classic ECDSA P-256 key and certificate for comparison:
   ```bash
   openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out ec.key
   openssl req -x509 -new -key ec.key -subj "/CN=ec-test" -days 30 -out ec.crt
   ```
5. Compare the certificate file sizes:
   ```bash
   ls -l *.crt
   ```
6. Look inside the post-quantum certificate:
   ```bash
   openssl x509 -in pq.crt -noout -text | head -30
   ```
7. Compare the **public key** sizes. This prints the public key in its standard binary form and counts the bytes:
   ```bash
   for k in pq ec; do printf "%s public key: " $k; openssl pkey -in $k.key -pubout -outform DER | wc -c; done
   ```
8. Compare **signature** sizes by signing a small message with each key:
   ```bash
   echo "hello quantum" > message.txt
   openssl pkeyutl -sign -rawin -inkey pq.key -in message.txt -out message.pq.sig
   openssl dgst -sha256 -sign ec.key -out message.ec.sig message.txt
   wc -c message.pq.sig message.ec.sig
   ```

## Expected output

Captured in the lab toolbox on 6 December 2026 (OpenSSL 3.5.10). Serial numbers, dates and key bytes will differ for you.

**Step 1:**
```
  { 2.16.840.1.101.3.4.3.17, id-ml-dsa-44, ML-DSA-44, MLDSA44 } @ default
  { 2.16.840.1.101.3.4.3.18, id-ml-dsa-65, ML-DSA-65, MLDSA65 } @ default
  { 2.16.840.1.101.3.4.3.19, id-ml-dsa-87, ML-DSA-87, MLDSA87 } @ default
```

**Step 5:**
```
-rw-r--r-- 1 student student  574 Dec  6 13:59 ec.crt
-rw-r--r-- 1 student student 7513 Dec  6 13:59 pq.crt
```

**Step 6 (first lines):**
```
Certificate:
    Data:
        Version: 3 (0x2)
        Serial Number:
            7e:c7:db:58:5c:73:42:de:1c:1c:cb:f5:dd:bf:c0:c3:b4:c8:57:ec
        Signature Algorithm: ML-DSA-65
        Issuer: CN=pq-test
        Validity
            Not Before: Dec  6 13:59:58 2026 GMT
            Not After : Jan  5 13:59:58 2027 GMT
        Subject: CN=pq-test
        Subject Public Key Info:
            Public Key Algorithm: ML-DSA-65
                ML-DSA-65 Public-Key:
                pub:
                    61:78:0d:6e:2b:75:d8:bf:7b:88:ad:35:f7:fe:b8:
                    ... (about 130 more lines of key bytes)
```

**Step 7:**
```
pq public key: 1974
ec public key: 91
```

**Step 8:**
```
3309 message.pq.sig
  70 message.ec.sig
3379 total
```

## What it means

| | ECDSA P-256 | ML-DSA-65 | Roughly |
|---|---|---|---|
| Raw public key | 64 bytes (65 with the `04` prefix) | **1,952 bytes** | 30× bigger |
| Public key as stored (step 7) | 91 bytes | 1,974 bytes | (includes a 22–26 byte header) |
| Signature (step 8) | about 64–72 bytes (70 here; it varies) | **3,309 bytes**, always | 45–50× bigger |
| Self-signed certificate, PEM (step 5) | 574 bytes | 7,513 bytes | 13× bigger |

- A certificate chain carries several public keys and signatures, so post-quantum chains get big. That's one reason the industry is working on smaller designs such as Merkle Tree Certificates.
- **CNSA 2.0 note:** for US National Security Systems, new purchases from **1 January 2027** must use CNSA 2.0 algorithms, which means **ML-DSA-87** for signatures and **ML-KEM-1024** for key establishment. ML-DSA-65 and ML-KEM-768 (used in this lab and in most browsers) are **not enough** for CNSA 2.0. Try `openssl genpkey -algorithm ML-DSA-87 -out pq87.key` and compare the size.

## Troubleshooting

| Problem | Fix |
|---|---|
| `Algorithm ML-DSA-65 not found` | Your OpenSSL is older than 3.5. Use the lab toolbox (`verify.sh` checks this). |
| `pkeyutl: … -rawin` error | ML-DSA signs the message itself, not a hash. Keep `-rawin` and don't add `-digest`. |
| Signature size for ECDSA is 71 or 72 | Normal. ECDSA signatures vary by a few bytes. |

## For your capstone

Note in your **Crypto inventory** which systems sign things (code, firmware, documents, certificates). Those are the ones where ML-DSA's size matters most. Add "supports ML-DSA (and ML-DSA-87 if CNSA 2.0 applies)?" to your vendor questions.
