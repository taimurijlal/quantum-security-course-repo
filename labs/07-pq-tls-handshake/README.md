# Lab 7 – Post-quantum TLS handshake

> Last verified: 6 December 2026 · Tested with OpenSSL 3.5.10 in the lab toolbox

> ⚠️ Run servers only on your own machine or the lab network. See [SAFETY.md](../../SAFETY.md).

## Track and time

Track 2 (command line) · 15 minutes

## Goal

Run your own TLS 1.3 server with the hybrid **X25519MLKEM768** key exchange and an **ML-DSA** certificate, connect to it, and read the proof in the output. Then compare with a classical server.

## Why this matters

This is the same handshake Chrome, Edge and Firefox use today for key exchange. Lab 1 showed you the browser's view; here you control both ends and can see the post-quantum pieces directly. This lab links to the course module *Hybrid In Practice: X25519MLKEM768*.

## Before you start

- Finish [Lab 6](../06-pq-key-and-certificate/README.md). You need `pq.key` and `pq.crt`.
- You need **two terminals** in the toolbox. In each one, run:
  ```bash
  cd environment
  docker compose exec toolbox bash
  cd ~/work/lab06
  ```

## Steps

1. **Terminal 1:** start a TLS server that only offers the hybrid group:
   ```bash
   openssl s_server -cert pq.crt -key pq.key -groups X25519MLKEM768 -accept 4433 -www
   ```
   You'll see `ACCEPT`. Leave it running.

2. **Terminal 2:** connect, trusting your self-signed certificate:
   ```bash
   openssl s_client -connect localhost:4433 -groups X25519MLKEM768 -CAfile pq.crt </dev/null
   ```
   Scroll up through the output, or filter it:
   ```bash
   openssl s_client -connect localhost:4433 -groups X25519MLKEM768 -CAfile pq.crt </dev/null 2>&1 | grep -E "Peer signature type|Negotiated TLS1.3 group|Verify return code"
   ```

3. **Terminal 2:** compare with the classical lab server `tls-legacy`:
   ```bash
   openssl s_client -connect tls-legacy:443 -CAfile /lab-certs/lab-roots.crt </dev/null 2>&1 | grep -E "Peer signature type|Negotiated TLS1.3 group|Peer Temp Key|Verify return code"
   ```

4. **See the key share size.** `-trace` prints the raw handshake messages. Compare the hybrid key share with plain X25519:
   ```bash
   openssl s_client -connect localhost:4433 -groups X25519MLKEM768 -CAfile pq.crt -trace </dev/null 2>/dev/null | grep -A2 "extension_type=key_share" | grep -E "NamedGroup|len="
   openssl s_client -connect tls-legacy:443 -groups X25519 -trace </dev/null 2>/dev/null | grep -A2 "extension_type=key_share" | grep -E "NamedGroup|len="
   ```
   The `key_exchange` lines also print the key bytes as one long hex string. Look at the `len=` value.

5. **Terminal 1:** press **Ctrl + C** to stop the server.

### Optional: capture with tshark

The toolbox includes `tshark` (command-line Wireshark). Capturing needs extra permissions, so open a root shell with `docker compose exec -u root toolbox bash` and run:
```bash
tshark -i eth0 -f "tcp port 443" -c 6 -Y "tls.handshake.type==1" -T fields -e tls.handshake.extensions_key_share_group -e tls.handshake.extensions_key_share_key_exchange_length
```
In a second toolbox terminal, run `openssl s_client -connect tls-pq:443 -groups X25519MLKEM768 </dev/null`. tshark prints the group number `4588` (X25519MLKEM768) and the length `1216`.

## Expected output

Captured in the lab toolbox on 6 December 2026 (OpenSSL 3.5.10).

**Step 2 (filtered):**
```
Peer signature type: mldsa65
Negotiated TLS1.3 group: X25519MLKEM768
Verify return code: 0 (ok)
```

**Step 3 (classical server):**
```
Peer signature type: ecdsa_secp256r1_sha256
Peer Temp Key: X25519, 253 bits
Verify return code: 0 (ok)
```

**Step 4 (client key share sizes):**
```
            NamedGroup: X25519MLKEM768 (4588)
            key_exchange:  (len=1216): D26BA658…
            NamedGroup: ecdh_x25519 (29)
            key_exchange:  (len=32): …
```

**Optional tshark capture:**
```
4588	1216
```

## What it means

| Line | Post-quantum server | Classical server |
|---|---|---|
| Key exchange | `Negotiated TLS1.3 group: X25519MLKEM768` | `Peer Temp Key: X25519` (no "Negotiated … group" line) |
| Server signature | `Peer signature type: mldsa65` | `ecdsa_secp256r1_sha256` |
| Client key share | **1,216 bytes** (1,184 ML-KEM-768 + 32 X25519) | **32 bytes** |

- `Verify return code: 0 (ok)` means the certificate chain checked out against the CA file you gave.
- The bigger key share is why some old middleboxes (firewalls, proxies) broke when browsers enabled post-quantum key exchange: the ClientHello no longer fits in one network packet.
- The server's reply carries a 1,120-byte key share: a 1,088-byte ML-KEM ciphertext plus 32 bytes for X25519.
- Hybrid means an attacker must break **both** X25519 and ML-KEM-768 to read the traffic.

## Troubleshooting

| Problem | Fix |
|---|---|
| `connect:errno=111` | The server in terminal 1 isn't running, or it stopped. Start step 1 again. |
| `Verify return code: 18 (self-signed certificate)` | You left out `-CAfile pq.crt`. |
| `Address already in use` | Another server is on port 4433. Stop it with Ctrl + C, or use `-accept 4434` (and connect to 4434). |
| No "Negotiated TLS1.3 group" line | Look for `Peer Temp Key` instead. OpenSSL prints the "Negotiated" line only for hybrid / KEM groups. |

## For your capstone

When you see `X25519MLKEM768` on a system in your inventory, mark its key exchange as **post-quantum** but its certificate as **classical** (unless it shows `mldsa`). In 2026 almost everything is "PQ key exchange, classical certificate".
