# Lab 2 – Is this connection quantum-safe? (TLS and SSH)

> Last verified: 7 December 2026 · Tested with OpenSSL 3.5.10 and OpenSSH client 10.6p2 (toolbox) against the lab's practice servers

> ⚠️ **Only test systems you own or are authorised to test.** Read [SAFETY.md](../../SAFETY.md) first.

## Track and time

Track 2 (command line) · 20 minutes

## Goal

Check whether a connection is protected by **post-quantum key exchange**. You'll do it for the two kinds of connection that carry most of an organisation's traffic: **TLS** (websites and apps) and **SSH** (IT staff logging in to servers). Then spot a connection that is **not** post-quantum.

## Why this matters

Anyone who records encrypted traffic today could decrypt it later with a quantum computer ("harvest now, decrypt later"), unless the key exchange is post-quantum. Browsers already use the hybrid **X25519MLKEM768**, and OpenSSH, the most widely used SSH software, has used post-quantum key exchange by default since 2022. But older servers, appliances and software often don't. In Lab 1 you saw your browser's view of one connection. Here you check connections yourself, and learn to read the evidence.

This lab follows the lecture *Hybrid In Practice: X25519MLKEM768*.

**You don't need to understand every character of the commands.** Copy and paste them. Each step tells you what it does and which line of the result to look at.

## The ideas in 5 minutes

### 1. Two kinds of connection

```text
  TLS: the padlock in your browser
  +-------------+                          +-------------------+
  |   CLIENT                                                   SERVER
     |                                                        |
     |  1. "Hello. I can use these key exchange methods.      |
     |      Here is my KEY SHARE." -------------------------->|
     |                                                        |
     |  2. "Let's use this one. Here is MY key share,         |
     |      my CERTIFICATE, and my SIGNATURE." <--------------|
     |                                                        |
     |  3. Both sides combine the two key shares into the     |
     |     same secret key. Nobody listening can work it out. |
     |                                                        |
     |  4. Everything after this is encrypted with that key   |
     |  <====================================================>|
```

The **client** is the side that starts the connection. The **server** is the side that answers. Both TLS and SSH have the same job: keep what travels between them secret, and prove you're talking to the right server.

### 2. Every connection starts with a handshake

Before any real data is sent, the client and server run a short **handshake**. Here's TLS 1.3, simplified:

```text
   CLIENT                                                    SERVER
     |                                                        |
     |  1. "Hello. I can use these key exchange methods.      |
     |      Here is my KEY SHARE."  ---------------------->   |
     |                                                        |
     |  2. "Let's use this one. Here is MY key share,         |
     |      my CERTIFICATE, and my SIGNATURE."  <----------   |
     |                                                        |
     |  3. Both sides combine the two key shares into the     |
     |     same secret key. Nobody listening can work it out. |
     |                                                        |
     |  4. Everything after this is encrypted with that key   |
     |  <====================================================>|
```

Two parts of the handshake matter for quantum risk:

| Part | Its job | If a quantum computer breaks it... | How urgent |
|---|---|---|---|
| **Key exchange** (steps 1–3) | Agree a secret key | ...an attacker who **recorded** the traffic can decrypt it, even years later | **Now.** Recorded traffic can't be protected after the fact. |
| **Certificate and signature** (step 2) | Prove the server is who it says it is | ...an attacker could pretend to be the server, but only while the connection is happening | Later. An attacker would need a quantum computer on the day. |

That's why this lab looks mainly at **key exchange**.

### 3. What "hybrid" means here

You met this in the lecture. **X25519MLKEM768** is two key exchanges run side by side:

```text
   X25519MLKEM768  =   X25519            +   ML-KEM-768
                       classical,            post-quantum,
                       well tested           NIST standard (FIPS 203)

   An attacker has to break BOTH to read the traffic.
```

### 4. Words you'll see in this lab

| Word | Plain meaning |
|---|---|
| **Key share** | The piece of key material each side sends in the handshake. The two pieces are combined into the secret key. |
| **Negotiate** | Client and server each list what they support, and pick one method they both have. |
| **Certificate** | The server's ID card. It names the server and is signed by a **certificate authority (CA)**, an organisation your computer already trusts. (Slide *Certificate Chains* covers this in more detail later in the course.) |
| **Signature** | Proof that the server really holds the private key matching its certificate. |
| **Byte** | A unit of data size. The longer the key share, the more bytes. |
| **Hex** | A way of printing raw bytes as the characters 0–9 and A–F. Two characters = one byte. |
| **OpenSSL** | A free tool that can act like a browser. We use it to connect to a TLS server and print every detail of the handshake. |
| **OpenSSH** | The most widely used SSH software. Its `ssh` command is the SSH client. |
| **Toolbox** | The lab's own small Linux computer, with all the tools already installed. You type every command inside it. |

## Before you start

Start the lab environment ([SETUP.md](../../SETUP.md)), then open the toolbox:

```bash
cd environment
docker compose exec toolbox bash
```

Your prompt changes to `student@…:~/work$`. You're now inside the toolbox.

### Your lab setup

Everything runs on your own computer, inside Docker. You don't touch the internet or anyone else's systems.

```text
  YOUR COMPUTER (Docker)
  +-----------------------------------------------------------------+
  |                                                                 |
  |   +-----------+          +----------------------------------+   |
  |   |  toolbox  | -------> | tls-pq      quantum-safe website |   |
  |   |  (you     | -------> | tls-legacy  classical website    |   |
  |   |   type    | -------> | ssh-pq      quantum-safe server  |   |
  |   |   here)   | -------> | ssh-legacy  classical server     |   |
  |   +-----------+          +----------------------------------+   |
  |                                                                 |
  +-----------------------------------------------------------------+
```

| Practice server | What it is | What you should find |
|---|---|---|
| `tls-pq` | A website set up the modern way | Post-quantum key exchange **and** a post-quantum (ML-DSA) certificate |
| `tls-legacy` | A website set up the old way | Classical key exchange and certificate |
| `ssh-pq` | An SSH server with today's default settings | Post-quantum key exchange |
| `ssh-legacy` | An SSH server deliberately limited to an older method | Classical key exchange, and a warning |

The toolbox has a **lab-only SSH key** (like a password stored in a file) for the user `student` on the SSH servers. That key, and the relaxed settings in `/etc/ssh/ssh_config.d/50-lab-targets.conf`, are for these throwaway practice servers only. **Never** copy them to real systems.

### How to read the commands

The TLS commands look long, but they're built from a few simple pieces. Here's step 1, taken apart:

```text
 openssl s_client           -> act like a browser and connect
   -connect tls-pq:443      -> to the server tls-pq, on port 443 (the web port)
   -CAfile /lab-certs/...   -> trust the lab's own test CA, so the certificate check works
   </dev/null               -> send nothing, so it disconnects right after the handshake
   2>&1                     -> include the error and status messages in the output too
   | grep -E "A|B|C"        -> only show me lines that contain A, B or C
```

The `|` symbol (called a "pipe") passes the output of one command to the next. `grep` filters it, so you see 3 lines instead of about 60. If you're curious, run a command without the `| grep ...` part to see everything.

## Part A: TLS (websites)

### Step 1. Connect to the post-quantum website

**What you're doing:** connecting to `tls-pq` like a browser would, and showing the three lines that answer "how is this connection protected?"

```bash
openssl s_client -connect tls-pq:443 -CAfile /lab-certs/lab-roots.crt </dev/null 2>&1 | grep -E "Peer signature type|Negotiated TLS1.3 group|Verify return code"
```

**Look for:** `X25519MLKEM768` on the `Negotiated TLS1.3 group` line. See [Reading your results](#reading-your-results) below.

### Step 2. Compare with the classical website

**What you're doing:** the same check against `tls-legacy`. We also ask for `Peer Temp Key`, the line where OpenSSL shows a classical key exchange.

```bash
openssl s_client -connect tls-legacy:443 -CAfile /lab-certs/lab-roots.crt </dev/null 2>&1 | grep -E "Peer signature type|Negotiated TLS1.3 group|Peer Temp Key|Verify return code"
```

**Look for:** `X25519` on its own, with no `MLKEM`.

### Step 3. Measure the key shares

**What you're doing:** `-trace` makes OpenSSL print the raw handshake messages. We pick out the **key shares** from step 1 of the handshake diagram, and their size (`len=`, in bytes). The first command uses the hybrid; the second uses classical X25519.

```bash
openssl s_client -connect tls-pq:443 -groups X25519MLKEM768 -CAfile /lab-certs/lab-roots.crt -trace </dev/null 2>/dev/null | grep -A2 "extension_type=key_share" | grep -E "NamedGroup|len="
openssl s_client -connect tls-legacy:443 -groups X25519 -trace </dev/null 2>/dev/null | grep -A2 "extension_type=key_share" | grep -E "NamedGroup|len="
```

**Look for:** the `len=` numbers. Each command prints two key shares: the **first is from your client**, the **second is from the server**. The long string of letters and numbers after each one is the key share itself, printed in hex. Ignore it; it's random every time.

## Part B: SSH (server logins)

SSH has its own handshake, with the same idea: client and server list the key exchange methods they support, and agree on one. OpenSSH writes these methods as long names. Here's how to decode them:

```text
   mlkem768x25519-sha256
   \______/\____/ \____/
      |      |      |
      |      |      +-- sha256: the method used to mix the result into one key
      |      +--------- x25519: the classical half
      +----------------- mlkem768: the post-quantum half (ML-KEM-768)

   So mlkem768x25519-sha256 is SSH's version of the same hybrid your browser uses.

   curve25519-sha256  ->  classical only. No post-quantum half.
```

### Step 4. What can your SSH client do?

**What you're doing:** `ssh -Q kex` lists every key exchange method this SSH client supports. `grep` keeps only the post-quantum ones.

```bash
ssh -Q kex | grep -iE "mlkem|sntrup"
```

**Look for:** `mlkem768x25519-sha256`.

### Step 5. What does a modern server agree to?

**What you're doing:** logging in to `ssh-pq`. `-v` ("verbose") makes `ssh` print what's happening, including which key exchange was agreed. `exit` logs out straight away, so the command finishes by itself.

```bash
ssh -v student@ssh-pq exit 2>&1 | grep "kex: algorithm"
```

**Look for:** `kex: algorithm: mlkem768x25519-sha256`. ("kex" is short for key exchange.)

### Step 6. What does the old server agree to, and does anyone notice?

**What you're doing:** the same login, to `ssh-legacy`.

```bash
ssh -v student@ssh-legacy exit 2>&1 | grep -iE "kex: algorithm|post-quantum"
```

**Look for:** `curve25519-sha256`, and a **WARNING** line.

### Step 7. See the warning a normal user sees

**What you're doing:** logging in without `-v`, the way an admin would every day.

```bash
ssh student@ssh-legacy exit
```

**Look for:** the three-line warning. OpenSSH shows it on every connection like this, from version 10.1 (October 2025) onwards. Your IT team may already be seeing it.

### Step 8 (optional). Check your own computer

Outside the toolbox, in a normal terminal on your own computer, see which SSH version you have:

```bash
ssh -V
```

Version 10.0 or later uses post-quantum key exchange by default. Version 9.0 to 9.9 uses an earlier post-quantum method by default (see the SSH table under [Reading your results](#reading-your-results)).

### Optional: capture with tshark

The toolbox includes `tshark` (command-line Wireshark), which captures the network traffic itself. Capturing needs extra permissions, so open a root shell with `docker compose exec -u root toolbox bash` and run:
```bash
tshark -i eth0 -f "tcp port 443" -c 6 -Y "tls.handshake.type==1" -T fields -e tls.handshake.extensions_key_share_group -e tls.handshake.extensions_key_share_key_exchange_length
```
In a second toolbox terminal, run `openssl s_client -connect tls-pq:443 -groups X25519MLKEM768 </dev/null`. tshark prints the group number `4588` (X25519MLKEM768's official number) and the length `1216`.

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

**Step 7.** The first line appears because the lab doesn't keep a list of servers it has seen before; you can ignore it.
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

## Reading your results

### Steps 1 and 2: the same three questions, two different answers

```text
                         tls-pq                       tls-legacy
                         (post-quantum)               (classical)

 How was the key   ->    Negotiated TLS1.3 group:     Peer Temp Key:
 agreed?                 X25519MLKEM768               X25519, 253 bits
                         = hybrid. Safe from          = classical only. Recorded
                           harvest now, decrypt later   traffic is at risk later

 How did the       ->    Peer signature type:         Peer signature type:
 server prove            mldsa65                      ecdsa_secp256r1_sha256
 who it is?              = ML-DSA, the post-quantum   = ECDSA on the P-256 curve,
                           signature standard           classical

 Did the           ->    Verify return code: 0 (ok)   Verify return code: 0 (ok)
 certificate             = yes                        = yes
 check out?
```

- **Why a different line for the classical server?** OpenSSL prints `Negotiated TLS1.3 group` only for the newer post-quantum and hybrid methods. For a classical method it prints `Peer Temp Key` instead. "Peer" means the other side of the connection; "temp" because the key is thrown away after this one connection.
- **Decoding `ecdsa_secp256r1_sha256`:** ECDSA is the classical signature method, `secp256r1` is another name for the P-256 curve, and SHA-256 is the hash used with it.
- **`Verify return code: 0 (ok)`** means the server's certificate was signed by a CA we trust. Here that's the lab's own test CA, which is why we gave `-CAfile`. Any number other than 0 means the check failed.
- Sites that have started moving to post-quantum usually sit in between: **post-quantum key exchange, classical certificate**. Post-quantum certificates, like the one on `tls-pq`, are the next step.

### Step 3: what the extra bytes are

```text
 Classical X25519
   client key share  [##]                                          32 bytes
   server key share  [##]                                          32 bytes

 Hybrid X25519MLKEM768
   client key share  [########################################|##] 1,216 bytes
                      ML-KEM-768 public key: 1,184             +X25519: 32
   server key share  [####################################|##]     1,120 bytes
                      ML-KEM-768 ciphertext: 1,088         +X25519: 32
```

- The hybrid key share is the classical one **with the ML-KEM part added**. You can see both halves in the numbers.
- The client sends an ML-KEM **public key**; the server uses it to lock up a secret and sends back the locked **ciphertext**. That's the "encapsulation" from the lecture on ML-KEM.
- About 1 KB extra per connection is the whole cost. It's tiny for a modern network, but it caused problems for some old firewalls and proxies: the first handshake message no longer fit in a single network packet, and they couldn't handle that.
- `NamedGroup: X25519MLKEM768 (4588)`: 4588 is the method's official number in the TLS standard (RFC 10024). It's how client and server refer to it on the wire.

### Steps 4–7: SSH

- **Post-quantum:** `mlkem768x25519-sha256` or `sntrup761x25519-sha512`. The session's encryption keys are protected against harvest now, decrypt later.
- **Not post-quantum:** `curve25519-sha256`, `ecdh-sha2-nistp256` or `diffie-hellman-group…`. Upgrade the server, or for appliances, ask the vendor.
- In step 4, you'll also see:
  - `sntrup761x25519-sha512`, an earlier post-quantum hybrid that OpenSSH used before ML-KEM was standardised.
  - `mlkem768nistp256-sha256`, a hybrid that uses the P-256 curve instead of X25519.

  Both are post-quantum.

When did SSH change?

| OpenSSH version | Released | What changed |
|---|---|---|
| 9.0 | April 2022 | `sntrup761x25519-sha512` becomes the **default**: the first post-quantum default |
| 9.9 | September 2024 | Adds `mlkem768x25519-sha256` (ML-KEM, the NIST standard) |
| 10.0 | April 2025 | `mlkem768x25519-sha256` becomes the **default** |
| 10.1 | October 2025 | The client **warns** when a connection isn't post-quantum (step 7) |

- SSH **host keys** (the server's ID) and **user keys** (your login) are still classical: usually Ed25519, RSA or ECDSA. Like certificates, they prove identity, so an attacker would need to break them in real time. They're less urgent than key exchange, but will need migrating later.

## Troubleshooting

| Problem | Fix |
|---|---|
| `Could not resolve hostname` or `connect:errno` | You're not inside the toolbox, or the environment isn't running. Run `docker compose up -d`, then `docker compose exec toolbox bash`. |
| `Verify return code: 20` or `21` | You left out `-CAfile /lab-certs/lab-roots.crt`, so OpenSSL doesn't trust the lab's test CA. |
| No "Negotiated TLS1.3 group" line | Look for `Peer Temp Key` instead. OpenSSL prints the "Negotiated" line only for post-quantum and hybrid methods. |
| `Permission denied (publickey)` | Restart the toolbox (`docker compose restart toolbox`). It copies the lab key when it starts. |
| Step 6 shows no WARNING line | Your client is older than OpenSSH 10.1. Use the toolbox. |
| Your own computer's `ssh -Q kex` shows no `mlkem` | Your OpenSSH is older than 9.9 (macOS and older Linux versions may be). Plan an update. |

## For your capstone

For each TLS or SSH service you're authorised to check, add a row to **1 Crypto inventory**:

- **TLS:** if you see `X25519MLKEM768`, mark key exchange as **post-quantum** but the certificate as **classical** (unless it shows `mldsa`).
- **SSH:** record the agreed key exchange and the server version, and mark quantum-vulnerable *Yes* or *No*. `ssh -v` prints the version on a line like `Remote protocol version … software version OpenSSH_…`.

Want to make your own post-quantum key and certificate? Try [Bonus lab B2](../../bonus/B2-pq-key-and-certificate/README.md).

## Where this fits

- **Builds on:** [Lab 1](../01-browser-pq-check/README.md), where you saw `X25519MLKEM768` in the browser. Here you read the same handshake from the command line and find a connection that isn't post-quantum.
- **Next:** [Lab 3](../03-nsa-advisory-tabletop/README.md). You can now tell a quantum-safe connection from one that isn't. Next: what should an organisation do when a warning like the December 2026 NSA advisory lands?
