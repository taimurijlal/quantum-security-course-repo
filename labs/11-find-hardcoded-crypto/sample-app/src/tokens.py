"""Signs session tokens. (Lab 11 sample: deliberately uses quantum-vulnerable crypto.)"""
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, padding, rsa


def new_signing_key():
    # Finding: ECDSA on curve P-256 (SECP256R1) - quantum-vulnerable signature
    return ec.generate_private_key(ec.SECP256R1())


def new_legacy_key():
    # Finding: RSA-2048 - quantum-vulnerable
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def sign_token(key, token: bytes) -> bytes:
    return key.sign(token, ec.ECDSA(hashes.SHA256()))


def encrypt_for_partner(partner_public_key, data: bytes) -> bytes:
    # Finding: RSA-OAEP encryption - harvest-now-decrypt-later risk
    return partner_public_key.encrypt(
        data, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
