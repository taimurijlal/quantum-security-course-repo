# Changelog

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
