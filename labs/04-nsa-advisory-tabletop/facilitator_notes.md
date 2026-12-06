# Facilitator notes: Lab 4 tabletop

**Time:** 45 minutes · **Group size:** 3–6 · **Materials:** `response_template.md`, the official links in the lab README, a timer.

## Running order

| Minutes | Activity | Facilitator's job |
|---|---|---|
| 0–5 | Read the scenario aloud | Set the scene: Thursday 3 December 2026, board on Tuesday. |
| 5–15 | Facts vs. speculation | Keep this strict. Make the team say where each claim came from. |
| 15–20 | Owner | Push for a named person. "IT" or "Security" is not an owner. |
| 20–30 | First 3 actions | Each action needs a verb, an owner and a date. |
| 30–35 | Vendors | Make sure at least one vendor controls firmware or hardware. |
| 35–42 | Board message and budget | Read the 5 sentences aloud. Challenge any adjective like "broken" or "catastrophic". |
| 42–45 | Debrief | Hand out `model_answer.md`. |

## Injects (use one or two to add pressure)

1. **10 minutes in:** "A vendor blog says P-256 and X25519 are broken." *Expected response:* this is speculation. NSA, CISA, ONCD and NIST haven't named any algorithm. Note it and don't act on it.
2. **20 minutes in:** "Bitcoin fell sharply and our CFO is asking if our crypto holdings are safe." *Expected response:* out of scope for this plan, but note that the Coinbase CEO said most custodied bitcoin sits on addresses whose public keys are not exposed. No investment advice.
3. **30 minutes in:** "Chrome just announced it will stop trusting P-256 CA certificates on 15 March 2027." *Expected response:* this is a hard, dated deadline with real outage risk. Add "check our certificate chains" (Lab 5) to the first actions if it isn't there.

## What good looks like

- The facts column contains only statements from the official sources.
- The plan doesn't depend on knowing which algorithm is weak.
- Inventory (action A) is in almost every good answer. Without it, nothing else can be prioritised.
- The board "ask" is specific: a decision, a budget, or a named sponsor.

## Common mistakes

- Treating the advisory as "quantum computers are here". The joint statement says recent advances "do not present an immediate and widespread threat", and the trigger was AI-assisted discoveries, not a working quantum computer.
- Promising the board a date for being "quantum-safe". It's a multi-year programme; promise the next milestone.
- Naming specific algorithms as broken.
