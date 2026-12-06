"""ML-KEM-768 key encapsulation, then AES-256-GCM key wrapping (Lab B3).

Same pattern as the course's MedSecure case study: ML-KEM protects the key,
AES protects the data. Requires cryptography==51.0.1 (pre-installed in the toolbox).
"""
import os
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# 1. Recipient (e.g. the records server) creates an ML-KEM-768 key pair once.
recipient_key = MLKEM768PrivateKey.generate()
public_key = recipient_key.public_key()

# 2. Sender encapsulates: gets a 32-byte shared secret plus a ciphertext to send.
shared_secret, kem_ciphertext = public_key.encapsulate()

# 3. Sender wraps a random AES-256 data key with the shared secret.
data_key = AESGCM.generate_key(bit_length=256)
nonce = os.urandom(12)
wrapped_key = AESGCM(shared_secret).encrypt(nonce, data_key, b"patient-records-v1")

# 4. Recipient decapsulates the ciphertext to recover the same secret, then unwraps.
recovered_secret = recipient_key.decapsulate(kem_ciphertext)
unwrapped_key = AESGCM(recovered_secret).decrypt(nonce, wrapped_key, b"patient-records-v1")

print("ML-KEM-768 public key bytes:", len(public_key.public_bytes_raw()))
print("KEM ciphertext bytes:       ", len(kem_ciphertext))
print("Shared secret bytes:        ", len(shared_secret))
print("Wrapped AES-256 key bytes:  ", len(wrapped_key), "(32-byte key + 16-byte GCM tag)")
print("Secrets match:              ", shared_secret == recovered_secret)
print("Data key recovered:         ", unwrapped_key == data_key)
