# Lab B4 – Find hard-coded crypto

> Last verified: 6 December 2026 · Tested with Semgrep 1.188.0 and GNU grep in the lab toolbox

> ⚠️ Scan only code you own or are authorised to review. See [SAFETY.md](../../SAFETY.md).

## Track and time

Bonus (optional) · developer (the `grep` part works for everyone) · 20 minutes

## Goal

Scan a small, deliberately vulnerable sample app for quantum-vulnerable cryptography (RSA, ECDSA, ECDH, P-256, classical Diffie-Hellman). Use a proper static-analysis tool (Semgrep) and a plain `grep` fallback.

## Why this matters

Network scans (Lab 6) only see what's on the wire. Much of the cryptography that needs replacing is **inside application code and configuration**: signing tokens, encrypting files, calling partner APIs. Finding it is what makes crypto-agility possible. This lab links to the course module *Developing A Quantum Risk Strategy → Discovery and Inventory*.

## Before you start

```bash
cd environment
docker compose exec toolbox bash
cd ~/bonus/B4-find-hardcoded-crypto
```

| File | What it is |
|---|---|
| [`sample-app/`](sample-app/) | A fake patient-portal backend in Python, JavaScript and Java, plus a TLS config file. It contains 12 deliberate findings and one file that's fine (`storage.py`, AES-256-GCM). |
| [`quantum-vulnerable-crypto.yml`](quantum-vulnerable-crypto.yml) | Semgrep rules written for this lab |

### Tool choice

We first evaluated IBM's open-source **CBOMkit / sonar-cryptography**. sonar-cryptography is a plugin for a SonarQube server, and CBOMkit runs as several cooperating services, which is too heavy to run reasonably inside the student toolbox. So this lab uses **Semgrep** with our own rules, plus `grep`. If your organisation already runs SonarQube, sonar-cryptography is worth a look: it produces a CycloneDX CBOM directly.

## Steps

### Option A – Semgrep (developers)

1. Run the lab rules against the sample app:
   ```bash
   semgrep scan --metrics=off --disable-version-check --config quantum-vulnerable-crypto.yml sample-app
   ```
2. Read each finding: the rule, the file, the line, and the message about what to record.
3. Open `quantum-vulnerable-crypto.yml` and read one rule. Each rule is a code pattern (for example `rsa.generate_private_key(...)`) plus a message.

### Option B – grep (everyone)

4. Find lines that mention common quantum-vulnerable algorithms, skipping comment lines:
   ```bash
   grep -rniE "rsa|ecdsa|ecdh|secp256r1|prime256v1|diffiehellman" sample-app --include=*.py --include=*.js --include=*.java --include=*.conf | grep -viE "^\S+:[0-9]+:\s*(#|//)"
   ```
5. List just the files that need a closer look:
   ```bash
   grep -rliE "rsa|ecdsa|ecdh|secp256r1|prime256v1|diffiehellman" sample-app | sort
   ```

## Expected output

Captured in the lab toolbox on 6 December 2026.

**Step 1, Semgrep (summary and first findings):**
```
Ran 6 rules on 5 files: 12 findings.

    sample-app/config/tls.conf
     ❱ config-p256-or-rsa
          Configuration mentions P-256 or RSA-2048. Check the certificate chain and key exchange (Labs 4 and
          6).
            3┆ ssl_ecdh_curve prime256v1;
            5┆ # The server certificate is RSA 2048
            6┆ ssl_certificate /etc/ssl/portal-rsa2048.crt;
    sample-app/src/Signer.java
    ❯❱ java-classical-pubkey
          Java classical public-key algorithm (RSA/EC/ECDSA, quantum-vulnerable).
            9┆ KeyPairGenerator kpg = KeyPairGenerator.getInstance("EC");
           12┆ Signature sig = Signature.getInstance("SHA256withECDSA");
           14┆ KeyPairGenerator rsa = KeyPairGenerator.getInstance("RSA");
    sample-app/src/keyexchange.js
    ❯❱ js-node-ecdh-or-rsa
          Node.js classical key agreement or RSA key generation (quantum-vulnerable).
            5┆ const ecdh = crypto.createECDH('prime256v1');
            9┆ const { publicKey, privateKey } = crypto.generateKeyPairSync('rsa', { modulusLength: 2048
               });
           12┆ const dh = crypto.getDiffieHellman('modp14');
    sample-app/src/tokens.py
    ❯❱ python-ec-keygen
            8┆ return ec.generate_private_key(ec.SECP256R1())
    ❯❱ python-rsa-keygen
           13┆ return rsa.generate_private_key(public_exponent=65537, key_size=2048)
   ❯❯❱ python-rsa-oaep-encrypt
          RSA encryption of data - harvest-now-decrypt-later risk. Consider ML-KEM key wrapping (Lab B3).
           22┆ return partner_public_key.encrypt(
```

**Step 4, grep:**
```
sample-app/config/tls.conf:3:ssl_ecdh_curve prime256v1;
sample-app/config/tls.conf:4:ssl_ciphers ECDHE-RSA-AES128-GCM-SHA256;
sample-app/config/tls.conf:6:ssl_certificate /etc/ssl/portal-rsa2048.crt;
sample-app/src/tokens.py:3:from cryptography.hazmat.primitives.asymmetric import ec, padding, rsa
sample-app/src/tokens.py:8:    return ec.generate_private_key(ec.SECP256R1())
sample-app/src/tokens.py:13:    return rsa.generate_private_key(public_exponent=65537, key_size=2048)
sample-app/src/tokens.py:17:    return key.sign(token, ec.ECDSA(hashes.SHA256()))
sample-app/src/Signer.java:10:        kpg.initialize(new ECGenParameterSpec("secp256r1"));
sample-app/src/Signer.java:12:        Signature sig = Signature.getInstance("SHA256withECDSA");
sample-app/src/Signer.java:14:        KeyPairGenerator rsa = KeyPairGenerator.getInstance("RSA");
sample-app/src/Signer.java:15:        rsa.initialize(2048);
sample-app/src/keyexchange.js:5:const ecdh = crypto.createECDH('prime256v1');
sample-app/src/keyexchange.js:6:ecdh.generateKeys();
sample-app/src/keyexchange.js:9:const { publicKey, privateKey } = crypto.generateKeyPairSync('rsa', { modulusLength: 2048 });
sample-app/src/keyexchange.js:12:const dh = crypto.getDiffieHellman('modp14');
sample-app/src/keyexchange.js:14:module.exports = { ecdh, publicKey, privateKey, dh };
```

**Step 5:**
```
sample-app/config/tls.conf
sample-app/src/Signer.java
sample-app/src/keyexchange.js
sample-app/src/tokens.py
```

## What it means

- Semgrep understands code structure, so it found the **12 real uses** and ignored the AES-only `storage.py`. It also caught `encrypt(... OAEP ...)`: RSA encryption of data is the most urgent pattern, because of harvest-now-decrypt-later.
- `grep` is noisier. It matches imports, variable names (`ecdh.generateKeys()`) and exports, and it would miss algorithms named in other ways. It's still a fast, free first pass that anyone can run.
- Neither tool finds everything. Crypto inside third-party libraries, binaries or cloud services needs a dependency inventory and vendor questions.
- Every finding is a **lead**: record it, find the owner, and decide whether it needs migrating.

## Troubleshooting

| Problem | Fix |
|---|---|
| Semgrep tries to reach the internet | Keep `--metrics=off` and use the local `--config` file. |
| `semgrep: command not found` | You're not in the toolbox, or the image is old. Rebuild with `docker compose build toolbox`. |
| grep shows nothing | Check you're in `~/bonus/B4-find-hardcoded-crypto`. |

## For your capstone

Add one inventory row per real finding in **1 Crypto inventory** (asset type *library*), with the file, algorithm and owner.
