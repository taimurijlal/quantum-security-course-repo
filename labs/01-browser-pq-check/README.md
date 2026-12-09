# Lab 1 – Is my connection post-quantum?

> Last verified: 6 December 2026

## Track and time

Track 1 (no code) · 10 minutes

## Goal

Use your browser's developer tools to see whether a website's connection uses post-quantum key exchange. Then check 5 sites you use for work and record the results.

## Why this matters

"Harvest now, decrypt later" means attackers can record encrypted traffic today and decrypt it once a large quantum computer exists. A hybrid key exchange such as `X25519MLKEM768` protects that traffic now. This lab links to the course module *Post-Quantum Cryptography → Hybrid In Practice: X25519MLKEM768*.

![Harvest now, decrypt later. Today, an attacker records your encrypted traffic, even though they can't read it yet, and stores it. Years later, once a large quantum computer exists, they break the classical key exchange and read it. A post-quantum key exchange used today stops this, because the recording stays unreadable.](images/harvest-now-decrypt-later.svg)

## Before you start

- Google Chrome or Microsoft Edge, version 131 or later. (Firefox instructions are below.)
- A copy of [`pq_check_template.csv`](pq_check_template.csv). Open it in Excel, Google Sheets or Numbers.
- You only *visit* websites in this lab. You don't scan anything, so you need no special permission. Read [SAFETY.md](../../SAFETY.md) anyway: the later labs depend on it.

### Words used in this lab

- **TLS**: the protocol behind the padlock in your browser. TLS 1.3 is the current version.
- **Key exchange**: how your browser and the website agree on a secret key. This is the part a quantum computer could break later.
- **X25519MLKEM768**: a *hybrid* key exchange. It combines a classical method (X25519) with a post-quantum one (ML-KEM-768). An attacker has to break both.

![X25519MLKEM768 is X25519 plus ML-KEM-768. The hybrid X25519MLKEM768 runs two key exchanges side by side: X25519, classical and well tested, and ML-KEM-768, post-quantum. An attacker has to break both to read the traffic.](images/hybrid.svg)

## Steps

### Chrome or Edge

Here's what you're looking for. The numbers in circles match steps 2 to 5 below.

![Where to look in Chrome or Edge DevTools (simplified sketch). Step 2, press F12 (Mac: Cmd+Option+I). Step 3, open the Security panel; it may be called Privacy and security, or be hidden behind the more-tabs arrow. Step 4, under Main origin, click the website's address. Step 5, in the Connection section, read Protocol and Key exchange. X25519MLKEM768 means post-quantum.](images/where-to-look.svg)

1. Open the website you want to check, for example `https://www.google.com`.
2. Press **F12** (on a Mac: **Cmd + Option + I**) to open Developer Tools.
3. Find the security panel. Its name depends on your browser version:
   - Newer versions (Chrome 146 and later): **Security**.
   - Some earlier versions: **Privacy and security**.

   If you can't see it, click the **»** (more tabs) arrow. Or press **Ctrl + Shift + P** (Mac: **Cmd + Shift + P**), type `security`, and choose **Show Security** (or **Show Privacy and security**).
4. In the left-hand list, under **Main origin**, click the website's address.
5. Read the **Connection** section. Note the values for **Protocol** and **Key exchange**.

   `[SCREENSHOT: Chrome DevTools Security panel, Connection section showing Protocol TLS 1.3 and Key exchange X25519MLKEM768 – highlight the Key exchange row]`

6. If the value is blank, press **F5** to reload the page with DevTools open, then click the origin again.

### Firefox (optional)

1. Open the website and press **F12** (Mac: **Cmd + Option + I**).
2. Click the **Network** tab and reload the page (**F5**).
3. Click the first request in the list (usually the page itself, type `html`).
4. In the panel on the right, click **Security**.
5. Read **Protocol version** and **Key Exchange Group**. Firefox shows the hybrid group as `mlkem768x25519`. It's the same thing as `X25519MLKEM768`.

   `[SCREENSHOT: Firefox Network panel, Security tab showing Key Exchange Group mlkem768x25519]`

### Record your results

7. Check 5 websites you use for work: your email, your HR or payroll portal, a supplier, your bank's business site, and one internal site if your company allows it.
8. For each one, fill in a row of `pq_check_template.csv`: site, TLS version, key exchange, and post-quantum yes/no.

## Expected output

On a site that supports hybrid post-quantum key exchange, Chrome shows a connection section like this:

```
Connection – secure connection settings
The connection to this site is encrypted and authenticated using
TLS 1.3, X25519MLKEM768, and AES_128_GCM.
```

On a site that doesn't, the key exchange is classical, for example `X25519` or `P-256`.

> **Verification note.** This lab uses the browser's DevTools, so a script can't capture its output. The wording above is the format Chrome is documented to show. It still needs to be confirmed against a real screenshot (see the `[SCREENSHOT]` placeholders). The panel layout changes between versions, so look for the key exchange name, not a fixed position on screen.

## What it means

![Is this connection post-quantum? First check the protocol. TLS 1.2 means no: it has no standard post-quantum key exchange. If it is TLS 1.3, check the key exchange. If it contains MLKEM (X25519MLKEM768, or mlkem768x25519 in Firefox), the answer is yes. If it is X25519, P-256, P-384 or secp256r1, the answer is no: classical only.](images/reading-the-result.svg)

| You see | Post-quantum? | Meaning |
|---|---|---|
| `X25519MLKEM768` (Firefox: `mlkem768x25519`) | **Yes** | Hybrid PQ key exchange. Traffic recorded today stays protected even if a quantum computer arrives later. |
| `X25519`, `P-256`, `P-384`, `secp256r1` | **No** | Classical only. A future quantum computer could decrypt recorded traffic. |
| `TLS 1.2` with any group | **No** | TLS 1.2 has no standard PQ key exchange. Upgrading to TLS 1.3 comes first. |

Two important limits:

- This checks **your browser's connection** to that site. A different browser, an old app or a corporate proxy may get a different result.
- It checks **key exchange only**. The site's **certificate** (its identity) is still classical almost everywhere in 2026. Post-quantum certificates are the next step: Cloudflare and Microsoft plan them for early 2027.

## Troubleshooting

| Problem | Fix |
|---|---|
| I can't find the Security panel | Use the command menu: **Ctrl/Cmd + Shift + P**, type `security`. |
| The Connection section is empty | Reload the page with DevTools open. |
| Every site shows `X25519`, even Google | Your company may use a TLS-inspecting proxy, which makes its own classical connection. Try on a home network to compare, and note the proxy as a finding. |
| The browser is older than version 131 | Update it. Older versions don't offer `X25519MLKEM768`. |

## For your capstone

Save your completed `pq_check_template.csv`. Each row becomes an entry in the **Crypto inventory** sheet of your Quantum Readiness Pack ([capstone](../../capstone/README.md)).

## Where this fits

- **Builds on:** the lecture *Hybrid In Practice: X25519MLKEM768*. You've seen how X25519 and ML-KEM-768 combine; now you see it in your own browser.
- **Next:** [Lab 2](../02-quantum-safe-connections/README.md). You saw the browser's side of one connection. Next you check both ends yourself, for websites (TLS) and server logins (SSH).
