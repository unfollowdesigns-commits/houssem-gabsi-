# -*- coding: utf-8 -*-
# Drawings for the projects on version 5 that have no picture yet (Houssem, 29 Dec 2026: improve the UX and UI).
# Each one shows what the project does, using facts from its project page. Replace with a real picture (SHOTS in v5.py) when there is one.
L = "rgba(27,32,28,.24)"
def T(x, y, s, size=17, fill="var(--ink)", w=400, a="start", serif=False):
    return '<text x="%s" y="%s" font-size="%s" fill="%s" font-weight="%s" text-anchor="%s" font-family="%s">%s</text>' % (
        x, y, size, fill, w, a, "Fraunces,serif" if serif else "Archivo,sans-serif", s)
def R(x, y, w, h, r=6, fill="none", stroke=L):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s/>' % (x, y, w, h, r, fill, ' stroke="%s"' % stroke if stroke else "")
def G(j, *parts): return '<g class="d" style="--j:%d">%s</g>' % (j, "".join(parts))
def svg(*parts): return '<svg viewBox="0 0 595 372" aria-hidden="true">%s</svg>' % "".join(parts)

# the lawyer's site: three languages, the path for a client abroad, one tap to message
law = svg(R(62, 34, 471, 304, 10, "var(--wall)"),
  G(0, R(88, 58, 52, 28, 14, "var(--door)", None), T(114, 77, "FR", 14, "var(--wall)", 500, "middle"),
       R(148, 58, 52, 28, 14), T(174, 77, "AR", 14, w=500, a="middle"), R(208, 58, 52, 28, 14), T(234, 77, "EN", 14, w=500, a="middle")),
  G(1, T(88, 132, "Start a case from abroad", 27, serif=True, w=300)),
  *[G(2 + i, T(88, 176 + i * 34, str(i + 1), 17, "var(--door)", 500), T(112, 176 + i * 34, s, 17),
      '<line x1="88" y1="%d" x2="330" y2="%d" stroke="%s"/>' % (188 + i * 34, 188 + i * 34, L))
    for i, s in enumerate(["First contact", "Documents by photo", "Power of attorney", "Updates at each step"])],
  G(6, R(352, 266, 158, 44, 22, "var(--ink)", None), T(431, 294, "Message the office", 15, "var(--wall)", 500, "middle")))

# the journalist's assistant: the same tasks, done the same way each week
CW, X0 = 62, 142
week = svg(*[T(62, 100 + r * 76, "Task %d" % (r + 1), 16, "var(--soft)") for r in range(3)],
  *[G(c, *([R(X0 + c * (CW + 5), 62 + r * 76, CW, 64, 3, ("var(--ink)" if r == 1 else "var(--door)") if c < 5 else "none", None if c < 5 else L) for r in range(3)]
           + [T(X0 + c * (CW + 5) + CW / 2, 318, "Week %d" % (c + 1), 14, "var(--soft)", a="middle")])) for c in range(6)])

# the decision desk: live data checked against written rules, one next step, all of it logged
def rule(i, ok):
    y = 92 + i * 56
    return G(i, '<line x1="62" y1="%d" x2="300" y2="%d" stroke="%s"/>' % (y + 20, y + 20, L), T(62, y, "Rule %d" % (i + 1), 18),
             T(300, y, "Met" if ok else "Not met", 16, "var(--door)" if ok else "var(--soft)", 500, "end"))
desk = svg(rule(0, 1), rule(1, 1), rule(2, 0),
  G(4, '<path d="M314 148H344" stroke="var(--ink)" fill="none"/>', R(344, 66, 189, 164, 8, "var(--ink)", None),
       T(366, 100, "Next step", 15, "rgba(233,231,222,.7)"), T(366, 156, "Wait", 44, "var(--wall)", 300, serif=True), T(366, 204, "You decide", 15, "rgba(233,231,222,.7)")),
  G(6, T(62, 318, "Saved to the log", 16, "var(--soft)"), T(533, 318, "Sample", 14, "var(--soft)", a="end"), '<line x1="62" y1="284" x2="533" y2="284" stroke="%s"/>' % L))
DRAW = {3: law, 4: week, 7: desk}
