#!/usr/bin/env python3
"""Builds the SVG diagrams used in the lab READMEs.

Run from the repository root:  python3 scripts/build_diagrams.py
Each lab's images go in its own images/ folder. Edit the drawing here, never the
SVG files by hand.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from svg import Diagram, COL, INK, MUTED, WARNINGS, est  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAB1 = os.path.join(ROOT, "labs/01-browser-pq-check/images")
LAB2 = os.path.join(ROOT, "labs/02-quantum-safe-connections/images")
LAB3 = os.path.join(ROOT, "labs/03-nsa-advisory-tabletop/images")
LAB4 = os.path.join(ROOT, "labs/04-find-p256-ca-certificates/images")
LAB5 = os.path.join(ROOT, "labs/05-mini-crypto-inventory/images")
BUILT = []


def done(d, folder):
    BUILT.append(d.save(folder))


# ============================================================ shared layouts
def stage_flow(name, folder, title, desc, stages, width=820):
    """Horizontal numbered stages: [(heading, [lines], footnote)]."""
    n = len(stages)
    gap = 26
    bw = (width - 40 - gap * (n - 1)) / n
    h = 200
    d = Diagram(name, width, h, title, desc)
    for i, (head, rows, foot) in enumerate(stages):
        x = 20 + i * (bw + gap)
        d.rect(x, 30, bw, 120, "blue")
        d.number(x + 22, 52, i + 1)
        d.text(x + 42, 57, head, size=15, weight="bold", colour="blue", fit=bw - 50)
        d.lines(x + 14, 86, rows, size=13.5, gap=19, fit=bw - 24)
        d.text(x + bw / 2, 175, foot, size=12.5, colour=MUTED, anchor="middle", fit=bw)
        if i < n - 1:
            d.arrow(x + bw + 3, 90, x + bw + gap - 3, 90, "blue")
    done(d, folder)


# ==================================================================== LAB 1
def lab1():
    # 1. harvest now, decrypt later
    d = Diagram("harvest-now-decrypt-later", 820, 330, "Harvest now, decrypt later",
                "Today, an attacker records your encrypted traffic, even though they can't read it yet, and stores it. "
                "Years later, once a large quantum computer exists, they break the classical key exchange and read it. "
                "A post-quantum key exchange used today stops this, because the recording stays unreadable.")
    d.text(30, 36, "TODAY", size=14, weight="bold", colour=MUTED)
    d.text(790, 36, "LATER (once a large quantum computer exists)", size=14, weight="bold", colour=MUTED, anchor="end")
    d.box(30, 52, 190, 70, ["You", "visit a website"], "blue")
    d.box(270, 52, 220, 70, ["Attacker", "records the traffic"], "red")
    d.box(560, 52, 230, 70, ["Quantum computer", "breaks the key exchange"], "purple")
    d.arrow(220, 87, 268, 87, "grey")
    d.arrow(490, 87, 558, 87, "red", dash=True)
    d.text(524, 76, "stores it", size=12.5, colour="red", anchor="middle", italic=True)
    d.rect(30, 150, 760, 64, "red")
    d.rich(410, 178, [("Classical key exchange (e.g. ", None, False), ("X25519", None, True), ("): ", None, False),
                      ("the recording can be read later.", "red", True)], size=15, anchor="middle")
    d.text(410, 200, "Your data from today is exposed years from now.", size=13.5, colour=MUTED, anchor="middle")
    d.rect(30, 228, 760, 64, "green")
    d.rich(410, 256, [("Post-quantum key exchange (", None, False), ("X25519MLKEM768", None, True), ("): ", None, False),
                      ("the recording stays unreadable.", "green", True)], size=15, anchor="middle")
    d.text(410, 278, "That's what this lab checks for.", size=13.5, colour=MUTED, anchor="middle")
    done(d, LAB1)

    # 2. hybrid
    d = Diagram("hybrid", 820, 210, "X25519MLKEM768 is X25519 plus ML-KEM-768",
                "The hybrid X25519MLKEM768 runs two key exchanges side by side: X25519, classical and well tested, "
                "and ML-KEM-768, post-quantum. An attacker has to break both to read the traffic.")
    d.box(30, 40, 200, 100, ["X25519", "classical,", "well tested"], "grey")
    d.text(262, 100, "+", size=34, anchor="middle", weight="bold", colour=MUTED)
    d.box(295, 40, 200, 100, ["ML-KEM-768", "post-quantum,", "new standard"], "green")
    d.text(527, 100, "=", size=34, anchor="middle", weight="bold", colour=MUTED)
    d.box(560, 40, 230, 100, ["X25519MLKEM768", "the hybrid you'll", "look for in this lab"], "blue")
    d.text(410, 182, "An attacker has to break BOTH to read the traffic.", size=15, weight="bold", anchor="middle")
    done(d, LAB1)

    # 3. where to click (schematic of DevTools)
    d = Diagram("where-to-look", 820, 400, "Where to look in Chrome or Edge DevTools (simplified sketch)",
                "Step 2, press F12 (Mac: Cmd+Option+I). Step 3, open the Security panel; it may be called Privacy and security, "
                "or be hidden behind the more-tabs arrow. Step 4, under Main origin, click the website's address. "
                "Step 5, in the Connection section, read Protocol and Key exchange. X25519MLKEM768 means post-quantum.")
    d.rect(30, 20, 760, 340, "grey", rx=8, fill="#FFFFFF")
    # tab bar
    d.rect(30, 20, 760, 40, "grey", rx=8)
    tabs = [("Elements", False), ("Console", False), ("Network", False), ("Security", True), ("»", False)]
    x = 46
    for name, on in tabs:
        w = len(name) * 8.5 + 22
        if on:
            d.rect(x - 6, 26, w, 28, "blue", rx=5)
        d.text(x + w / 2 - 6, 46, name, size=13.5, weight="bold" if on else "normal",
               colour="blue" if on else MUTED, anchor="middle")
        x += w + 6
    d.number(x + 160, 40, 3)
    d.text(x + 180, 45, "Security panel", size=13.5, weight="bold", colour="blue")
    # left list
    d.line(250, 60, 250, 360, "grey", sw=1)
    d.text(46, 90, "Overview", size=13.5, colour=MUTED)
    d.text(46, 122, "Main origin", size=12.5, weight="bold", colour=MUTED)
    d.rect(40, 132, 180, 30, "blue", rx=4)
    d.text(50, 152, "https://www.google.com", size=12.5, mono=True, colour="blue", fit=166)
    d.number(235, 147, 4)
    d.text(46, 210, "Other origins", size=12.5, weight="bold", colour=MUTED)
    d.text(46, 236, "...", size=13.5, colour=MUTED)
    # connection section
    d.text(272, 96, "Connection", size=16, weight="bold")
    d.text(272, 118, "secure connection settings", size=13, colour=MUTED)
    rows = [("Protocol", "TLS 1.3", None), ("Key exchange", "X25519MLKEM768", "green"), ("Cipher", "AES_128_GCM", None)]
    for i, (k, v, c) in enumerate(rows):
        y = 156 + i * 40
        if c:
            d.rect(264, y - 24, 500, 36, c, rx=5)
        d.text(280, y, k, size=14, colour=MUTED)
        d.text(430, y, v, size=14.5, mono=True, weight="bold" if c else "normal", colour=c)
    d.number(776, 176, 5, "green")
    d.text(272, 296, "Blank? Press F5 to reload with DevTools open, then click the address again.", size=13, colour=MUTED, fit=560)
    d.number(44, 381, 2)
    d.rich(66, 386, [("Press ", None, False), ("F12", None, True), (" (Mac: ", None, False),
                     ("Cmd + Option + I", None, True), (") to open DevTools. Panel names vary by browser version.", None, False)],
           size=13.5)
    done(d, LAB1)

    # 4. reading the result
    d = Diagram("reading-the-result", 820, 300, "Is this connection post-quantum?",
                "First check the protocol. TLS 1.2 means no: it has no standard post-quantum key exchange. If it is TLS 1.3, "
                "check the key exchange. If it contains MLKEM (X25519MLKEM768, or mlkem768x25519 in Firefox), the answer is yes. "
                "If it is X25519, P-256, P-384 or secp256r1, the answer is no: classical only.")
    d.box(30, 110, 170, 70, ["Protocol?"], "grey")
    d.arrow(200, 130, 268, 62, "red")
    d.arrow(200, 160, 268, 222, "grey")
    d.text(222, 88, "TLS 1.2", size=13, weight="bold", colour="red", anchor="end")
    d.text(222, 210, "TLS 1.3", size=13, weight="bold", colour=MUTED, anchor="end")
    d.rect(270, 30, 520, 60, "red")
    d.text(290, 56, "NO", size=15, weight="bold", colour="red")
    d.text(340, 56, "TLS 1.2 has no standard post-quantum key exchange.", size=14, fit=440)
    d.text(340, 77, "Upgrading to TLS 1.3 comes first.", size=13, colour=MUTED)
    d.box(270, 190, 170, 70, ["Key exchange?"], "grey")
    d.arrow(440, 210, 500, 170, "green")
    d.arrow(440, 240, 500, 262, "red")
    d.rect(502, 132, 288, 70, "green")
    d.text(518, 158, "YES: contains MLKEM", size=14.5, weight="bold", colour="green")
    d.text(518, 182, "X25519MLKEM768 / mlkem768x25519", size=12.5, mono=True, fit=264)
    d.rect(502, 222, 288, 64, "red")
    d.text(518, 248, "NO: classical only", size=14.5, weight="bold", colour="red")
    d.text(518, 272, "X25519, P-256, P-384, secp256r1", size=12.5, mono=True, fit=264)
    done(d, LAB1)


# ==================================================================== LAB 2
def lab2():
    # 1. two kinds of connection
    d = Diagram("connections", 820, 300, "Two kinds of connection: TLS and SSH",
                "TLS: your browser (the client) talks to a website or app (the server). "
                "SSH: an admin laptop (the client) logs in to a Linux server. In both, traffic "
                "travels encrypted in both directions.")
    for i, (label, c, s) in enumerate([
            ("TLS: the padlock in your browser", ["CLIENT", "your browser"], ["SERVER", "the website or app"]),
            ("SSH: how IT staff log in to servers to manage them", ["CLIENT", "an admin's laptop"], ["SERVER", "a Linux server"])]):
        y = 30 + i * 125
        d.text(30, y + 10, label, size=15, weight="bold")
        d.box(30, y + 25, 200, 70, c, "blue")
        d.box(590, y + 25, 200, 70, s, "grey")
        d.arrow(240, y + 48, 580, y + 48, "green")
        d.arrow(580, y + 74, 240, y + 74, "green")
        d.text(410, y + 42, "encrypted", size=13, colour="green", anchor="middle")
        d.text(410, y + 92, "encrypted", size=13, colour="green", anchor="middle")
    d.text(410, 285, "The client starts the connection. The server answers.", size=13.5, colour=MUTED, anchor="middle")
    done(d, LAB2)

    # 2. the handshake
    d = Diagram("tls-handshake", 820, 470, "The TLS 1.3 handshake, simplified",
                "1. The client says hello, lists the key exchange methods it supports and sends its key share. "
                "2. The server picks one and replies with its own key share, its certificate and its signature. "
                "3. Both sides combine the two key shares into the same secret key. "
                "4. Everything after that is encrypted with that key.")
    cx, sx = 110, 710
    d.box(cx - 70, 20, 140, 44, ["CLIENT"], "blue")
    d.box(sx - 70, 20, 140, 44, ["SERVER"], "grey")
    d.line(cx, 64, cx, 412, "grey", dash=True)
    d.line(sx, 64, sx, 412, "grey", dash=True)
    # message 1
    d.number(cx + 34, 105, 1)
    d.rich(cx + 56, 110, [("Hello. I can use these key exchange methods.", None, False)], size=15)
    d.rich(cx + 56, 132, [("Here is my ", None, False), ("KEY SHARE", "green", True), (".", None, False)], size=15)
    d.arrow(cx, 150, sx - 2, 150, "blue")
    # message 2
    d.number(cx + 34, 195, 2)
    d.rich(cx + 56, 200, [("Let's use this one. Here is ", None, False), ("MY KEY SHARE", "green", True), (",", None, False)], size=15)
    d.rich(cx + 56, 222, [("my ", None, False), ("CERTIFICATE", "purple", True), (" and my ", None, False), ("SIGNATURE", "purple", True), (".", None, False)], size=15)
    d.arrow(sx, 240, cx + 2, 240, "grey")
    # step 3
    d.rect(cx - 60, 270, sx - cx + 120, 62, "green")
    d.number(cx - 32, 301, 3, "green")
    d.text(cx - 10, 296, "Both sides combine the two key shares into the same secret key.", size=15, fit=620)
    d.text(cx - 10, 318, "Someone listening in sees both shares but can't work out the key.", size=13.5, colour=MUTED, fit=620)
    # step 4
    d.number(cx + 34, 372, 4)
    d.text(cx + 56, 377, "Everything after this is encrypted with that key.", size=15)
    d.arrow(cx + 4, 400, sx - 4, 400, "green", sw=4, both=True)
    d.rich(410, 440, [("KEY EXCHANGE", "green", True), (": urgent (harvest now, decrypt later)     ", None, False),
                      ("CERTIFICATE + SIGNATURE", "purple", True), (": later", None, False)], size=13, anchor="middle")
    done(d, LAB2)

    # 3. hybrid
    d = Diagram("hybrid", 820, 210, "X25519MLKEM768 is X25519 plus ML-KEM-768",
                "The hybrid X25519MLKEM768 runs two key exchanges side by side: X25519, classical and well tested, "
                "and ML-KEM-768, the post-quantum NIST standard FIPS 203. An attacker has to break both to read the traffic.")
    d.box(30, 40, 200, 100, ["X25519", "classical,", "well tested"], "grey")
    d.text(262, 100, "+", size=34, anchor="middle", weight="bold", colour=MUTED)
    d.box(295, 40, 200, 100, ["ML-KEM-768", "post-quantum,", "NIST FIPS 203"], "green")
    d.text(527, 100, "=", size=34, anchor="middle", weight="bold", colour=MUTED)
    d.box(560, 40, 230, 100, ["X25519MLKEM768", "the hybrid your", "browser already uses"], "blue")
    d.text(410, 182, "An attacker has to break BOTH to read the traffic.", size=15, weight="bold", anchor="middle")
    done(d, LAB2)

    # 4. lab setup
    d = Diagram("lab-setup", 820, 330, "Your lab setup",
                "Everything runs inside Docker on your own computer. You type commands in the toolbox, which connects "
                "to four practice servers: tls-pq, a quantum-safe website; tls-legacy, a classical website; "
                "ssh-pq, a quantum-safe server; and ssh-legacy, a classical server.")
    d.rect(15, 15, 790, 300, "grey", rx=12, dash=True, fill="#FFFFFF")
    d.text(35, 42, "YOUR COMPUTER (Docker)", size=14, weight="bold", colour=MUTED)
    d.box(45, 115, 190, 110, ["toolbox", "you type", "commands here"], "blue")
    servers = [("tls-pq", "quantum-safe website", "green"), ("tls-legacy", "classical website", "red"),
               ("ssh-pq", "quantum-safe server", "green"), ("ssh-legacy", "classical server", "red")]
    for i, (n, what, c) in enumerate(servers):
        y = 62 + i * 62
        d.rect(430, y, 340, 48, c)
        d.text(448, y + 30, n, size=16, weight="bold", mono=True, colour=c)
        d.text(588, y + 30, what, size=14.5)
        d.arrow(237, 170, 428, y + 24, "blue", sw=1.6)
    done(d, LAB2)

    # 5. SSH name decoder
    d = Diagram("ssh-kex-name", 820, 250, "How to read an SSH key exchange name",
                "mlkem768x25519-sha256 has three parts: mlkem768, the post-quantum half (ML-KEM-768); "
                "x25519, the classical half; and sha256, the method used to mix the result into one key. "
                "It is SSH's version of the hybrid your browser uses. curve25519-sha256 is classical only.")
    parts = [("mlkem768", "green", "post-quantum half", "(ML-KEM-768)"),
             ("x25519", "blue", "classical half", "(X25519)"),
             ("-sha256", "grey", "mixes the result", "into one key")]
    x = 95
    widths = [230, 190, 190]
    for (txt, c, l1, l2), w in zip(parts, widths):
        d.rect(x, 30, w, 58, c)
        d.text(x + w / 2, 68, txt, size=26, mono=True, weight="bold", colour=c, anchor="middle", fit=w - 10)
        d.text(x + w / 2, 112, l1, size=14.5, weight="bold", colour=c, anchor="middle")
        d.text(x + w / 2, 132, l2, size=14, colour=MUTED, anchor="middle")
        x += w + 8
    d.text(410, 172, "Together: SSH's version of the same hybrid your browser uses.", size=15, anchor="middle")
    d.rect(150, 192, 520, 40, "red")
    d.rich(410, 218, [("curve25519-sha256", "red", True), ("  classical only: no post-quantum half", None, False)],
           size=15, anchor="middle")
    done(d, LAB2)

    # 6. results compared
    d = Diagram("tls-results", 820, 330, "Steps 1 and 2: the same three questions, two different answers",
                "tls-pq: key agreed with X25519MLKEM768, a hybrid that is safe from harvest now, decrypt later; "
                "the server proves who it is with mldsa65, the post-quantum ML-DSA signature; the certificate check returns 0 (ok). "
                "tls-legacy: key agreed with X25519 only, which is classical, so recorded traffic is at risk later; "
                "the signature is ecdsa_secp256r1_sha256, ECDSA on the P-256 curve, classical; the certificate check also returns 0 (ok).")
    d.text(345, 32, "tls-pq (post-quantum)", size=15, weight="bold", colour="green", anchor="middle")
    d.text(640, 32, "tls-legacy (classical)", size=15, weight="bold", colour="red", anchor="middle")
    rows = [
        ("How was the key", "agreed?",
         ("Negotiated TLS1.3 group:", "X25519MLKEM768", "green", "hybrid: safe from harvest", "now, decrypt later"),
         ("Peer Temp Key:", "X25519, 253 bits", "red", "classical: recorded traffic", "is at risk later")),
        ("How did the server", "prove who it is?",
         ("Peer signature type:", "mldsa65", "green", "ML-DSA: post-quantum", "signature"),
         ("Peer signature type:", "ecdsa_secp256r1_sha256", "red", "ECDSA on the P-256 curve,", "classical")),
        ("Did the certificate", "check out?",
         ("Verify return code:", "0 (ok)", "green", "yes", ""),
         ("Verify return code:", "0 (ok)", "green", "yes", "")),
    ]
    for i, (q1, q2, a, b) in enumerate(rows):
        y = 50 + i * 92
        d.text(20, y + 36, q1, size=14.5, weight="bold")
        d.text(20, y + 56, q2, size=14.5, weight="bold")
        for x, (k, v, c, n1, n2) in [(200, a), (495, b)]:
            d.rect(x, y + 6, 290, 80, c)
            d.text(x + 12, y + 28, k, size=12.5, mono=True, colour=MUTED)
            d.text(x + 12, y + 48, v, size=14, mono=True, weight="bold", colour=c, fit=270)
            d.text(x + 12, y + 68, n1 + (" " + n2 if n2 else ""), size=12.5, fit=300)
    done(d, LAB2)

    # 7. key share sizes
    d = Diagram("key-share-sizes", 820, 300, "Key share sizes: classical X25519 versus hybrid X25519MLKEM768",
                "Classical X25519: client and server key shares are 32 bytes each. Hybrid X25519MLKEM768: the client key "
                "share is 1,216 bytes, made of a 1,184-byte ML-KEM-768 public key plus the 32-byte X25519 key; the server "
                "key share is 1,120 bytes, made of a 1,088-byte ML-KEM-768 ciphertext plus 32 bytes of X25519.")
    scale = 500 / 1216
    x0 = 200
    d.text(20, 38, "Classical X25519", size=15, weight="bold")
    d.text(20, 160, "Hybrid X25519MLKEM768", size=15, weight="bold")
    bars = [(64, "client key share", [(32, "blue")], "32 bytes", None),
            (100, "server key share", [(32, "blue")], "32 bytes", None),
            (186, "client key share", [(1184, "green"), (32, "blue")], "1,216 bytes", "ML-KEM-768 public key: 1,184"),
            (250, "server key share", [(1088, "green"), (32, "blue")], "1,120 bytes", "ML-KEM-768 ciphertext: 1,088")]
    for y, label, segs, total, note in bars:
        d.text(x0 - 12, y + 16, label, size=13.5, anchor="end", colour=MUTED)
        x = x0
        for size, c in segs:
            w = max(size * scale, 6)
            d.rect(x, y, w, 22, c, rx=3, fill=COL[c][1], stroke=COL[c][1])
            x += w
        d.text(x + 10, y + 16, total, size=14, weight="bold")
        if note:
            d.text(x0 + 8, y + 40, note, size=12.5, colour="green")
            d.text(x - 4, y + 40, "+ X25519: 32", size=12.5, colour="blue", anchor="end")
    done(d, LAB2)


# ==================================================================== LAB 3
def lab3():
    # 1. who said what
    events = [
        ("30 Nov", "Lattice research papers", "grey",
         "A theoretical attack on the maths behind ML-KEM and ML-DSA, at an impractical cost. Unrelated to 2 Dec."),
        ("2 Dec", "NSA", "blue",
         "\"Immediately accelerate\" the move to post-quantum cryptography. Lists 6 actions (step 3)."),
        ("", "NSA + CISA + ONCD (joint statement)", "blue",
         "AI companies disclosed discoveries affecting some cryptography in use. No immediate, widespread threat."),
        ("", "", None, "The affected algorithms are NOT named."),
        ("3 Dec", "Chrome", "red", "Blocks P-256 CA certificate chains from 15 March 2027."),
        ("", "NIST", "green", "Confident its post-quantum standards are sound."),
        ("4 Dec", "Microsoft Edge", "red", "Same P-256 CA change, same date."),
        ("5 Dec", "OpenAI + Anthropic", "green",
         "The weaknesses are in underlying maths. NIST's post-quantum standards are not affected."),
    ]
    d = Diagram("week-timeline", 820, 540, "Who said what, 30 November to 5 December 2026",
                " ".join(f"{a} {b}: {c}" for a, b, _, c in events))
    x_line = 100
    y = 40
    for date, who, c, what in events:
        if date:
            d.circle(x_line, y + 4, 7, "blue")
            d.text(x_line - 18, y + 9, date, size=15, weight="bold", anchor="end")
        if who:
            d.text(x_line + 24, y + 9, who, size=15, weight="bold", colour=c)
            # wrap description at ~85 chars
            words, rows, cur = what.split(), [], ""
            for w_ in words:
                if len(cur) + len(w_) > 84:
                    rows.append(cur.strip()); cur = ""
                cur += w_ + " "
            rows.append(cur.strip())
            d.lines(x_line + 24, y + 31, rows, size=14, gap=20, fit=680)
            y += 31 + 20 * len(rows) + 10
        else:
            d.rect(x_line + 20, y - 8, 330, 30, "amber")
            d.text(x_line + 34, y + 12, what, size=14, weight="bold", colour="amber")
            y += 42
    d.items.insert(0, f'<line x1="{x_line}" y1="30" x2="{x_line}" y2="{y - 20}" stroke="{COL["grey"][1]}" stroke-width="2"/>')
    d.h = y
    done(d, LAB3)

    # 2. fact or speculation
    d = Diagram("fact-or-speculation", 820, 360, "Fact or speculation? One test",
                "For each claim you heard this week, ask: can you point to an official source that says this, in those "
                "words? If yes, it is a fact: use it to make decisions. If no, it is speculation: write it down, but don't act on it.")
    d.box(260, 20, 300, 46, ["A claim you heard this week"], "grey")
    d.arrow(410, 66, 410, 92, "grey")
    d.box(170, 94, 480, 74, ["Can you point to an OFFICIAL SOURCE", "that says this, in those words?"], "blue")
    d.arrow(300, 168, 210, 232, "green")
    d.arrow(520, 168, 610, 232, "red")
    d.text(232, 200, "YES", size=15, weight="bold", colour="green", anchor="end")
    d.text(588, 200, "NO", size=15, weight="bold", colour="red")
    d.box(70, 234, 280, 84, ["FACT", "Use it to make decisions."], "green")
    d.box(470, 234, 280, 84, ["SPECULATION", "Write it down, but don't act on it."], "red")
    d.text(410, 344, "A headline, vendor blog or social post is not an official source, even if it quotes one.",
           size=13, colour=MUTED, anchor="middle")
    done(d, LAB3)

    # 3. timetable (Gantt)
    steps = [("1", "Separate fact from speculation", 0, 10), ("2", "Name an owner", 10, 2),
             ("3", "Choose your first 3 actions", 12, 10), ("4", "List 5 vendors to contact", 22, 5),
             ("5", "Draft the board message", 27, 10), ("6", "Estimate the budget", 37, 5),
             ("7", "Debrief", 42, 3)]
    d = Diagram("timetable", 820, 360, "How the 45 minutes run",
                "; ".join(f"Step {n}, {name}: minute {s} to {s + l} ({l} minutes)" for n, name, s, l in steps))
    x0, scale = 300, 10
    for m in range(0, 46, 5):
        x = x0 + m * scale
        d.line(x, 34, x, 318, "grey", sw=0.8, dash=True)
        d.text(x, 30, str(m), size=12, colour=MUTED, anchor="middle")
    d.text(x0 - 10, 30, "minute", size=12, colour=MUTED, anchor="end")
    for i, (n, name, s, l) in enumerate(steps):
        y = 46 + i * 38
        d.number(36, y + 13, n)
        d.text(58, y + 18, name, size=14.5, fit=230)
        d.rect(x0 + s * scale, y + 2, l * scale, 24, "blue", rx=4, fill=COL["blue"][1])
        d.text(x0 + (s + l) * scale + 8, y + 19, f"{l} min", size=13, colour=MUTED)
    d.text(410, 345, "Each step fills one part of response_template.md.", size=13.5, colour=MUTED, anchor="middle")
    done(d, LAB3)

    # 4. weak vs strong action
    d = Diagram("weak-vs-strong-action", 820, 250, "Turn each action into who does what by when",
                "Weak: 'Inventory our crypto.' Strong: who, Head of Security Architecture; does what, lists the "
                "encryption used by our 20 most critical systems; by when, by 31 January 2027.")
    d.rect(20, 20, 780, 52, "red")
    d.text(40, 52, "WEAK", size=15, weight="bold", colour="red")
    d.text(130, 52, "“Inventory our crypto.”", size=15)
    d.rect(20, 86, 780, 144, "green")
    d.text(40, 118, "STRONG", size=15, weight="bold", colour="green")
    for i, (k, v) in enumerate([("WHO", "Head of Security Architecture"),
                                 ("DOES WHAT", "lists the encryption used by our 20 most critical systems"),
                                 ("BY WHEN", "by 31 January 2027")]):
        y = 118 + i * 36
        d.badge(130, y, k, "green")
        d.text(250, y, v, size=15, fit=540)
    done(d, LAB3)

    # 5. vendors
    vendors = [("CDN", ["Serves your website", "and often holds its", "certificate"]),
               ("Cloud provider", ["Hosts your systems", "and stored data"]),
               ("Firewall / VPN", ["Protects links between", "sites and home workers"]),
               ("Identity provider", ["Runs staff sign-in", "and single sign-on"]),
               ("Device maker", ["Signs the firmware", "in your devices"])]
    d = Diagram("vendors", 820, 300, "Five kinds of vendor whose cryptography you can't change yourself",
                "Your organisation depends on: " + "; ".join(f"{n}, which {' '.join(r).lower()}" for n, r in vendors) + ".")
    d.box(300, 20, 220, 48, ["YOUR ORGANISATION"], "blue")
    bw, gap = 146, 12
    xs = [20 + i * (bw + gap) for i in range(5)]
    d.line(410, 68, 410, 96, "grey", sw=2)
    d.line(xs[0] + bw / 2, 96, xs[-1] + bw / 2, 96, "grey", sw=2)
    for x, (name, rows) in zip(xs, vendors):
        d.arrow(x + bw / 2, 96, x + bw / 2, 126, "grey")
        d.box(x, 128, bw, 50, [name], "amber", size=14)
        d.lines(x + bw / 2, 206, rows, size=13, gap=19, anchor="middle", fit=bw)
    done(d, LAB3)

    # 6. board message
    parts = [("FACTS", "What actually happened, from official sources only."),
             ("IMPACT", "What it means for us, in business terms."),
             ("PLAN", "What we are doing about it, and by when."),
             ("ASK", "The one decision or resource we need from the board."),
             ("YOUR CHOICE", "One more sentence for whichever part needs it most.")]
    d = Diagram("board-message", 820, 360, "The 5-sentence board message",
                " ".join(f"Sentence {i + 1}, {k}: {v}" for i, (k, v) in enumerate(parts)))
    for i, (k, v) in enumerate(parts):
        y = 20 + i * 66
        c = "grey" if i == 4 else "blue"
        d.rect(20, y, 780, 50, c, dash=(i == 4))
        d.number(48, y + 25, i + 1, c)
        d.text(76, y + 31, k, size=15, weight="bold", colour=c)
        d.text(220, y + 31, v, size=15, fit=570)
        if i < 4:
            d.arrow(48, y + 50, 48, y + 64, "grey", sw=1.5)
    done(d, LAB3)


# ==================================================================== LAB 4
def lab4():
    # 1. the chain
    d = Diagram("certificate-chain", 820, 400, "A certificate chain is a chain of signatures",
                "The root CA, for example ISRG Root X2, is already in your computer's trust store and is usually not "
                "sent by the website. It signs the intermediate CA, for example Let's Encrypt E7, which the website sends "
                "and which does the day-to-day signing. The intermediate signs the leaf: the website's own certificate, "
                "for example example.com, which names the site.")
    tiers = [("ROOT CA", "e.g. ISRG Root X2", "purple", "Already on your computer, in the", "trust store. Usually NOT sent by the site."),
             ("INTERMEDIATE CA", "e.g. Let's Encrypt E7", "blue", "Sent by the website. Does the day-to-day", "signing, so the root can stay offline."),
             ("LEAF", "the website's own certificate, e.g. example.com", "grey", "Sent by the website.", "Names the site.")]
    for i, (h, sub, c, n1, n2) in enumerate(tiers):
        y = 22 + i * 128
        d.box(30, y, 380, 76, [h, sub], c)
        d.text(440, y + 34, n1, size=14.5, fit=360)
        d.text(440, y + 56, n2, size=14.5, fit=360)
        if i < 2:
            d.arrow(220, y + 76, 220, y + 126, "grey")
            d.text(236, y + 106, "signs", size=13.5, colour=MUTED, italic=True)
    d.rect(18, 140, 404, 246, "blue", fill="none", dash=True, sw=1.2)
    d.text(30, 376, "sent by the website", size=12.5, colour="blue", weight="bold")
    done(d, LAB4)

    # 2. what Chrome checks
    d = Diagram("chrome-check", 820, 260, "What Chrome and Edge check from 15 March 2027",
                "If the root CA's key is on P-256, the whole chain is blocked. If the intermediate CA's key is on P-256, "
                "the whole chain is blocked. The leaf's key is not checked yet. So the question is: is any CA in my chain on P-256?")
    rows = [("ROOT CA", "key on P-256", "BLOCKED: the whole chain", "red"),
            ("INTERMEDIATE CA", "key on P-256", "BLOCKED: the whole chain", "red"),
            ("LEAF", "key on P-256", "not checked (yet)", "grey")]
    for i, (who, key, verdict, c) in enumerate(rows):
        y = 22 + i * 64
        d.box(30, y, 220, 48, [who], "purple" if i == 0 else ("blue" if i == 1 else "grey"), size=14)
        d.arrow(252, y + 24, 300, y + 24, "grey")
        d.text(312, y + 30, key, size=15)
        d.arrow(430, y + 24, 478, y + 24, "grey")
        d.rect(486, y, 304, 48, c)
        d.text(638, y + 30, verdict, size=15, weight="bold", colour=c, anchor="middle")
    d.rich(410, 238, [("The question this lab answers: ", None, False),
                      ("is any CA in my chain on P-256?", None, True)], size=15, anchor="middle")
    done(d, LAB4)

    # 3. the plan
    stage_flow("lab4-plan", LAB4, "What you'll do in this lab",
               "1, download the chain the server sends (step 1). 2, split it into one file per certificate (step 2). "
               "3, read each key type (steps 3 and 4). 4, find the root and its key type (steps 5, 7 and 8). "
               "5, decide: is any CA on P-256?",
               [("Download", ["the chain the", "server sends"], "step 1"),
                ("Split", ["it into one file", "per certificate"], "step 2"),
                ("Read", ["each certificate's", "key type"], "steps 3-4"),
                ("Find root", ["and look up its", "key type"], "steps 5, 7-8"),
                ("Decide", ["Is any CA", "on P-256?"], "")])

    # 4. csplit
    d = Diagram("csplit", 820, 420, "What csplit does to chain.txt",
                "chain.txt holds the connection details and a summary of certificate 0, then certificate 0 (the leaf) "
                "followed by a summary of certificate 1, then certificate 1 (the intermediate) followed by more connection "
                "details. csplit cuts the file before each BEGIN CERTIFICATE line, making cert-00 (connection details, not a "
                "certificate), cert-01 (the leaf) and cert-02 (the intermediate CA).")
    d.text(30, 32, "chain.txt", size=15, weight="bold", mono=True)
    d.text(560, 32, "after csplit", size=15, weight="bold")
    segs = [(["CONNECTED(00000003)", "Certificate chain", " 0 s:CN=tls-legacy ...", "   a:PKEY: ..."], "grey",
             "cert-00", "connection details,", "NOT a certificate", "grey"),
            (["-----BEGIN CERTIFICATE-----", "  ... certificate 0 ...", "-----END CERTIFICATE-----",
              " 1 s:CN=Lab P-256 Inter...", "   a:PKEY: ..."], "blue", "cert-01", "the LEAF", "", "blue"),
            (["-----BEGIN CERTIFICATE-----", "  ... certificate 1 ...", "-----END CERTIFICATE-----",
              "Server certificate ..."], "purple", "cert-02", "the INTERMEDIATE CA", "", "purple")]
    y = 46
    for rows, c, name, l1, l2, lc in segs:
        h = 20 * len(rows) + 22
        d.rect(30, y, 420, h, c, rx=4)
        for k, r in enumerate(rows):
            bold = r.startswith("-----BEGIN")
            d.text(46, y + 26 + k * 20, r, size=13, mono=True, weight="bold" if bold else "normal",
                   colour=c if bold else INK, fit=395)
        d.arrow(458, y + h / 2, 540, y + h / 2, lc)
        d.text(552, y + h / 2 - 2, name, size=16, mono=True, weight="bold", colour=lc)
        d.text(640, y + h / 2 - 2, l1, size=14.5, fit=170)
        if l2:
            d.text(640, y + h / 2 + 18, l2, size=14.5, weight="bold", colour="red")
        y += h + 8
    # annotate summaries
    d.text(30, y + 22, "csplit cuts the file just before each  -----BEGIN CERTIFICATE-----  line.",
           size=13.5, colour=MUTED)
    d.h = y + 40
    done(d, LAB4)

    # 5. trust store lookup
    d = Diagram("trust-store-lookup", 820, 300, "The root is named in chain.txt but not included in it",
                "The last i: (issuer) line in chain.txt names the root, for example Lab P-384 Root CA. The root itself "
                "is in the trust store on the computer, which holds about 150 roots. Look it up there by name: step 7 for "
                "the lab's test root, step 8 for a real root such as ISRG Root X2.")
    d.text(30, 34, "chain.txt (from the server)", size=15, weight="bold")
    d.rect(30, 48, 330, 150, "grey", rx=6)
    d.text(48, 80, "0  leaf", size=14, mono=True)
    d.text(48, 110, "1  intermediate", size=14, mono=True)
    d.rect(40, 126, 310, 34, "amber", rx=4)
    d.text(48, 148, "i: Lab P-384 Root CA", size=14, mono=True, weight="bold", colour="amber")
    d.text(48, 186, "names the root, but doesn't include it", size=12.5, colour=MUTED)
    d.arrow(362, 143, 478, 143, "amber", sw=2.2)
    d.text(420, 132, "look up", size=13, colour="amber", anchor="middle", weight="bold")
    d.text(420, 166, "by name", size=13, colour="amber", anchor="middle", weight="bold")
    d.text(486, 34, "trust store (on the computer)", size=15, weight="bold")
    d.rect(486, 48, 304, 210, "purple", rx=6)
    roots = [("...", None), ("Lab P-384 Root CA", "step 7"), ("ISRG Root X2", "step 8"),
             ("DigiCert Global Root G2", None), ("...", None)]
    for k, (r, step) in enumerate(roots):
        yy = 80 + k * 34
        if step:
            d.rect(496, yy - 20, 284, 30, "purple", rx=4, fill="#FFFFFF")
            d.badge(714, yy, step, "purple")
        d.text(506, yy, r, size=14, mono=r != "...", weight="bold" if step else "normal",
               colour="purple" if step else INK)
    d.text(638, 280, "about 150 root CAs in all", size=12.5, colour=MUTED, anchor="middle")
    done(d, LAB4)

    # 6. reading the step 4 summary
    d = Diagram("read-summary", 820, 360, "How to read the step 4 summary lines",
                "' 0 s:CN=tls-legacy, O=...': 0 is the position in the chain (0 is the leaf, 1 the intermediate); "
                "s: is the subject, whose certificate this is. 'a:PKEY: EC, (prime256v1); sigalg: ecdsa-with-SHA256': "
                "EC means an elliptic-curve key; prime256v1 is the curve, the same as P-256; sigalg is how its issuer signed it. "
                "'i:CN=Lab P-384 Root CA ...': the issuer, who signed it. The last i: line names the root.")

    def chips(y, chips_):
        x = 30
        for txt, c, l1, l2, w in chips_:
            d.rect(x, y, w, 40, c, rx=6)
            d.text(x + w / 2, y + 26, txt, size=14.5, mono=True, weight="bold", colour=c, anchor="middle", fit=w - 8)
            lx, align = (x, "start") if w < 100 else (x + w / 2, "middle")
            if l1:
                d.text(lx, y + 60, l1, size=13.5, weight="bold", colour=c, anchor=align)
            if l2:
                d.text(lx, y + 79, l2, size=13, colour=MUTED, anchor=align)
            x += w + 8

    chips(20, [("0", "grey", "position in the chain", "0 = leaf, 1 = intermediate", 50),
               ("s:CN=tls-legacy, O=Quantum Security Labs ...", "blue", "subject", "whose certificate this is", 520)])
    chips(140, [("a:PKEY: EC,", "grey", "EC = elliptic-", "curve key", 140),
                ("(prime256v1);", "red", "the curve", "prime256v1 = P-256", 160),
                ("sigalg: ecdsa-with-SHA256", "grey", "how its issuer", "signed it", 270)])
    chips(260, [("i:CN=Lab P-384 Root CA (TEST ONLY), ...", "purple", "issuer: who signed it",
                 "The LAST i: line in the file names the root.", 470)])
    done(d, LAB4)

    # 7. the two chains compared
    d = Diagram("chains-compared", 820, 420, "Your two practice chains, side by side",
                "tls-legacy: root Lab P-384 Root CA on P-384, fine; intermediate Lab P-256 Intermediate CA on P-256, "
                "blocked; leaf tls-legacy on P-256, not checked. Verdict: affected, blocked from 15 March 2027. "
                "tls-good: root on P-384, fine; intermediate Lab P-384 Intermediate CA on P-384, fine; leaf on P-256, "
                "not checked. Verdict: not affected.")
    cols = [(60, "tls-legacy", [("ROOT", "Lab P-384 Root CA", "P-384", "ok", "green"),
                                ("INTERMEDIATE", "Lab P-256 Intermediate CA", "P-256", "BLOCKED", "red"),
                                ("LEAF", "tls-legacy", "P-256", "not checked", "grey")],
             ("AFFECTED: blocked from 15 March 2027", "red")),
            (440, "tls-good", [("ROOT", "Lab P-384 Root CA", "P-384", "ok", "green"),
                               ("INTERMEDIATE", "Lab P-384 Intermediate CA", "P-384", "ok", "green"),
                               ("LEAF", "tls-good", "P-256", "not checked", "grey")],
             ("NOT AFFECTED", "green"))]
    for x, name, tiers, (verdict, vc) in cols:
        d.text(x + 160, 32, name, size=17, mono=True, weight="bold", anchor="middle")
        for i, (tier, cn, curve, status, c) in enumerate(tiers):
            y = 48 + i * 92
            d.rect(x, y, 320, 68, c)
            d.text(x + 14, y + 24, tier, size=12, weight="bold", colour=MUTED)
            d.text(x + 14, y + 48, cn, size=14.5, fit=200)
            d.text(x + 306, y + 24, curve, size=15, weight="bold", mono=True, anchor="end")
            d.text(x + 306, y + 48, status, size=14, weight="bold", colour=c, anchor="end")
            if i < 2:
                d.arrow(x + 160, y + 68, x + 160, y + 90, "grey", sw=1.5)
        d.rect(x, 330, 320, 52, vc)
        d.text(x + 160, 362, verdict, size=15, weight="bold", colour=vc, anchor="middle", fit=300)
    done(d, LAB4)


# ==================================================================== LAB 5
def lab5():
    # 1. a CBOM entry
    rows = [("Where", "tls-legacy, port 443", None),
            ("Used for", "key exchange (agreeing the secret key)", None),
            ("Algorithm", "ECDH with X25519, P-256 or P-384", None),
            ("Quantum-vulnerable?", "YES: no post-quantum option offered", "red"),
            ("Found by", "testssl.sh, 6 December 2026", None)]
    d = Diagram("cbom-entry", 820, 290, "One entry in a CBOM: TLS on tls-legacy",
                "; ".join(f"{k}: {v}" for k, v, _ in rows) + ".")
    d.rect(60, 20, 700, 250, "blue")
    d.text(84, 54, "CBOM entry: TLS on tls-legacy", size=17, weight="bold", colour="blue")
    d.line(60, 70, 760, 70, "blue", sw=1)
    for i, (k, v, c) in enumerate(rows):
        y = 102 + i * 36
        d.text(84, y, k, size=14.5, weight="bold", colour=MUTED)
        d.text(290, y, v, size=15, weight="bold" if c else "normal", colour=c, fit=450)
    done(d, LAB5)

    # 2. the plan
    stage_flow("lab5-plan", LAB5, "How you'll build the inventory",
               "1, what's running? Find the servers and their open ports with nmap (step 1). 2, which crypto? Ask each "
               "one how it protects its connections, with testssl.sh and ssh (steps 2 to 4). 3, write it down: one row "
               "per item in the CBOM table, my_cbom.csv (step 5). 4, so what? Write 5 findings, one sentence each (the exercise).",
               [("What's running?", ["Find the servers", "and open ports"], "nmap · step 1"),
                ("Which crypto?", ["Ask each one how it", "protects connections"], "testssl.sh, ssh · steps 2-4"),
                ("Write it down", ["One row per item", "in the CBOM table"], "my_cbom.csv · step 5"),
                ("So what?", ["5 findings,", "one sentence each"], "the exercise")])

    # 3. ports
    d = Diagram("ports", 820, 290, "Servers have numbered doors, called ports",
                "A port scan knocks on each numbered door of a server. On tls-pq, door 22 (SSH) is closed and nothing "
                "answers; door 443 (HTTPS) is open and a website answers. Common ports: 443 for websites using TLS, 22 for SSH.")
    d.box(30, 95, 160, 70, ["nmap", "the port scanner"], "blue")
    d.rect(300, 30, 300, 200, "grey", rx=10)
    d.text(450, 60, "SERVER: tls-pq", size=16, weight="bold", mono=True, anchor="middle")
    for i, (port, svc, state, c, note) in enumerate([("22", "SSH", "CLOSED", "grey", "nothing answers"),
                                                     ("443", "HTTPS", "OPEN", "green", "a website answers")]):
        y = 85 + i * 72
        d.arrow(192, 130, 318, y + 24, "blue", sw=1.6)
        d.text(236, y + 4 if i == 0 else y + 46, "knock", size=12.5, colour="blue", italic=True)
        d.rect(320, y, 260, 48, c)
        d.text(336, y + 30, f"door {port}", size=15, weight="bold", mono=True)
        d.text(440, y + 30, svc, size=14.5)
        d.text(566, y + 30, state, size=14, weight="bold", colour=c, anchor="end")
        d.text(612, y + 30, note, size=14, colour=c if c == "green" else MUTED)
    d.rich(410, 268, [("Common ports:  ", None, False), ("443", None, True), (" = websites (HTTPS, uses TLS)     ", None, False),
                      ("22", None, True), (" = SSH", None, False)], size=14, anchor="middle")
    done(d, LAB5)

    # 4. testssl output, annotated
    out = [("Testing robust forward secrecy (FS) -- omitting Null ...", None, None),
           ("", None, None),
           ("FS is offered (OK)       TLS_AES_256_GCM_SHA384", "grey", "cipher suites: how the data"),
           ("                         TLS_CHACHA20_POLY1305_SHA256", None, "is encrypted (fine)"),
           ("                         TLS_AES_128_GCM_SHA256", None, None),
           ("KEMs offered             X25519MLKEM768", "green", "1. POST-QUANTUM key exchange"),
           ("Elliptic curves offered: X25519", "blue", "2. classical key exchange"),
           ("TLS 1.3 sig_algs offered: ML-DSA-65", "purple", "3. how the server proves who it is")]
    d = Diagram("testssl-output", 820, 300, "testssl.sh output for tls-pq, annotated",
                "Cipher suites TLS_AES_256_GCM_SHA384, TLS_CHACHA20_POLY1305_SHA256 and TLS_AES_128_GCM_SHA256 show how the "
                "data is encrypted, which is fine. 'KEMs offered X25519MLKEM768' means post-quantum key exchange is offered. "
                "'Elliptic curves offered: X25519' is the classical key exchange. 'TLS 1.3 sig_algs offered: ML-DSA-65' is "
                "how the server proves who it is. If there is no KEMs offered line, the server is classical only.")
    d.rect(20, 18, 470, 220, "grey", rx=6, fill="#F6F8FA")
    for i, (line, c, note) in enumerate(out):
        y = 44 + i * 24
        if c in ("green", "blue", "purple"):
            d.rect(26, y - 16, 458, 23, c, rx=3, sw=1)
        d.text(34, y, line, size=12.5, mono=True, colour=MUTED if i == 0 else INK,
               weight="bold" if c in ("green",) else "normal", fit=450)
        if note:
            nc = c or "grey"
            d.line(492, y - 4, 512, y - 4, nc, sw=1.5)
            d.text(518, y, note, size=13.5, weight="bold" if c in ("green", "blue", "purple") else "normal",
                   colour=nc if c else MUTED, fit=290)
    d.rect(20, 252, 780, 34, "red")
    d.rich(410, 275, [("No ", None, False), ("KEMs offered", "red", True),
                      (" line at all?  The server is classical only. That missing line is the finding.", None, False)],
           size=14, anchor="middle")
    done(d, LAB5)

    # 5. a CBOM row in four groups
    groups = [("WHAT IS IT?", "purple", [("bom-ref", "proto-tls-legacy"), ("Asset name", "TLS on tls-legacy"),
                                         ("Asset type", "protocol")]),
              ("WHERE?", "teal", [("Where found", "tls-legacy:443"), ("Owner", "Lab")]),
              ("HOW DOES IT WORK?", "blue", [("Primitive", "key-agree"), ("Algorithm", "ECDH"),
                                              ("Key size or curve", "X25519; P-256; P-384"),
                                              ("Protocol", "TLS 1.2 and 1.3")]),
              ("IS IT A PROBLEM?", "red", [("Quantum-vulnerable", "Yes"), ("Notes", "No PQ group offered")])]
    d = Diagram("cbom-row", 820, 290, "One row of the CBOM, in four groups of columns",
                " ".join(f"{g}: " + "; ".join(f"{k} {v}" for k, v in f) + "." for g, _, f in groups))
    widths = [190, 140, 230, 196]
    x = 20
    for (g, c, fields), w in zip(groups, widths):
        d.text(x + 4, 34, g, size=13, weight="bold", colour=c)
        d.rect(x, 46, w, 224, c)
        for k, (key, val) in enumerate(fields):
            y = 74 + k * 50
            d.text(x + 12, y, key, size=12.5, colour=MUTED, fit=w - 20)
            d.text(x + 12, y + 20, val, size=14, mono=True, weight="bold", colour=c, fit=w - 20)
        x += w + 8
    done(d, LAB5)

    # 6. the finding sentence
    d = Diagram("finding-sentence", 820, 250, "A finding, part by part",
                "tls-legacy (system) uses ECDH (X25519, P-256, P-384) (algorithm) for TLS key exchange (purpose). "
                "This is quantum-vulnerable (verdict) because no post-quantum group is offered (reason). "
                "Suggested action: upgrade to OpenSSL 3.5+ and enable X25519MLKEM768 (action).")
    d.rich(30, 46, [("tls-legacy", "purple", True), (" uses ", None, False),
                    ("ECDH (X25519, P-256, P-384)", "blue", True), (" for ", None, False),
                    ("TLS key exchange", "teal", True), (".", None, False)], size=17)
    d.rich(30, 84, [("This is ", None, False), ("quantum-vulnerable", "red", True), (" because ", None, False),
                    ("no post-quantum group is offered", "amber", True), (".", None, False)], size=17)
    d.rich(30, 122, [("Suggested action: ", None, False),
                     ("upgrade to OpenSSL 3.5+ and enable X25519MLKEM768", "green", True), (".", None, False)], size=17)
    d.line(20, 150, 800, 150, "grey", sw=1)
    x = 30
    for label, c in [("SYSTEM", "purple"), ("ALGORITHM", "blue"), ("PURPOSE", "teal"),
                     ("VERDICT", "red"), ("REASON", "amber"), ("ACTION", "green")]:
        x += d.badge(x, 186, label, c, size=13) + 12
    d.text(30, 228, "Fill in the same six parts for each of your 5 findings.", size=14, colour=MUTED)
    done(d, LAB5)

    # 7. CSV vs JSON
    d = Diagram("csv-vs-json", 820, 248, "The same inventory in two formats: CSV for people, JSON for tools",
                "cbom_example.csv is a table you open in Excel; it is easy to fill in and share with managers. "
                "cbom_example.json holds the same findings in the CycloneDX 1.6 standard, which scanners, asset tools and "
                "vendors can read. You only need the CSV for this course.")
    for x, title, sub, c in [(20, "cbom_example.csv", "for people", "teal"), (420, "cbom_example.json", "for tools", "purple")]:
        d.text(x, 34, title, size=15, mono=True, weight="bold", colour=c)
        d.text(x + 380, 34, sub, size=13.5, colour=MUTED, anchor="end")
        d.rect(x, 46, 380, 130, c)
    # csv table
    cols = [(32, "Asset name"), (172, "Primitive"), (292, "Q-vulnerable")]
    for cx_, h in cols:
        d.text(cx_, 76, h, size=13, weight="bold")
    d.line(28, 88, 392, 88, "teal", sw=1)
    for cx_, v in zip([32, 172, 292], ["TLS on tls-...", "key-agree", "Yes"]):
        d.text(cx_, 114, v, size=13, mono=True)
    d.line(162, 60, 162, 166, "teal", sw=0.8)
    d.line(282, 60, 282, 166, "teal", sw=0.8)
    # json
    for k, l in enumerate(['{', '  "name": "ECDH X25519",', '  "primitive": "key-agree",',
                           '  "nistQuantumSecurityLevel": 0', '}']):
        d.text(436, 72 + k * 21, l, size=13, mono=True)
    d.lines(20, 204, ["Open in Excel or Google Sheets.", "Easy to fill in and share with managers."], size=13.5, gap=20)
    d.lines(420, 204, ["The CycloneDX 1.6 standard. Scanners,", "asset tools and vendors can read it."], size=13.5, gap=20)
    done(d, LAB5)


# ==================================================================== main
if __name__ == "__main__":
    which = sys.argv[1:] or ["1", "2", "3", "4", "5"]
    for w in which:
        globals()["lab" + w]()
    for p in BUILT:
        print("wrote", os.path.relpath(p, ROOT))
    for w in WARNINGS:
        print("WARNING", w)
