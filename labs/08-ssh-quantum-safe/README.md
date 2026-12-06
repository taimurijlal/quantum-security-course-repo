# Lab 8 – Is your SSH quantum-safe?

> Last verified: 6 December 2026 · Tested with OpenSSH client 10.6p2 (toolbox) against OpenSSH server 10.0p2 (targets)

> ⚠️ **Only test systems you own or are authorised to test.** Read [SAFETY.md](../../SAFETY.md) first.

## Track and time

Track 2 (command line) · 10 minutes

## Goal

Check which SSH key exchange your client supports and which one a server actually uses. Spot a connection that is **not** post-quantum.

## Why this matters

SSH protects server administration, file transfers and automation. Anyone who records an SSH session today could decrypt it later with a quantum computer, unless the key exchange is post-quantum. OpenSSH has defaulted to post-quantum key exchange since 2022, but old servers and appliances often aren't. This lab links to the course module *Post-Quantum Cryptography → Hybrid In Practice*.

## Before you start

```bash
cd environment
docker compose exec toolbox bash
```

The toolbox is set up with a **lab-only SSH key** for the user `student` on the two practice servers:

- **`ssh-pq`**: OpenSSH 10.0 with default settings.
- **`ssh-legacy`**: deliberately restricted to `curve25519-sha256` (classical).

The lab key and the relaxed host-key settings in `/etc/ssh/ssh_config.d/50-lab-targets.conf` are for these throwaway containers only. **Never** copy them to real systems.

## Steps

1. Which post-quantum key exchanges does **your client** support?
   ```bash
   ssh -Q kex | grep -iE "mlkem|sntrup"
   ```
2. What does a modern server **negotiate**?
   ```bash
   ssh -v student@ssh-pq exit 2>&1 | grep "kex: algorithm"
   ```
3. What does the legacy server negotiate, and does the client warn you?
   ```bash
   ssh -v student@ssh-legacy exit 2>&1 | grep -iE "kex: algorithm|post-quantum"
   ```
4. See the full warning that OpenSSH 10.1+ shows on a normal (non-verbose) connection:
   ```bash
   ssh student@ssh-legacy exit
   ```
5. Optional: check the version of the SSH client on your own computer (outside the toolbox):
   ```bash
   ssh -V
   ```

## Expected output

Captured in the lab toolbox on 6 December 2026.

**Step 1 (OpenSSH 10.6p2 client):**
```
mlkem768nistp256-sha256
sntrup761x25519-sha512
sntrup761x25519-sha512@openssh.com
mlkem768x25519-sha256
```

**Step 2:**
```
debug1: kex: algorithm: mlkem768x25519-sha256
```

**Step 3:**
```
debug1: kex: algorithm: curve25519-sha256
** WARNING: connection is not using a post-quantum key exchange algorithm.
```

**Step 4.** The first line appears because the lab config doesn't keep a list of known hosts; you can ignore it.
```
Warning: Permanently added 'ssh-legacy' (ED25519) to the list of known hosts.
** WARNING: connection is not using a post-quantum key exchange algorithm.
** This session may be vulnerable to "store now, decrypt later" attacks.
** The server may need to be upgraded. See https://openssh.com/pq.html
```

## What it means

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
| `Permission denied (publickey)` | Restart the lab (`docker compose up -d`). The toolbox copies the lab key when it starts. |
| `Could not resolve hostname ssh-pq` | You're not inside the toolbox. Run `docker compose exec toolbox bash` first. |
| Step 3 shows no WARNING line | Your client is older than OpenSSH 10.1. Use the toolbox. |
| Your own computer's `ssh -Q kex` shows no `mlkem` | Your OpenSSH is older than 9.9 (macOS and older Linux versions may be). Plan an update. |

## For your capstone

For each SSH server you're authorised to check, add a row to **1 Crypto inventory**: the negotiated key exchange, the server version (`ssh -v` prints it as `Remote protocol version … software version OpenSSH_…`), and quantum-vulnerable *Yes* or *No*.
