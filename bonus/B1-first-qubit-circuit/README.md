# Lab B1 – Your first qubit circuit

> Last verified: 6 December 2026 (IBM plan limits checked against IBM's documentation. The Composer screens still need checking with a screenshot.)

## Track and time

Bonus (optional) · no code · 20 minutes

## Goal

Build two tiny quantum circuits in IBM Quantum Composer. With them you'll see **superposition** (one qubit, 50/50 results) and **entanglement** (two qubits whose results always match). Then decide whether to spend a few seconds of free time on real quantum hardware.

## Why this matters

You don't need to be a physicist to manage quantum risk. But seeing a real circuit makes two things clear: what a quantum computer actually does, and why today's machines are still noisy and small. This lab links to the course module *Quantum Computing Key Concepts* (superposition, entanglement, decoherence, interference).

## Before you start

- A free IBM Quantum account: go to <https://quantum.cloud.ibm.com/> and sign up. The free tier is the **Open Plan**.
- Know your limits. The Open Plan gives up to **10 minutes of quantum hardware time per rolling 28 days** ([IBM plans overview](https://quantum.cloud.ibm.com/docs/guides/plans-overview)). The steps below use **no** hardware time except the optional last step.
- There are no simulators to choose from. IBM retired its cloud simulators in 2024. In Composer, the **Probabilities** view is calculated in your browser, and **Run** always means real hardware.

### Words used in this lab

- **Qubit**: the quantum version of a bit.
- **Gate**: an operation on qubits, like a step in a recipe.
- **H (Hadamard) gate**: puts a qubit into an equal superposition of 0 and 1.
- **CNOT gate**: flips the second qubit if the first is 1. With an H gate before it, this creates entanglement.
- **Measurement**: reading the qubit. You always get just 0 or 1.

## Steps

### Part A – Superposition (one qubit)

1. Sign in, open **Composer** (in the IBM Quantum Platform menu, under the tools or *Composer* entry), and start a **new, untitled circuit**.
2. Drag an **H** gate onto the first line, `q[0]`.
3. Look at the **Probabilities** panel. You'll see `0` and `1` at about **50% each**.

   `[SCREENSHOT: Composer with H on q[0]; Probabilities panel showing 50% / 50%]`

### Part B – Entanglement (two qubits)

4. Drag a **CNOT** (the ⊕ symbol) so that its control dot is on `q[0]` and its target ⊕ is on `q[1]`. Place it to the right of the H gate.
5. Look at **Probabilities** again. Only **`00`** and **`11`** appear, at about 50% each. `01` and `10` have 0%.

   `[SCREENSHOT: H on q[0] then CNOT q[0]→q[1]; Probabilities showing only 00 and 11]`

6. Turn on **Inspect** (a toggle near the top of the circuit). Use the step controls to move through the circuit one gate at a time and watch the state change:
   - before H: `00` only
   - after H: `00` and `01` ("01" here means q[0]=1, because Composer reads qubits right to left)
   - after CNOT: `00` and `11`

   `[SCREENSHOT: Inspect mode stepping through the Bell circuit]`

### Part C – Optional: run on real hardware (uses a few seconds of your Open Plan time)

7. Add a **measurement** to each qubit (drag the measure gate to the end of `q[0]` and `q[1]`).
8. Click **Run** (or **Set up and run**). Choose any available system and a small number of shots, for example **1,024**. Then start the job.
9. Wait for the job to finish. Waiting in the queue doesn't use your minutes; only running does. Open the result histogram.

   `[SCREENSHOT: hardware result histogram showing mostly 00 and 11 with a few 01 and 10]`

## Expected output

| Step | What you should see |
|---|---|
| Part A (H on q[0]) | `0`: ~50%, `1`: ~50% |
| Part B (H + CNOT) | `00`: ~50%, `11`: ~50%, `01` and `10`: 0% |
| Part C (real hardware, 1,024 shots) | Mostly `00` and `11`, plus a **few** `01` / `10` results (usually a few percent) |

> The Probabilities values are exact maths, calculated in your browser. Real hardware results change every run. Replace the screenshots with your own.

## What it means

**Why do 01 and 10 appear on real hardware?** They come from **noise and decoherence**. Real qubits are disturbed by heat, vibration and stray signals, and gates and measurements are not perfect. This is why error correction matters so much. It's also why breaking RSA needs a very large, error-corrected machine, not the hundred-qubit devices of today.

### Two myths this lab corrects

1. **"A quantum computer tries every answer at once."** No. In Part A the qubit was in a superposition, but measuring it gave **one** answer, 0 or 1. Quantum algorithms work by using **interference** to make the right answer more likely before you measure. That only works for problems with special structure, like the factoring that Shor's algorithm attacks.
2. **"Entanglement sends information faster than light."** No. In Part B the results always match, but each result on its own is a random 50/50. Neither side can choose what the other sees, so no message can be sent. Entanglement is a **correlation**, not a communication channel.

## Troubleshooting

| Problem | Fix |
|---|---|
| I can't find Composer | IBM moves menu items. Search the platform for "Composer", or open the Composer guide from IBM's documentation. |
| The Probabilities panel is hidden | Use the view or visualizations menu above the circuit to switch it on. |
| I see `10` where I expected `01` | Composer orders bits right to left (`q[1]q[0]`). The two-qubit Bell result `00`/`11` reads the same either way. |
| Run says I have no time left | Your 10 minutes per 28 days are used up. Parts A and B still work, because Probabilities needs no hardware time. |

## For your capstone

Nothing to add to the pack. Note, in one sentence for your board briefing, why today's quantum computers are noisy and small. It helps explain why the threat is about *future* machines and *today's* recorded data.
