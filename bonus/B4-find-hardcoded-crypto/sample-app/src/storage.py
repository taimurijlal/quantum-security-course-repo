"""Encrypts records at rest. (Lab B4 sample: this one is fine - AES-256-GCM.)"""
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def encrypt_record(key: bytes, record: bytes) -> bytes:
    nonce = os.urandom(12)
    return nonce + AESGCM(key).encrypt(nonce, record, None)
