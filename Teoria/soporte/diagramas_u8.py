"""Figuras de la unidad 8: física estadística."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle, Wedge

import diagramas as DG
from diagramas import Lienzo, _fin, bloque
from diagramas_u1 import bola
from diagramas_u2 import coma
from estilo import (AGUA, AZUL, AZUL_SUAVE, FONDO, GRIS, NARANJA, NARANJA_SUAVE, TINTA, VIOLETA)

KB = 8.617e-5       # eV/K
CF = 6.812e27       # 8 raiz(2) pi m^1.5 / h^3, en eV^-1.5 m^-3
EF_CU = 7.05


def fd(E, EF, T):
    return 1 / (np.exp(np.clip((E - EF) / (KB * T), -500, 500)) + 1)


def recorrido():
    return DG.recorrido([
        [("Contar", "lugares × ocupación", False), ("Maxwell-Boltzmann", "partículas clásicas", False),
         ("Fermiones", "por qué cambia", False)],
        [("Fermi-Dirac", "gráfico y significado", True), ("Lugares", "densidad de estados", False),
         ("Energía de Fermi", "deducir y calcular", True)]])


def cancha():
    """n = g por f, con filas de una tribuna."""
    c = Lienzo((-2.6, 14.2), (-0.9, 4.6), 0.56)
    g = [3, 5, 7, 8]
    f = [3, 4, 3, 1]
    for k in range(4):
        y = 0.95 * k
        for j in range(g[k]):
            lleno = j < f[k]
            c.ax.add_patch(Rectangle((0.75 * j, y), 0.58, 0.58, fc=NARANJA if lleno else FONDO, ec=NARANJA if lleno else GRIS, lw=1.4, zorder=3))
        c.texto(-0.35, y + 0.29, f"$E_{k + 1}$", ha="right")
        c.texto(7.6, y + 0.29, f"{g[k]}", color=AZUL, fontsize=11)
        c.texto(9.9, y + 0.29, f"{f[k]}/{g[k]}", color=TINTA, fontsize=11)
        c.texto(12.4, y + 0.29, f"{f[k]}", color=NARANJA, fontsize=11)
    c.texto(7.6, 4.2, "lugares\n$g(E)$", color=AZUL)
    c.texto(9.9, 4.2, "ocupación\n$f(E)$")
    c.texto(12.4, 4.2, "partículas\n$n = g\\,f$", color=NARANJA)
    c.flecha((-1.7, -0.2), (-1.7, 3.9), GRIS)
    c.texto(-2.15, 1.9, "energía", rotation=90, color=GRIS, fontsize=9)
    return _fin()


def velocidades():
    fig, ax = plt.subplots(figsize=(6.6, 3.3))
    x = np.linspace(0, 3, 400)
    y = 4 / np.sqrt(np.pi) * x ** 2 * np.exp(-x ** 2)
    ax.plot(x, y, color=AZUL, lw=2.4)
    for v, s, col, dy in ((1, "$v_{mp}$", GRIS, 0.0), (np.sqrt(4 / np.pi), "$\\bar v$", VIOLETA, 0.07), (np.sqrt(1.5), "$v_{rms}$", NARANJA, 0.14)):
        h = 4 / np.sqrt(np.pi) * v ** 2 * np.exp(-v ** 2)
        ax.plot([v, v], [0, h], color=col, lw=1.8, ls="--")
        ax.annotate(s, (v, h), (v + 0.42 + dy, h + 0.02 - dy * 0.9), color=col, fontsize=11, va="center",
                    arrowprops=dict(arrowstyle="-", color=col, lw=0.8))
    ax.text(0.12, 0.42, "crece\ncomo $v^2$", color=GRIS, fontsize=9)
    ax.text(2.1, 0.3, "la exponencial\nla mata", color=GRIS, fontsize=9)
    ax.set(xlabel="rapidez, en unidades de $\\sqrt{2k_BT/m}$", ylabel="$n(v)$", yticks=[], xlim=(0, 3), ylim=(0, 0.95))
    ax.xaxis.set_major_formatter(coma)
    return _fin()


def conteo():
    """Dos particulas en tres niveles: 9, 6 y 3 maneras."""
    c = Lienzo((-0.6, 16.2), (-1.5, 4.0), 0.56)
    def caja(x, y, ocup, col):
        for i in range(3):
            c.cable((x, y + 0.42 * i), (x + 0.92, y + 0.42 * i), color=GRIS, lw=1.2)
        lug = {}
        for s, i in ocup:
            k = lug.get(i, 0)
            lug[i] = k + 1
            bola(c, x + 0.27 + 0.4 * k, y + 0.42 * i + 0.13, s, r=0.14, col=col, relleno=FONDO, tam=6.5)
    X0 = 0
    st = [(("A", a), ("B", b)) for a in range(3) for b in range(3)]
    for k, o in enumerate(st):
        caja(X0 + 1.3 * (k % 3), 1.75 - 1.45 * (k // 3) + 0.25, o, AZUL)
    X0 = 5.8
    st = [(("", a), ("", b)) for a in range(3) for b in range(a, 3)]
    for k, o in enumerate(st):
        caja(X0 + 1.3 * (k % 3), 1.75 - 1.45 * (k // 3) + 0.25, o, VIOLETA)
    X0 = 11.6
    st = [(("", a), ("", b)) for a in range(3) for b in range(a + 1, 3)]
    for k, o in enumerate(st):
        caja(X0 + 1.3 * (k % 3), 2.0, o, NARANJA)
    c.texto(1.75, 3.75, "clásicas: 9 maneras", weight="bold", color=AZUL, fontsize=9.5)
    c.texto(7.55, 3.75, "bosones: 6", weight="bold", color=VIOLETA, fontsize=9.5)
    c.texto(13.35, 3.75, "fermiones: 3", weight="bold", color=NARANJA, fontsize=9.5)
    c.texto(1.75, -1.25, "se distingue A de B", fontsize=9, color=GRIS)
    c.texto(7.55, 0.1, "no se distinguen,\npueden compartir", fontsize=9, color=GRIS)
    c.texto(13.35, 1.35, "no se distinguen\ny no comparten", fontsize=9, color=GRIS)
    return _fin()


def fermi_dirac():
    """El gráfico que pide el final: f(E) a T = 0 y a T > 0."""
    fig, ax = plt.subplots(1, 2, figsize=(7.6, 3.2), sharey=True)
    E = np.linspace(0, 10, 900)
    a = ax[0]
    a.plot([0, 7, 7, 10], [1, 1, 0, 0], color=AZUL, lw=2.6)
    a.fill_between([0, 7], [1, 1], color=AZUL, alpha=0.15)
    a.text(3.5, 0.5, "todos los\nestados llenos", ha="center", fontsize=9.5)
    a.text(8.5, 0.5, "todos\nvacíos", ha="center", fontsize=9.5)
    a.set_title("$T = 0$ K")
    a.set_ylabel("$f_{FD}(E)$")
    a = ax[1]
    a.plot([0, 7, 7, 10], [1, 1, 0, 0], color=GRIS, lw=1.1, ls="--")
    f = 1 / (np.exp((E - 7) / 0.45) + 1)
    a.plot(E, f, color=NARANJA, lw=2.6)
    a.plot(7, 0.5, "o", color=NARANJA, ms=7, zorder=5)
    a.annotate("en $E_F$ vale 1/2,\na cualquier $T$", (6.93, 0.5), (2.1, 0.42), fontsize=9.5, va="center",
               arrowprops=dict(arrowstyle="-|>", color=TINTA, lw=1))
    a.annotate("", (5.9, 1.09), (8.1, 1.09), arrowprops=dict(arrowstyle="<|-|>", color=GRIS, lw=1.1))
    a.text(7, 1.12, "unos pocos $k_BT$", ha="center", va="bottom", fontsize=9, color=GRIS)
    a.set_title("$T > 0$")
    for a in ax:
        a.set(xlabel="energía $E$", xticks=[0, 7], xticklabels=["0", "$E_F$"], yticks=[0, 0.5, 1], ylim=(0, 1.25), xlim=(0, 10))
        a.yaxis.set_major_formatter(coma)
    fig.tight_layout()
    return _fin()


def temperaturas():
    fig, ax = plt.subplots(figsize=(6.6, 3.1))
    E = np.linspace(5, 9, 900)
    for T, col in ((300, AZUL), (1200, VIOLETA), (3000, NARANJA)):
        ax.plot(E, fd(E, EF_CU, T), color=col, label=f"{T} K")
    ax.plot([5, EF_CU, EF_CU, 9], [1, 1, 0, 0], color=GRIS, ls="--", lw=1.2, label="0 K")
    ax.set(xlabel="$E$ (eV)", ylabel="$f_{FD}(E)$", xlim=(5, 9), ylim=(0, 1.08))
    ax.yaxis.set_major_formatter(coma)
    ax.xaxis.set_major_formatter(coma)
    ax.legend(loc="upper right")
    return _fin()


def octante():
    """Estados en el espacio de los n: puntos y un cuarto de circulo."""
    c = Lienzo((-0.9, 13.6), (-0.9, 7.4), 0.5)
    R = 5.6
    c.ax.add_patch(Wedge((0, 0), R, 0, 90, fc=AZUL_SUAVE, ec=AZUL, lw=1.8, zorder=1))
    c.ax.add_patch(Wedge((0, 0), R + 0.55, 0, 90, width=0.55, fc=NARANJA_SUAVE, ec=NARANJA, lw=1.4, zorder=1))
    for i in range(1, 7):
        for j in range(1, 7):
            r = np.hypot(i, j)
            c.ax.add_patch(Circle((i, j), 0.09, color=AZUL if r <= R else (NARANJA if r <= R + 0.55 else GRIS), zorder=4))
    c.flecha((0, 0), (0, 7.1), GRIS)
    c.flecha((0, 0), (7.1, 0), GRIS)
    c.texto(-0.45, 6.9, "$n_y$")
    c.texto(6.9, -0.45, "$n_x$")
    c.flecha((0, 0), (R * np.cos(0.62), R * np.sin(0.62)), TINTA, 1.6)
    c.texto(1.65, 1.6, "$n$", fontsize=12, bbox=dict(fc=AZUL_SUAVE, ec="none", pad=1))
    c.texto(7.7, 5.4, "Cada punto es un estado.", ha="left", fontsize=10)
    c.texto(7.7, 4.0, "Adentro: energía menor que $E$.", ha="left", fontsize=10, color=AZUL)
    c.texto(7.7, 2.6, "En la cáscara: entre $E$ y $E + dE$.", ha="left", fontsize=10, color=NARANJA)
    c.texto(7.7, 1.1, "(en 3D es un octavo de esfera)", ha="left", fontsize=9, color=GRIS)
    return _fin()


def llenado():
    """n(E) = g f para el cobre, a 0 K y a T alta."""
    fig, ax = plt.subplots(figsize=(6.8, 3.4))
    E = np.linspace(0, 10, 900)
    g = CF * np.sqrt(E) / 1e28
    ax.plot(E, g, color=GRIS, ls="--", lw=1.3, label="lugares, $g(E)$")
    m = E <= EF_CU
    ax.fill_between(E[m], g[m], color=AZUL, alpha=0.25)
    ax.plot(np.append(E[m], [EF_CU, EF_CU]), np.append(g[m], [g[m][-1], 0]), color=AZUL, label="electrones a 0 K")
    ax.plot(E, g * fd(E, EF_CU, 2500), color=NARANJA, label="electrones a 2500 K")
    ax.text(3.9, 0.55, "área = $n$, los electrones\npor unidad de volumen", ha="center", fontsize=9.5)
    ax.text(EF_CU, -0.17, "$E_F$", ha="center", va="top", color=AZUL)
    ax.set(xlabel="$E$ (eV)", ylabel="$n(E)$, en $10^{28}$ m$^{-3}$ eV$^{-1}$", xlim=(0, 10), ylim=(0, 2.4), xticks=[0, 2, 4, 6, 8, 10])
    ax.yaxis.set_major_formatter(coma)
    ax.legend(loc="upper left", fontsize=8.5)
    return _fin()
