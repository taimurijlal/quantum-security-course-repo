# Lab 4 – Find P-256 CA certificates

> Last verified: 6 December 2026 · Tested with OpenSSL 3.5.10 and GNU coreutils 9.7 (csplit) in the lab toolbox

> ⚠️ **Only test systems you own or are authorised to test.** Read [SAFETY.md](../../SAFETY.md) first.

## Track and time

Track 2 (command line) · 15 minutes

## Goal

Find out whether a website's certificate chain contains a **CA certificate with an ECDSA P-256 key**. Practise on two lab servers, one affected and one not, and then (optionally) on a site you own.

## Why this matters

From **15 March 2027**, Chrome and Edge will block certificates whose chain includes **any CA certificate with an ECDSA P-256 key**: the intermediate **or** the root. The site's own (leaf) key isn't checked yet. Chrome recommends P-384 or RSA-3072+ for CA keys. A site with an affected chain will show a full-page warning, so this is an outage risk with a fixed date. This lab links to the course module *The Week Everything Accelerated → Deadlines Hitting In 2027*.

## Before you start

1. Start the lab environment ([SETUP.md](../../SETUP.md)), then open the toolbox:
   ```bash
   cd environment
   docker compose exec toolbox bash
   ```
2. You'll use two practice servers:
   - **`tls-legacy`**: its intermediate CA uses **P-256**. This is the *affected* example.
   - **`tls-good`**: its CAs use **P-384**. This is the *not affected* example.

### Words used in this lab

- **Certificate chain**: the site's certificate (the **leaf**), plus one or more **intermediate CA** certificates, leading up to a **root CA** that your browser already trusts.
- **P-256 / prime256v1 / secp256r1**: three names for the same elliptic curve. **P-384 / secp384r1** is the larger curve Chrome recommends.

## Steps

1. Make a folder and download the chain from the affected server. Replace `HOST` with `tls-legacy`:
   ```bash
   mkdir -p ~/work/lab04/legacy && cd ~/work/lab04/legacy
   openssl s_client -connect tls-legacy:443 -showcerts </dev/null > chain.txt
   ```
   *Why:* `-showcerts` saves every certificate the server sends. `</dev/null` closes the connection straight away. You'll see some `verify error` lines on screen. That's expected: the toolbox doesn't trust the lab's test root yet, and it doesn't stop the download.

2. Split the file into one certificate per file:
   ```bash
   csplit -s -z -f cert- chain.txt '/BEGIN CERTIFICATE/' '{*}'
   ls cert-*
   ```

3. Show each certificate's name and key type:
   ```bash
   for c in cert-*; do openssl x509 -in "$c" -noout -subject -text 2>/dev/null | grep -E "subject=|Public Key Algorithm|NIST CURVE"; done
   ```
   **`cert-00` prints nothing. That's expected.** It contains the connection header that comes before the first certificate (`CONNECTED(00000003)`, `Certificate chain`), so it isn't a certificate.

4. A quicker summary straight from `chain.txt`. One `s:` (subject) line and one `a:` (key) line per certificate the server sent:
   ```bash
   grep -E " s:| a:PKEY" chain.txt
   ```

5. Find the root's name. Servers usually don't send the root, but the last `i:` (issuer) line names it:
   ```bash
   grep " i:" chain.txt | tail -1
   ```

6. Repeat steps 1–5 for the not-affected server, in a new folder:
   ```bash
   mkdir -p ~/work/lab04/good && cd ~/work/lab04/good
   openssl s_client -connect tls-good:443 -showcerts </dev/null > chain.txt
   csplit -s -z -f cert- chain.txt '/BEGIN CERTIFICATE/' '{*}'
   for c in cert-*; do openssl x509 -in "$c" -noout -subject -text 2>/dev/null | grep -E "subject=|Public Key Algorithm|NIST CURVE"; done
   grep -E " s:| a:PKEY" chain.txt
   grep " i:" chain.txt | tail -1
   ```

### Find the root's key type (the root isn't sent)

Chrome checks the root too, so you need its key type. The root is in your trust store, not in `chain.txt`:

7. **Lab servers:** the lab's test roots are in `/lab-certs`:
   ```bash
   openssl x509 -in /lab-certs/p384-root.crt -noout -subject -text | grep -E "subject=|Public Key Algorithm|NIST CURVE"
   ```
8. **Real sites:** take the root name from step 5 and look it up in the toolbox's trust store, which holds one file per root, named after it. Example for Let's Encrypt's *ISRG Root X2*:
   ```bash
   openssl x509 -in /etc/ssl/certs/ISRG_Root_X2.pem -noout -subject -text | grep -E "subject=|Public Key Algorithm|NIST CURVE"
   ```
   If you can't find the file, search for the root name on <https://crt.sh>. It shows the key type of every public CA certificate.

### Optional: a site you own

9. Repeat steps 1–5 with your own hostname, for example `openssl s_client -connect www.example.com:443 -showcerts </dev/null > chain.txt`. **Only do this for sites you own or are authorised to test.**

## Expected output

Captured in the lab toolbox on 6 December 2026 (OpenSSL 3.5.10).

**`tls-legacy`, step 3 (affected):**
```
subject=CN=tls-legacy, O=Quantum Security Labs TEST ONLY
            Public Key Algorithm: id-ecPublicKey
                NIST CURVE: P-256
subject=CN=Lab P-256 Intermediate CA (TEST ONLY), O=Quantum Security Labs TEST ONLY
            Public Key Algorithm: id-ecPublicKey
                NIST CURVE: P-256
```

**`tls-legacy`, steps 4 and 5:**
```
 0 s:CN=tls-legacy, O=Quantum Security Labs TEST ONLY
   a:PKEY: EC, (prime256v1); sigalg: ecdsa-with-SHA256
 1 s:CN=Lab P-256 Intermediate CA (TEST ONLY), O=Quantum Security Labs TEST ONLY
   a:PKEY: EC, (prime256v1); sigalg: ecdsa-with-SHA256
   i:CN=Lab P-384 Root CA (TEST ONLY), O=Quantum Security Labs TEST ONLY
```

**`tls-good`, step 6 (not affected):**
```
subject=CN=tls-good, O=Quantum Security Labs TEST ONLY
            Public Key Algorithm: id-ecPublicKey
                NIST CURVE: P-256
subject=CN=Lab P-384 Intermediate CA (TEST ONLY), O=Quantum Security Labs TEST ONLY
            Public Key Algorithm: id-ecPublicKey
                NIST CURVE: P-384
 0 s:CN=tls-good, O=Quantum Security Labs TEST ONLY
   a:PKEY: EC, (prime256v1); sigalg: ecdsa-with-SHA256
 1 s:CN=Lab P-384 Intermediate CA (TEST ONLY), O=Quantum Security Labs TEST ONLY
   a:PKEY: EC, (secp384r1); sigalg: ecdsa-with-SHA256
   i:CN=Lab P-384 Root CA (TEST ONLY), O=Quantum Security Labs TEST ONLY
```

**Root lookups, steps 7 and 8:**
```
subject=CN=Lab P-384 Root CA (TEST ONLY), O=Quantum Security Labs TEST ONLY
            Public Key Algorithm: id-ecPublicKey
                NIST CURVE: P-384
subject=C=US, O=Internet Security Research Group, CN=ISRG Root X2
            Public Key Algorithm: id-ecPublicKey
                NIST CURVE: P-384
```

## What it means

| Chain | Leaf | Intermediate | Root | Blocked by Chrome/Edge from 15 Mar 2027? |
|---|---|---|---|---|
| `tls-legacy` | P-256 | **P-256** | P-384 | **Yes**: a CA key in the chain is P-256 |
| `tls-good` | P-256 | P-384 | P-384 | **No**: the leaf is P-256, but leaf keys aren't checked (yet) |

- Look at the **CA** lines (position 1 and above, plus the root), not just the leaf.
- `prime256v1` in the `a:PKEY` line means the same as `NIST CURVE: P-256`.
- If any CA is P-256, ask your CA or hosting provider for a chain using P-384 or RSA CAs, and **reissue before 15 March 2027**. A 90-day certificate issued from a P-256 CA after mid-December 2026 will still be valid on 15 March, and will stop working in Chrome before it expires.
- Some servers send their chain in a different order or send extra certificates. Always check every CA certificate, not just position 1.

## Troubleshooting

| Problem | Fix |
|---|---|
| `connect:errno=…` or `Name or service not known` | Is the lab running? Run `docker compose ps` on your computer (outside the toolbox). |
| Only one certificate in `chain.txt` | The server sends no intermediates. That's a misconfiguration in itself; check the root from step 5. |
| `csplit: '/BEGIN CERTIFICATE/': match not found` | `chain.txt` is empty. Look at the error from step 1. |
| Real site shows a different certificate than expected | Add `-servername yourhost` to step 1. OpenSSL normally sends the name automatically when you connect by hostname. |

## For your capstone

For every public site you own, add a row to **3 P-256 CA findings**: leaf, intermediate and root key types, *affected yes/no*, expiry date and action. Keep `chain.txt` as evidence.

## Where this fits

- **Builds on:** the lecture *Deadlines Hitting In 2027*, the `openssl s_client` skills from [Lab 2](../02-quantum-safe-connections/README.md), and the "check our certificate chains" action from [Lab 3](../03-nsa-advisory-tabletop/README.md).
- **Next:** [Lab 5](../05-mini-crypto-inventory/README.md). You've now checked connections and certificates one at a time. Next you record everything in one place: a crypto inventory.
