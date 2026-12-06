# Lab 2 – Is this connection quantum-safe? (TLS and SSH)

> Last verified: 6 December 2026 · Tested with OpenSSL 3.5.10 and OpenSSH client 10.6p2 (toolbox) against the lab's practice servers

> ⚠️ **Only test systems you own or are authorised to test.** Read [SAFETY.md](../../SAFETY.md) first.

## Track and time

Track 2 (command line) · 20 minutes

## Goal

Check whether a connection uses **post-quantum key exchange**, for the two protocols that protect most of an organisation's traffic: **TLS** (websites and APIs) and **SSH** (server administration). Spot a connection that is **not** post-quantum.

## Why this matters

Anyone who records encrypted traffic today could decrypt it later with a quantum computer ("store now, decrypt later"), unless the key exchange is post-quantum. Browsers already use the hybrid **X25519MLKEM768** for TLS, and OpenSSH has used post-quantum key exchange by default since 2022. But older servers, appliances and libraries often don't. Lab 1 showed you the browser's view; here you check both ends yourself. This lab links to the course module *Hybrid In Practice: X25519MLKEM768*.

## Before you start

Start the lab environment ([SETUP.md](../../SETUP.md)), then open the toolbox:

```bash
cd environment
docker compose exec toolbox bash
```

You'll use four practice servers:

| Server | What it is |
|---|---|
| `tls-pq` | TLS with hybrid post-quantum key exchange and an ML-DSA-65 certificate |
| `tls-legacy` | Classical TLS (X25519 key exchange, ECDSA P-256 certificates) |
| `ssh-pq` | OpenSSH 10.0 with default settings |
| `ssh-legacy` | SSH deliberately restricted to `curve25519-sha256` (classical) |

The toolbox has a **lab-only SSH key** for the user `student` on the SSH servers. That key, and the relaxed host-key settings in `/etc/ssh/ssh_config.d/50-lab-targets.conf`, are for these throwaway containers only. **Never** copy them to real systems.

## Part A: TLS

1. **Connect to the post-quantum server** and pick out the three lines that matter:
   ```bash
   openssl s_client -connect tls-pq:443 -CAfile /lab-certs/lab-roots.crt </dev/null 2>&1 | grep -E "Peer signature type|Negotiated TLS1.3 group|Verify return code"
   ```
   `-CAfile` tells OpenSSL to trust the lab's test root certificates.

2. **Compare with the classical server:**
   ```bash
   openssl s_client -connect tls-legacy:443 -CAfile /lab-certs/lab-roots.crt </dev/null 2>&1 | grep -E "Peer signature type|Negotiated TLS1.3 group|Peer Temp Key|Verify return code"
   ```

3. **See the key share sizes.** `-trace` prints the raw handshake messages. Compare the hybrid key shares with plain X25519:
   ```bash
   openssl s_client -connect tls-pq:443 -groups X25519MLKEM768 -CAfile /lab-certs/lab-roots.crt -trace </dev/null 2>/dev/null | grep -A2 "extension_type=key_share" | grep -E "NamedGroup|len="
   openssl s_client -connect tls-legacy:443 -groups X25519 -trace </dev/null 2>/dev/null | grep -A2 "extension_type=key_share" | grep -E "NamedGroup|len="
   ```
   Each command prints two key shares: the first is from your client, the second from the server. The `key_exchange` lines also print the key bytes as one long hex string; look at the `len=` value.

## Part B: SSH

4. Which post-quantum key exchanges does **your client** support?
   ```bash
   ssh -Q kex | grep -iE "mlkem|sntrup"
   ```
5. What does a modern server **negotiate**?
   ```bash
   ssh -v student@ssh-pq exit 2>&1 | grep "kex: algorithm"
   ```
   `exit` logs out straight away, so the command finishes.
6. What does the legacy server negotiate, and does the client warn you?
   ```bash
   ssh -v student@ssh-legacy exit 2>&1 | grep -iE "kex: algorithm|post-quantum"
   ```
7. See the full warning that OpenSSH 10.1+ shows on a normal (non-verbose) connection:
   ```bash
   ssh student@ssh-legacy exit
   ```
8. Optional: check the version of the SSH client on your own computer (outside the toolbox):
   ```bash
   ssh -V
   ```

### Optional: capture with tshark

The toolbox includes `tshark` (command-line Wireshark). Capturing needs extra permissions, so open a root shell with `docker compose exec -u root toolbox bash` and run:
```bash
tshark -i eth0 -f "tcp port 443" -c 6 -Y "tls.handshake.type==1" -T fields -e tls.handshake.extensions_key_share_group -e tls.handshake.extensions_key_share_key_exchange_length
```
In a second toolbox terminal, run `openssl s_client -connect tls-pq:443 -groups X25519MLKEM768 </dev/null`. tshark prints the group number `4588` (X25519MLKEM768) and the length `1216`.

## Expected output

Captured in the lab toolbox on 6 December 2026.

**Step 1 (post-quantum server):**
```
Peer signature type: mldsa65
Negotiated TLS1.3 group: X25519MLKEM768
Verify return code: 0 (ok)
```

**Step 2 (classical server):**
```
Peer signature type: ecdsa_secp256r1_sha256
Peer Temp Key: X25519, 253 bits
Verify return code: 0 (ok)
```

**Step 3 (key shares: client first, then server; hex shortened):**
```
            NamedGroup: X25519MLKEM768 (4588)
            key_exchange:  (len=1216): EFFB9ECA80AD3C7B97FC6…
            NamedGroup: X25519MLKEM768 (4588)
            key_exchange:  (len=1120): 71F1559B41075F111DBF3…
            NamedGroup: ecdh_x25519 (29)
            key_exchange:  (len=32): 1DE45A0D61D0C7C2EBD682E…
            NamedGroup: ecdh_x25519 (29)
            key_exchange:  (len=32): 05D630619AABEBE488CB133…
```
The hex values are random and will be different every time.

**Step 4 (OpenSSH 10.6p2 client):**
```
mlkem768nistp256-sha256
sntrup761x25519-sha512
sntrup761x25519-sha512@openssh.com
mlkem768x25519-sha256
```

**Step 5:**
```
debug1: kex: algorithm: mlkem768x25519-sha256
```

**Step 6:**
```
debug1: kex: algorithm: curve25519-sha256
** WARNING: connection is not using a post-quantum key exchange algorithm.
```

**Step 7.** The first line appears because the lab config doesn't keep a list of known hosts; you can ignore it.
```
Warning: Permanently added 'ssh-legacy' (ED25519) to the list of known hosts.
** WARNING: connection is not using a post-quantum key exchange algorithm.
** This session may be vulnerable to "store now, decrypt later" attacks.
** The server may need to be upgraded. See https://openssh.com/pq.html
```

**Optional tshark capture:**
```
4588	1216
```

## What it means

### TLS

| Line | Post-quantum server | Classical server |
|---|---|---|
| Key exchange | `Negotiated TLS1.3 group: X25519MLKEM768` | `Peer Temp Key: X25519` (no "Negotiated … group" line) |
| Server signature | `Peer signature type: mldsa65` | `ecdsa_secp256r1_sha256` |
| Client key share | **1,216 bytes** (1,184 ML-KEM-768 public key + 32 X25519) | **32 bytes** |
| Server key share | **1,120 bytes** (1,088 ML-KEM ciphertext + 32 X25519) | **32 bytes** |

- `Verify return code: 0 (ok)` means the certificate chain checked out against the CA file you gave.
- Hybrid means an attacker must break **both** X25519 and ML-KEM-768 to read the traffic.
- The bigger key share is why some old middleboxes (firewalls, proxies) broke when browsers enabled post-quantum key exchange: the ClientHello no longer fits in one network packet.
- The `tls-pq` server also has an ML-DSA certificate. On the real internet in 2026, almost every site is "post-quantum key exchange, classical certificate".

### SSH

| OpenSSH version | Release | Post-quantum key exchange |
|---|---|---|
| 9.0 | April 2022 | `sntrup761x25519-sha512` becomes the **default** (first PQ default) |
| 9.9 | September 2024 | Adds `mlkem768x25519-sha256` (ML-KEM, the NIST standard) |
| 10.0 | April 2025 | `mlkem768x25519-sha256` becomes the **default** |
| 10.1 | October 2025 | The client **warns** when a connection doesn't use post-quantum key exchange |

- `mlkem768x25519-sha256` or `sntrup761x25519-sha512` means the session's **encryption keys** are protected against "store now, decrypt later".
- `curve25519-sha256`, `ecdh-sha2-nistp256` or `diffie-hellman-group…` means it's **not** post-quantum. Upgrade the server, or for appliances, ask the vendor.
- SSH **host keys and user keys** (Ed25519, RSA, ECDSA) are still classical. They protect *authentication*, which an attacker would need to break in real time, so they're less urgent than key exchange. They will need migrating later.

## Troubleshooting

| Problem | Fix |
|---|---|
| `Could not resolve hostname` or `connect:errno` | You're not inside the toolbox, or the environment isn't running. Run `docker compose up -d`, then `docker compose exec toolbox bash`. |
| `Verify return code: 20` or `21` | You left out `-CAfile /lab-certs/lab-roots.crt`. |
| No "Negotiated TLS1.3 group" line | Look for `Peer Temp Key` instead. OpenSSL prints the "Negotiated" line only for hybrid / KEM groups. |
| `Permission denied (publickey)` | Restart the toolbox (`docker compose restart toolbox`). It copies the lab key when it starts. |
| Step 6 shows no WARNING line | Your client is older than OpenSSH 10.1. Use the toolbox. |
| Your own computer's `ssh -Q kex` shows no `mlkem` | Your OpenSSH is older than 9.9 (macOS and older Linux versions may be). Plan an update. |

## For your capstone

For each TLS or SSH service you're authorised to check, add a row to **1 Crypto inventory**:

- **TLS:** if you see `X25519MLKEM768`, mark key exchange as **post-quantum** but the certificate as **classical** (unless it shows `mldsa`).
- **SSH:** record the negotiated key exchange and the server version (`ssh -v` prints it as `Remote protocol version … software version OpenSSH_…`), and mark quantum-vulnerable *Yes* or *No*.

Want to make your own post-quantum key and certificate? Try [Bonus lab B2](../../bonus/B2-pq-key-and-certificate/README.md).

## Where this fits

- **Builds on:** [Lab 1](../01-browser-pq-check/README.md), where you saw `X25519MLKEM768` in the browser. Here you read the same handshake from the command line and find a connection that isn't post-quantum.
- **Next:** [Lab 3](../03-nsa-advisory-tabletop/README.md). You can now tell a quantum-safe connection from one that isn't. Next: what should an organisation do when a warning like the December 2026 NSA advisory lands?
