"""Figuras de la unidad 5: Schrödinger en una dimensión.
Las funciones de onda están calculadas, no dibujadas a mano. Energías en eV, longitudes en Å."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

import diagramas as DG
from diagramas import Lienzo, _fin
from diagramas_u2 import coma
from estilo import (AGUA, AZUL, AZUL_SUAVE, FONDO, GRIS, GRIS_SUAVE, NARANJA,
                    NARANJA_SUAVE, TINTA, VIOLETA)

K1 = 0.5123            # sqrt(2 m_e · 1 eV) / hbar, en 1/Å


def k(E):
    return K1 * np.sqrt(E)


def recorrido():
    return DG.recorrido([
        [("La ecuación", "qué dice y qué exige", False), ("Pozo infinito", "niveles discretos", True),
         ("Pared finita", "la onda se mete", True), ("Trascendentes", "niveles por gráfico", True)],
        [("Corriente J", "contar partículas", True), ("Escalón", "R y T", True),
         ("Barrera", "efecto túnel", False), ("Cajas 2D y 3D", "degeneración", True)]])


def _sin_marco(ax):
    ax.set(xticks=[], yticks=[])
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)


def dos_formas():
    """Oscila donde E > U, decae donde E < U."""
    fig, ax = plt.subplots(figsize=(7, 2.9))
    _sin_marco(ax)
    x1, x2 = np.linspace(-9, 0, 500), np.linspace(0, 6, 300)
    a, kk = 0.55, 1.5
    ph = np.arctan(-kk / a)
    ax.plot([-9, 0, 0, 6], [0, 0, 2.6, 2.6], color=TINTA, lw=2.2)
    ax.plot([-9, 6], [1.5, 1.5], color=GRIS, lw=1, ls="--")
    A = 0.62
    ax.plot(x1, 1.5 + A * np.sin(kk * x1 + ph) / 1, color=AZUL)
    ax.plot(x2, 1.5 + A * np.sin(ph) * np.exp(-a * x2), color=NARANJA)
    ax.text(-4.5, 2.75, "$E > U$: oscila", color=AZUL, ha="center", fontsize=11)
    ax.text(3.0, 0.35, "$E < U$: decae", color=NARANJA, ha="center", fontsize=11)
    ax.text(6.1, 2.6, "$U_0$", va="center", fontsize=11)
    ax.text(6.1, 1.5, "$E$", va="center", color=GRIS, fontsize=11)
    ax.set(xlim=(-9, 6.7), ylim=(-0.2, 3.1))
    return _fin()


def pozo_infinito():
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 4.0))
    x = np.linspace(0, 1, 400)
    for a, cuad in zip(ax, (False, True)):
        for n in (1, 2, 3):
            y = np.sin(n * np.pi * x)
            a.plot([0, 1], [n * n] * 2, color=GRIS, lw=1, ls="--")
            a.plot(x, n * n + (1.25 * y ** 2 if cuad else 0.95 * y), color=NARANJA if cuad else AZUL)
            a.text(1.09, n * n, f"$E_{n}$" + (f" = {n * n}$E_1$" if n > 1 else ""), va="center", fontsize=9.5)
        a.plot([0, 0], [0, 11.4], color=TINTA, lw=3)
        a.plot([1, 1], [0, 11.4], color=TINTA, lw=3)
        a.plot([0, 1], [0, 0], color=TINTA, lw=1.5)
        _sin_marco(a)
        a.text(0, -0.75, "0", ha="center")
        a.text(1, -0.75, "$L$", ha="center")
        a.set(xlim=(-0.1, 1.5), ylim=(-1.1, 11.6))
    ax[0].set_title("$\\psi_n(x)$", loc="center")
    ax[1].set_title("$|\\psi_n|^2$: dónde puede estar", loc="center")
    return _fin()


def _biseccion(f, a, b):
    for _ in range(80):
        m = (a + b) / 2
        a, b = (a, m) if f(a) * f(m) <= 0 else (m, b)
    return (a + b) / 2


def _semi(L=3.0, U0=20.0):
    f = lambda E: k(E) * np.cos(k(E) * L) + k(U0 - E) * np.sin(k(E) * L)
    return [_biseccion(f, a, b) for a, b in ((1, 6), (8, 18))]


def semi_infinito():
    L, U0 = 3.0, 20.0
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    ax.plot([0, 0, L, L, 7.4], [23.5, 0, 0, U0, U0], color=TINTA, lw=2.4)
    x = np.linspace(0, 7.4, 900)
    for E, n in zip(_semi(), (1, 2)):
        al = k(U0 - E)
        psi = np.where(x < L, np.sin(k(E) * x), np.sin(k(E) * L) * np.exp(-al * (x - L)))
        ax.plot([0, 7.4], [E, E], color=GRIS, lw=1, ls="--")
        ax.plot(x[x <= L], E + 2.9 * psi[x <= L], color=AZUL)
        ax.plot(x[x >= L], E + 2.9 * psi[x >= L], color=NARANJA)
        ax.text(7.5, E, f"$E_{n}$", va="center")
    ax.text(7.5, U0, "$U_0$", va="center")
    ax.text(-0.15, 22.5, "$\\infty$", ha="right", fontsize=13)
    for t, xx in (("0", 0), ("$L$", L)):
        ax.text(xx, -1.6, t, ha="center")
    ax.text(5.3, 6.4, "se mete en la pared", color=NARANJA, ha="center", fontsize=9.5)
    _sin_marco(ax)
    ax.set(xlim=(-0.7, 8.1), ylim=(-2.4, 24))
    return _fin()


def grafico_trascendente():
    """tan(kL) contra -k/alfa para el pozo semiinfinito."""
    L, U0 = 3.0, 20.0
    fig, ax = plt.subplots(figsize=(6.8, 3.4))
    E = np.linspace(0.02, U0 - 0.02, 5000)
    t = np.tan(k(E) * L)
    t[np.abs(t) > 14] = np.nan
    ax.plot(E, t, color=AZUL, label="$\\tan(kL)$")
    ax.plot(E, -np.sqrt(E / (U0 - E)), color=NARANJA, label="$-\\sqrt{E/(U_0 - E)}$")
    for q, e in enumerate(_semi(), 1):
        ax.plot(e, -np.sqrt(e / (U0 - e)), "o", color=TINTA, zorder=5)
        ax.annotate(f"$E_{q}$ = " + coma(round(e, 2)) + " eV", (e, -np.sqrt(e / (U0 - e))),
                    (e + 0.6, -3.6), fontsize=9.5, arrowprops=dict(arrowstyle="-", color=GRIS))
    ax.axhline(0, color=GRIS, lw=0.8)
    ax.set(xlabel="$E$ (eV)", ylim=(-6, 6), xlim=(0, 20), xticks=range(0, 21, 4))
    ax.legend(loc="upper right")
    return _fin()


def finito_vs_infinito():
    """Primeros estados de un pozo finito simétrico."""
    L, U0 = 3.0, 20.0
    f = {1: lambda E: k(E) * np.sin(k(E) * L / 2) - k(U0 - E) * np.cos(k(E) * L / 2),
         0: lambda E: k(E) * np.cos(k(E) * L / 2) + k(U0 - E) * np.sin(k(E) * L / 2)}
    Es = [_biseccion(f[1], 1, 5), _biseccion(f[0], 6, 13), _biseccion(f[1], 17, 19.9)]
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    h = L / 2
    ax.plot([-5, -h, -h, h, h, 5], [U0, U0, 0, 0, U0, U0], color=TINTA, lw=2.4)
    x = np.linspace(-5, 5, 1201)
    for q, E in enumerate(Es):
        par = q % 2 == 0
        tr = np.cos if par else np.sin
        al = k(U0 - E)
        borde = tr(k(E) * h)
        psi = np.where(np.abs(x) < h, tr(k(E) * x),
                       borde * np.exp(-al * (np.abs(x) - h)) * (1 if par else np.sign(x)))
        ax.plot([-5, 5], [E, E], color=GRIS, lw=1, ls="--")
        ax.plot(x, E + 2.3 * psi, color=AZUL if par else VIOLETA)
        ax.text(5.15, E, "par" if par else "impar", va="center", fontsize=9.5, color=AZUL if par else VIOLETA)
    ax.text(-5.15, U0, "$U_0$", va="center", ha="right")
    ax.text(-h, -1.7, "$-L/2$", ha="center")
    ax.text(h, -1.7, "$L/2$", ha="center")
    _sin_marco(ax)
    ax.set(xlim=(-5.8, 6), ylim=(-2.4, 23))
    return _fin()


def pozo_con_barrera():
    """Pozo infinito de -a a a con una barrera U0 entre -b y b (a = 5 Å, b = 1 Å, U0 = 5 eV)."""
    a, b, U0 = 5.0, 1.0, 5.0
    f = {1: lambda E: k(E) * np.cos(k(E) * (a - b)) - k(E - U0) * np.tan(k(E - U0) * b) * np.sin(k(E) * (a - b)),
         0: lambda E: k(E) * np.cos(k(E) * (a - b)) + k(E - U0) / np.tan(k(E - U0) * b) * np.sin(k(E) * (a - b))}
    Es = [(_biseccion(f[1], 5.05, 5.6), 1), (_biseccion(f[0], 6, 7.5), 0), (_biseccion(f[1], 10, 12), 1)]
    x = np.linspace(-a, a, 1201)
    fig, ax = plt.subplots(figsize=(6.8, 3.6))
    ax.plot([-a, -a, -b, -b, b, b, a, a], [13.8, 0, 0, U0, U0, 0, 0, 13.8], color=TINTA, lw=2.4)
    for E, par in Es:
        be, q = k(E - U0), k(E)
        tr = np.cos if par else np.sin
        F = tr(be * b) / np.sin(q * (a - b))
        lado = F * np.sin(q * (a - np.abs(x)))
        psi = np.where(np.abs(x) < b, tr(be * x), lado * (1 if par else np.sign(x)))
        psi = psi / np.abs(psi).max()
        col = AZUL if par else VIOLETA
        ax.plot([-a, a], [E, E], color=GRIS, lw=1, ls="--")
        ax.plot(x, E + 1.15 * psi, color=col)
        ax.text(a + 0.25, E, coma(round(E, 2)) + " eV, " + ("par" if par else "impar"), va="center", fontsize=9, color=col)
    for t, xx in (("$-a$", -a), ("$-b$", -b), ("$b$", b), ("$a$", a)):
        ax.text(xx, -1.1, t, ha="center")
    ax.text(0, 2.2, "$U_0$ = 5 eV", ha="center", fontsize=9.5)
    _sin_marco(ax)
    ax.set(xlim=(-5.8, 8), ylim=(-1.6, 14))
    return _fin()


def espectros():
    """Un potencial con las tres situaciones de espectro."""
    c = Lienzo((-6.4, 9.8), (-0.6, 5.4), 0.6)
    c.cable((-5, 3.6), (-1.2, 3.6), (-1.2, 0), (1.2, 0), (1.2, 1.9), (5, 1.9), lw=2.6)
    c.texto(-5.3, 3.6, "$U_1$", ha="right", fontsize=11)
    c.texto(5.2, 1.9, "$U_0$", ha="left", fontsize=11)
    c.cable((-1.2, 1.0), (1.2, 1.0), color=AZUL, lw=2)
    c.texto(5.2, 0.9, "$E_1$: ligado. Discreto, no degenerado", ha="left", color=AZUL, fontsize=9)
    c.cable((-1.2, 2.8), (5, 2.8), color=AGUA, lw=2)
    c.texto(5.2, 2.8, "$E_2$: se escapa por un lado.\nContinuo, no degenerado", ha="left", color=AGUA, fontsize=9)
    c.cable((-5, 4.6), (5, 4.6), color=NARANJA, lw=2)
    c.texto(5.2, 4.6, "$E_3$: se escapa por los dos.\nContinuo, doblemente degenerado", ha="left", color=NARANJA, fontsize=9)
    c.ax.set_xlim(-6.4, 12.4)
    c.ax.figure.set_size_inches(18.8 * 0.5, 6 * 0.5)
    return _fin()


def _escalon(ax, E, U0, x0=-14, x1=14):
    x = np.linspace(x0, x1, 1500)
    k1 = k(E)
    k2 = k(E - U0 + 0j)
    B, C = (k1 - k2) / (k1 + k2), 2 * k1 / (k1 + k2)
    psi = np.where(x < 0, np.exp(1j * k1 * x) + B * np.exp(-1j * k1 * x), C * np.exp(1j * k2 * x))
    return x, np.abs(psi) ** 2


def escalon():
    """Escalón: potencial y densidad de probabilidad en los dos casos."""
    fig, ax = plt.subplots(1, 2, figsize=(7.6, 3.3))
    for a, E, tit in ((ax[0], 6.0, "$E > U_0$: parte pasa, parte vuelve"), (ax[1], 3.0, "$E < U_0$: vuelve todo")):
        x, P = _escalon(a, E, 4.0)
        a.plot([-14, 0, 0, 14], [0, 0, 4, 4], color=TINTA, lw=2.2)
        a.plot([-14, 14], [E, E], color=GRIS, lw=1, ls="--")
        a.text(14.4, E, "$E$", va="center", color=GRIS)
        a.text(14.4, 4, "$U_0$", va="center")
        a.plot(x[x <= 0], 8 + 0.8 * P[x <= 0], color=AZUL, lw=1.6)
        a.plot(x[x >= 0], 8 + 0.8 * P[x >= 0], color=NARANJA, lw=1.9)
        a.plot([-14, 14], [8, 8], color=GRIS, lw=0.8)
        a.text(-14, 11.7, "$|\\psi|^2$", fontsize=10, color=GRIS)
        _sin_marco(a)
        a.set_title(tit, fontsize=10.5, loc="center")
        a.set(xlim=(-14.5, 17.5), ylim=(-0.4, 12.6))
    return _fin()


def escalon_niquel():
    c = Lienzo((-6.2, 10.4), (-2.0, 3.6), 0.6)
    c.cable((-5.5, 0), (0, 0), (0, -1.3), (5.5, -1.3), lw=2.6)
    c.cable((-5.5, 2.3), (5.5, 2.3), color=NARANJA, lw=2)
    c.texto(5.7, 2.3, "$E = 54$ eV (la total no cambia)", ha="left", color=NARANJA, fontsize=9.5)
    c.texto(5.7, -1.3, "$U = -10$ eV", ha="left", fontsize=9.5)
    c.texto(-5.5, -0.35, "$U = 0$", ha="left", fontsize=9.5)
    for x, y, s in ((-3, 0, "$K_I$ = 54 eV"), (3, -1.3, "$K_{II}$ = 64 eV")):
        c.flecha((x, y), (x, 2.3), AZUL, 1.8)
        c.texto(x + 0.2, 0.9, s, ha="left", color=AZUL)
    c.texto(-2.75, 3.1, "vacío", weight="bold")
    c.texto(2.75, 3.1, "níquel", weight="bold")
    c.cable((0, -1.9), (0, 3.4), color=GRIS, lw=0.9, ls="--")
    return _fin()


def barrera():
    """Una onda que atraviesa una barrera con E < U."""
    E, U, a = 5.0, 8.0, 2.4
    q, al = k(E), k(U - E)
    x = np.linspace(-11, 13, 2400)
    F = 1.0
    C = F / 2 * np.exp((1j * q - al) * a) * (1 + 1j * q / al)
    D = F / 2 * np.exp((1j * q + al) * a) * (1 - 1j * q / al)
    A = (C * (1 - 1j * al / q) + D * (1 + 1j * al / q)) / 2
    B = C + D - A
    psi = np.where(x < 0, A * np.exp(1j * q * x) + B * np.exp(-1j * q * x),
                   np.where(x < a, C * np.exp(al * x) + D * np.exp(-al * x), F * np.exp(1j * q * x)))
    y = (psi / A * np.exp(0.6j)).real
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    ax.add_patch(Rectangle((0, 0), a, 8, fc=GRIS_SUAVE, ec="none"))
    ax.plot([-11, 0, 0, a, a, 13], [0, 0, 8, 8, 0, 0], color=TINTA, lw=2.2)
    ax.plot([-11, 13], [5, 5], color=GRIS, lw=1, ls="--")
    for m, col in ((x <= 0, AZUL), ((x >= 0) & (x <= a), NARANJA), (x >= a, AGUA)):
        ax.plot(x[m], 5 + 1.5 * y[m], color=col, lw=2)
    ax.text(-5.5, 8.6, "incidente + reflejada", color=AZUL, ha="center", fontsize=9.5)
    ax.text(a / 2, 9.3, "decae", color=NARANJA, ha="center", fontsize=9.5)
    ax.text(8, 8.6, "la que pasó: misma $\\lambda$, menos amplitud", color=AGUA, ha="center", fontsize=9.5)
    ax.text(13.2, 5, "$E$", va="center", color=GRIS)
    ax.text(a + 0.2, 7.6, "$U$", ha="left")
    ax.text(0, -0.95, "0", ha="center")
    ax.text(a, -0.95, "$a$", ha="center")
    _sin_marco(ax)
    ax.set(xlim=(-11.3, 13.9), ylim=(-1.3, 9.9))
    return _fin()


def t_de_barrera():
    """T(E) para electrones y barrera de 8 eV y 5 Å."""
    U, a = 8.0, 5.0
    E = np.linspace(0.02, 30, 3000)
    E = E[np.abs(E - U) > 1e-3]
    s = np.where(E < U, np.sinh(k(np.clip(U - E, 0, None)) * a), np.sin(k(np.clip(E - U, 0, None)) * a))
    T = 1 / (1 + U ** 2 * s ** 2 / (4 * E * np.abs(U - E)))
    fig, ax = plt.subplots(figsize=(6.6, 3.1))
    ax.axvspan(0, U, color=GRIS_SUAVE, lw=0)
    ax.plot(E, np.where(E > U, 1, 0), color=GRIS, ls="--", lw=1.4, label="clásico")
    ax.plot(E, T, color=NARANJA, lw=2.4, label="cuántico")
    for n in (1, 2):
        er = U + (n * np.pi / (a * K1)) ** 2
        ax.plot(er, 1, "o", color=AZUL)
    ax.annotate("resonancias:\npasa todo", (U + (np.pi / (a * K1)) ** 2, 1), (10.3, 0.42), color=AZUL, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=AZUL))
    ax.text(4, 0.55, "túnel", ha="center", color=GRIS)
    ax.set(xlabel="$E$ (eV)", ylabel="$T$", xlim=(0, 30), ylim=(0, 1.08))
    ax.yaxis.set_major_formatter(coma)
    ax.legend(loc="lower right")
    return _fin()


def caja_2d():
    c = Lienzo((-0.4, 11.4), (-0.6, 5.6), 0.6)
    datos = [(2, ["(1,1)"], "fundamental"), (5, ["(1,2)", "(2,1)"], "1.º excitado, degenerado"),
             (8, ["(2,2)"], "2.º excitado"), (10, ["(1,3)", "(3,1)"], "3.º excitado, degenerado")]
    for n, est, s in datos:
        y = 0.5 * n
        for j, e in enumerate(est):
            x = 2.2 + 1.9 * j
            c.cable((x, y), (x + 1.6, y), color=AZUL, lw=2.4)
            c.texto(x + 0.8, y + 0.25, e, fontsize=9)
        c.texto(1.9, y, f"${n}\\,E_0$", ha="right")
        c.texto(6.3, y, s, ha="left", color=GRIS, fontsize=9.5)
    c.flecha((0.4, 1.0), (0.4, 4.0), NARANJA, 2.2)
    c.texto(0.2, 0.55, "fotón: $6E_0$", ha="left", color=NARANJA, fontsize=9.5)
    c.texto(2.2, -0.2, "$(n_x, n_y)$, con $E_0 = h^2/8mL^2$", ha="left", color=GRIS, fontsize=9)
    return _fin()
