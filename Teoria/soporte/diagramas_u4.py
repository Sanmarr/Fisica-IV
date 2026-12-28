"""Figuras de la unidad 4: del átomo de Bohr a los rayos X característicos."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle

import diagramas as DG
from diagramas import Lienzo, _fin
from diagramas_u1 import bola, foton
from diagramas_u2 import _medidor, coma
from estilo import (AGUA, AZUL, AZUL_SUAVE, FONDO, GRIS, GRIS_SUAVE, NARANJA,
                    NARANJA_SUAVE, TINTA, VIOLETA)


def recorrido():
    return DG.recorrido([
        [("Millikan", "la carga del electrón", True), ("Rutherford", "el núcleo", False),
         ("Espectros", "líneas, no colores", False), ("Bohr", "niveles de energía", True)],
        [("Correcciones", "masa reducida, retroceso", True), ("Franck-Hertz", "niveles sin luz", True),
         ("Rayos X", "las líneas K y L", True), ("Auger", "sale un electrón", True)]])


def gota():
    """Fuerzas sobre la gota, sin campo y con campo."""
    c = Lienzo((-0.2, 12.6), (-2.7, 2.7), 0.62)
    for x, tit in ((2.2, "sin campo: cae con $v$"), (8.6, "con campo: sube con $v'$")):
        for y in (1.9, -1.9):
            c.cable((x - 1.9, y), (x + 1.9, y), lw=3)
        c.texto(x, 2.45, tit, weight="bold")
        bola(c, x, 0, "$-q$", 0.3)
    c.flecha((2.2, -0.3), (2.2, -1.3), TINTA, 2)
    c.texto(2.4, -1.05, "peso $mg$", ha="left")
    c.flecha((2.2, 0.3), (2.2, 1.3), AZUL, 2)
    c.texto(2.4, 1.05, "aire $6\\pi\\eta rv$", ha="left", color=AZUL)
    c.flecha((0.8, 0.5), (0.8, -0.5), GRIS, 1.4)
    c.texto(0.55, 0, "$v$", color=GRIS)
    c.flecha((8.6, 0.3), (8.6, 1.6), NARANJA, 2.4)
    c.texto(8.8, 1.2, "eléctrica $qE$", ha="left", color=NARANJA)
    c.flecha((8.5, -0.3), (8.5, -1.2), TINTA, 2)
    c.texto(8.3, -1.05, "$mg$", ha="right")
    c.flecha((8.7, -0.3), (8.7, -0.95), AZUL, 2)
    c.texto(8.9, -0.8, "aire $6\\pi\\eta rv'$", ha="left", color=AZUL)
    c.flecha((7.2, -0.5), (7.2, 0.5), GRIS, 1.4)
    c.texto(6.9, 0, "$v'$", color=GRIS)
    c.texto(10.75, 1.9, "+", fontsize=14, color=NARANJA)
    c.texto(10.75, -1.9, "−", fontsize=14, color=AZUL)
    return _fin()


def orbitas():
    """Órbitas n = 1, 2, 3 a escala, con un salto y su fotón."""
    c = Lienzo((-5.2, 10.2), (-4.9, 4.9), 0.46)
    c.ax.add_patch(Circle((0, 0), 0.13, color=NARANJA, zorder=5))
    for n in (1, 2, 3):
        c.ax.add_patch(Circle((0, 0), 0.5 * n * n, fc="none", ec=AZUL, lw=1.5, ls="-" if n < 3 else "--"))
        a = np.radians(118)
        c.texto(0.5 * n * n * np.cos(a) - 0.05, 0.5 * n * n * np.sin(a) + 0.32, f"$n={n}$", color=AZUL, fontsize=9)
    a, b = np.radians(20), np.radians(12)
    p3, p2 = 4.5 * np.array([np.cos(a), np.sin(a)]), 2 * np.array([np.cos(b), np.sin(b)])
    bola(c, *p3, r=0.2)
    c.flecha(p3 - 0.22 * np.array([np.cos(a), np.sin(a)]), p2, NARANJA, 2)
    foton(c, (3.0, 0.2), (7.4, -1.4))
    c.texto(7.6, -1.5, "fotón: $hf = E_3 - E_2$", ha="left", color=NARANJA)
    c.texto(5.4, 3.6, "los radios crecen como $n^2$:\n1, 4 y 9 veces $a_0$", ha="left", color=GRIS)
    return _fin()


def onda_orbita():
    fig, ax = plt.subplots(1, 2, figsize=(6.6, 3.2))
    t = np.linspace(0, 2 * np.pi, 900)
    for a, n, tit, col in ((ax[0], 4, "entran 4 ondas justas: se sostiene", AZUL),
                           (ax[1], 4.4, "no cierra: se cancela sola", NARANJA)):
        a.plot(np.cos(t), np.sin(t), color=GRIS, lw=1, ls="--")
        for v in range(1 if n == 4 else 3):
            r = 1 + 0.16 * np.sin(n * (t + 2 * np.pi * v))
            a.plot(r * np.cos(t), r * np.sin(t), color=col, lw=2, alpha=1 - 0.3 * v)
        a.set_aspect("equal")
        a.axis("off")
        a.set_title(tit, fontsize=10, loc="center")
    return _fin()


def niveles():
    """Niveles del hidrógeno y series. Escala de energía verdadera."""
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    for n in range(1, 8):
        E = -13.6 / n ** 2
        ax.plot([0, 10], [E, E], color=AZUL, lw=1.8 if n < 5 else 0.8)
        if n < 5:
            ax.text(10.15, E - (0.25 if n == 3 else 0.12 if n == 2 else 0), f"$n={n}$:  {-E:.2f}".replace(".", ",").replace(":  ", ":  −") + " eV",
                    va="center", fontsize=9)
    ax.plot([0, 10], [0, 0], color=TINTA, lw=1, ls="--")
    ax.text(10.15, 0.45, "$n = \\infty$:  0, ionizado", fontsize=9, va="center")
    for x0, nf, col, tit in ((0.6, 1, VIOLETA, "Lyman\nultravioleta"), (4.2, 2, NARANJA, "Balmer\nvisible"),
                             (7.6, 3, AGUA, "Paschen, infrarrojo")):
        for k in range(4):
            ax.annotate("", (x0 + 0.55 * k, -13.6 / nf ** 2), (x0 + 0.55 * k, -13.6 / (nf + 1 + k) ** 2),
                        arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6, shrinkA=0, shrinkB=0))
        y = {1: -14.9, 2: -5.0, 3: -2.45}[nf]
        ax.text(x0 + 0.8, y, tit, color=col, ha="center", fontsize=9, va="center")
    ax.set(xlim=(-0.2, 13.4), ylim=(-15.6, 1.2), xticks=[], ylabel="energía (eV)")
    ax.spines["bottom"].set_visible(False)
    ax.grid(False)
    return _fin()


def fh_circuito():
    c = Lienzo((-1.8, 11.4), (-3.0, 3.0), 0.64)
    c.ax.add_patch(Rectangle((0, -0.7), 9.0, 2.7, fc=GRIS_SUAVE, ec=TINTA, lw=1.4, zorder=1))
    rng = np.random.default_rng(3)
    for x, y in zip(rng.uniform(1.2, 8.2, 26), rng.uniform(-0.45, 1.8, 26)):
        c.ax.add_patch(Circle((x, y), 0.06, color=AGUA, alpha=0.6, zorder=2))
    c.cable((0.6, -0.3), (0.6, 1.6), lw=4, color=NARANJA)
    c.cable((6.4, -0.4), (6.4, 1.7), lw=2, ls=":", color=AZUL)
    c.cable((8.4, -0.3), (8.4, 1.6), lw=4)
    c.texto(0.6, 2.4, "cátodo\ncaliente", fontsize=9, color=NARANJA)
    c.texto(6.4, 2.3, "rejilla", fontsize=9, color=AZUL)
    c.texto(8.4, 2.3, "ánodo", fontsize=9)
    c.texto(3.5, 2.3, "vapor de mercurio", fontsize=9, color=AGUA)
    for y in (0.2, 0.9):
        c.flecha((0.9, y), (3.2, y), NARANJA, 1.5)
    c.cable((0.6, -0.3), (0.6, -2.2), (2.9, -2.2))
    c.cable((4.1, -2.2), (6.4, -2.2), (6.4, -0.4))
    c.nudo(6.4, -2.2)
    c.cable((6.4, -2.2), (7.0, -2.2))
    # batería variable
    for x, a in ((2.9, 0.14), (3.3, 0.28), (3.7, 0.14), (4.1, 0.28)):
        c.cable((x, -2.2 - a), (x, -2.2 + a), lw=2)
    c.cable((2.9, -2.2), (4.1, -2.2), lw=0.6, color=GRIS)
    c.flecha((2.8, -2.75), (4.3, -1.65), AZUL, 1.4)
    c.texto(3.5, -1.35, "$V$ variable, 0 a 30 V", fontsize=9, color=AZUL)
    c.cable((7.0, -2.48), (7.0, -1.92), lw=2)
    c.cable((7.25, -2.34), (7.25, -2.06), lw=2)
    c.texto(8.1, -1.55, "1,5 V en contra", fontsize=9)
    c.cable((7.25, -2.2), (9.8, -2.2), (9.8, -0.5))
    _medidor(c, 9.8, -0.14, "A")
    c.cable((9.8, 0.22), (9.8, 0.7), (8.4, 0.7))
    return _fin()


def fh_curva():
    """Forma típica de la curva I-V del mercurio (dibujada, no son datos)."""
    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    V = np.linspace(0, 20, 900)
    base = np.where(V > 1.5, 0.55 * np.clip(V - 1.5, 0, None) ** 1.35, 0)
    caida = 1.0
    for k in (1, 2, 3, 4):
        caida = caida * (1 - 0.62 / (1 + np.exp(-(V - 4.9 * k - 0.55) / 0.16)) * np.exp(-np.clip(V - 4.9 * k - 0.55, 0, None) / 2.0))
    I = base * caida
    ax.plot(V, I, color=AZUL, lw=2.4)
    for k in (1, 2, 3):
        ax.axvline(4.9 * k, color=NARANJA, lw=1.1, ls="--")
        ax.text(4.9 * k, 24.5, coma(round(4.9 * k, 1)) + " V", color=NARANJA, ha="center", fontsize=9)
    ax.set(xlabel="tensión aceleradora $V$ (V)", ylabel="corriente", yticks=[], xlim=(0, 18), ylim=(0, 24))
    return _fin()


def capas():
    """Tres dibujos: vacante en K, emisión K-alfa, Auger."""
    c = Lienzo((-2.7, 15.6), (-3.2, 3.0), 0.56)
    R = {"K": 0.75, "L": 1.45, "M": 2.1}
    for i, tit in enumerate(("1. el proyectil saca un\nelectrón de K", "2. uno de L baja y\nsale un fotón K$\\alpha$",
                             "3. o la energía se la\nlleva otro: Auger")):
        x = 6.3 * i
        c.ax.add_patch(Circle((x, 0), 0.16, color=NARANJA, zorder=5))
        for s, r in R.items():
            c.ax.add_patch(Circle((x, 0), r, fc="none", ec=GRIS, lw=1.2))
            c.texto(x, -r + 0.02, s, fontsize=8, color=GRIS, bbox=dict(fc=FONDO, ec="none", pad=0.6))
        c.texto(x, 2.7, tit, fontsize=9.5)
        bola(c, x - R["K"], 0, r=0.13)
        for a in (60, 135, 225, 300):
            bola(c, x + R["L"] * np.cos(np.radians(a)), R["L"] * np.sin(np.radians(a)), r=0.13)
        for a in (100, 190, 350):
            bola(c, x + R["M"] * np.cos(np.radians(a)), R["M"] * np.sin(np.radians(a)), r=0.13)
    # 1
    c.flecha((-2.6, 0.75), (0.55, 0.12), VIOLETA, 1.8)
    c.flecha((0.8, 0), (3.0, 0.6), NARANJA, 1.8)
    # 2 y 3: salto de L a K
    for x in (6.3, 12.6):
        c.ax.add_patch(Circle((x + 0.75, 0), 0.13, fc=FONDO, ec=NARANJA, lw=1.6, ls=":", zorder=5))
        c.flecha((x + 0.72, 1.18), (x + 0.76, 0.16), NARANJA, 1.8)
    foton(c, (7.4, 0.5), (9.7, 1.4))
    c.flecha((12.6 + 0.78, -1.2), (15.4, -2.2), VIOLETA, 2)
    return _fin()


def moseley():
    fig, ax = plt.subplots(figsize=(6.2, 3.2))
    Z = np.array([26, 27, 28, 29])
    lam = np.array([1.94, 1.79, 1.66, 1.54]) * 1e-10
    f = np.sqrt(2.998e8 / lam) / 1e9
    ax.plot(Z, f, "o", color=NARANJA, ms=7, zorder=4, label="datos de la guía (Fe, Co, Ni, Cu)")
    z = np.linspace(0, 32, 10)
    ax.plot(z, np.sqrt(0.75 * 1.0974e7 * 2.998e8) * (z - 1) / 1e9, color=AZUL, label="Bohr con carga $Z - 1$")
    ax.plot(1, 0, "o", color=AZUL)
    ax.annotate("corta en $Z = 1$", (1, 0), (4.5, 0.12), color=AZUL, fontsize=9, va="center")
    ax.set(xlabel="número atómico $Z$", ylabel="$\\sqrt{f}$  ($10^9$ Hz$^{1/2}$)", xlim=(0, 32), ylim=(0, 1.6))
    ax.yaxis.set_major_formatter(coma)
    ax.legend(loc="upper left")
    return _fin()
