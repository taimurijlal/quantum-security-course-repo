# Lab 3 – Tabletop: the December 2026 NSA advisory

> Last verified: 6 December 2026 (all source links checked on this date)

## Track and time

Track 1 (no code) · 45 minutes, alone or as a team of 3–6

## Goal

Practise the first 72 hours after a major cryptography warning. Turn the NSA's 2 December 2026 advisory into a one-page plan: who owns it, the first 3 actions, which vendors to call, what to tell the board and roughly what it will cost.

## Why this matters

When the next warning lands, the hard part isn't the cryptography. It's deciding who acts, what to do first, and how to brief leaders without overstating or understating the risk. This lab links to the course module *The Week Everything Accelerated* and *Developing A Quantum Risk Strategy → Sponsorship*.

## Before you start

- Print or open [`response_template.md`](response_template.md) (one page).
- Read the official sources (10 minutes):
  - NSA press release, 2 Dec 2026: [NSA Advises Immediate Transition to Post-Quantum Cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
  - NSA advisory (PDF): [Immediate Actions to Push Toward Post-Quantum](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)
  - ONCD / NSA / CISA joint statement, 2 Dec 2026: [Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
  - NIST statement: [NIST Statement on Implications of Recent Research on Cryptographic Security](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security)
  - OpenAI and Anthropic joint statement, 5 Dec 2026: [Joint statement on recent advances in cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography/)
- Facilitators: read [`facilitator_notes.md`](facilitator_notes.md) first. Don't share [`model_answer.md`](model_answer.md) until the debrief.

## The scenario

> It is **Thursday 3 December 2026**. Your CISO forwards you the NSA press release with one line:
>
> *"Board meets Tuesday. What do we do on Monday?"*
>
> You work for a mid-sized organisation in your own sector. You are **not** a US National Security System, but you supply services to government and critical-infrastructure customers.

## Steps

1. **Separate facts from speculation (10 min).** On a blank page, draw two columns: *What the official sources actually say* and *What people are saying*. Put each claim you've heard this week into one column. Only use the first column for decisions.
2. **Name an owner (2 min).** Who owns the response? Write a name and role, not "IT".
3. **Choose your first 3 actions (10 min).** Pick 3 from the NSA's list of 6 (in `response_template.md`) and make each one concrete: who does what by when.
4. **List 5 vendors to contact (5 min).** Choose the 5 whose cryptography you can't change yourself, such as your CDN, cloud provider, firewall/VPN, identity provider, or a device manufacturer. Write the one question you'll ask each.
5. **Draft the board message (10 min).** Exactly 5 sentences: **facts, impact, plan, ask**, plus one more for whichever needs it most.
6. **Estimate the budget (5 min).** A rough range for the next 12 months, split into people, tools and vendor or upgrade costs.
7. **Debrief (if in a team).** Compare with [`model_answer.md`](model_answer.md). Where did you mix fact and speculation?

## Expected output

A completed one-page `response_template.md`. There is no single right answer. Compare yours with the model answer on three points:

- Every statement in the board message can be traced to an official source.
- No algorithm is named as "broken". The officials haven't named the affected algorithms.
- The 3 actions have owners and dates.

## What it means

You don't need to know *which* algorithm is weak to act. The NSA's actions (inventory, prioritise long-lived systems, crypto-agility, vendor requirements) are the right moves whatever the answer turns out to be. Organisations with an up-to-date inventory had a calm week in December 2026.

## Troubleshooting

| Problem | Fix |
|---|---|
| The team keeps debating which algorithm is broken | Park it. Write "unknown – not named by NSA, CISA, ONCD or NIST" and move on. |
| We're not a US organisation | Use your own agency's equivalent. In the same week, the UK NCSC, Australia's ASD and Germany's BSI also urged faster migration. The actions are the same. |
| A link doesn't open | Government sites sometimes block some networks or automated tools. Try a different browser or network, or search the title on the agency's site. |

## For your capstone

Your 5-sentence board message becomes **Part 4: Board briefing** in `capstone/templates/4_board_briefing.md`. Your vendor list feeds the **5 Roadmap** sheet.

## Where this fits

- **Builds on:** the module *The Week Everything Accelerated*. You saw what happened and what is and isn't affected; here you decide what your organisation does about it.
- **Next:** [Lab 4](../04-find-p256-ca-certificates/README.md). Most teams put "check our certificates" on their action list. Next you act on the first hard deadline: Chrome and Edge's P-256 CA change on 15 March 2027.
