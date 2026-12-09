"""Tiny helper for drawing the lab diagrams as SVG.

Every diagram sits on a white card with a light border, so it reads the same in
GitHub's light and dark themes. Text sizes are estimated (no font metrics), so
boxes are drawn with generous padding; `check_fit` warns when text may overflow.
"""
from xml.sax.saxutils import escape

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

# Colours (GitHub Primer palette): text, line, fill
INK, MUTED, BORDER, CARD = "#1F2328", "#59636E", "#D1D9E0", "#FFFFFF"
COL = {
    "green": ("#1A7F37", "#1A7F37", "#DAFBE1"),
    "red":   ("#CF222E", "#CF222E", "#FFEBE9"),
    "blue":  ("#0969DA", "#0969DA", "#DDF4FF"),
    "amber": ("#9A6700", "#BF8700", "#FFF8C5"),
    "grey":  ("#59636E", "#818B98", "#F6F8FA"),
    "purple": ("#8250DF", "#8250DF", "#FBEFFF"),
    "teal":  ("#0E7C86", "#0E7C86", "#D8F5F3"),
}

WARNINGS = []


def est(text, size, mono=False):
    """Rough rendered width in px."""
    return len(text) * size * (0.61 if mono else 0.56)


class Diagram:
    def __init__(self, name, width, height, title, desc):
        self.name, self.w, self.h = name, width, height
        self.title, self.desc = title, desc
        self.items = []
        self.markers = set()

    # ---- primitives -------------------------------------------------------
    def rect(self, x, y, w, h, colour="grey", rx=8, fill=None, stroke=None, sw=1.5, dash=False):
        _, line, bg = COL[colour]
        d = ' stroke-dasharray="6 4"' if dash else ""
        self.items.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="{fill or bg}" stroke="{stroke or line}" stroke-width="{sw}"{d}/>')

    def text(self, x, y, s, size=15, colour=None, weight="normal", anchor="start",
             mono=False, italic=False, fit=None):
        fill = colour if (colour or "").startswith("#") else (COL[colour][0] if colour else INK)
        fam = MONO if mono else SANS
        st = ' font-style="italic"' if italic else ""
        if fit is not None and est(s, size, mono) > fit:
            WARNINGS.append(f"{self.name}: '{s}' ~{est(s, size, mono):.0f}px > {fit}px")
        self.items.append(
            f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" xml:space="preserve"{st}>{escape(s)}</text>')

    def rich(self, x, y, parts, size=15, anchor="start", mono=False):
        """parts: list of (text, colour or None, bold?)."""
        spans = []
        for s, c, b in parts:
            fill = COL[c][0] if c else INK
            spans.append(f'<tspan fill="{fill}" font-weight="{"bold" if b else "normal"}">{escape(s)}</tspan>')
        fam = MONO if mono else SANS
        self.items.append(
            f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" text-anchor="{anchor}" '
            f'xml:space="preserve">{"".join(spans)}</text>')

    def lines(self, x, y, rows, size=15, gap=None, **kw):
        gap = gap or round(size * 1.4)
        for i, r in enumerate(rows):
            self.text(x, y + i * gap, r, size=size, **kw)

    def line(self, x1, y1, x2, y2, colour="grey", sw=1.5, dash=False):
        line = COL[colour][1]
        d = ' stroke-dasharray="6 4"' if dash else ""
        self.items.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{line}" stroke-width="{sw}"{d}/>')

    def arrow(self, x1, y1, x2, y2, colour="grey", sw=2, both=False, dash=False):
        self.markers.add(colour)
        d = ' stroke-dasharray="6 4"' if dash else ""
        start = f' marker-start="url(#s-{colour})"' if both else ""
        self.items.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{COL[colour][1]}" '
            f'stroke-width="{sw}" marker-end="url(#e-{colour})"{start}{d}/>')

    def path(self, d, colour="grey", sw=1.5, fill="none", arrow=False):
        m = ""
        if arrow:
            self.markers.add(colour)
            m = f' marker-end="url(#e-{colour})"'
        self.items.append(f'<path d="{d}" fill="{fill}" stroke="{COL[colour][1]}" stroke-width="{sw}"{m}/>')

    def circle(self, cx, cy, r, colour="blue", solid=True):
        t, line, bg = COL[colour]
        self.items.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{line if solid else bg}" stroke="{line}" stroke-width="1.5"/>')

    # ---- composites -------------------------------------------------------
    def box(self, x, y, w, h, rows, colour="grey", size=15, title_bold=True, mono_rows=(), rx=8, dash=False):
        """Box with centred lines; first line bold."""
        self.rect(x, y, w, h, colour, rx=rx, dash=dash)
        gap = round(size * 1.35)
        top = y + h / 2 - (len(rows) - 1) * gap / 2 + size * 0.35
        for i, r in enumerate(rows):
            self.text(x + w / 2, top + i * gap, r, size=size if i else size + 1,
                      weight="bold" if (i == 0 and title_bold) else "normal",
                      colour=COL[colour][0] if i == 0 else INK, anchor="middle",
                      mono=i in mono_rows, fit=w - 16)

    def badge(self, x, y, label, colour, size=12):
        w = est(label, size) * 1.2 + 18  # bold capitals run wide
        self.rect(x, y - size - 3, w, size + 9, colour, rx=(size + 9) / 2, sw=1)
        self.text(x + w / 2, y + 1, label, size=size, colour=colour, weight="bold", anchor="middle")
        return w

    def number(self, cx, cy, n, colour="blue", r=13):
        self.circle(cx, cy, r, colour)
        self.text(cx, cy + 5, str(n), size=14, colour="#FFFFFF", weight="bold", anchor="middle")

    # ---- output -------------------------------------------------------------
    def svg(self):
        defs = []
        for c in sorted(self.markers):
            col = COL[c][1]
            defs.append(
                f'<marker id="e-{c}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                f'<path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>'
                f'<marker id="s-{c}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                f'<path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>')
        body = "\n  ".join(self.items)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
            f'viewBox="0 0 {self.w} {self.h}" role="img" aria-labelledby="t d">\n'
            f'  <title id="t">{escape(self.title)}</title>\n'
            f'  <desc id="d">{escape(self.desc)}</desc>\n'
            f'  <defs>{"".join(defs)}</defs>\n'
            f'  <rect x="0.75" y="0.75" width="{self.w - 1.5}" height="{self.h - 1.5}" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>\n'
            f'  {body}\n</svg>\n')

    def save(self, folder):
        import os
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, self.name + ".svg")
        with open(path, "w") as f:
            f.write(self.svg())
        return path
