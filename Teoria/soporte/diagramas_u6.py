"""Figuras de la unidad 6: operadores, medición y superposición."""
import matplotlib.pyplot as plt
import numpy as np

import diagramas as DG
from diagramas import Lienzo, _fin, bloque
from diagramas_u2 import coma
from estilo import (AGUA, AZUL, AZUL_SUAVE, GRIS, NARANJA, NARANJA_SUAVE, TINTA, VIOLETA)


def recorrido():
    return DG.recorrido([
        [("Operadores", "qué son", False), ("Autovalores", "lo que da la medición", True),
         ("Hermíticos", "tres demostraciones", True)],
        [("Superposición", "probabilidades $|c|^2$", True), ("Valor medio", "y dispersión", True),
         ("Conmutadores", "qué se mide junto", True)]])


def autofuncion():
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9))
    x = np.linspace(0, 1, 300)
    f = np.sin(np.pi * x)
    ax[0].plot(x, f, color=AZUL, label="$f = $ sen$\\,\\pi x$")
    ax[0].plot(x, 0.45 * f, color=NARANJA, label="$\\hat Af$: misma forma")
    ax[0].set_title("es autofunción de $-d^2/dx^2$", fontsize=10)
    g = 4 * x * (1 - x)
    ax[1].plot(x, g, color=AZUL, label="$g = 4x(1 - x)$")
    ax[1].plot(x, 0.45 * np.ones_like(x), color=NARANJA, label="$\\hat Ag$: otra forma")
    ax[1].set_title("no es autofunción", fontsize=10)
    for a in ax:
        a.set(xticks=[], yticks=[], ylim=(0, 1.55))
        a.legend(loc="upper center", ncol=2, fontsize=8.5)
    fig.tight_layout()
    return _fin()


def medicion():
    c = Lienzo((-0.2, 13.6), (-2.4, 2.5), 0.6)
    bloque(c, 1.9, 0, 3.8, 1.9, relleno=AZUL_SUAVE)
    c.texto(1.9, 0.45, "antes", weight="bold")
    c.texto(1.9, -0.3, "$\\Psi = c_1\\psi_1 + c_2\\psi_2 + c_3\\psi_3$", fontsize=9.5)
    c.flecha((3.8, 0), (5.9, 0), TINTA, 2)
    c.texto(4.5, 0.45, "medís $A$", fontsize=9.5)
    for y, n in ((1.6, 1), (0, 2), (-1.6, 3)):
        col, bor = (NARANJA_SUAVE, NARANJA) if n == 2 else (AZUL_SUAVE, AZUL)
        bloque(c, 9.7, y, 6.9, 1.2, relleno=col, borde=bor)
        c.texto(9.7, y, f"da $a_{n}$ con probabilidad $|c_{n}|^2$;  queda en $\\psi_{n}$", fontsize=9.5)
        if n != 2:
            c.flecha((5.2, 0.12 * np.sign(y)), (6.2, y), GRIS, 1.3)
    return _fin()


def vaiven():
    """|Psi|^2 de (psi1 + psi2)/raiz2 en cuatro instantes y <x>(t)."""
    fig = plt.figure(figsize=(7.4, 3.9))
    gs = fig.add_gridspec(2, 4, height_ratios=[1.15, 1], hspace=0.5)
    x = np.linspace(-0.5, 0.5, 400)
    a, b = np.cos(np.pi * x), np.sin(2 * np.pi * x)
    for j, (ph, s) in enumerate(((0, "$t = 0$"), (np.pi / 2, "$T/4$"), (np.pi, "$T/2$"), (3 * np.pi / 2, "$3T/4$"))):
        ax = fig.add_subplot(gs[0, j])
        P = a ** 2 + b ** 2 + 2 * a * b * np.cos(ph)
        ax.fill_between(x, P, color=AZUL, alpha=0.3)
        ax.plot(x, P, color=AZUL)
        xm = (x * P).sum() / P.sum()
        ax.axvline(xm, color=NARANJA, lw=2)
        ax.set(xticks=[], yticks=[], ylim=(0, 3.4), xlim=(-0.5, 0.5))
        ax.set_title(s, fontsize=10, loc="center")
    ax = fig.add_subplot(gs[1, :])
    t = np.linspace(0, 2, 400)
    ax.plot(t, 16 / (9 * np.pi ** 2) * np.cos(2 * np.pi * t), color=NARANJA)
    ax.set(xlabel="tiempo, en períodos $T = h/(E_2 - E_1)$", ylabel="$\\langle x\\rangle/L$", ylim=(-0.27, 0.27),
           xlim=(0, 2), yticks=[-0.2, 0, 0.2])
    ax.yaxis.set_major_formatter(coma)
    ax.xaxis.set_major_formatter(coma)
    return _fin()


def barras():
    """Probabilidades de la guía 6, adicional 14, con el valor medio marcado."""
    fig, ax = plt.subplots(figsize=(6.2, 2.7))
    ax.bar([4, 9], [0.05, 0.95], width=0.35, color=AZUL)
    ax.axvline(8.75, color=NARANJA, lw=2)
    ax.text(8.6, 0.72, "$\\langle E\\rangle = 8{,}75\\,E_1$\nnunca sale en una medición".replace("{,}", ","), color=NARANJA, ha="right", fontsize=9.5)
    ax.text(4, 0.1, "5 %", ha="center")
    ax.text(9.35, 0.85, "95 %", ha="left")
    ax.set(xlabel="energía medida, en unidades de $E_1$", ylabel="probabilidad", xticks=[1, 4, 9], xlim=(0, 10.4), ylim=(0, 1.05))
    ax.yaxis.set_major_formatter(coma)
    return _fin()
