# Lab 3 – Tabletop: the December 2026 NSA advisory

> Last verified: 7 December 2026 (all source links checked on 6 December 2026)

## Track and time

Track 1 (no code) · 45 minutes, alone or as a team of 3–6

## Goal

Practise the first 72 hours after a major cryptography warning. Turn the NSA's 2 December 2026 advisory into a one-page plan: who owns it, the first 3 actions, which vendors to call, what to tell the board and roughly what it will cost.

## Why this matters

When the next warning lands, the hard part isn't the cryptography. It's deciding who acts, what to do first, and how to brief leaders without overstating or understating the risk. This lab links to the course module *The Week Everything Accelerated* and *Developing A Quantum Risk Strategy → Sponsorship*.

A **tabletop exercise** is a practice run of an emergency, done on paper around a table. Nothing is switched off or changed. You talk through what you would do, so the real thing feels familiar.

## The ideas in 5 minutes

### 1. Who said what, that week

You met this timeline in the lecture. These are the organisations whose words count as **official sources** in this lab:

```text
 30 Nov   Lattice research papers   A theoretical attack on the maths behind ML-KEM and
                                    ML-DSA, at an impractical cost. Unrelated to 2 Dec.

  2 Dec   NSA                       "Immediately accelerate" the move to post-quantum
                                    cryptography. Lists 6 actions (Step 3 below).
          NSA + CISA + ONCD         AI companies disclosed discoveries that affect some
          (joint statement)         cryptography in use. No immediate, widespread threat.
                                    The affected algorithms are NOT named.

  3 Dec   Chrome                    Blocks P-256 CA certificate chains from 15 Mar 2027.
          NIST                      Confident its post-quantum standards are sound.

  4 Dec   Microsoft Edge            Same P-256 CA change, same date.

  5 Dec   OpenAI + Anthropic        The weaknesses are in underlying maths. NIST's
                                    post-quantum standards are not affected.
```

| Name | Who they are |
|---|---|
| **NSA** | The US National Security Agency. It sets the cryptography rules for US national security systems. |
| **CISA** | The US Cybersecurity and Infrastructure Security Agency. It protects government networks and critical infrastructure. |
| **ONCD** | The Office of the National Cyber Director, part of the White House. It coordinates US cyber policy. |
| **NIST** | The US National Institute of Standards and Technology. It publishes the post-quantum standards (ML-KEM, ML-DSA). |
| **National Security System** | US government systems that handle military, intelligence or classified information. The NSA's advisory is written for them and **the vendors that supply them**. |

### 2. Fact or speculation? One test

```text
               A claim you heard this week
                             |
                             v
     +-----------------------------------------------+
     | Can you point to an OFFICIAL SOURCE that says |
     | this, in those words? (see Before you start)  |
     +-----------------------------------------------+
              |                           |
             YES                          NO
              |                           |
              v                           v
     +-----------------+        +----------------------+
     |      FACT       |        |     SPECULATION      |
     | Use it to make  |        | Write it down, but   |
     | decisions.      |        | don't act on it.     |
     +-----------------+        +----------------------+
```

A news headline, a vendor blog or a social media post is **not** an official source, even if it quotes one. Check the original.

### 3. How the 45 minutes run

```text
 minute
    0  +--  Step 1  Separate fact from speculation  (10 min)
       |
   10  +--  Step 2  Name an owner                   (2 min)
       |
   12  +--  Step 3  Choose your first 3 actions     (10 min)
       |
   22  +--  Step 4  List 5 vendors to contact       (5 min)
       |
   27  +--  Step 5  Draft the board message         (10 min)
       |
   37  +--  Step 6  Estimate the budget             (5 min)
       |
   42  +--  Step 7  Debrief                         (3 min)
       |
   45  +--  Done: a one-page response_template.md
```

Running it with a team? [`facilitator_notes.md`](facilitator_notes.md) has a version of this timetable with 5 minutes at the start to read the scenario aloud, and shorter steps later on.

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

### Step 1. Separate facts from speculation (10 min)

On a blank page, draw two columns: *What the official sources actually say* and *What people are saying*. Put each claim you've heard this week into one column, using the test in section 2 above. Only use the first column for decisions.

### Step 2. Name an owner (2 min)

Who owns the response? Write a name and role, not "IT". You need two people:

- An **accountable executive**: the senior person who answers to the board for it.
- A **day-to-day lead**: the person who actually runs the work.

### Step 3. Choose your first 3 actions (10 min)

Pick 3 from the NSA's list of 6 (in `response_template.md`) and make each one concrete: **who does what by when**.

The template quotes the NSA's exact words, which are written for government technical teams. Here's what each one means in plain English:

| | The NSA says | In plain English | Example for a typical organisation |
|---|---|---|---|
| **A** | Inventory cryptographic dependencies | Make a list of everywhere you use encryption and digital signatures. | List the encryption used by your 20 most important systems (you'll practise this in Lab 5). |
| **B** | Prioritize quantum-resistant firmware signatures and hardware roots of trust | **Firmware** is the software built into a device, such as a router, laptop or medical device. Devices check that their firmware is genuine using a signature, often checked by a chip (the **hardware root of trust**) that can't be changed later. Deal with these first: if they can't be upgraded, the device has to be replaced. | List devices whose firmware you can't update yourself, and ask each maker for its plan. |
| **C** | Specify CNSA 2.0 requirements in acquisitions and prioritize appropriately validated products | **CNSA 2.0** is the NSA's list of approved algorithms, including post-quantum ones. **Acquisitions** means purchases. **Validated products** have had their cryptography independently tested and certified (for example, under FIPS 140-3). In short: write post-quantum requirements into what you buy. | Add a post-quantum clause to new contracts above a set value. |
| **D** | Develop transition plans for fielded equipment, including hardware replacement when necessary | **Fielded equipment** means devices already installed and in use. Plan how each will be upgraded, or replaced if it can't be. | A plan for your VPN appliances and building-access systems. |
| **E** | Ensure systems support cryptographic agility | **Crypto-agility** (from the lecture *The Second Clock*) means you can swap one algorithm for another in weeks, not years. That needs spare processing power and memory, and software that isn't hard-wired to one algorithm. | Make "can change algorithm by configuration" a requirement for new systems. |
| **F** | Track and report quantum-vulnerable systems | Keep a running list of systems that still use algorithms a quantum computer could break, and report on it. | A quarterly report to the risk committee. |

Turn each action into a sentence with **a verb, an owner and a date**:

```text
   WEAK:     "Inventory our crypto."

   STRONG:   WHO        Head of Security Architecture
             DOES WHAT  lists the encryption used by our 20 most critical systems
             BY WHEN    by 31 January 2027
```

### Step 4. List 5 vendors to contact (5 min)

Choose the 5 vendors whose cryptography **you can't change yourself**. Only they can upgrade it, so they need to hear from you.

```text
                          +-------------------+
                          | YOUR ORGANISATION |
                          +-------------------+
                                    |
        +-------------+-------------+-------------+-------------+
        |             |             |             |             |
        v             v             v             v             v
   +---------+   +---------+   +---------+   +---------+   +---------+
   |   CDN   |   |  Cloud  |   | Firewall|   | Identity|   |  Device |
   |         |   | provider|   |  / VPN  |   | provider|   |  maker  |
   +---------+   +---------+   +---------+   +---------+   +---------+
   Serves        Hosts your    Protects      Handles       Signs the
   your web-     systems and   links         staff         firmware in
   site and      stored data   between       sign-ins      your devices
   holds its                   sites and
   certificate                 home
                               workers
```

- A **CDN** (content delivery network), such as Cloudflare or Akamai, delivers your website to visitors. It often holds your site's certificate for you.
- An **identity provider**, such as Microsoft Entra ID or Okta, runs staff sign-in and single sign-on.

For each vendor, write the **one question** you'll ask. For example: *"When will you support post-quantum key exchange, and which product version adds it?"*

### Step 5. Draft the board message (10 min)

Exactly 5 sentences. Boards have little time and no cryptography background, so each sentence has one job:

```text
  1. FACTS    What actually happened, from official sources only.
                 |
                 v
  2. IMPACT   What it means for us, in business terms.
                 |
                 v
  3. PLAN     What we are doing about it, and by when.
                 |
                 v
  4. ASK      The one decision or resource we need from the board.
                 |
                 v
  5. (your choice) One more sentence for whichever part needs it most.
```

Avoid words like "broken", "catastrophic" or "quantum computers are here". The official sources don't say any of those things.

### Step 6. Estimate the budget (5 min)

A rough range (low to high) for the next 12 months, split three ways:

| Part | What goes in it |
|---|---|
| **People** | Staff time and contractors, for example for the inventory. |
| **Tools** | Software to find and track cryptography. |
| **Vendor upgrades and replacements** | Paid upgrades, and replacing devices that can't be upgraded. |

### Step 7. Debrief (if in a team)

Compare with [`model_answer.md`](model_answer.md). Where did you mix fact and speculation?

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
| We don't know which vendors handle our cryptography | That's a finding in itself. Start with whoever hosts your website, your email and your VPN, and add "find out" as an action. |
| A link doesn't open | Government sites sometimes block some networks or automated tools. Try a different browser or network, or search the title on the agency's site. |

## For your capstone

Your 5-sentence board message becomes **Part 4: Board briefing** in `capstone/templates/4_board_briefing.md`. Your vendor list feeds the **5 Roadmap** sheet.

## Where this fits

- **Builds on:** the module *The Week Everything Accelerated*. You saw what happened and what is and isn't affected; here you decide what your organisation does about it.
- **Next:** [Lab 4](../04-find-p256-ca-certificates/README.md). Most teams put "check our certificates" on their action list. Next you act on the first hard deadline: Chrome and Edge's P-256 CA change on 15 March 2027.
