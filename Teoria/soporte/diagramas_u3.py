"""Figuras de la unidad 3: ondas de materia e incertidumbre."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Rectangle

import diagramas as DG
from diagramas import Lienzo, _fin, bloque
from diagramas_u1 import bola
from estilo import (AGUA, AZUL, AZUL_SUAVE, FONDO, GRIS, GRIS_SUAVE, NARANJA,
                    NARANJA_SUAVE, TINTA, VIOLETA)


def recorrido():
    return DG.recorrido([
        [("De Broglie", "toda partícula ondula", True), ("Bragg", "el cristal como rejilla", True),
         ("Davisson-Germer", "electrones difractados", True)],
        [("Paquete de ondas", "una onda localizada", True), ("Incertidumbre", "lo que no se puede saber", True),
         ("Estimar", "energía y tiempo mínimos", True)]])


def dos_columnas():
    c = Lienzo((0, 11), (-0.2, 3.0), 0.66)
    bloque(c, 2.2, 1.4, 4.2, 2.6, relleno=AZUL_SUAVE, borde=AZUL)
    bloque(c, 8.8, 1.4, 4.2, 2.6, relleno=NARANJA_SUAVE, borde=NARANJA)
    c.texto(2.2, 2.3, "lado partícula", weight="bold")
    c.texto(8.8, 2.3, "lado onda", weight="bold")
    c.texto(2.2, 1.45, "momento $p$", fontsize=11)
    c.texto(2.2, 0.65, "energía $E$", fontsize=11)
    c.texto(8.8, 1.45, "longitud de onda $\\lambda = h/p$", fontsize=11)
    c.texto(8.8, 0.65, "frecuencia $f = E/h$", fontsize=11)
    c.flecha((4.4, 1.45), (6.6, 1.45), GRIS)
    c.flecha((4.4, 0.65), (6.6, 0.65), GRIS)
    c.texto(5.5, 2.0, "el puente es $h$", color=GRIS, fontsize=9)
    return _fin()


def _rayo(c, p, q, col, lw=2):
    p, q = np.array(p, float), np.array(q, float)
    c.cable(p, q, color=col, lw=lw)
    m = p + 0.55 * (q - p)
    c.flecha(m - 0.05 * (q - p), m + 0.02 * (q - p), col, lw)


def bragg():
    """Dos planos, el rayo de abajo camina de más dos tramos d sen(theta)."""
    c = Lienzo((-5.2, 7.4), (-2.6, 3.0), 0.62)
    th, d = np.radians(32), 1.7
    for y in (0, -d):
        c.cable((-4.9, y), (4.9, y), color=GRIS, lw=1, ls="--")
        for x in np.arange(-4.8, 4.9, 1.2):
            bola(c, x, y, r=0.11, col=TINTA, relleno=GRIS_SUAVE)
    t = np.array([np.cos(th), np.sin(th)])
    v = np.array([np.cos(th), -np.sin(th)])
    L = 4.6
    _rayo(c, -L * v, (0, 0), AZUL)
    _rayo(c, (0, 0), L * t, AZUL)
    B = np.array([0, -d])
    L2 = L + d * np.sin(th)
    _rayo(c, B - L2 * v, B, AZUL)
    _rayo(c, B, B + L2 * t, AZUL)
    P = B - d * np.sin(th) * v
    Q = B + d * np.sin(th) * t
    c.cable((0, 0), P, color=GRIS, lw=1.2)
    c.cable((0, 0), Q, color=GRIS, lw=1.2)
    c.cable(P, B, Q, color=NARANJA, lw=4)
    c.texto(-1.9, -2.15, "$d\\,$sen$\\,\\theta$", color=NARANJA, fontsize=11)
    c.texto(1.9, -2.15, "$d\\,$sen$\\,\\theta$", color=NARANJA, fontsize=11)
    c.cable((-0.75, -1.62), (-1.45, -1.98), color=NARANJA, lw=0.8)
    c.cable((0.75, -1.62), (1.45, -1.98), color=NARANJA, lw=0.8)
    c.ax.add_patch(Arc((0, 0), 2.6, 2.6, theta1=0, theta2=32, color=VIOLETA, lw=1.5, zorder=5))
    c.texto(1.65, 0.42, "$\\theta$", color=VIOLETA, fontsize=12)
    c.flecha((5.3, 0), (5.3, -d), GRIS, 1.2)
    c.flecha((5.3, -d), (5.3, 0), GRIS, 1.2)
    c.texto(5.5, -d / 2, "$d$: distancia\nentre planos", ha="left", color=GRIS)
    c.texto(5.0, 2.5, "salen en fase si el de abajo\ncamina $n\\lambda$ de más", ha="left", fontsize=9)
    return _fin()


def davisson():
    """Cristal de níquel: haz vertical, plano inclinado, phi y theta."""
    c = Lienzo((-4.6, 8.4), (-2.5, 4.3), 0.62)
    phi = np.radians(50)
    a = np.radians(25)                       # inclinación de los planos
    D = 1.5
    u = np.array([D, 0])
    esc = D * np.tan(a)
    for j in range(3):
        for i in range(-2, 3):
            bola(c, i * D, -j * esc * 1.0, r=0.11, col=TINTA, relleno=GRIS_SUAVE)
    # planos: pendiente hacia abajo a la derecha, pasan por átomos vecinos
    for i in (-2, -1, 0, 1):
        x0 = i * D
        c.cable((x0 - 0.55, 0.55 * np.tan(a)), (min(x0 + 2 * D, 2 * D) + 0.4, -(min(2 * D, 2 * D - x0) + 0.4) * np.tan(a)),
                color=AZUL if i in (-1, 0) else GRIS, lw=1.1, ls="--")
    for i in (-1, 0):
        x = i * D
        c.flecha((x, 3.6), (x, 0.13), NARANJA, 2)
        c.flecha((x, 0), (x + 3.6 * np.sin(phi), 3.6 * np.cos(phi)), NARANJA, 2)
    c.texto(-0.75, 4.0, "electrones, $K = 54$ eV", color=NARANJA)
    c.ax.add_patch(Arc((0, 0), 2.6, 2.6, theta1=40, theta2=90, color=VIOLETA, lw=1.6, zorder=5))
    c.texto(0.72, 1.5, "$\\varphi$", color=VIOLETA, fontsize=13)
    c.ax.add_patch(Arc((0, 0), 1.5, 1.5, theta1=-25, theta2=40, color=AGUA, lw=1.6, zorder=5))
    c.texto(1.05, 0.2, "$\\theta$", color=AGUA, fontsize=13)
    c.flecha((-3.0, 0.45), (-1.5, 0.45), GRIS, 1.1)
    c.flecha((-1.5, 0.45), (-3.0, 0.45), GRIS, 1.1)
    c.texto(-2.3, 0.75, "$D$", color=GRIS, fontsize=12)
    c.texto(3.6, 1.6, "$\\varphi$: entre el haz que entra y el que sale", ha="left", color=VIOLETA, fontsize=9.5)
    c.texto(3.6, 0.95, "$\\theta$: entre el rayo y el plano de Bragg", ha="left", color=AGUA, fontsize=9.5)
    c.texto(3.6, -0.6, "planos de Bragg,\ninclinados, separados $d$", ha="left", color=AZUL, fontsize=9.5)
    c.texto(3.6, -1.7, "$D$: entre átomos de la superficie", ha="left", color=GRIS, fontsize=9.5)
    return _fin()


def paquetes():
    """Paquete angosto y ancho, con su espectro."""
    fig, ax = plt.subplots(2, 2, figsize=(7.4, 3.9), width_ratios=[2, 1])
    x = np.linspace(-20, 20, 1500)
    k0 = 3.0
    k = np.linspace(0, 6, 500)
    for f, (s, col, tit) in enumerate(((1.2, NARANJA, "corto: $\\Delta x$ chico, $\\Delta k$ grande"),
                                       (6.0, AZUL, "largo: $\\Delta x$ grande, $\\Delta k$ chico"))):
        env = np.exp(-x ** 2 / (4 * s ** 2))
        ax[f, 0].plot(x, env * np.cos(k0 * x), color=col, lw=1.4)
        ax[f, 0].plot(x, env, color=GRIS, lw=1, ls="--")
        ax[f, 0].set_title(tit, fontsize=10)
        ax[f, 0].set(yticks=[], xticks=[], ylim=(-1.15, 1.15))
        sk = 1 / (2 * s)
        ax[f, 1].fill_between(k, np.exp(-(k - k0) ** 2 / (2 * sk ** 2)), color=col, alpha=0.35)
        ax[f, 1].plot(k, np.exp(-(k - k0) ** 2 / (2 * sk ** 2)), color=col, lw=1.6)
        ax[f, 1].set(yticks=[], xticks=[3], ylim=(0, 1.15))
        ax[f, 1].set_xticklabels(["$k_0$"])
    ax[1, 0].set_xlabel("posición $x$")
    ax[1, 1].set_xlabel("número de onda $k = p/\\hbar$")
    fig.tight_layout()
    return _fin()


def rendija():
    c = Lienzo((-3.6, 9.4), (-2.6, 2.9), 0.62)
    for y in np.linspace(-1.9, 1.9, 7):
        c.flecha((-3.3, y), (-0.3, y), AZUL, 1.3)
    c.texto(-2.0, 2.45, "haz con $p$ conocido", color=AZUL)
    for y0, h in ((0.45, 2.0), (-2.45, 2.0)):
        c.ax.add_patch(Rectangle((-0.12, y0), 0.24, h, fc=TINTA, ec="none", zorder=3))
    c.texto(0.35, -0.95, "$d$", fontsize=12)
    c.flecha((0.35, -0.68), (0.35, -0.42), GRIS, 1)
    c.cable((6.2, -2.4), (6.2, 2.4), lw=2.4)
    y = np.linspace(-2.3, 2.3, 400)
    b = np.pi * y / 1.35 + 1e-9
    I = (np.sin(b) / b) ** 2
    c.ax.plot(6.3 + 1.7 * I, y, color=NARANJA, lw=2)
    c.flecha((0.1, 0), (6.1, 1.0), NARANJA, 1.8)
    c.flecha((0.1, 0), (6.1, -1.0), NARANJA, 1.8)
    c.cable((0.1, 0), (6.1, 0), color=GRIS, lw=1, ls="--")
    c.ax.add_patch(Arc((0.1, 0), 5, 5, theta1=0, theta2=9.5, color=VIOLETA, lw=1.5))
    c.texto(2.85, 0.22, "$\\theta$", color=VIOLETA, fontsize=11)
    c.flecha((8.5, -1.0), (8.5, 1.0), GRIS, 1.2)
    c.flecha((8.5, 1.0), (8.5, -1.0), GRIS, 1.2)
    c.texto(8.75, 0, "$D$", fontsize=12, ha="left")
    c.flecha((0.2, -2.1), (6.1, -2.1), GRIS, 1.2)
    c.flecha((6.1, -2.1), (0.2, -2.1), GRIS, 1.2)
    c.texto(3.1, -1.85, "$L \\gg d$")
    return _fin()


def doble_rendija():
    """Impactos uno por uno. Los puntos se sortean con el patrón de interferencia."""
    rng = np.random.default_rng(4)
    x = np.linspace(-1, 1, 4001)
    P = np.cos(6 * np.pi * x / 1.2) ** 2 * np.sinc(x / 0.62) ** 2
    F = np.cumsum(P) / P.sum()
    fig, ax = plt.subplots(1, 4, figsize=(7.6, 2.3))
    for a, n in zip(ax[:3], (30, 300, 4000)):
        xs = np.interp(rng.random(n), F, x)
        a.plot(xs, rng.random(n), ".", ms=3 if n < 1000 else 1.4, color=AZUL)
        a.set_title(f"{n} electrones", fontsize=9.5)
        a.set(xticks=[], yticks=[], xlim=(-1, 1), ylim=(0, 1))
        a.grid(False)
        for s in a.spines.values():
            s.set_visible(True)
    ax[3].plot(x, P, color=NARANJA)
    ax[3].set_title("$|\\Psi|^2$", fontsize=9.5)
    ax[3].set(xticks=[], yticks=[], xlim=(-1, 1))
    fig.tight_layout()
    return _fin()


def minimo():
    """Oscilador: la energía mínima sale del compromiso entre K y U."""
    fig, ax = plt.subplots(figsize=(6.2, 3.1))
    x = np.linspace(0.25, 2.2, 400)
    ax.plot(x, 0.25 / x ** 2, color=AZUL, label="cinética: sube si lo apretás")
    ax.plot(x, 0.25 * x ** 2, color=AGUA, label="elástica: sube si lo soltás")
    ax.plot(x, 0.25 / x ** 2 + 0.25 * x ** 2, color=NARANJA, lw=2.8, label="total")
    ax.plot(1, 0.5, "o", color=NARANJA, ms=8)
    ax.annotate("mínimo: $hf/2$", (1, 0.5), (1.02, 1.02), color=NARANJA, ha="center",
                arrowprops=dict(arrowstyle="->", color=NARANJA))
    ax.set(xlabel="$\\Delta x$", ylabel="energía", ylim=(0, 1.8), xticks=[], yticks=[0.5], xlim=(0.2, 2.2))
    ax.set_yticklabels(["$hf/2$"])
    ax.legend(loc="upper right", fontsize=9)
    return _fin()


def selector():
    c = Lienzo((-1.2, 9.6), (-2.0, 2.4), 0.66)
    c.cable((0.2, 0), (7.4, 0), color=GRIS, lw=3)
    for x, ang, s in ((1.4, 90, "A"), (5.8, 80, "B")):
        c.ax.add_patch(plt.matplotlib.patches.Ellipse((x, 0), 0.9, 3.0, fc=AZUL_SUAVE, ec=AZUL, lw=1.6, zorder=3))
        c.texto(x, -1.8, f"disco {s}")
    for a, b in (((1.4, 1.05), (1.4, 1.48)), ((5.8, 1.05), (5.8, 1.48))):
        c.ax.plot(*zip(a, b), color=NARANJA, lw=5, zorder=6)
    c.flecha((-1.0, 1.3), (1.3, 1.3), NARANJA, 1.8)
    c.flecha((1.6, 1.3), (5.75, 1.3), NARANJA, 1.8)
    c.flecha((6.1, 1.3), (8.4, 1.3), NARANJA, 1.8)
    c.texto(-1.0, 1.75, "neutrones de\nmuchas velocidades", ha="left", fontsize=9)
    c.texto(3.6, 1.6, "tardan $t = L/v$", fontsize=9.5)
    c.texto(7.3, 1.75, "salen los de una sola $v$", fontsize=9)
    c.texto(3.6, -0.4, "giran juntos con $\\omega$", fontsize=9.5, color=GRIS)
    return _fin()
