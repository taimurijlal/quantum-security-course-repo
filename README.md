# Quantum Security Labs

Hands-on labs for the Udemy course **Quantum Computing Security and Risk Masterclass (2027 edition)**.

> **Last verified: 6 December 2026.** Every command-line lab was run end to end, and every "Expected output" block was captured from a real run. See [CHANGELOG.md](CHANGELOG.md) for what's changed.

These labs are written for security, risk and GRC professionals. **You don't need to be able to code.** Tracks 1 and 2 use copy-paste steps, and each step explains *why* you're doing it.

## Safety first

**Only test systems you own or are authorised to test.** The command-line labs come with their own practice servers, so you never need to scan anyone else's systems. Read [SAFETY.md](SAFETY.md) before starting Track 2.

## The labs

| # | Lab | Track | Time | You'll need |
|---|---|---|---|---|
| 1 | [Is my connection post-quantum?](labs/01-browser-pq-check/README.md) | No code | 10 min | Chrome, Edge or Firefox |
| 2 | [Your first qubit circuit](labs/02-first-qubit-circuit/README.md) | No code | 20 min | Free IBM Quantum account |
| 3 | [Mosca risk calculator](labs/03-mosca-calculator/README.md) | No code | 30 min | Excel or Google Sheets |
| 4 | [Tabletop: the December 2026 NSA advisory](labs/04-nsa-advisory-tabletop/README.md) | No code | 45 min | Nothing but a pen |
| 5 | [Find P-256 CA certificates](labs/05-find-p256-ca-certificates/README.md) | Command line | 15 min | Lab environment |
| 6 | [Generate a post-quantum key and certificate](labs/06-pq-key-and-certificate/README.md) | Command line | 15 min | Lab environment |
| 7 | [Post-quantum TLS handshake](labs/07-pq-tls-handshake/README.md) | Command line | 15 min | Lab environment |
| 8 | [Is your SSH quantum-safe?](labs/08-ssh-quantum-safe/README.md) | Command line | 10 min | Lab environment |
| 9 | [Mini crypto inventory](labs/09-mini-crypto-inventory/README.md) | Command line | 30 min | Lab environment |
| 10 | [ML-KEM in code](labs/10-ml-kem-in-code/README.md) | Developer (optional) | 20 min | Lab environment |
| 11 | [Find hard-coded crypto](labs/11-find-hardcoded-crypto/README.md) | Developer (optional) | 20 min | Lab environment |
| 12 | [Blockchain key exposure](labs/12-blockchain-key-exposure/README.md) | Developer track, no code | 15 min | Web browser |

Then put it all together in the **[capstone: your Quantum Readiness Pack](capstone/README.md)**.

## How to start

- **Track 1 (Labs 1–4) and Lab 12:** just open the lab and follow it. Nothing to install.
- **Track 2 (Labs 5–9) and Labs 10–11:** set up the lab environment once (about 10 minutes), following **[SETUP.md](SETUP.md)**. In short:

  ```bash
  git clone <this repository>
  cd <repository folder>/environment
  docker compose up -d --build
  docker compose exec toolbox verify.sh
  docker compose exec toolbox bash
  ```

## What's in the lab environment

| Container | What it is |
|---|---|
| `toolbox` | Your workbench: OpenSSL 3.5.10, OpenSSH 10.6, nmap, testssl.sh, tshark, Python with `cryptography` and Semgrep |
| `tls-pq` | TLS server with hybrid post-quantum key exchange (X25519MLKEM768) and an ML-DSA-65 certificate |
| `tls-legacy` | Classical TLS server whose intermediate CA uses ECDSA **P-256**: the "affected" example for Chrome's March 2027 change |
| `tls-good` | Classical TLS server whose CAs use **P-384**: the "not affected" example |
| `ssh-pq` | OpenSSH 10.0 server with default (post-quantum) key exchange |
| `ssh-legacy` | SSH server restricted to `curve25519-sha256` (not post-quantum) |

All certificates and keys are throwaway **test-only** values, generated fresh when the environment starts. They are never committed to this repository.

## Repository layout

```
README.md         this page
SETUP.md          install Docker, start the environment, troubleshooting
SAFETY.md         legal and ethical rules
CHANGELOG.md      what changed and when
environment/      Dockerfiles, docker-compose.yml, verify.sh, practice-target configs
labs/             the 12 labs
capstone/         Quantum Readiness Pack templates and a worked example
scripts/          test_labs.sh (end-to-end test), spreadsheet build and check scripts
.github/          CI: builds the environment and runs every command-line lab
```

## For maintainers

- `scripts/test_labs.sh` builds the environment and runs Labs 5–11, checking 33 key results. It runs in GitHub Actions on every push and weekly.
- `scripts/build_spreadsheets.py` regenerates the Lab 3 and capstone spreadsheets. `scripts/check_spreadsheets.py` recalculates their formulas with an independent engine.
- Versions are pinned: the base image by digest, Debian packages via snapshot.debian.org (`SNAPSHOT=20261205T000000Z`), and Python packages in `environment/requirements-toolbox.txt`. To update, change the pins, run `scripts/test_labs.sh`, re-capture any output that changed, and update the "Last verified" dates.

## Licence

Documentation and templates: [CC BY 4.0](LICENSE-CC-BY-4.0.txt). Scripts and code: MIT. See [LICENSE](LICENSE).
