"""Figuras de la unidad 7: átomo de hidrógeno, spin y láser."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Ellipse

import diagramas as DG
from diagramas import Lienzo, _fin, bloque
from diagramas_u1 import bola, foton
from diagramas_u2 import coma
from estilo import (AGUA, AZUL, AZUL_SUAVE, FONDO, GRIS, NARANJA, NARANJA_SUAVE, TINTA, VIOLETA)


def recorrido():
    return DG.recorrido([
        [("Números cuánticos", "de dónde salen", True), ("Momento angular", "cuantización espacial", True),
         ("Zeeman", "un imán separa niveles", True)],
        [("Spin", "Stern-Gerlach", True), ("Spin-órbita", "y el momento total", True),
         ("Láser", "emisión estimulada", True)]])


def esfericas():
    c = Lienzo((-2.6, 3.4), (-1.7, 3.0), 0.72)
    c.flecha((0, 0), (0, 2.8), GRIS)
    c.flecha((0, 0), (3.1, -0.1), GRIS)
    c.flecha((0, 0), (-1.9, -1.35), GRIS)
    c.texto(0.2, 2.8, "$z$")
    c.texto(3.25, -0.1, "$y$")
    c.texto(-2.1, -1.35, "$x$")
    P = (1.7, 1.75)
    c.cable((0, 0), P, color=AZUL, lw=2.4)
    c.cable(P, (1.7, -0.75), color=GRIS, ls="--", lw=1.2)
    c.cable((0, 0), (1.7, -0.75), color=GRIS, ls="--", lw=1.2)
    bola(c, *P, "−", r=0.2)
    c.ax.add_patch(Circle((0, 0), 0.17, color=NARANJA, zorder=5))
    c.texto(0.75, 1.15, "$r$", color=AZUL, fontsize=13)
    c.flecha((0, 1.0), (0.65, 0.72), NARANJA, curva=-0.25)
    c.texto(0.4, 1.5, "$\\theta$", color=NARANJA, fontsize=13)
    c.flecha((-0.62, -0.44), (0.72, -0.33), NARANJA, curva=0.35)
    c.texto(0.05, -0.95, "$\\varphi$", color=NARANJA, fontsize=13)
    return _fin()


def separacion():
    c = Lienzo((-0.1, 14.5), (-4.5, 2.5), 0.62)
    bloque(c, 7.2, 1.8, 6.6, 1.15, "$\\psi(r,\\theta,\\varphi) = R(r)\\; f(\\theta)\\; g(\\varphi)$", "separar variables")
    datos = [("$g(\\varphi)$", "tiene que repetirse\nal dar la vuelta", "$m_l = 0, \\pm 1, \\pm 2\\ldots$"),
             ("$f(\\theta)$", "tiene que ser finita\nen los polos", "$l = |m_l|, |m_l| + 1\\ldots$"),
             ("$R(r)$", "tiene que anularse\nmuy lejos", "$n = l + 1, l + 2\\ldots$")]
    for k, (t, cond, num) in enumerate(datos):
        x = 2.3 + 4.9 * k
        c.flecha((7.2 + (x - 7.2) * 0.45, 1.2), (x, 0.4), TINTA)
        bloque(c, x, -0.6, 4.3, 1.9)
        c.texto(x, -0.05, t, weight="bold", fontsize=12)
        c.texto(x, -0.95, cond, fontsize=9)
        c.flecha((x, -1.55), (x, -2.7), NARANJA, 1.8)
        bloque(c, x, -3.4, 4.3, 1.3, relleno=NARANJA_SUAVE, borde=NARANJA)
        c.texto(x, -3.4, num, fontsize=11)
    return _fin()


def niveles():
    """Niveles por l, con las transiciones permitidas de Lyman y Balmer."""
    fig, ax = plt.subplots(figsize=(6.8, 4.1))
    y = {1: 0, 2: 2.5, 3: 3.9, 4: 4.7}
    E = {1: "−13,6 eV", 2: "−3,40 eV", 3: "−1,51 eV", 4: "−0,85 eV"}
    for n in y:
        for l in range(n):
            ax.plot([l - 0.32, l + 0.32], [y[n]] * 2, color=TINTA, lw=2)
        ax.text(-0.55, y[n], f"$n = {n}$", ha="right", va="center", fontsize=10)
        ax.text(3.6, y[n], E[n], ha="left", va="center", fontsize=9.5, color=GRIS)
    def tr(a, b, col, d=0.0):
        ax.annotate("", (b[1] + d, y[b[0]]), (a[1], y[a[0]]), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.5, shrinkA=0, shrinkB=0))
    tr((2, 1), (1, 0), NARANJA, 0.05)
    tr((3, 1), (1, 0), NARANJA, -0.1)
    for a in ((3, 0), (4, 0)):
        tr(a, (2, 1), AZUL, -0.15)
    for a in ((3, 2), (4, 2)):
        tr(a, (2, 1), AZUL, 0.15)
    for a in ((3, 1), (4, 1)):
        tr(a, (2, 0), AZUL, 0.1)
    ax.plot([-0.12, -0.12], [2.42, 0.12], color=GRIS, ls=":", lw=1.4)
    ax.text(-0.12, 1.25, "✕", color=GRIS, ha="center", va="center", fontsize=13, family="DejaVu Sans")
    ax.text(1.15, 0.9, "Lyman", color=NARANJA, fontsize=10)
    ax.text(2.0, 3.0, "Balmer", color=AZUL, fontsize=10)
    for l, s in enumerate("spdf"):
        ax.text(l, 5.25, f"$l = {l}$ ({s})", ha="center", fontsize=9.5)
    ax.set(xlim=(-1.2, 4.6), ylim=(-0.3, 5.6))
    ax.axis("off")
    return _fin()


def radial():
    fig, ax = plt.subplots(1, 2, figsize=(7.4, 3.0))
    r = np.linspace(0, 6, 400)
    P = 4 * r ** 2 * np.exp(-2 * r)
    ax[0].plot(r, P, color=AZUL)
    m = r >= 1
    ax[0].fill_between(r[m], P[m], color=NARANJA, alpha=0.3)
    ax[0].axvline(1, color=NARANJA, ls="--", lw=1.3)
    ax[0].text(1.15, 0.56, "máximo en $a_0$", color=NARANJA, fontsize=9.5)
    ax[0].text(2.6, 0.24, "68 %: más\nlejos que $a_0$", fontsize=9.5)
    ax[0].set(title="1s", xlabel="$r / a_0$", ylabel="$P(r)$, por $a_0$", xlim=(0, 6), ylim=(0, 0.62))
    r = np.linspace(0, 16, 500)
    ax[1].plot(r, r ** 2 * (2 - r) ** 2 * np.exp(-r) / 8, color=AZUL, label="2s")
    ax[1].plot(r, r ** 4 * np.exp(-r) / 24, color=NARANJA, label="2p")
    ax[1].axvline(4, color=GRIS, ls="--", lw=1.1)
    ax[1].text(4.2, 0.232, "Bohr: $4a_0$", color=GRIS, fontsize=9)
    ax[1].set(title="$n = 2$", xlabel="$r / a_0$", xlim=(0, 16), ylim=(0, 0.25))
    ax[1].legend(loc="center right")
    for a in ax:
        a.yaxis.set_major_formatter(coma)
        a.xaxis.set_major_formatter(coma)
    fig.tight_layout()
    return _fin()


def espira():
    c = Lienzo((-2.9, 8.6), (-2.6, 2.6), 0.6)
    c.ax.add_patch(Ellipse((0, 0), 4.2, 1.5, fc=AZUL_SUAVE, ec=AZUL, lw=1.8))
    c.ax.add_patch(Circle((0, 0), 0.17, color=NARANJA, zorder=5))
    bola(c, 1.8, -0.4, "−", r=0.24)
    c.flecha((1.95, -0.15), (2.15, 0.65), AZUL, 1.8, curva=0.2)
    c.texto(2.55, 0.35, "$\\vec v$", color=AZUL)
    c.flecha((0, 0.2), (0, 2.3), AZUL, 2.4)
    c.texto(0.45, 2.1, "$\\vec L$", color=AZUL, fontsize=13)
    c.flecha((0, -0.2), (0, -2.3), NARANJA, 2.4)
    c.texto(0.45, -2.1, "$\\vec\\mu$", color=NARANJA, fontsize=13)
    c.texto(3.6, 0.9, "Un electrón que gira es una\nespira con corriente:\ntiene momento magnético.", ha="left", fontsize=9.5)
    c.texto(3.6, -1.0, "Como la carga es negativa,\n$\\vec\\mu$ apunta al revés que $\\vec L$.", ha="left", fontsize=9.5, color=NARANJA)
    return _fin()


def zeeman():
    fig, ax = plt.subplots(figsize=(7.2, 3.7))
    ax.plot([0, 1.6], [3, 3], color=TINTA, lw=2)
    ax.plot([0, 1.6], [0, 0], color=TINTA, lw=2)
    ax.annotate("", (0.8, 0.03), (0.8, 2.97), arrowprops=dict(arrowstyle="-|>", color=AZUL, lw=1.6))
    ax.text(0.95, 1.4, "$hf_0$", color=AZUL)
    ax.text(0.8, 4.15, "sin campo", ha="center", weight="bold")
    ax.text(-0.1, 3, "$l = 1$", ha="right", va="center")
    ax.text(-0.1, 0, "$l = 0$", ha="right", va="center")
    for k, ml in enumerate((1, 0, -1)):
        yy = 3 + 0.5 * ml
        ax.plot([2.8, 5.2], [yy, yy], color=TINTA, lw=2)
        ax.plot([1.6, 2.8], [3, yy], color=GRIS, lw=1, ls=":")
        ax.text(5.3, yy, f"$m_l = {ml:+d}$" if ml else "$m_l = 0$", va="center")
        x = 3.2 + 0.75 * k
        col = AZUL if ml == 0 else NARANJA
        ax.annotate("", (x, 0.03), (x, yy - 0.03), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6))
        ax.text(x, -0.42, ["$f_0 + \\Delta f$", "$f_0$", "$f_0 - \\Delta f$"][k], ha="center", color=col, fontsize=9)
    ax.plot([2.8, 5.2], [0, 0], color=TINTA, lw=2)
    ax.plot([1.6, 2.8], [0, 0], color=GRIS, lw=1, ls=":")
    ax.annotate("", (6.75, 3.5), (6.75, 3.0), arrowprops=dict(arrowstyle="<|-|>", color=NARANJA, lw=1.3, shrinkA=0, shrinkB=0))
    ax.text(6.9, 3.25, "$\\mu_B B$", color=NARANJA, va="center")
    ax.text(4, 4.15, "con campo $B$", ha="center", weight="bold")
    ax.set(xlim=(-0.8, 7.8), ylim=(-0.7, 4.4))
    ax.axis("off")
    return _fin()


def stern():
    c = Lienzo((-0.2, 13.4), (-2.0, 2.5), 0.6)
    for k, (t, s) in enumerate((("lo que esperaba la\nfísica clásica", "mancha continua"), ("lo que predice solo\n$L$ (con $l = 0$)", "una sola raya"),
                               ("lo que se vio\ncon plata", "dos rayas"))):
        x = 2.1 + 4.6 * k
        fin = k == 2
        bloque(c, x, -0.3, 3.0, 2.8, relleno=FONDO, borde=NARANJA if fin else GRIS)
        ys = np.linspace(-0.95, 0.95, 60) if k == 0 else ([0] if k == 1 else [-0.8, 0.8])
        for y in ys:
            c.ax.plot([x - 0.9, x + 0.9], [y - 0.05] * 2, color=NARANJA if fin else AZUL, lw=3, zorder=5)
        c.texto(x, 1.75, t, fontsize=9.5, weight="bold" if fin else None)
        c.texto(x, -1.42, s, fontsize=9, color=GRIS)
    return _fin()


def marcos_so():
    c = Lienzo((-3.0, 11.2), (-2.6, 2.7), 0.62)
    c.ax.add_patch(Circle((0, 0), 1.6, fc="none", ec=GRIS, ls="--", lw=1.3))
    bola(c, 0, 0, "$+Ze$", r=0.42, col=NARANJA, relleno=NARANJA_SUAVE)
    bola(c, 1.6, 0, "−", r=0.26)
    c.flecha((1.6, 0.3), (1.6, 1.4), AZUL, 1.8)
    c.texto(0, 2.35, "visto desde el núcleo", weight="bold")
    c.texto(0, -2.2, "el electrón gira", fontsize=9.5, color=GRIS)
    X = 7.6
    c.ax.add_patch(Circle((X, 0), 1.6, fc="none", ec=GRIS, ls="--", lw=1.3))
    bola(c, X, 0, "−", r=0.26)
    bola(c, X - 1.6, 0, "$+Ze$", r=0.42, col=NARANJA, relleno=NARANJA_SUAVE)
    c.flecha((X - 1.6, -0.46), (X - 1.6, -1.5), NARANJA, 1.8)
    c.texto(X, 2.35, "visto desde el electrón", weight="bold")
    c.texto(X, -2.2, "el núcleo gira: es una espira\ny genera un campo $\\vec B$", fontsize=9.5, color=GRIS)
    c.ax.add_patch(Circle((X + 0.55, 0.62), 0.2, fc=FONDO, ec=VIOLETA, lw=1.6, zorder=4))
    c.nudo(X + 0.55, 0.62, VIOLETA)
    c.texto(X + 0.95, 0.95, "$\\vec B$", color=VIOLETA, fontsize=12)
    c.flecha((2.6, 0), (4.9, 0), TINTA, 1.8)
    c.texto(3.75, 0.42, "cambio de punto\nde vista", fontsize=9, va="bottom")
    return _fin()


def vector_j():
    """L, S y J a escala para l = 1, j = 3/2; y mu, en unidades de mu_B."""
    L, S, J = np.sqrt(2), np.sqrt(0.75), np.sqrt(3.75)
    aL = np.arccos((L ** 2 + J ** 2 - S ** 2) / (2 * L * J))
    vL = np.array([-L * np.sin(aL), L * np.cos(aL)])
    vJ = np.array([0, J])
    vS = vJ - vL
    mu = -(vL + 2 * vS)
    c = Lienzo((-3.2, 7.4), (-3.0, 2.5), 0.66)
    c.cable((0, -2.9), (0, 2.4), color=GRIS, lw=1, ls=":")
    c.flecha((0, 0), tuple(vJ), TINTA, 2.6)
    c.flecha((0, 0), tuple(vL), AZUL, 2.2)
    c.flecha(tuple(vL), tuple(vJ), VIOLETA, 2.2)
    c.flecha((0, 0), tuple(mu), NARANJA, 2.6)
    c.texto(0.35, 1.3, "$\\vec J$", fontsize=13)
    c.texto(-0.85, 0.55, "$\\vec L$", fontsize=13, color=AZUL)
    c.texto(-0.75, 1.75, "$\\vec S$", fontsize=13, color=VIOLETA)
    c.texto(mu[0] - 0.4, mu[1] + 0.35, "$\\vec\\mu$", fontsize=13, color=NARANJA)
    c.texto(1.4, 1.3, "$\\vec J = \\vec L + \\vec S$", ha="left", fontsize=11)
    c.texto(1.4, 0.4, "$\\vec\\mu = -\\dfrac{\\mu_B}{\\hbar}(\\vec L + 2\\vec S)$", ha="left", fontsize=11, color=NARANJA)
    c.texto(1.4, -0.9, "El 2 del spin hace que $\\vec\\mu$ no quede\nsobre la línea punteada de $\\vec J$.", ha="left", fontsize=9.5)
    return _fin()


def sodio():
    fig, ax = plt.subplots(figsize=(7.0, 3.5))
    ax.plot([0, 1.5], [3, 3], color=TINTA, lw=2)
    ax.plot([0, 1.5], [0, 0], color=TINTA, lw=2)
    ax.annotate("", (0.75, 0.04), (0.75, 2.96), arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=1.6))
    ax.text(0.75, 3.9, "sin spin-órbita", ha="center", weight="bold", fontsize=9.5)
    ax.text(-0.1, 3, "3p", ha="right", va="center")
    ax.text(-0.1, 0, "3s", ha="right", va="center")
    for yy, s, x, t, col in ((3.35, "$3p_{3/2}$: $\\vec L$ y $\\vec S$ paralelos", 3.1, "588,995 nm", NARANJA),
                             (2.65, "$3p_{1/2}$: antiparalelos", 4.2, "589,592 nm", AZUL)):
        ax.plot([2.7, 4.7], [yy, yy], color=TINTA, lw=2)
        ax.plot([1.5, 2.7], [3, yy], color=GRIS, lw=1, ls=":")
        ax.text(4.85, yy, s, va="center", fontsize=9.5)
        ax.annotate("", (x, 0.04), (x, yy - 0.04), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.8))
        ax.text(x - 0.08 if x < 4 else x + 0.08, 1.4, t, color=col, fontsize=9, ha="right" if x < 4 else "left")
    ax.plot([2.7, 4.7], [0, 0], color=TINTA, lw=2)
    ax.plot([1.5, 2.7], [0, 0], color=GRIS, lw=1, ls=":")
    ax.text(4.85, 0, "$3s_{1/2}$: no se desdobla, $l = 0$", va="center", fontsize=9.5)
    ax.text(3.7, 3.9, "con spin-órbita", ha="center", weight="bold", fontsize=9.5)
    ax.set(xlim=(-0.5, 8.2), ylim=(-0.3, 4.2))
    ax.axis("off")
    return _fin()


def electrones_pozo():
    c = Lienzo((-1.3, 12.0), (-0.6, 5.6), 0.55)
    y = {1: 0.0, 2: 0.95, 3: 2.5, 4: 4.7}
    for X, tit in ((0, "al principio"), (6.4, "al final")):
        c.texto(X + 1.6, 5.4, tit, weight="bold")
        for n, yy in y.items():
            c.cable((X, yy), (X + 3.2, yy), color=GRIS)
            c.texto(X - 0.25, yy, f"$n={n}$", ha="right", fontsize=9)
    def sp(x, yy, up, col=AZUL):
        c.flecha((x, yy - 0.36 if up else yy + 0.36), (x, yy + 0.36 if up else yy - 0.36), col, 2)
    for X in (0, 6.4):
        sp(X + 0.9, 0, True)
        sp(X + 2.1, 0, False)
        sp(X + 2.1, 0.95, False)
    sp(2.1, 4.7, False, NARANJA)
    sp(6.4 + 0.9, 0.95, True, NARANJA)
    c.flecha((3.4, 4.5), (6.3 + 0.5, 1.35), NARANJA, 1.6, curva=-0.12)
    return _fin()


def procesos():
    c = Lienzo((-0.3, 15.6), (-1.0, 3.6), 0.6)
    for k, t in enumerate(("absorción", "emisión espontánea", "emisión estimulada")):
        X = 5.3 * k
        c.texto(X + 2.2, 3.3, t, weight="bold", color=NARANJA if k == 2 else TINTA)
        for yy, n in ((0, 1), (2.2, 2)):
            c.cable((X + 1.2, yy), (X + 3.2, yy), lw=2)
            c.texto(X + 0.95, yy, f"$E_{n}$", ha="right", fontsize=9.5)
        x = X + 2.2
        if k == 0:
            bola(c, x, 0, r=0.18)
            c.flecha((x, 0.25), (x, 2.05), AZUL, 1.8)
            foton(c, (X - 0.2, 1.1), (X + 1.9, 1.1))
        else:
            bola(c, x, 2.2, r=0.18)
            c.flecha((x, 1.95), (x, 0.12), AZUL, 1.8)
            if k == 1:
                foton(c, (x + 0.3, 1.1), (x + 2.3, 1.1))
            else:
                foton(c, (X - 0.2, 1.1), (X + 1.9, 1.1))
                foton(c, (x + 0.3, 1.35), (x + 2.4, 1.35))
                foton(c, (x + 0.3, 0.75), (x + 2.4, 0.75))
    c.texto(2.2, -0.65, "entra 1, sale 0", fontsize=9, color=GRIS)
    c.texto(7.5, -0.65, "entra 0, sale 1", fontsize=9, color=GRIS)
    c.texto(12.8, -0.65, "entra 1, salen 2 idénticos", fontsize=9, color=NARANJA)
    return _fin()


def poblacion():
    c = Lienzo((-0.8, 13.6), (-1.5, 4.6), 0.58)
    def nivel(x, y, w, n, s, col=AZUL, lado="izq"):
        c.cable((x, y), (x + w, y), lw=2)
        for k in range(n):
            bola(c, x + (k + 0.6) * w / (n + 0.2), y + 0.2, r=0.13, col=col, relleno=NARANJA_SUAVE if col == NARANJA else AZUL_SUAVE)
        c.texto(x - 0.2, y, s, ha="right", fontsize=9.5)
    c.texto(1.7, 4.3, "equilibrio", weight="bold")
    nivel(0, 0, 3.4, 9, "$E_1$")
    nivel(0, 2.3, 3.4, 1, "$E_2$")
    c.texto(1.7, -0.9, "un fotón casi siempre\nse absorbe", fontsize=9, color=GRIS)
    X = 6.6
    c.texto(X + 3.2, 4.3, "bombeo e inversión de población", weight="bold")
    nivel(X, 0, 3.4, 2, "$E_1$")
    nivel(X, 3.4, 2.2, 1, "$E_3$")
    nivel(X + 2.9, 2.3, 3.4, 8, "", NARANJA)
    c.texto(X + 6.4, 2.3, "$E_2$", ha="left", fontsize=9.5)
    c.texto(X + 4.6, 2.95, "metaestable", fontsize=9, color=NARANJA)
    c.flecha((X + 0.7, 0.4), (X + 0.7, 3.3), VIOLETA, 2)
    c.texto(X + 0.55, 1.7, "bombeo", ha="right", fontsize=9, color=VIOLETA)
    c.flecha((X + 1.9, 3.3), (X + 2.95, 2.55), GRIS, 1.5)
    c.texto(X + 2.55, 3.35, "rápido", fontsize=8.5, color=GRIS, ha="left")
    c.flecha((X + 4.0, 2.15), (X + 2.7, 0.45), NARANJA, 2)
    c.texto(X + 3.75, 1.1, "láser", color=NARANJA, ha="left", weight="bold")
    c.texto(X + 3.2, -0.9, "un fotón casi siempre\nproduce otro igual", fontsize=9, color=GRIS)
    return _fin()
