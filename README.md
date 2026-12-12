# Quantum Security Labs

Hands-on labs for the Udemy course **[Quantum Computing Security and Risk Masterclass (2027 edition)](https://www.udemy.com/course/quantum-computing-risk-and-security-masterclass/?referralCode=14A9105D498E620ED4F9)**.

These labs are written for security, risk and GRC professionals. **You don't need to be able to code.** Tracks 1 and 2 use copy-paste steps, and each step explains *why* you're doing it.

## Safety first

**Only test systems you own or are authorised to test.** The command-line labs come with their own practice servers, so you never need to scan anyone else's systems. Read [SAFETY.md](SAFETY.md) before starting Lab 4.

## The labs

Six core labs, then the capstone. The labs follow the order of the course: each one comes straight after the lecture it puts into practice, and each one feeds part of your Quantum Readiness Pack.

| # | Lab | Do it after the lecture | Track | Time | You'll need |
|---|---|---|---|---|---|
| 1 | [Is my connection post-quantum?](labs/01-browser-pq-check/README.md) | Hybrid In Practice: X25519MLKEM768 | No code | 10 min | Chrome, Edge or Firefox |
| 2 | [Is this connection quantum-safe? (TLS and SSH)](labs/02-quantum-safe-connections/README.md) | Hybrid In Practice: X25519MLKEM768 | Command line | 20 min | Lab environment |
| 3 | [Tabletop: the December 2026 NSA advisory](labs/03-nsa-advisory-tabletop/README.md) | The Week Everything Accelerated | No code | 45 min | Nothing but a pen |
| 4 | [Find P-256 CA certificates](labs/04-find-p256-ca-certificates/README.md) | Deadlines Hitting In 2027 | Command line | 15 min | Lab environment |
| 5 | [Mini crypto inventory](labs/05-mini-crypto-inventory/README.md) | Developing A Quantum Risk Strategy → Discovery and Inventory | Command line | 30 min | Lab environment |
| 6 | [Mosca risk calculator](labs/06-mosca-calculator/README.md) | Developing A Quantum Risk Strategy → Quantum Risk Assessment | No code | 30 min | Excel or Google Sheets |

Then put it all together in the **[capstone: your Quantum Readiness Pack](capstone/README.md)**.

### Bonus labs (optional)

For learners who want to go further. None of them is needed for the capstone.

| # | Lab | Type | Time | You'll need |
|---|---|---|---|---|
| B1 | [Your first qubit circuit](bonus/B1-first-qubit-circuit/README.md) | No code | 20 min | Free IBM Quantum account |
| B2 | [Generate a post-quantum key and certificate](bonus/B2-pq-key-and-certificate/README.md) | Command line | 15 min | Lab environment |
| B3 | [ML-KEM in code](bonus/B3-ml-kem-in-code/README.md) | Developer | 20 min | Lab environment |
| B4 | [Find hard-coded crypto](bonus/B4-find-hardcoded-crypto/README.md) | Developer | 20 min | Lab environment |
| B5 | [Blockchain key exposure](bonus/B5-blockchain-key-exposure/README.md) | No code | 15 min | Web browser |

## How to start

- **Labs 1, 3 and 6** (and bonus labs B1 and B5): just open the lab and follow it. Nothing to install.
- **Labs 2, 4 and 5** (and bonus labs B2–B4): set up the lab environment once (about 10 minutes), following **[SETUP.md](SETUP.md)**. In short:

  ```bash
  git clone https://github.com/taimurijlal/quantum-security-course-repo.git
  cd quantum-security-course-repo/environment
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
labs/             the 6 core labs
bonus/            5 optional bonus labs
capstone/         Quantum Readiness Pack templates and a worked example
scripts/          test_labs.sh (end-to-end test), spreadsheet build and check scripts
.github/          CI: builds the environment and runs every command-line lab
```

## For maintainers

- `scripts/test_labs.sh` builds the environment and runs Labs 2, 4 and 5 and bonus labs B2–B4, checking 33 key results. It runs in GitHub Actions on every push and weekly.
- `scripts/build_diagrams.py` draws the SVG diagrams in Labs 1–5 (into each lab's `images/` folder). Edit the drawing code and re-run it; don't edit the SVG files by hand.
- `scripts/build_spreadsheets.py` regenerates the Lab 6 and capstone spreadsheets. `scripts/check_spreadsheets.py` recalculates their formulas with an independent engine.
- Versions are pinned: the base image by digest, Debian packages via snapshot.debian.org (`SNAPSHOT=20261205T000000Z`), and Python packages in `environment/requirements-toolbox.txt`. To update, change the pins, run `scripts/test_labs.sh`, re-capture any output that changed, and update the "Last verified" dates.

## Last verified

**6 December 2026.** Every command-line lab was run end to end, and every "Expected output" block was captured from a real run. See [CHANGELOG.md](CHANGELOG.md) for what's changed.

## Licence

Documentation and templates: [CC BY 4.0](LICENSE-CC-BY-4.0.txt). Scripts and code: MIT. See [LICENSE](LICENSE).
