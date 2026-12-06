# 3-year post-quantum migration roadmap

*Fictional example: Larkspur Health.* **Owner:** CISO · **Version:** 1.0, December 2026

The detailed milestones are in the **5 Roadmap** sheet of `quantum_readiness_pack_example.xlsx`.

## Year 1 (2027): See and fix the urgent

- **Goal:** Know where our public-key cryptography is, and fix anything with a hard deadline.
- **Must-do deadlines:** Reissue the patient portal certificate from a chain without P-256 CA keys **before 15 March 2027**.
- **Key milestones:** Inventory of the top 50 systems (June); PQC roadmaps from 5 critical vendors (April); billing API moved to TLS 1.3 with X25519MLKEM768 (September); legacy SSH gateway upgraded or isolated (December).
- **Budget:** about $130,000.

## Year 2 (2028): Migrate what matters most

- **Goal:** Protect data that is RED in every Mosca scenario.
- **First in line:** Patient record backups (ML-KEM key wrapping), the site-to-site VPN (hybrid ML-KEM), and app code signing (ML-DSA alongside ECDSA).
- **Budget:** about $160,000.

## Year 3 (2029): Make it routine

- **Goal:** Post-quantum readiness becomes part of normal buying and architecture.
- **Crypto-agility:** PQC firmware-signing requirements in all device purchases; internal PKI migration plan to ML-DSA.
- **Budget:** about $155,000.

## Vendors we depend on

| Vendor | What they protect | Their PQC plan | Our fallback if they're late |
|---|---|---|---|
| CDN | Patient portal | PQ certificates planned for 2027 | Hybrid key exchange already on; accept classical certificates for now |
| Firewall / VPN | Inter-site traffic | Awaiting reply | Replace at 2028 refresh |
| Backup provider | 20+ years of backups | Awaiting reply | Encrypt with ML-KEM before upload |
| Lab equipment vendor | Lab results SSH feed | No plan | Network isolation and monitoring |
| Medical device makers | Firmware updates | Mixed | Procurement requirement from 2028 |

## Risks to the roadmap

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Vendors miss dates | High | High | Contract clauses; fallback options above |
| Deadlines move earlier (for example, NIST tightening) | Medium | High | Review the roadmap every quarter |
| Skills shortage | Medium | Medium | Train two engineers through these labs |

## How we'll track progress

- % of critical systems inventoried.
- % of RED Mosca data types with a funded migration.
- Quarterly review at the risk committee.
