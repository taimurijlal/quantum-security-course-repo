// Key agreement with the billing service. (Lab B4 sample: deliberately quantum-vulnerable.)
const crypto = require('crypto');

// Finding: ECDH on prime256v1 (P-256)
const ecdh = crypto.createECDH('prime256v1');
ecdh.generateKeys();

// Finding: RSA key pair generation, 2048 bits
const { publicKey, privateKey } = crypto.generateKeyPairSync('rsa', { modulusLength: 2048 });

// Finding: classical Diffie-Hellman group
const dh = crypto.getDiffieHellman('modp14');

module.exports = { ecdh, publicKey, privateKey, dh };
