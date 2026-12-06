# Board briefing: post-quantum cryptography and the December 2026 advisory

*Fictional example: Larkspur Health.*

**To:** Board of Directors **From:** Chief Information Security Officer **Date:** 8 December 2026 **Decision needed:** Yes

## The message

1. **Facts:** On 2 December the NSA urged an immediate acceleration of the move to post-quantum cryptography, after AI companies disclosed discoveries affecting some cryptography in use today; US agencies say this is not an immediate, widespread threat, and they have not named the affected algorithms.
2. **Impact:** Our patient records must stay confidential for 20+ years, so data protected with today's public-key cryptography is at risk if it is recorded now and decrypted later.
3. **Plan:** We will complete a crypto inventory of our 20 most critical systems by 31 January, fix the website certificate affected by the browsers' 15 March deadline, and require post-quantum plans from our five key vendors.
4. **Ask:** We ask the board to name the CISO as accountable executive and approve $150,000–$250,000 for the next 12 months.
5. **Next step:** We will return in March with a three-year migration roadmap and cost estimate based on the inventory.

## Our exposure in numbers

| Measure | Value | Source |
|---|---|---|
| Critical systems inventoried | 12 of 20 | Part 1 |
| Systems using quantum-vulnerable public-key crypto | 12 of 12 (5 partly protected by hybrid key exchange) | Part 1 |
| Data types RED in the 15-year Mosca scenario | 3 of 6 (patient records, clinical trial data, firmware signing keys) | Part 2 |
| Public sites affected by the 15 March 2027 browser change | 1 of 3 (patient portal) | Part 3 |

## Key dates

| Date | What | Applies to us? |
|---|---|---|
| 1 Jan 2027 | CNSA 2.0 required for new US National Security System acquisitions | Indirectly, if we bid for defence work |
| 15 Mar 2027 | Chrome and Edge stop trusting certificate chains with ECDSA P-256 CA keys | **Yes**: patient portal |
| 31 Dec 2030 | US federal high-value systems: post-quantum key establishment (EO 14412 / OMB M-26-15) | Through our state health contract |
| After 2030 / 2035 | NIST: RSA and ECC deprecated / disallowed (IR 8547; tightening planned) | Yes, for all systems |

## Facts vs. speculation

- **Confirmed by official sources:** NSA advisory and ONCD/NSA/CISA joint statement (2 Dec); NIST statement (Dec); OpenAI/Anthropic joint statement (5 Dec); Chrome and Edge P-256 CA deadline.
- **Not confirmed (we are not acting on these):** claims that specific algorithms such as P-256 or X25519 are "broken"; any claim that a quantum computer has broken RSA.

## Decision requested

- Name the CISO as accountable executive for the post-quantum programme.
- Approve $150,000–$250,000 for 2027.
