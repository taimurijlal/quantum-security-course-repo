# Model answer: Lab 3 tabletop

*Fictional organisation: Larkspur Health, a mid-sized private clinic group that also provides services to a state health department. This is one good answer, not the only one.*

## Facts vs. speculation

| What the official sources say (FACT) | What people are saying (SPECULATION – don't act on it) |
|---|---|
| The NSA advised National Security System owners, operators and vendors to "immediately accelerate" the move to post-quantum cryptography (NSA, 2 Dec 2026). | That P-256, X25519 or Ed25519 is "broken". |
| US AI companies disclosed discoveries that "impact the security of some cryptography currently in use". The current assessment is that they "do not present an immediate and widespread threat" (ONCD / NSA / CISA, 2 Dec 2026). | That a quantum computer has broken RSA. |
| The affected algorithms have **not** been named. | That NIST's post-quantum standards are also broken. |
| NIST says it remains confident in its post-quantum standards and plans a more aggressive deprecation timeline (NIST, Dec 2026). | Specific dates for "Q-Day". |
| OpenAI and Anthropic say the weaknesses are in underlying mathematics and do not affect NIST's post-quantum standards (5 Dec 2026). | |
| Chrome and Edge will distrust certificate chains with P-256 CA keys from 15 March 2027 (Chrome Root Program; Microsoft). | |

## 1. Owner

| Role | Name | Why them |
|---|---|---|
| Accountable executive | Chief Information Security Officer (CISO) | Owns cyber risk; already reports to the board. |
| Day-to-day lead | Head of Security Architecture | Knows the systems and the vendors. |

## 2. First 3 actions

| # | NSA action | What exactly we will do | Owner | Due |
|---|---|---|---|---|
| 1 | A – Inventory | Build a crypto inventory of our 20 most critical systems: protocols, certificates, key types, firmware signing (using the Lab 5 template). | Head of Security Architecture | 31 Jan 2027 |
| 2 | B – Firmware and roots of trust | List every medical device and network appliance whose firmware signing we can't change, and ask each manufacturer for its PQC plan. | Head of Biomedical Engineering | 28 Feb 2027 |
| 3 | E – Crypto-agility | Add a PQC and crypto-agility clause to every new purchase over $50k, starting with contracts renewing in Q1. | Head of Procurement | 15 Jan 2027 |

*Also urgent but outside the NSA list:* check public certificate chains for P-256 CA keys before 15 March 2027 (Lab 4).

## 3. Five vendors to contact

| Vendor | What they protect for us | Our question |
|---|---|---|
| CDN / web hosting | Patient portal | When will you issue post-quantum certificates, and are any of our chains P-256? |
| Email and productivity SaaS | Staff email and documents | What is your PQC roadmap for TLS and stored-data key wrapping? |
| Firewall / VPN | Site-to-site links | Which firmware version supports ML-KEM in IKEv2, and when? |
| Backup provider | 20+ years of patient backups | Can new backups use ML-KEM key wrapping, and when? |
| Medical device manufacturer | Device firmware updates | How are firmware updates signed, and can that be changed in the field? |

## 4. Board message (5 sentences)

| Part | Sentence |
|---|---|
| Facts | On 2 December the NSA urged an immediate acceleration of the move to post-quantum cryptography, after AI companies disclosed discoveries affecting some cryptography in use today; US agencies say this is not an immediate, widespread threat, and they have not named the affected algorithms. |
| Impact | Our patient records must stay confidential for 20+ years, so data protected with today's public-key cryptography is at risk if it is recorded now and decrypted later. |
| Plan | We will complete a crypto inventory of our 20 most critical systems by 31 January, fix any website certificates affected by the browsers' 15 March deadline, and require post-quantum plans from our five key vendors. |
| Ask | We ask the board to name the CISO as accountable executive and approve $150,000–$250,000 for the next 12 months. |
| Plan (next step) | We will return in March with a three-year migration roadmap and cost estimate based on the inventory. |

## 5. Budget estimate (next 12 months)

| Item | Low | High | Notes |
|---|---|---|---|
| People | $80,000 | $120,000 | 0.5 FTE architect + contractor support for the inventory |
| Tools | $30,000 | $60,000 | Crypto discovery or CBOM tooling |
| Vendor upgrades | $40,000 | $70,000 | Certificate reissue, VPN firmware, backup licence uplift |
| **Total** | **$150,000** | **$250,000** | Rough order of magnitude; refined after the inventory |

## Why this is a good answer

- Every fact can be traced to an official source, and no algorithm is named as broken.
- The plan works whatever the affected algorithms turn out to be.
- The board is asked for a decision, not just told about a risk.
