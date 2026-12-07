# Changelog

## 2027.3 – 7 December 2026: Labs 2, 3, 4 and 5 in plain language

**Labs 3, 4 and 5** now get the same treatment as Lab 2 (below):

- **Lab 3:** a who-said-what timeline of the December 2026 week, a table explaining NSA, CISA, ONCD, NIST and "National Security System", a fact-or-speculation test, a minute-by-minute timetable, and the NSA's six actions translated into plain English with an example each (firmware, hardware roots of trust, CNSA 2.0, fielded equipment, crypto-agility). Plus diagrams for turning an action into "who does what by when", the five vendor types (with CDN and identity provider explained), and the 5-sentence board message.
- **Lab 4:** diagrams of a certificate chain (root, intermediate, leaf), what Chrome and Edge check from 15 March 2027, the five-stage plan, what `csplit` does to `chain.txt`, and where the root is looked up. Each command is taken apart, the `s:` / `a:PKEY` / `i:` lines are annotated, and the two practice chains are shown side by side with a verdict. A leftover "Replace `HOST`" instruction was removed.
- **Lab 5:** a CBOM explained as an ingredients list, the four-stage plan, ports as numbered doors, and a table of terms (nmap, testssl.sh, KEM, sig_algs, cipher suite, forward secrecy, CSV, CycloneDX). Each command is taken apart, the testssl.sh output is annotated, a CBOM row is broken into its four column groups, the finding sentence is labelled part by part, and there's a one-glance summary of all five servers and a CSV-vs-JSON comparison.
- The steps, commands and expected output of all three labs are unchanged. `scripts/test_labs.sh` still passes all 33 checks.

Lab 2 used terms the course hadn't explained yet (handshake, key share, certificate, verify code, hex) and long commands with no explanation. It now has:

- **The ideas in 5 minutes**: text diagrams of a client and server, the TLS handshake, and the X25519 + ML-KEM-768 hybrid, plus a table of the words used in the lab.
- A diagram of the lab setup, and one that takes an `openssl` command apart piece by piece.
- For every step, **What you're doing** and **Look for** lines.
- A guide to decoding SSH names such as `mlkem768x25519-sha256`.
- **Reading your results** (replacing "What it means"): side-by-side annotated results for the two TLS servers, and a diagram of where the extra 1,184 and 1,088 bytes of the hybrid key shares come from.

The steps, commands and expected output are unchanged. `scripts/test_labs.sh` still passes all 33 checks.

## 2027.2 – 6 December 2026: a shorter core path, in course order

12 labs was too many for a course aimed at security, risk and GRC professionals. There are now **6 core labs**, each feeding the capstone, plus **5 optional bonus labs**. No lab content was lost.

The core labs now follow the order of the course: each one comes straight after the lecture it puts into practice, and ends with a **Where this fits** section saying what it builds on and what comes next.

| Before (2027.1) | Now | Do it after the lecture |
|---|---|---|
| Lab 1 Is my connection post-quantum? | **Lab 1** | Hybrid In Practice: X25519MLKEM768 |
| Lab 7 Post-quantum TLS handshake + Lab 8 Is your SSH quantum-safe? | **Lab 2** Is this connection quantum-safe? (TLS and SSH) | Hybrid In Practice: X25519MLKEM768 |
| Lab 4 NSA advisory tabletop | **Lab 3** | The Week Everything Accelerated |
| Lab 5 Find P-256 CA certificates | **Lab 4** | Deadlines Hitting In 2027 |
| Lab 9 Mini crypto inventory | **Lab 5** | Discovery and Inventory |
| Lab 3 Mosca risk calculator | **Lab 6** | Quantum Risk Assessment |
| Lab 2 Your first qubit circuit | Bonus **B1** | Four key principles of quantum mechanics |
| Lab 6 Generate a post-quantum key and certificate | Bonus **B2** | NIST Standards on PQC |
| Lab 10 ML-KEM in code | Bonus **B3** | NIST Standards on PQC |
| Lab 11 Find hard-coded crypto | Bonus **B4** | Discovery and Inventory |
| Lab 12 Blockchain key exposure | Bonus **B5** | The Real Blockchain Risk: Exposed Keys |

- **New Lab 2** merges the TLS and SSH labs. Its TLS part uses the `tls-pq` practice server, so it doesn't depend on the key and certificate made in B2. Its expected output now also shows the server's 1,120-byte key share.
- Bonus labs live in `bonus/` and are mounted read-only at `~/bonus` in the toolbox.
- `scripts/test_labs.sh` still has 33 checks; the TLS checks were rewritten for `tls-pq`. Its scratch folder is inside the toolbox (`/tmp`), not the bind-mounted `environment/work`, which on Linux hosts can belong to a different user ID. SETUP.md has a fix for Linux learners who hit this.
- The capstone example's "Source lab" column uses the new numbers.
- The repository is now `taimurijlal/quantum-security-course-repo`.

The entry below describes the first release and uses the **old** lab numbers.

## 2027.1 – 6 December 2026 (first release)

First release of the hands-on labs for the 2027 edition of the course.

### Added

- 12 labs in three tracks (no code, command line, developer), each with real captured output.
- A Docker lab environment: a toolbox plus five practice targets (`tls-pq`, `tls-legacy`, `tls-good`, `ssh-pq`, `ssh-legacy`) and a script that generates throwaway test certificates.
- Capstone templates (XLSX, CSV, Markdown) and a worked example for the fictional Larkspur Health.
- `scripts/test_labs.sh`: 33 end-to-end checks across Labs 5–11, run in GitHub Actions on every push and weekly.

### Versions verified

| Tool | Version | Source |
|---|---|---|
| OpenSSL | 3.5.10 | Debian 13 (trixie), snapshot 2026-12-05 |
| OpenSSH client | 10.6p2 | trixie-backports. Chosen over trixie's 10.0p1 so students see the non-PQ warning added in 10.1. |
| OpenSSH server (targets) | 10.0p2 | Debian 13 |
| nmap | 7.95 | Debian 13 |
| testssl.sh | 3.2.1 | Debian 13 |
| Python / cryptography / Semgrep | 3.13.5 / 51.0.1 / 1.188.0 | Debian 13 / PyPI |

### Facts checked against official sources (December 2026)

- **RFC 10024** (August 2026) standardises X25519MLKEM768, codepoint `0x11EC` (4588). The lab captured the 1,216-byte client key share (Lab 7).
- **ML-DSA-65**: 1,952-byte public key and 3,309-byte signature, measured in Lab 6.
- **Chrome Root Program** (CCADB announcement) and **Microsoft Edge**: from 15 March 2027, certificate chains with an ECDSA P-256 CA key are blocked; leaf keys are not checked.
- **NSA press release**, 2 December 2026, and the **ONCD / NSA / CISA joint statement**: the affected algorithms are not named. The joint statement also confirms **Executive Order 14412** (June 2026).
- **IBM Quantum Open Plan**: up to 10 minutes per rolling 28-day window ([IBM plans overview](https://quantum.cloud.ibm.com/docs/guides/plans-overview)).

### Changes since the course was updated (December 2026)

- **Chrome DevTools panel name.** Chrome's release notes for version 146 say the "Privacy and security" panel has been renamed back to **Security**. Lab 1 gives both names.
- **OpenSSH 10.6** (in trixie-backports) also lists a new hybrid, `mlkem768nistp256-sha256`, in `ssh -Q kex`.
- **IBM Open Plan promotion.** Since March 2026, active Open Plan users can opt in to an extra 180 minutes over 12 months. The standard limit is unchanged.
- **NIST statement date.** NIST's statement on the recent research is dated **3 December 2026** (the course deck originally said 4 December).

### Differences from the original lab specification

- **Lab 8:** added `exit` to the `ssh -v` commands (`ssh -v student@ssh-pq exit …`). Without it, a successful login opens an interactive shell and the pipe never finishes. The lab user is `student`, not `user`.
- **Lab 9:** `nmap --script ssl-enum-ciphers` doesn't show key exchange groups, and returned no TLS results at all against the ML-DSA server. The lab teaches **testssl.sh `-f`**, which shows `KEMs offered: X25519MLKEM768`.
- **Lab 7:** the key share size is shown with `openssl s_client -trace` (no special permissions needed). The tshark capture is optional and needs a root shell in the toolbox.
- **Lab 10:** uses `cryptography` 51.0.1, which has ML-KEM built in, instead of liboqs-python, which needs a separate C library build.
- **Lab 11:** uses Semgrep with lab-specific rules plus a `grep` fallback. CBOMkit / sonar-cryptography needs a SonarQube server and several services, which is too heavy for the student toolbox.
- **Lab 12:** the not-exposed example is the well-known unspendable burn address `1BitcoinEaterAddressDontSendf59kuE`. For Taproot, students look at any `bc1p…` output in a recent block rather than a named address, to avoid pointing at individuals.
- **Practice certificates** are generated when the environment starts, into a Docker volume. No private keys are committed, not even test ones.

### Not yet verified hands-on

- **Labs 1 and 2:** the browser DevTools and IBM Composer screens could not be scripted. The wording follows current vendor documentation, and the `[SCREENSHOT]` placeholders need real screenshots.
- **Spreadsheets:** formulas were verified with an independent engine (Python `formulas`). They haven't yet been opened in Microsoft Excel.
