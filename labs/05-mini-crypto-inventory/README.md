# Lab 5 – Mini crypto inventory

> Last verified: 6 December 2026 · Tested with testssl.sh 3.2.1 and nmap 7.95 (OpenSSL 3.5.10) in the lab toolbox

> ⚠️ **Scanning is the most sensitive activity in this course. Scan only the practice targets, or systems you own or are authorised to test.** Read [SAFETY.md](../../SAFETY.md) first. Unauthorised scanning can be illegal.

## Track and time

Track 2 (command line) · 30 minutes

## Goal

Scan the practice servers, record what cryptography they use in a simple **cryptographic bill of materials (CBOM)**, and write up your first 5 findings.

## Why this matters

"Inventory your cryptography" is the first action in every government post-quantum guide, including the NSA's December 2026 advisory. A CBOM is an inventory in a standard format, CycloneDX 1.6, so tools and vendors can exchange it. This lab links to the course module *Developing A Quantum Risk Strategy → Discovery and Inventory*.

## Before you start

```bash
cd environment
docker compose exec toolbox bash
mkdir -p ~/work/lab05 && cd ~/work/lab05
```

Files in this folder:

| File | What it is |
|---|---|
| [`cbom_template.csv`](cbom_template.csv) | Blank CBOM table (headers only). Fill it in. |
| [`cbom_example.csv`](cbom_example.csv) | Completed example for the 5 practice targets |
| [`cbom_example.json`](cbom_example.json) | The same findings as a real CycloneDX 1.6 CBOM, validated against the official schema |

## Which tool shows key exchange groups? (We tested both.)

| Tool | Shows post-quantum key exchange? | Result against the practice targets |
|---|---|---|
| `nmap --script ssl-enum-ciphers` (7.95) | **No** | Against `tls-pq` it returned **no results at all**. Against classical servers it shows cipher suites with one curve, for example `(secp256r1)`, but not the list of groups. |
| `testssl.sh -f` (3.2.1) | **Yes** | Lists `KEMs offered: X25519MLKEM768` and the classical `Elliptic curves offered`. |

So this lab uses **testssl.sh** for key exchange. nmap is still useful for finding open ports.

## Steps

1. Find which services are running (port discovery):
   ```bash
   nmap -Pn -p 22,443 tls-pq tls-legacy tls-good ssh-pq ssh-legacy
   ```
2. Show what nmap's TLS script reports, so you can see its limits:
   ```bash
   nmap -Pn -p 443 --script ssl-enum-ciphers tls-legacy
   nmap -Pn -p 443 --script ssl-enum-ciphers tls-pq
   ```
3. Check key exchange groups with testssl.sh (`-f` = forward secrecy and groups):
   ```bash
   testssl --quiet --color 0 -f tls-pq:443
   testssl --quiet --color 0 -f tls-legacy:443
   testssl --quiet --color 0 -f tls-good:443
   ```
   Each scan takes about 10 seconds. To see only the key lines, add `| grep -E "KEMs offered|Elliptic curves offered|sig_algs offered"`.
4. Check the SSH servers (from Lab 2):
   ```bash
   for h in ssh-pq ssh-legacy; do echo "$h:"; ssh -v student@$h exit 2>&1 | grep -E "kex: algorithm|Remote protocol"; done
   ```
5. Copy `cbom_template.csv` to your work folder and add one row per finding. Compare yours with `cbom_example.csv`:
   ```bash
   cp ~/labs/05-mini-crypto-inventory/cbom_template.csv ~/work/lab05/my_cbom.csv
   ```
   `~/work` is the `environment/work` folder on your computer, so you can open `my_cbom.csv` in Excel or Google Sheets.

### Exercise: your first 5 findings

Write 5 findings, one sentence each, in this format:

> **[System]** uses **[algorithm]** for **[purpose]**. This is **[quantum-vulnerable / post-quantum]** because **[reason]**. Suggested action: **[action]**.

Example: *"tls-legacy uses ECDH (X25519, P-256, P-384) for TLS key exchange. This is quantum-vulnerable because no post-quantum group is offered. Suggested action: upgrade to OpenSSL 3.5+ and enable X25519MLKEM768."*

## Expected output

Captured in the lab toolbox on 6 December 2026. IP addresses will differ.

**Step 1 (filtered with `| grep -E "report for|^22|^443"`):**
```
Nmap scan report for tls-pq (172.18.0.6)
22/tcp  closed ssh
443/tcp open   https
Nmap scan report for tls-legacy (172.18.0.5)
22/tcp  closed ssh
443/tcp open   https
Nmap scan report for tls-good (172.18.0.2)
22/tcp  closed ssh
443/tcp open   https
Nmap scan report for ssh-pq (172.18.0.3)
22/tcp  open   ssh
443/tcp closed https
Nmap scan report for ssh-legacy (172.18.0.7)
22/tcp  open   ssh
443/tcp closed https
```

**Step 2, nmap against `tls-pq` (note: nothing about TLS):**
```
PORT    STATE SERVICE
443/tcp open  https

Nmap done: 1 IP address (1 host up) scanned in 1.68 seconds
```

**Step 2, nmap against `tls-legacy` (trimmed):**
```
| ssl-enum-ciphers:
|   TLSv1.2:
|     ciphers:
|       TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256 (secp256r1) - A
|       ...
|   TLSv1.3:
|     ciphers:
|       TLS_AKE_WITH_AES_128_GCM_SHA256 (secp256r1) - A
|       TLS_AKE_WITH_AES_256_GCM_SHA384 (secp256r1) - A
|       TLS_AKE_WITH_CHACHA20_POLY1305_SHA256 (secp256r1) - A
|_  least strength: A
```

**Step 3, testssl.sh (key lines only):**
```
######## tls-pq
 KEMs offered                 X25519MLKEM768
 Elliptic curves offered:     X25519
 TLS 1.3 sig_algs offered:    ML-DSA-65
######## tls-legacy
 Elliptic curves offered:     prime256v1 secp384r1 X25519
 TLS 1.2 sig_algs offered:    ECDSA+SHA512 ECDSA+SHA384 ECDSA+SHA256
 TLS 1.3 sig_algs offered:    ECDSA+SHA256
######## tls-good
 Elliptic curves offered:     prime256v1 secp384r1 X25519
 TLS 1.2 sig_algs offered:    ECDSA+SHA512 ECDSA+SHA384 ECDSA+SHA256
 TLS 1.3 sig_algs offered:    ECDSA+SHA256
```

**Step 4:**
```
ssh-pq:
debug1: Remote protocol version 2.0, remote software version OpenSSH_10.0p2 Debian-7+deb13u4
debug1: kex: algorithm: mlkem768x25519-sha256
ssh-legacy:
debug1: Remote protocol version 2.0, remote software version OpenSSH_10.0p2 Debian-7+deb13u4
debug1: kex: algorithm: curve25519-sha256
```

## What it means

- **`KEMs offered: X25519MLKEM768`** = post-quantum key exchange is available. No "KEMs offered" line = classical only.
- `tls-good` passes the Chrome P-256 CA check (Lab 4) but is still **not** post-quantum for key exchange. "Not affected by March 2027" and "quantum-safe" are different questions.
- In the CBOM, the post-quantum items get `nistQuantumSecurityLevel: 3` and the classical ones `0`. That one field lets a tool sort your inventory by quantum risk.
- A scan only sees what's exposed on the network. Libraries inside applications (Lab B4), stored data and hardware keys need other discovery methods.

### CBOM format notes

`cbom_example.json` uses the CycloneDX 1.6 `cryptographic-asset` component type and these fields:

| CycloneDX 1.6 field | Our CSV column |
|---|---|
| `bom-ref` | bom-ref |
| `cryptoProperties.assetType` (`algorithm`, `certificate`, `protocol`, `related-crypto-material`) | Asset type |
| `algorithmProperties.primitive` (`kem`, `key-agree`, `signature`, …) | Primitive |
| `algorithmProperties.parameterSetIdentifier` / `curve` | Key size or curve |
| `algorithmProperties.nistQuantumSecurityLevel` (0 = vulnerable) | Quantum-vulnerable |
| `protocolProperties.type` / `version` | Protocol and version |
| `certificateProperties.signatureAlgorithmRef` | Certificate signature algorithm |

The JSON was validated with `cyclonedx-python-lib` 11.14.0 against the official CycloneDX 1.6 schema.

## Troubleshooting

| Problem | Fix |
|---|---|
| testssl.sh: `doesn't seem to be a TLS/SSL enabled server` | The target isn't running. Run `docker compose ps` on your computer. |
| testssl.sh is slow | Use `-f` only (as above), not a full scan. |
| No "KEMs offered" line against a real PQ server | Your testssl.sh or OpenSSL is too old. Use the toolbox (testssl.sh 3.2.1 with OpenSSL 3.5). |

## For your capstone

Your 5 findings and your CBOM rows go into **1 Crypto inventory**. Aim for 10+ systems across Labs 1, 2, 4 and 5.

## Where this fits

- **Builds on:** the lecture *Developing A Quantum Risk Strategy → Discovery and Inventory*. Your findings from Labs 1, 2 and 4 become the first rows of your inventory.
- **Next:** [Lab 6](../06-mosca-calculator/README.md). An inventory tells you *where* quantum-vulnerable cryptography is. Next you decide *which data is at risk first*, using Mosca's inequality.
