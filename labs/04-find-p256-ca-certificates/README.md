# Lab 4 – Find P-256 CA certificates

> Last verified: 7 December 2026 · Tested with OpenSSL 3.5.10 and GNU coreutils 9.7 (csplit) in the lab toolbox

> ⚠️ **Only test systems you own or are authorised to test.** Read [SAFETY.md](../../SAFETY.md) first.

## Track and time

Track 2 (command line) · 15 minutes

## Goal

Find out whether a website's certificate chain contains a **CA certificate with an ECDSA P-256 key**. Practise on two lab servers, one affected and one not, and then (optionally) on a site you own.

## Why this matters

From **15 March 2027**, Chrome and Edge will block certificates whose chain includes **any CA certificate with an ECDSA P-256 key**: the intermediate **or** the root. The site's own (leaf) key isn't checked yet. Chrome recommends P-384 or RSA-3072+ for CA keys. A site with an affected chain will show a full-page warning, so this is an outage risk with a fixed date. This lab links to the course module *The Week Everything Accelerated → Deadlines Hitting In 2027*.

**You don't need to understand every character of the commands.** Copy and paste them. Each step tells you what it does and which line of the result to look at.

## The ideas in 5 minutes

### 1. A certificate chain is a chain of signatures

You met this on the slide *Certificate Chains: What Changes On 15 March*. A website's certificate is its ID card. Your browser trusts it because it was signed by a **certificate authority (CA)**, and that CA was signed by another CA your browser already trusts.

```text
  +--------------------------------+
  | ROOT CA                        |   Already on your computer, in the
  | e.g. "ISRG Root X2"            |   browser's TRUST STORE.
  +--------------------------------+   Usually NOT sent by the website.
                  |
                  | signs
                  v
  +--------------------------------+
  | INTERMEDIATE CA                |   Sent by the website.
  | e.g. "Let's Encrypt E7"        |   Does the day-to-day signing,
  +--------------------------------+   so the root can stay offline.
                  |
                  | signs
                  v
  +--------------------------------+
  | LEAF: the website's own        |   Sent by the website.
  | certificate, e.g. example.com  |   Names the site.
  +--------------------------------+
```

Every certificate in the chain contains a **public key**, and each key uses an algorithm. For most websites today that's ECDSA on an elliptic curve, such as **P-256** or **P-384**, or RSA.

### 2. What Chrome and Edge check from 15 March 2027

```text
                       Key on P-256?      Blocked?
  ROOT CA          ->  yes           ->   YES, the whole chain is blocked
  INTERMEDIATE CA  ->  yes           ->   YES, the whole chain is blocked
  LEAF             ->  yes           ->   no (leaf keys aren't checked, yet)
```

So the question this lab answers is: **"Is any CA in my chain (the intermediate or the root) on P-256?"**

### 3. One curve, three names

Different tools use different names for the same curve. Treat each row as one thing:

| The curve | Also written as | Chrome's view for a CA key from 15 March 2027 |
|---|---|---|
| **P-256** | `prime256v1`, `secp256r1`, `NIST CURVE: P-256` | Blocked |
| **P-384** | `secp384r1`, `NIST CURVE: P-384` | Fine (recommended) |

### 4. Words you'll see in this lab

| Word | Plain meaning |
|---|---|
| **Subject** | Who the certificate belongs to. Shown as `subject=` or `s:`. |
| **Issuer** | Who signed it: the CA one level up the chain. Shown as `i:`. |
| **CN, O** | Parts of a name: **CN** is the common name (for example the website), **O** is the organisation. |
| **Trust store** | The list of root CAs your computer or browser trusts. It comes with your operating system or browser. |
| **PEM** | The text format certificates are usually saved in. Each one starts with `-----BEGIN CERTIFICATE-----`. |
| **`id-ecPublicKey`** | OpenSSL's way of saying "this key uses elliptic-curve cryptography". The next line says which curve. |

## Before you start

1. Start the lab environment ([SETUP.md](../../SETUP.md)), then open the toolbox:
   ```bash
   cd environment
   docker compose exec toolbox bash
   ```
2. You'll use two practice servers:
   - **`tls-legacy`**: its intermediate CA uses **P-256**. This is the *affected* example.
   - **`tls-good`**: its CAs use **P-384**. This is the *not affected* example.

### What you'll do

```text
  1. DOWNLOAD     2. SPLIT        3. READ          4. FIND THE      5. DECIDE
  the chain  -->  it into    -->  each key   -->   ROOT and its -->  Is any CA
  the server      one file        type             key type          on P-256?
  sends           per cert
  (step 1)        (step 2)        (steps 3-4)      (steps 5, 7-8)
```

You do this twice: first for `tls-legacy`, then for `tls-good` (step 6).

## Steps

### Step 1. Download the chain from the affected server

**What you're doing:** making a folder for your results, then connecting to `tls-legacy` and saving every certificate it sends into a file called `chain.txt`.

```bash
mkdir -p ~/work/lab04/legacy && cd ~/work/lab04/legacy
openssl s_client -connect tls-legacy:443 -showcerts </dev/null > chain.txt
```

```text
 mkdir -p ~/work/lab04/legacy     -> make a folder (~/work is shared with your computer)
 cd ~/work/lab04/legacy           -> go into it
 openssl s_client                 -> connect like a browser (as in Lab 2)
   -connect tls-legacy:443        -> to the server tls-legacy, on the web port
   -showcerts                     -> print EVERY certificate the server sends
   </dev/null                     -> send nothing, so it disconnects straight away
   > chain.txt                    -> save the output into the file chain.txt
```

**You'll see some `verify error` lines on screen. That's expected.** This time we didn't give `-CAfile`, so the toolbox doesn't trust the lab's test root. It doesn't stop the download.

### Step 2. Split the file into one certificate per file

**What you're doing:** `chain.txt` holds several certificates one after another. `csplit` cuts the file at every `BEGIN CERTIFICATE` line, so each certificate gets its own file. `ls` lists the files it made.

```bash
csplit -s -z -f cert- chain.txt '/BEGIN CERTIFICATE/' '{*}'
ls cert-*
```

```text
   chain.txt                                   after csplit
  +-----------------------------------------+
  | CONNECTED(00000003)                     |   ->   cert-00   connection details,
  | Certificate chain                       |                  NOT a certificate
  |  0 s:CN=tls-legacy ...   <- summary     |
  |    a:PKEY: ...              of cert 0   |
  +-----------------------------------------+
  | -----BEGIN CERTIFICATE-----             |   ->   cert-01   the LEAF
  |   ... certificate 0, the leaf ...       |
  | -----END CERTIFICATE-----               |
  |  1 s:CN=Lab P-256 Inter... <- summary   |
  |    a:PKEY: ...              of cert 1   |
  +-----------------------------------------+
  | -----BEGIN CERTIFICATE-----             |   ->   cert-02   the INTERMEDIATE CA
  |   ... certificate 1, the intermediate   |
  | -----END CERTIFICATE-----               |
  | Server certificate ... (more details)   |
  +-----------------------------------------+
```

**Look for:** `cert-00  cert-01  cert-02`.

### Step 3. Show each certificate's name and key type

**What you're doing:** for each file, `openssl x509` reads the certificate, and `grep` keeps three lines: whose certificate it is, the key type, and the curve.

```bash
for c in cert-*; do openssl x509 -in "$c" -noout -subject -text 2>/dev/null | grep -E "subject=|Public Key Algorithm|NIST CURVE"; done
```

```text
 for c in cert-*; do ... ; done   -> repeat the command for each file cert-00, cert-01, ...
 openssl x509 -in "$c"            -> read the certificate in that file
   -noout -subject -text          -> print its name and details (not the raw PEM)
   2>/dev/null                    -> hide error messages (cert-00 isn't a certificate)
 | grep -E "A|B|C"                -> only show lines containing A, B or C
```

**`cert-00` prints nothing. That's expected.** It's the connection details, not a certificate.

**Look for:** the `NIST CURVE` line under the certificate with `Intermediate CA` in its name.

### Step 4. A quicker summary

**What you're doing:** the same information, read straight from `chain.txt`. Above each certificate, OpenSSL wrote a short summary of it (see the diagram in step 2). `grep` picks out the `s:` (subject) and `a:` (key) lines, one pair per certificate the server sent.

```bash
grep -E " s:| a:PKEY" chain.txt
```

**Look for:** `prime256v1` on the `a:PKEY` line of certificate **1**, the intermediate.

### Step 5. Find the root's name

**What you're doing:** servers usually don't send the root, but each certificate names its **issuer** on an `i:` line. The **last** `i:` line is the issuer of the top certificate the server sent, which is the root. `tail -1` keeps just that last line.

```bash
grep " i:" chain.txt | tail -1
```

**Look for:** the root's name after `CN=`.

### Step 6. Repeat for the not-affected server

**What you're doing:** steps 1–5 again, for `tls-good`, in a new folder.

```bash
mkdir -p ~/work/lab04/good && cd ~/work/lab04/good
openssl s_client -connect tls-good:443 -showcerts </dev/null > chain.txt
csplit -s -z -f cert- chain.txt '/BEGIN CERTIFICATE/' '{*}'
for c in cert-*; do openssl x509 -in "$c" -noout -subject -text 2>/dev/null | grep -E "subject=|Public Key Algorithm|NIST CURVE"; done
grep -E " s:| a:PKEY" chain.txt
grep " i:" chain.txt | tail -1
```

**Look for:** `P-384` (or `secp384r1`) on the intermediate this time.

### Find the root's key type (the root isn't sent)

Chrome checks the root too, so you need its key type. The root lives in a trust store, not in `chain.txt`:

```text
   chain.txt (from the server)          trust store (on the computer)
   +-------------------------+          +---------------------------+
   | 0  leaf                 |          | ...                       |
   | 1  intermediate         |          | Lab P-384 Root CA         | <- step 7
   |    i: Lab P-384 Root CA | ------>  | ISRG Root X2              | <- step 8
   +-------------------------+   look   | ... 148 roots in all      |
     names the root,               up   +---------------------------+
     but doesn't include it        by name
```

### Step 7. Lab servers: look up the lab's test root

**What you're doing:** the lab's test roots aren't in the normal trust store. They're in `/lab-certs`. This prints the root's name and curve.

```bash
openssl x509 -in /lab-certs/p384-root.crt -noout -subject -text | grep -E "subject=|Public Key Algorithm|NIST CURVE"
```

**Look for:** `NIST CURVE: P-384`.

### Step 8. Real sites: look up the root by name

**What you're doing:** take the root name from step 5 and look it up in the toolbox's trust store, which holds one file per root, named after it. Here's the example for Let's Encrypt's *ISRG Root X2*:

```bash
openssl x509 -in /etc/ssl/certs/ISRG_Root_X2.pem -noout -subject -text | grep -E "subject=|Public Key Algorithm|NIST CURVE"
```

If you can't find the file, search for the root name on <https://crt.sh>, a free public website that lists every publicly trusted certificate and shows its key type.

### Step 9 (optional). A site you own

Repeat steps 1–5 with your own hostname, for example `openssl s_client -connect www.example.com:443 -showcerts </dev/null > chain.txt`. **Only do this for sites you own or are authorised to test.**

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

## Reading your results

### How to read the step 4 summary

```text
  0 s:CN=tls-legacy, O=Quantum Security Labs TEST ONLY
  |  \___________________________________________/
  |        subject: whose certificate this is
  |
  +-- position in the chain: 0 = leaf, 1 = intermediate, and so on

    a:PKEY: EC, (prime256v1); sigalg: ecdsa-with-SHA256
            \_/  \________/   \______________________/
             |        |                  |
             |        |                  +-- how its issuer signed it
             |        +-- the curve: prime256v1 = P-256
             +-- EC = elliptic-curve key

    i:CN=Lab P-384 Root CA (TEST ONLY), ...
      \_________________________________/
         issuer: who signed it. The last i: line names the root.
```

### Your two chains, side by side

```text
              tls-legacy                       tls-good

  ROOT        Lab P-384 Root CA                Lab P-384 Root CA
              P-384           ok               P-384           ok
                |                                |
  INTER-      Lab P-256 Intermediate CA        Lab P-384 Intermediate CA
  MEDIATE     P-256           BLOCKED          P-384           ok
                |                                |
  LEAF        tls-legacy                       tls-good
              P-256           not checked      P-256           not checked

  VERDICT     AFFECTED: blocked from           NOT AFFECTED
              15 March 2027
```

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
| `cert-*: No such file or directory` | You're in a different folder from step 1. Run the `cd` line from step 1 (or step 6) again. |
| Real site shows a different certificate than expected | Add `-servername yourhost` to step 1. OpenSSL normally sends the name automatically when you connect by hostname. |

## For your capstone

For every public site you own, add a row to **3 P-256 CA findings**: leaf, intermediate and root key types, *affected yes/no*, expiry date and action. Keep `chain.txt` as evidence.

## Where this fits

- **Builds on:** the lecture *Deadlines Hitting In 2027*, the `openssl s_client` skills from [Lab 2](../02-quantum-safe-connections/README.md), and the "check our certificate chains" action from [Lab 3](../03-nsa-advisory-tabletop/README.md).
- **Next:** [Lab 5](../05-mini-crypto-inventory/README.md). You've now checked connections and certificates one at a time. Next you record everything in one place: a crypto inventory.
