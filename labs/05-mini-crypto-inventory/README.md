# Lab 5 – Mini crypto inventory

> Last verified: 7 December 2026 · Tested with testssl.sh 3.2.1 and nmap 7.95 (OpenSSL 3.5.10) in the lab toolbox

> ⚠️ **Scanning is the most sensitive activity in this course. Scan only the practice targets, or systems you own or are authorised to test.** Read [SAFETY.md](../../SAFETY.md) first. Unauthorised scanning can be illegal.

## Track and time

Track 2 (command line) · 30 minutes

## Goal

Scan the practice servers, record what cryptography they use in a simple **cryptographic bill of materials (CBOM)**, and write up your first 5 findings.

## Why this matters

"Inventory your cryptography" is the first action in every government post-quantum guide, including the NSA's December 2026 advisory (action A in Lab 3). A CBOM is an inventory in a standard format, CycloneDX 1.6, so tools and vendors can exchange it. This lab links to the course module *Developing A Quantum Risk Strategy → Discovery and Inventory*.

**You don't need to understand every character of the commands.** Copy and paste them. Each step tells you what it does and which line of the result to look at.

## The ideas in 5 minutes

### 1. A CBOM is an ingredients list for cryptography

A food label lists what's inside, so you can spot an allergen fast. A **bill of materials** does the same for a product. A **cryptographic bill of materials (CBOM)** lists the cryptography a system uses, so that when an algorithm becomes a problem, you can answer *"where do we use it?"* in minutes, not months.

```text
   +---------------------------------------------------------------+
   | CBOM: TLS on tls-legacy                                       |
   +---------------------------------------------------------------+
   | Where:         tls-legacy, port 443                           |
   | Used for:      key exchange (agreeing the secret key)         |
   | Algorithm:     ECDH with X25519, P-256 or P-384               |
   | Quantum-       YES: no post-quantum option offered            |
   | vulnerable?                                                   |
   | Found by:      testssl.sh, 6 Dec 2026                         |
   +---------------------------------------------------------------+
```

You'll fill in a table like this, with one row per thing you find.

### 2. How you'll build it

```text
  1. WHAT'S RUNNING?  -->  2. WHICH CRYPTO?  -->  3. WRITE IT DOWN  -->  4. SO WHAT?
     Find the servers       Ask each one how       One row per item       5 findings,
     and their open         it protects its        in the CBOM table      one sentence
     ports                  connections                                   each
     nmap (step 1)          testssl.sh and ssh     my_cbom.csv            (exercise)
                            (steps 2-4)            (step 5)
```

### 3. Servers have numbered doors, called ports

A server can offer several services at once. Each one listens on a numbered **port**, like a numbered door into a building. A **port scan** knocks on each door to see which ones open.

```text
           +-----------------------------+
           |       SERVER: tls-pq        |
           |                             |
   knock-->| door 22  (SSH)    CLOSED    |   nothing answers
   knock-->| door 443 (HTTPS)  OPEN      |   a website answers
           +-----------------------------+

   Common ports:  443 = websites (HTTPS, uses TLS)    22 = SSH
```

Knocking on someone else's doors without permission can be illegal, which is why this lab only scans the practice servers.

### 4. Words you'll see in this lab

| Word | Plain meaning |
|---|---|
| **nmap** | A free, widely used tool that finds which servers are up and which ports are open. |
| **testssl.sh** | A free tool that connects to a TLS server many times and reports everything it supports. The toolbox runs it as `testssl`. |
| **KEM** | Key encapsulation mechanism: a way of agreeing a key where one side locks up a secret using the other side's public key. ML-KEM, from the NIST standards lecture, is the post-quantum one. In testssl.sh's output, a KEM line means post-quantum or hybrid key exchange. |
| **Elliptic curves offered** | The classical key exchange methods a server accepts, such as X25519 or P-256. |
| **sig_algs** | Signature algorithms: how the server proves who it is (its certificate's key type). |
| **Cipher suite** | The set of algorithms used once the connection is set up, such as AES to encrypt the data. |
| **Forward secrecy** | Using a fresh, temporary key for every connection, so stealing the server's long-term key later doesn't unlock recordings of old connections. testssl.sh's `-f` checks this, and lists the key exchange methods along the way. |
| **CSV** | A plain-text table that opens in Excel or Google Sheets. |
| **CycloneDX** | An open standard for bills of materials. Version 1.6 added cryptography, so tools can read each other's CBOMs. |

## Before you start

```bash
cd environment
docker compose exec toolbox bash
mkdir -p ~/work/lab05 && cd ~/work/lab05
```

The last line makes a folder for your results and moves into it. `~/work` is shared with the `environment/work` folder on your computer.

Files in this folder:

| File | What it is |
|---|---|
| [`cbom_template.csv`](cbom_template.csv) | Blank CBOM table (headers only). Fill it in. |
| [`cbom_example.csv`](cbom_example.csv) | Completed example for the 5 practice targets |
| [`cbom_example.json`](cbom_example.json) | The same findings as a real CycloneDX 1.6 CBOM, validated against the official schema |

## Steps

### Step 1. What's running? (port discovery)

**What you're doing:** asking nmap to knock on doors 22 (SSH) and 443 (websites) on all five practice servers.

```bash
nmap -Pn -p 22,443 tls-pq tls-legacy tls-good ssh-pq ssh-legacy
```

```text
 nmap                          -> the port scanner
   -Pn                         -> don't check first whether each server is up; just scan it
   -p 22,443                   -> only knock on doors 22 and 443
   tls-pq tls-legacy ...       -> the five practice servers
```

**Look for:** which servers have `443/tcp open` (websites) and which have `22/tcp open` (SSH). That's your list of systems to check.

### Step 2. Try nmap's TLS check, and see its limits

**What you're doing:** nmap has a script, `ssl-enum-ciphers`, that lists a website's encryption settings. Run it against a classical server and then the post-quantum one.

```bash
nmap -Pn -p 443 --script ssl-enum-ciphers tls-legacy
nmap -Pn -p 443 --script ssl-enum-ciphers tls-pq
```

**Look for:** against `tls-legacy`, a list of cipher suites. Against `tls-pq`, **nothing about TLS at all**.

That's the lesson of this step: **a tool can quietly miss exactly what you're looking for.** nmap 7.95 doesn't understand post-quantum key exchange, so it reports nothing rather than an error. We tested both tools:

| Tool | Shows post-quantum key exchange? | Result against the practice targets |
|---|---|---|
| `nmap --script ssl-enum-ciphers` (7.95) | **No** | Against `tls-pq` it returned **no results at all**. Against classical servers it shows cipher suites with one curve, for example `(secp256r1)`, but not the list of key exchange methods. |
| `testssl.sh -f` (3.2.1) | **Yes** | Lists `KEMs offered: X25519MLKEM768` and the classical `Elliptic curves offered`. |

So this lab uses **testssl.sh** for key exchange. nmap is still useful for finding open ports.

### Step 3. Which crypto does each website use?

**What you're doing:** running testssl.sh against each of the three websites. Each scan takes about 10 seconds.

```bash
testssl --quiet --color 0 -f tls-pq:443
testssl --quiet --color 0 -f tls-legacy:443
testssl --quiet --color 0 -f tls-good:443
```

```text
 testssl                -> the TLS checking tool
   --quiet              -> skip the long banner at the start
   --color 0            -> plain text, no colours
   -f                   -> check forward secrecy, which lists the key exchange methods
   tls-pq:443           -> the server and port to check
```

Here's what a scan of `tls-pq` looks like, with the three lines that matter marked:

```text
 Testing robust forward secrecy (FS) -- omitting Null Authentication/Encryption, 3DES, RC4

 FS is offered (OK)           TLS_AES_256_GCM_SHA384           <- cipher suites:
                              TLS_CHACHA20_POLY1305_SHA256        how the data is
                              TLS_AES_128_GCM_SHA256              encrypted (fine)
 KEMs offered                 X25519MLKEM768                   <- 1. POST-QUANTUM key
                                                                     exchange offered
 Elliptic curves offered:     X25519                           <- 2. classical key
                                                                     exchange offered
 TLS 1.3 sig_algs offered:    ML-DSA-65                        <- 3. how the server
                                                                     proves who it is
```

**Look for:** the `KEMs offered` line. If it's there, the server offers post-quantum key exchange. **If there's no `KEMs offered` line at all, the server is classical only.** On `tls-legacy` and `tls-good`, that missing line is the finding.

To see only those lines, add `| grep -E "KEMs offered|Elliptic curves offered|sig_algs offered"` to the end of each command.

### Step 4. Which crypto does each SSH server use?

**What you're doing:** the same check as Lab 2, for both SSH servers in one go. The `for` loop runs the `ssh` command once for each server name.

```bash
for h in ssh-pq ssh-legacy; do echo "$h:"; ssh -v student@$h exit 2>&1 | grep -E "kex: algorithm|Remote protocol"; done
```

```text
 for h in ssh-pq ssh-legacy; do ... ; done  -> repeat for each server, calling it $h
 echo "$h:"                                 -> print the server's name as a heading
 ssh -v student@$h exit                     -> log in, report details, log out (Lab 2)
 | grep -E "kex: algorithm|Remote protocol" -> keep the key exchange and version lines
```

**Look for:** `mlkem768x25519-sha256` (post-quantum) or `curve25519-sha256` (classical), plus the server's software version, `OpenSSH_10.0p2`.

### Step 5. Write it down

**What you're doing:** copying the blank CBOM table into your work folder, so you can fill it in.

```bash
cp ~/labs/05-mini-crypto-inventory/cbom_template.csv ~/work/lab05/my_cbom.csv
```

On your own computer, open `environment/work/lab05/my_cbom.csv` in Excel or Google Sheets. Add **one row per thing you found**, and compare yours with [`cbom_example.csv`](cbom_example.csv).

Here's how to read one row of the example. The columns fall into four groups:

```text
  WHAT IS IT?               WHERE?           HOW DOES IT WORK?             IS IT A PROBLEM?
  +-----------------------+ +--------------+ +---------------------------+ +-----------------+
  | bom-ref:              | | Where found: | | Primitive: key-agree      | | Quantum-        |
  |   proto-tls-legacy    | |  tls-legacy: | | Algorithm: ECDH           | | vulnerable: Yes |
  | Asset name:           | |  443         | | Key size or curve:        | |                 |
  |   TLS on tls-legacy   | | Owner: Lab   | |   X25519; P-256; P-384    | | Notes: No PQ    |
  | Asset type: protocol  | |              | | Protocol: TLS 1.2 and 1.3 | | group offered   |
  +-----------------------+ +--------------+ +---------------------------+ +-----------------+
```

| Column | What to write |
|---|---|
| **bom-ref** | A short, unique label you make up, such as `proto-tls-pq`. Other rows can refer to it. |
| **Asset type** | What kind of thing it is: a `protocol` (TLS, SSH), a `certificate`, or an `algorithm`. |
| **Primitive** | What the cryptography does: `kem` (post-quantum key agreement), `key-agree` (classical key agreement) or `signature`. |
| **Quantum-vulnerable** | `Yes`, `No`, or `Partly` (for example, post-quantum key exchange but a classical certificate). |
| **Source tool, Date found** | How you know. Anyone checking your inventory can repeat it. |

### Exercise: your first 5 findings

A CBOM row is evidence. A **finding** turns it into a sentence a manager can act on. Write 5, one sentence each, in this format:

> **[System]** uses **[algorithm]** for **[purpose]**. This is **[quantum-vulnerable / post-quantum]** because **[reason]**. Suggested action: **[action]**.

```text
   "tls-legacy uses ECDH (X25519, P-256, P-384) for TLS key exchange.
    \________/      \_________________________/     \______________/
      SYSTEM                 ALGORITHM                  PURPOSE

    This is quantum-vulnerable because no post-quantum group is offered.
            \________________/         \______________________________/
                 VERDICT                            REASON

    Suggested action: upgrade to OpenSSL 3.5+ and enable X25519MLKEM768."
                      \_______________________________________________/
                                           ACTION
```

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

## Reading your results

```text
  SERVER       KEY EXCHANGE                     POST-QUANTUM?   NOTE
  tls-pq       X25519MLKEM768 (+ X25519)        YES             also an ML-DSA certificate
  tls-legacy   X25519, P-256, P-384             NO              P-256 CA: affected in March (Lab 4)
  tls-good     X25519, P-256, P-384             NO              passes Lab 4, still not PQ
  ssh-pq       mlkem768x25519-sha256            YES
  ssh-legacy   curve25519-sha256                NO              client shows a warning (Lab 2)
```

- **`KEMs offered: X25519MLKEM768`** = post-quantum key exchange is available. No "KEMs offered" line = classical only.
- `tls-good` passes the Chrome P-256 CA check (Lab 4) but is still **not** post-quantum for key exchange. "Not affected by March 2027" and "quantum-safe" are different questions.
- In the CBOM, the post-quantum items get `nistQuantumSecurityLevel: 3` and the classical ones `0`. That one field lets a tool sort your inventory by quantum risk.
- A scan only sees what's exposed on the network. Libraries inside applications (bonus lab [B4](../../bonus/B4-find-hardcoded-crypto/README.md)), stored data and hardware keys need other discovery methods.

### CSV or JSON? The same inventory, two formats

```text
   cbom_example.csv                         cbom_example.json
   for people                               for tools
   +----------------------------------+     +-----------------------------------+
   | Asset name | Primitive | Q-vuln. |     | "name": "ECDH X25519",            |
   |------------|-----------|---------|     | "primitive": "key-agree",         |
   | TLS on ... | key-agree | Yes     |     | "nistQuantumSecurityLevel": 0     |
   +----------------------------------+     +-----------------------------------+
   Open in Excel. Easy to fill in           The CycloneDX 1.6 standard. Scanners,
   and share with managers.                 asset tools and vendors can read it.
```

You only need the CSV for this course. The JSON shows what a real, machine-readable CBOM looks like.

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
| I can't find `my_cbom.csv` on my computer | It's in the `environment/work/lab05` folder of the repository you downloaded. On Linux, see the `Permission denied` row in [SETUP.md](../../SETUP.md). |

## For your capstone

Your 5 findings and your CBOM rows go into **1 Crypto inventory**. Aim for 10+ systems across Labs 1, 2, 4 and 5.

## Where this fits

- **Builds on:** the lecture *Developing A Quantum Risk Strategy → Discovery and Inventory*. Your findings from Labs 1, 2 and 4 become the first rows of your inventory.
- **Next:** [Lab 6](../06-mosca-calculator/README.md). An inventory tells you *where* quantum-vulnerable cryptography is. Next you decide *which data is at risk first*, using Mosca's inequality.
