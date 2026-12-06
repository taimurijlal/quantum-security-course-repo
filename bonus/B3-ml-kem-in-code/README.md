# Lab B3 – ML-KEM in code

> Last verified: 6 December 2026 · Tested with Python 3.13.5 and `cryptography` 51.0.1 (OpenSSL 3.5.10) in the lab toolbox

> ⚠️ Teaching code only. See [SAFETY.md](../../SAFETY.md). Production systems should use a reviewed protocol (TLS, HPKE) rather than hand-built key wrapping.

## Track and time

Bonus (optional) · developer · 20 minutes

## Goal

Use **ML-KEM-768** (FIPS 203) in about 15 lines of Python: generate a key pair, encapsulate, decapsulate, and use the shared secret to wrap an **AES-256-GCM** data key.

## Why this matters

This is the pattern from the course's **MedSecure Health** case study: keep using AES for the data, but protect the AES key with a post-quantum KEM instead of RSA. It's how most stored data will move to post-quantum protection. This lab links to the course module *NIST PQC Standards – Case Study*.

## Before you start

```bash
cd environment
docker compose exec toolbox bash
cd ~/bonus/B3-ml-kem-in-code
```

### Library choice

The toolbox uses **`cryptography` 51.0.1**, the most widely used Python crypto library. Its `MLKEM768PrivateKey` and `MLKEM1024PrivateKey` classes install cleanly with `pip` and need no compiling. The alternative, `liboqs-python` (Open Quantum Safe), needs the C library `liboqs` built separately, so we didn't use it.

### Words used in this lab

- **KEM (key encapsulation mechanism)**: instead of agreeing on a key (like Diffie-Hellman), the sender "encapsulates" a fresh random secret to the recipient's public key. Only the recipient's private key can "decapsulate" it.
- **Key wrapping**: encrypting one key with another.

## Steps

1. Read the script [`mlkem_wrap.py`](mlkem_wrap.py). The core is these lines:
   ```python
   recipient_key = MLKEM768PrivateKey.generate()                 # 1. key pair
   public_key = recipient_key.public_key()
   shared_secret, kem_ciphertext = public_key.encapsulate()      # 2. sender
   data_key = AESGCM.generate_key(bit_length=256)                # 3. wrap AES key
   nonce = os.urandom(12)
   wrapped_key = AESGCM(shared_secret).encrypt(nonce, data_key, b"patient-records-v1")
   recovered_secret = recipient_key.decapsulate(kem_ciphertext)  # 4. recipient
   unwrapped_key = AESGCM(recovered_secret).decrypt(nonce, wrapped_key, b"patient-records-v1")
   ```
2. Run it:
   ```bash
   python3 mlkem_wrap.py
   ```
3. Tamper test. Change one bit of the ciphertext and check that decapsulation gives a **different** secret:
   ```bash
   python3 -c "
   from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
   k = MLKEM768PrivateKey.generate(); s, c = k.public_key().encapsulate()
   bad = bytearray(c); bad[0] ^= 1
   print('tampered ciphertext gives same secret:', k.decapsulate(bytes(bad)) == s)"
   ```
4. Optional: switch to the CNSA 2.0 level by changing `MLKEM768PrivateKey` to `MLKEM1024PrivateKey` in a copy of the script (`cp mlkem_wrap.py ~/work/` first; the labs folder is read-only). Compare the sizes.

## Expected output

Captured in the lab toolbox on 6 December 2026.

**Step 2:**
```
ML-KEM-768 public key bytes: 1184
KEM ciphertext bytes:        1088
Shared secret bytes:         32
Wrapped AES-256 key bytes:   48 (32-byte key + 16-byte GCM tag)
Secrets match:               True
Data key recovered:          True
```

**Step 3:**
```
tampered ciphertext gives same secret: False
```

**Step 4 (ML-KEM-1024 copy, first two lines):**
```
ML-KEM-1024 public key bytes: 1568
KEM ciphertext bytes:        1568
```

## What it means

- The **1,184-byte public key** is the ML-KEM-768 half of the 1,216-byte browser key share you saw in Lab 2. The other 32 bytes are X25519.
- The **1,088-byte ciphertext** is what you'd store next to the encrypted data, or send over the network.
- A tampered ciphertext doesn't cause an error. ML-KEM quietly returns a different, unrelated secret ("implicit rejection"). The AES-GCM step then fails to decrypt, which is how you'd detect it.
- In a real system you'd also run the shared secret through a key-derivation function (HKDF) and store the nonce with the wrapped key. Hybrid designs combine ML-KEM with X25519, as TLS does.

## Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: ...mlkem` | Your `cryptography` is too old. In the toolbox it's pinned to 51.0.1; outside, run `pip install cryptography==51.0.1`. |
| `UnsupportedAlgorithm` | The OpenSSL library under `cryptography` doesn't support ML-KEM. Use the toolbox. |
| `Read-only file system` when editing | Copy the script to `~/work` first. |

## For your capstone

In your roadmap, note which stored-data systems wrap keys with RSA today (backups, document vaults, databases). They are candidates for exactly this change.
