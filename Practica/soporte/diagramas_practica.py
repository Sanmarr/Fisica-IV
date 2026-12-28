"""Figuras propias del libro de práctica: potenciales y autofunciones de los enunciados."""
import matplotlib.pyplot as plt
import numpy as np

from estilo import AZUL, GRIS, NARANJA, TINTA


def _sin_marco(ax):
    ax.set(xticks=[], yticks=[])
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)


def potencial(tramos, E=None, marcas=None, U0=None, paredes=(None, None), niveles=None):
    """Potencial por tramos: tramos = [(x0, x1, U), ...], con paredes infinitas opcionales."""
    fig, ax = plt.subplots(figsize=(5.6, 2.6))
    _sin_marco(ax)
    x0, x1 = tramos[0][0], tramos[-1][1]
    alto = max(U for *_, U in tramos + [(0, 0, E or 0)])
    techo = alto * 1.3
    ax.plot([v for a, b, _ in tramos for v in (a, b)],
            [U for *_, U in tramos for _ in (0, 1)], color=TINTA, lw=2.4)
    ancho = (x1 - x0) * 0.035
    for x, lado in zip(paredes, (-1, 1)):
        if x is not None:
            ax.fill_between(sorted([x, x + lado * ancho]), 0, techo, color=GRIS, alpha=0.35, lw=0)
            ax.plot([x, x], [0, techo], color=TINTA, lw=2.4)
            ax.text(x, techo * 1.03, r"$\infty$", ha="center", va="bottom", fontsize=12)
    der = x1 + ancho * 1.6
    if E is not None:
        ax.plot([x0, x1], [E, E], color=AZUL, lw=1.4, ls="--")
        ax.text(der, E, "$E$", va="center", color=AZUL, fontsize=12)
    rotulos = dict(niveles or {})
    if U0 is not None:
        rotulos["$U_0$"] = U0
    for t, U in rotulos.items():
        a, b, _ = next(s for s in tramos if s[2] == U)
        ax.text((a + b) / 2, U + alto * 0.04, t, ha="center", va="bottom", fontsize=12)
    for x, t in (marcas or {}).items():
        ax.plot([x, x], [0, -alto * 0.05], color=TINTA, lw=1)
        ax.text(x, -alto * 0.09, t, ha="center", va="top", fontsize=11)
    ax.set(xlim=(x0 - ancho * 1.5, x1 + ancho * 4), ylim=(-alto * 0.28, techo * 1.15))
    plt.show()


def dos_autofunciones():
    """Pozo infinito: n = 2 a la izquierda y n = 4 a la derecha."""
    fig, ax = plt.subplots(1, 2, figsize=(6.4, 2.3))
    x = np.linspace(0, 1, 400)
    for a, n, t, c in zip(ax, (2, 4), (r"$\Psi$", r"$\Psi'$"), (AZUL, NARANJA)):
        _sin_marco(a)
        a.plot([0, 1], [0, 0], color=GRIS, lw=1)
        for p in (0, 1):
            a.plot([p, p], [-1.25, 1.45], color=TINTA, lw=2.4)
        a.plot(x, np.sin(n * np.pi * x), color=c)
        a.text(0, -1.4, "0", ha="center", va="top")
        a.text(1, -1.4, "$a$", ha="center", va="top")
        a.set(xlim=(-0.08, 1.08), ylim=(-1.9, 1.6))
        a.set_title(t, fontsize=13)
    plt.show()
