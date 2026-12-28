"""Figuras de la unidad 9: conducción en metales y teoría de bandas."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle

import diagramas as DG
from diagramas import Lienzo, _fin
from diagramas_u1 import bola, foton
from diagramas_u2 import coma
from estilo import (AGUA, AZUL, AZUL_SUAVE, FONDO, GRIS, NARANJA, NARANJA_SUAVE, TINTA, VIOLETA)


def recorrido():
    return DG.recorrido([
        [("Modelo clásico", "bolitas que chocan", True), ("Sus fallas", "10 veces menos", True),
         ("Arreglo cuántico", "cambia $v$ y cambia $L$", False)],
        [("Bandas", "muchos átomos juntos", True), ("Conductor", "banda a medio llenar", True),
         ("Semiconductor", "brecha chica y dopaje", True)]])


def caminata():
    """Camino de un electrón sin y con campo. La deriva está exagerada."""
    c = Lienzo((-0.6, 14.4), (-1.6, 3.9), 0.58)
    rng = np.random.default_rng(11)
    ang = rng.uniform(0, 2 * np.pi, 11)
    lar = rng.uniform(0.6, 1.3, 11)
    d = np.c_[lar * np.cos(ang), lar * np.sin(ang)]
    d -= d.mean(axis=0)                      # sin campo: termina donde empezó
    for X, der, t in ((2.6, 0.0, "sin campo: no avanza"), (11.6, -0.42, "con campo: deriva")):
        P = np.vstack([[0, 0], np.cumsum(d + [der, 0], axis=0)])
        P = P + [X, 1.0]
        ax = c.ax
        ax.plot(P[:, 0], P[:, 1], color=AZUL, lw=1.3, zorder=3)
        ax.plot(P[1:-1, 0], P[1:-1, 1], "o", color=GRIS, ms=4, zorder=4)
        ax.plot(*P[0], "o", color=TINTA, ms=7, zorder=5)
        ax.plot(*P[-1], "o", color=NARANJA, ms=9, mfc="none" if der == 0 else NARANJA, mew=2, zorder=5)
        c.texto(X if der == 0 else X - 1.7, 3.6, t, weight="bold")
        if der:
            c.flecha((P[0][0], -0.85), (P[-1][0], -0.85), NARANJA, 2)
            c.texto((P[0][0] + P[-1][0]) / 2, -1.25, "$\\vec v_d$ (muy exagerada)", color=NARANJA, fontsize=9.5)
            c.flecha((X - 3.4, 3.0), (X - 0.4, 3.0), VIOLETA, 2)
            c.texto(X - 0.1, 3.0, "$\\vec E$", color=VIOLETA, ha="left", fontsize=12)
        else:
            c.texto(X, -0.95, "negro: inicio; naranja: final;\ngris: choques", fontsize=9, color=GRIS)
    return _fin()


def diente():
    """Velocidad de un electrón en el tiempo: acelera, choca, vuelve a empezar."""
    fig, ax = plt.subplots(figsize=(6.6, 2.7))
    t, area, v0 = 0.0, 0.0, [0.25, -0.55, 0.5, -0.3, -0.05, 0.4, -0.35]
    for k, dt in enumerate((1.0, 1.5, 0.7, 1.2, 0.8, 1.3, 1.0)):
        ax.plot([t, t + dt], [v0[k], v0[k] + 0.55 * dt], color=AZUL, lw=2)
        t += dt
        area += v0[k] * dt + 0.55 * dt ** 2 / 2
        if k < 6:
            ax.plot([t, t], [v0[k] + 0.55 * dt, v0[k + 1]], color=GRIS, lw=1, ls=":")
    ax.plot([0, t], [area / t] * 2, color=NARANJA, lw=2)
    ax.text(t + 0.1, area / t, "$v_d$, el promedio", color=NARANJA, va="center")
    ax.axhline(0, color=TINTA, lw=0.8)
    ax.text(0.1, 1.2, "cada raya: acelera entre choques", color=AZUL, fontsize=9.5)
    ax.set(xlabel="tiempo", ylabel="velocidad en la\ndirección de la fuerza", xticks=[], yticks=[0], xlim=(0, 9.8), ylim=(-0.7, 1.45))
    return _fin()


def resistividad():
    fig, ax = plt.subplots(figsize=(6.4, 3.1))
    T = np.linspace(100, 700, 200)
    ax.plot(T, 1 + 0.00393 * (T - 293), color=NARANJA, lw=2.4, label="medido: recta")
    ax.plot(T, np.sqrt(T / 293), color=AZUL, ls="--", label="clásico: $\\sqrt{T}$")
    ax.plot(293, 1, "o", color=TINTA, ms=6, zorder=5)
    ax.set(xlabel="$T$ (K)", ylabel="$\\rho/\\rho(20$ °C$)$", xlim=(100, 700), ylim=(0, 2.8))
    ax.yaxis.set_major_formatter(coma)
    ax.legend(loc="upper left")
    return _fin()


def bandas_n():
    """Niveles que se abren al acercar 1, 2, 6 y muchos átomos."""
    c = Lienzo((-1.2, 14.0), (-1.2, 4.9), 0.56)
    for k, (N, t) in enumerate(((1, "1 átomo"), (2, "2 átomos"), (6, "6 átomos"), (40, "$10^{23}$ átomos"))):
        x = 3.6 * k
        for y0, ancho, col in ((0.3, 0.55, AZUL), (2.9, 1.3, NARANJA)):
            if N == 1:
                ys = [y0 + ancho / 2]
            else:
                ys = np.linspace(y0 + (0.12 if N == 2 else 0), y0 + ancho - (0.12 if N == 2 else 0), N)
            if N == 40:
                c.ax.add_patch(Rectangle((x, y0), 2.2, ancho, fc=col, alpha=0.75, ec=col))
            else:
                for y in ys:
                    c.cable((x, y), (x + 2.2, y), color=col, lw=2)
        c.texto(x + 1.1, -0.75, t, fontsize=10)
    c.texto(3.6 * 3 + 1.1, 1.9, "prohibido", color=GRIS, fontsize=9.5)
    c.flecha((-0.7, 0), (-0.7, 4.7), GRIS)
    c.texto(-1.05, 2.3, "energía", rotation=90, color=GRIS, fontsize=9)
    return _fin()


def separacion():
    """Curvas esquemáticas de los niveles 3s y 3p en función de la distancia."""
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    r = np.linspace(0.62, 4, 300)
    for E0, w, col, s in ((1.0, 1.0, AZUL, "3s"), (2.6, 1.7, NARANJA, "3p")):
        ab = np.exp(-(r - 1) / 0.55)
        up = E0 + 0.55 * w * ab
        dn = E0 - 0.45 * w * ab + 0.30 * w * np.exp(-(r - 1) / 0.2)
        ax.fill_between(r, dn, up, color=col, alpha=0.4)
        ax.plot(r, up, color=col, lw=1.4)
        ax.plot(r, dn, color=col, lw=1.4)
        ax.text(4.05, E0, s, color=col, va="center")
    ax.axvline(1.35, color=TINTA, ls="--", lw=1.2)
    ax.text(1.42, 4.15, "distancia real en el sólido", fontsize=9.5)
    ax.text(3.1, 1.75, "átomos lejos:\nniveles", ha="center", fontsize=9.5, color=GRIS)
    ax.set(xlabel="separación entre átomos", ylabel="energía", xticks=[], yticks=[], xlim=(0.6, 4.4), ylim=(0, 4.5))
    return _fin()


def tres_materiales():
    c = Lienzo((-1.3, 15.2), (-2.3, 5.4), 0.56)
    def banda(x, y, h, lleno, col=AZUL):
        c.ax.add_patch(Rectangle((x, y), 3.0, h, fc=FONDO, ec=col, lw=1.6, zorder=2))
        c.ax.add_patch(Rectangle((x, y), 3.0, h * lleno, fc=col, alpha=0.55, ec="none", zorder=3))
    X = 0
    banda(X, 0, 1.0, 1)
    banda(X, 2.2, 1.9, 0.5)
    c.cable((X - 0.25, 3.15), (X + 3.25, 3.15), color=NARANJA, ls="--")
    c.texto(X - 0.4, 3.15, "$E_F$", ha="right", color=NARANJA)
    c.texto(X + 1.5, 5.0, "conductor", weight="bold")
    c.texto(X + 1.5, -1.2, "banda a medio llenar:\nlugares vacíos pegados\na los ocupados", fontsize=9)
    X = 5.5
    banda(X, 0, 1.2, 1)
    banda(X, 3.6, 0.9, 0)
    c.texto(X + 1.5, 5.0, "aislante", weight="bold")
    c.flecha((X + 1.5, 1.3), (X + 1.5, 3.5), GRIS)
    c.flecha((X + 1.5, 3.5), (X + 1.5, 1.3), GRIS)
    c.texto(X + 1.7, 2.4, "$E_g \\sim 5$ a 10 eV", ha="left", fontsize=9)
    c.texto(X + 1.5, -1.2, "banda llena y brecha\ngrande: nadie se\npuede mover", fontsize=9)
    X = 11
    banda(X, 0, 1.2, 1)
    banda(X, 1.95, 0.9, 0)
    c.texto(X + 1.5, 5.0, "semiconductor", weight="bold")
    c.texto(X + 3.1, 1.57, "$E_g \\sim 1$ eV", ha="left", fontsize=9)
    for x in (0.7, 2.2):
        bola(c, X + x, 2.15, "−", r=0.15)
        bola(c, X + x, 0.98, "", r=0.15, col=NARANJA, relleno=FONDO)
        c.flecha((X + x + 0.02, 1.16), (X + x + 0.02, 1.98), NARANJA, 1.4)
    c.texto(X + 1.5, -1.2, "igual que el aislante,\npero la brecha es chica:\nalgunos saltan", fontsize=9)
    c.texto(8.25, -2.1, "", fontsize=9)
    return _fin()


def hueco():
    c = Lienzo((-1.6, 10.4), (-0.6, 4.0), 0.6)
    for i, y in enumerate((3.2, 1.9, 0.6)):
        for k in range(8):
            if k == 5 - i * 2:
                c.ax.add_patch(Circle((k * 1.1, y), 0.27, fc=FONDO, ec=NARANJA, lw=1.8, zorder=4))
            else:
                bola(c, k * 1.1, y, "−", r=0.27)
        if i < 2:
            h = 5 - i * 2
            c.flecha(((h - 1) * 1.1, y + 0.34), (h * 1.1 - 0.05, y + 0.34), AZUL, 1.4, curva=-0.35)
            c.flecha(((h - 2) * 1.1, y - 0.34), ((h - 1) * 1.1 - 0.05, y - 0.34), AZUL, 1.4, curva=0.35)
        c.texto(-1.0, y, f"$t_{i + 1}$", color=GRIS)
    c.flecha((8.9, 3.2), (8.9, 0.6), GRIS)
    c.texto(9.2, 1.9, "tiempo", ha="left", color=GRIS, fontsize=9)
    c.texto(3.85, -0.3, "los electrones van a la derecha; el hueco, a la izquierda", fontsize=9.5, color=NARANJA)
    return _fin()


def dopaje():
    c = Lienzo((-1.0, 14.4), (-1.6, 4.2), 0.58)
    for X, t in ((0, "intrínseco"), (5.2, "tipo n: donantes (P, As)"), (10.4, "tipo p: aceptores (B, Al)")):
        c.ax.add_patch(Rectangle((X, 2.6), 3.2, 0.8, fc=FONDO, ec=AZUL, lw=1.6))
        c.ax.add_patch(Rectangle((X, 0), 3.2, 0.8, fc=AZUL, alpha=0.4, ec=AZUL, lw=1.6))
        c.texto(X + 1.6, 3.9, t, weight="bold", fontsize=9.5)
    X = 0
    bola(c, X + 1.6, 2.82, "−", r=0.16)
    bola(c, X + 1.6, 0.6, "", r=0.16, col=NARANJA, relleno=FONDO)
    c.cable((X, 1.7), (X + 3.2, 1.7), color=NARANJA, ls="--", lw=1.3)
    c.texto(X - 0.15, 1.7, "$E_F$", ha="right", color=NARANJA)
    c.texto(X + 1.6, -0.9, "un electrón por\ncada hueco", fontsize=9)
    X = 5.2
    for k in range(4):
        x = X + 0.5 + 0.73 * k
        c.cable((x - 0.2, 2.25), (x + 0.2, 2.25), color=VIOLETA, lw=2)
        bola(c, x, 2.85, "−", r=0.16)
        c.flecha((x, 2.3), (x, 2.68), VIOLETA, 1.2)
    c.texto(X + 1.6, 1.75, "nivel donante, 0,05 eV\ndebajo de la banda", fontsize=8.5, color=VIOLETA)
    c.texto(X + 1.6, -0.9, "conducen electrones", fontsize=9)
    X = 10.4
    for k in range(4):
        x = X + 0.5 + 0.73 * k
        c.cable((x - 0.2, 1.15), (x + 0.2, 1.15), color=VIOLETA, lw=2)
        bola(c, x, 0.55, "", r=0.16, col=NARANJA, relleno=FONDO)
        c.flecha((x, 0.72), (x, 1.1), VIOLETA, 1.2)
    c.texto(X + 1.6, 1.75, "nivel aceptor, 0,05 eV\narriba de la banda", fontsize=8.5, color=VIOLETA)
    c.texto(X + 1.6, -0.9, "conducen huecos", fontsize=9)
    return _fin()


def fotones():
    c = Lienzo((-0.4, 13.2), (-0.9, 3.6), 0.58)
    for X, t in ((1.6, "fotodiodo, celda solar"), (8.4, "LED")):
        c.ax.add_patch(Rectangle((X, 2.2), 2.8, 0.7, fc=FONDO, ec=AZUL, lw=1.6))
        c.ax.add_patch(Rectangle((X, 0), 2.8, 0.7, fc=AZUL, alpha=0.4, ec=AZUL, lw=1.6))
        c.texto(X + 1.4, 3.3, t, weight="bold")
    foton(c, (-0.3, 1.45), (2.7, 1.45), "$hf \\geq E_g$")
    bola(c, 3.0, 2.42, "−", r=0.16)
    bola(c, 3.0, 0.5, "", r=0.16, col=NARANJA, relleno=FONDO)
    c.flecha((3.0, 0.68), (3.0, 2.24), AZUL, 1.8)
    bola(c, 9.8, 2.42, "−", r=0.16)
    bola(c, 9.8, 0.5, "", r=0.16, col=NARANJA, relleno=FONDO)
    c.flecha((9.8, 2.24), (9.8, 0.68), AZUL, 1.8)
    foton(c, (10.1, 1.45), (13.0, 1.45), "$hf \\approx E_g$")
    c.texto(3.0, -0.5, "entra luz, sale un par", fontsize=9, color=GRIS)
    c.texto(9.8, -0.5, "se juntan, sale luz", fontsize=9, color=GRIS)
    return _fin()
