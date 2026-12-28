"""Figuras de la unidad 10: partículas."""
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
        [("El mapa", "quarks, leptones, bosones", False), ("Antipartículas", "¿puede ser la propia?", True),
         ("Neutrón", "neutro, pero con imán", True)],
        [("Virtuales", "cómo se hace una fuerza", True), ("Conservación", "qué procesos se permiten", False),
         ("Neutrinos", "cambian al viajar", True)]], w=3.5)


def arbol():
    c = Lienzo((-0.1, 15.3), (-3.9, 0.7), 0.6)
    def caja(x, y, t, s, fin=False, w=3.5):
        bloque(c, x, y, w, 1.15, t, s, NARANJA_SUAVE if fin else AZUL_SUAVE, NARANJA if fin else AZUL)
    caja(3.6, 0, "Elementales", "no tienen partes")
    caja(12.0, 0, "Hadrones", "hechos de quarks", True)
    for x, t, s in ((0.0 + 1.5, "Quarks", "u, d, c, s, t, b"), (4.6, "Leptones", "e, $\\mu$, $\\tau$ y neutrinos"), (7.75, "Mediadores", "fotón, W, Z, gluón")):
        caja(x, -2.1, t, s, w=2.95)
        c.flecha((3.6 + (x - 3.6) * 0.3, -0.58), (x, -1.5))
    for x, t, s in ((11.0, "Bariones", "3 quarks: p, n"), (13.8, "Mesones", "quark + antiquark")):
        caja(x, -2.1, t, s, True, w=2.7)
        c.flecha((12.0 + (x - 12) * 0.4, -0.58), (x, -1.5), NARANJA)
    c.texto(3.05, -3.5, "fermiones, spin ½", color=GRIS, fontsize=9.5)
    c.texto(7.75, -3.5, "bosones, spin 1", color=GRIS, fontsize=9.5)
    c.texto(11.0, -3.5, "fermiones", color=GRIS, fontsize=9.5)
    c.texto(13.8, -3.5, "bosones", color=GRIS, fontsize=9.5)
    return _fin()


def quarks():
    """Contenido de quarks de p, n, anti-n y pi0."""
    c = Lienzo((-1.5, 15.3), (-2.4, 2.1), 0.58)
    def saco(x, t, qs, pie, col=AZUL):
        c.ax.add_patch(Circle((x, 0), 1.25, fc=NARANJA_SUAVE if col == NARANJA else AZUL_SUAVE, ec=col, lw=1.6, zorder=2))
        n = len(qs)
        for k, q in enumerate(qs):
            a = np.pi / 2 + 2 * np.pi * k / n
            r = 0.62
            bola(c, x + r * np.cos(a), r * np.sin(a), q, r=0.38, col=col, relleno=FONDO, tam=11)
        c.texto(x, 1.75, t, weight="bold")
        c.texto(x, -1.8, pie, fontsize=9)
    saco(0, "protón", ["$u$", "$u$", "$d$"], "$+\\frac{2}{3} + \\frac{2}{3} - \\frac{1}{3} = +1$")
    saco(4.6, "neutrón", ["$d$", "$d$", "$u$"], "$-\\frac{1}{3} - \\frac{1}{3} + \\frac{2}{3} = 0$")
    saco(9.2, "antineutrón", ["$\\bar d$", "$\\bar d$", "$\\bar u$"], "$+\\frac{1}{3} + \\frac{1}{3} - \\frac{2}{3} = 0$", NARANJA)
    saco(13.8, "$\\pi^0$", ["$u$", "$\\bar u$"], "$+\\frac{2}{3} - \\frac{2}{3} = 0$", VIOLETA)
    return _fin()


def espiras_neutron():
    c = Lienzo((-2.8, 12.6), (-2.5, 2.7), 0.6)
    c.ax.add_patch(Ellipse((0, 0.15), 3.6, 1.35, fc="none", ec=NARANJA, lw=1.8))
    c.ax.add_patch(Ellipse((0, -0.15), 4.6, 1.75, fc="none", ec=AZUL, lw=1.8))
    c.texto(0, 2.4, "carga neta cero…", weight="bold")
    c.texto(1.05, 1.25, "cargas + que giran", color=NARANJA, fontsize=9, ha="left")
    c.texto(1.6, -1.35, "cargas − que giran, más afuera", color=AZUL, fontsize=9, ha="left")
    c.flecha((0.2, 0.825), (-0.2, 0.825), NARANJA, 1.8)
    c.flecha((-0.2, -1.025), (0.2, -1.025), AZUL, 1.8)
    c.flecha((3.7, 0), (5.3, 0), TINTA, 1.8)
    X = 7.3
    c.ax.add_patch(Circle((X, 0), 0.95, fc=AZUL_SUAVE, ec=AZUL, lw=1.6))
    c.texto(X, 0, "n", fontsize=15)
    c.flecha((X, 1.0), (X, 2.1), VIOLETA, 2.4)
    c.texto(X + 0.4, 1.7, "$\\vec S$", color=VIOLETA, fontsize=13)
    c.flecha((X, -1.0), (X, -2.1), NARANJA, 2.4)
    c.texto(X + 0.4, -1.7, "$\\vec\\mu$", color=NARANJA, fontsize=13)
    c.texto(X + 1.4, 0, "…pero momento\nmagnético no nulo,\nopuesto al spin", ha="left", weight="bold")
    return _fin()


def feynman():
    c = Lienzo((-0.8, 15.6), (-1.0, 4.6), 0.58)
    def onda(p, q, col, amp=0.13, n=6):
        p, q = np.array(p, float), np.array(q, float)
        t = np.linspace(0, 1, 200)
        d = q - p
        nrm = np.array([-d[1], d[0]]) / np.hypot(*d)
        P = p + np.outer(t, d) + np.outer(amp * np.sin(2 * np.pi * n * t), nrm)
        c.ax.plot(P[:, 0], P[:, 1], color=col, lw=2)
    def lin(p, q, s, lado):
        c.flecha(p, ((p[0] + q[0]) / 2 + 0.06 * (q[0] - p[0]), (p[1] + q[1]) / 2 + 0.06 * (q[1] - p[1])), AZUL, 1.8)
        c.cable(p, q, color=AZUL, lw=1.8)
        return s
    # dos electrones
    a, b = (1.4, 1.9), (3.8, 1.9)
    for p, q in (((0.4, 0), a), (a, (0.4, 3.8)), ((4.8, 0), b), (b, (4.8, 3.8))):
        lin(p, q, "", 0)
    onda(a, b, NARANJA)
    c.texto(2.6, 2.4, "fotón virtual", color=NARANJA, fontsize=9.5)
    for x, y in ((0.0, 0), (0.0, 3.8), (5.2, 0), (5.2, 3.8)):
        c.texto(x, y, "$e^-$")
    c.texto(2.6, -0.7, "dos electrones se repelen", fontsize=9.5, weight="bold")
    # p n
    a, b = (10.0, 1.9), (12.4, 1.9)
    for p, q in (((9.0, 0), a), (a, (9.0, 3.8)), ((13.4, 0), b), (b, (13.4, 3.8))):
        lin(p, q, "", 0)
    c.cable(a, b, color=NARANJA, lw=2, ls="--")
    c.texto(11.2, 2.4, "pion virtual", color=NARANJA, fontsize=9.5)
    c.texto(11.2, 1.5, "$\\pi^+$", color=NARANJA, fontsize=10)
    for x, y, s in ((8.6, 0, "p"), (8.6, 3.8, "n"), (13.8, 0, "n"), (13.8, 3.8, "p")):
        c.texto(x, y, s)
    c.texto(11.2, -0.7, "un protón y un neutrón se atraen", fontsize=9.5, weight="bold")
    c.flecha((7.1, 0.3), (7.1, 3.5), GRIS)
    c.texto(6.8, 1.9, "tiempo", rotation=90, color=GRIS, fontsize=9)
    return _fin()


def oscilacion():
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    L = np.linspace(0, 2000, 500)
    P = np.sin(1.27 * 2.5e-3 * L) ** 2
    ax.plot(L, 1 - P, color=AZUL, label="sigue siendo $\\nu_\\mu$")
    ax.plot(L, P, color=NARANJA, label="se detecta como otro")
    ax.set(xlabel="distancia recorrida (km)", ylabel="probabilidad", xlim=(0, 2000), ylim=(0, 1.32), yticks=[0, 0.5, 1])
    ax.yaxis.set_major_formatter(coma)
    ax.legend(loc="upper center", ncol=2)
    return _fin()
