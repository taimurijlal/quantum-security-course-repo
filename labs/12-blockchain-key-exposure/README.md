# Lab 12 – Blockchain key exposure

> Last verified: 6 December 2026 (example transactions checked on mempool.space)

## Track and time

Track 3 (Developer track, but no code needed) · 15 minutes

## Goal

Use a public block explorer to see the difference between a Bitcoin output whose **public key is visible** and one where only a **hash** of the key is visible. Then explain why that difference decides which coins are at risk from a future quantum computer.

## Why this matters

The main quantum risk to Bitcoin is **Shor's algorithm** recovering a private key from a public key that's visible on the blockchain. **"Quantum mining" is not the main risk**: mining is hashing, Grover's algorithm gives only a square-root speed-up, and specialised mining hardware is extremely fast. This lab links to the course module *The Quantum Threat To Blockchain → The Real Blockchain Risk: Exposed Keys*.

## Before you start

- A web browser. You'll use the public explorer <https://mempool.space> (read-only; no account needed).
- No wallet, no coins, no code.
- **This lab is educational only. It is not investment advice.** The examples are famous, non-personal outputs. Don't look up or record addresses belonging to people you know.

### Words used in this lab

- **Output**: a "coin" on the Bitcoin blockchain, locked by a small script.
- **Public key**: the part of a key pair that anyone may see. With a big enough quantum computer, Shor's algorithm could compute the private key from it.
- **Hash**: a one-way fingerprint. A quantum computer gives no useful shortcut to reverse a hash.
- **P2PK** (pay-to-public-key): an early output type that puts the public key itself on the chain.
- **P2PKH** (pay-to-public-key-hash): an output type that shows only a hash of the public key, until the coins are spent.
- **Taproot (P2TR)**: a newer output type, from 2021, whose address contains a (tweaked) public key.

## Steps

### Part A – A public key that is exposed: the genesis block

1. Open the genesis block's coinbase transaction:
   <https://mempool.space/tx/4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b>
2. Look at the single output (50 BTC). Expand the details (**Details** / script view) and find the **ScriptPubKey**.
3. You'll see a long hex value followed by `OP_CHECKSIG`. That long value **is the public key**.

   `[SCREENSHOT: mempool.space genesis transaction, output script expanded, showing type P2PK and the 65-byte public key]`

### Part B – A key that is not exposed: an unspent hash-based address

4. Open: <https://mempool.space/address/1BitcoinEaterAddressDontSendf59kuE>
   This is a famous "burn" address: a valid-looking address that nobody has the key for. People send coins there to destroy them on purpose.
5. Note the type (**P2PKH**) and that **no transactions spend from it**. The blockchain holds only a hash of a public key; no public key has ever been revealed.

   `[SCREENSHOT: mempool.space address page for 1BitcoinEater… showing P2PKH and zero spent outputs]`

### Part C – Address reuse and Taproot (discussion)

6. Open the genesis **address**: <https://mempool.space/address/1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa>
   Tens of thousands of later payments were sent here as tributes. These later outputs are P2PKH, so on their own they show only a hash. But the matching public key is **already public** because of the genesis output in Part A. So every coin sent to this address shares the same exposure. **Address reuse after a key is revealed is how many ordinary users become exposed.**
7. Open any recent block on the mempool.space home page and find an output whose address starts with `bc1p`. That is **Taproot (P2TR)**. The address encodes a tweaked public key, so it's exposed from the moment the coins arrive. You don't need to record the address.

## Expected output

What mempool.space showed for these outputs on 6 December 2026:

```
Genesis coinbase output (tx 4a5e1e4b…a33b, output 0)
  type:   p2pk
  value:  5000000000 sats (50 BTC)
  script: OP_PUSHBYTES_65 04678afdb0fe5548271967f1a67130b7105cd6a828e03909a67962e0ea1f61deb6
          49f6bc3f4cef38c4f35504e51ec112de5c384df7ba0b8d578a4c702b6bf11d5f OP_CHECKSIG

1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa   funded outputs: 83674   spent outputs: 0
1BitcoinEaterAddressDontSendf59kuE   funded outputs: 5899    spent outputs: 0
```

*(Captured with the mempool.space public API, `GET /api/tx/<txid>` and `GET /api/address/<address>`. Output counts and balances grow over time.)*

## What it means

| Example | Public key visible on-chain? | Exposed to a future quantum attacker? |
|---|---|---|
| Genesis P2PK output | **Yes**, in the output script | **Yes** |
| Coins later sent to the genesis address | Yes, via the genesis output | **Yes** (address reuse) |
| Taproot (`bc1p…`) outputs | Yes (tweaked key in the address) | **Yes** |
| Unspent P2PKH that has never spent (for example, the burn address) | No, only a hash | **Not exposed** while unspent |
| Any coin at the moment it is spent | Yes: the spend reveals the key in the mempool | Briefly exposed until confirmed |

- The BIP-361 authors estimated that **over 34% of bitcoin** was in exposed categories as of March 2026. Other estimates range from about 30% to 35%.
- **BIP-360 (P2MR)** proposes a new Taproot-like output type without the exposed key path: [bip-0360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki). **BIP-361** is a draft, and controversial. It proposes phasing out ECDSA/Schnorr spends and eventually freezing coins that never migrate: [bip-0361](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki). Neither has been activated. Reasonable people disagree on BIP-361 in particular.

## Troubleshooting

| Problem | Fix |
|---|---|
| I can't see the script | On the transaction page, click **Details** (or the expand arrow) on the output. |
| The explorer is slow or down | Use another explorer, such as <https://blockstream.info>, and search for the same transaction ID. |
| I see "address" not "public key" for the genesis output | Explorers often show a P2PKH-style address for P2PK outputs as a convenience. The script itself contains the full public key. |

## For your capstone

If your organisation holds or custodies digital assets, add one row to the **Crypto inventory** sheet: algorithm *ECDSA / Schnorr (secp256k1)*, quantum-vulnerable *Yes*, and a note on whether keys are reused or exposed.
