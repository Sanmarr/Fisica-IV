"""Figuras de la unidad 1: dinámica relativista. Usa el kit de diagramas.py."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, Polygon

from diagramas import Lienzo, _fin, bloque
from estilo import (AGUA, AZUL, AZUL_SUAVE, FONDO, GRIS, GRIS_SUAVE, NARANJA,
                    NARANJA_SUAVE, TINTA, VIOLETA)


# ---------------------------------------------------------------- piezas
def bola(c, x, y, s="", r=0.26, col=AZUL, relleno=AZUL_SUAVE, tam=9):
    c.ax.add_patch(Circle((x, y), r, fc=relleno, ec=col, lw=1.6, zorder=4))
    c.texto(x, y, s, fontsize=tam)


def foton(c, p, q, s="", col=NARANJA, dy=0.3):
    """Flecha ondulada de p a q."""
    p, q = np.array(p, float), np.array(q, float)
    largo = np.hypot(*(q - p))
    e = (q - p) / largo
    n = np.array([-e[1], e[0]])
    t = np.linspace(0, largo - 0.22, 200)
    onda = 0.08 * np.sin(2 * np.pi * t / 0.3)
    xy = p + np.outer(t, e) + np.outer(onda, n)
    c.ax.plot(xy[:, 0], xy[:, 1], color=col, lw=1.6, zorder=3)
    c.flecha(q - 0.24 * e, q, col)
    if s:
        m = (p + q) / 2
        c.texto(m[0], m[1] + dy, s, color=col)


def separador(c, x, y0, y1):
    c.cable((x, y0), (x, y1), color=GRIS, lw=1, ls="--")


# ---------------------------------------------------------------- sistemas y gamma
def marcos():
    c = Lienzo((-1.0, 8.6), (-0.9, 3.4), 0.7)
    c.flecha((0, 0), (0, 3))
    c.flecha((0, 0), (8.2, 0))
    c.texto(-0.35, 2.9, "$y$")
    c.texto(8.4, -0.3, "$x$")
    c.texto(0.4, 2.9, "S", weight="bold", fontsize=12)
    c.texto(-0.3, -0.3, "$O$")
    c.flecha((3, 0), (3, 3), AZUL)
    c.flecha((3, 0.04), (7.4, 0.04), AZUL)
    c.texto(2.65, 2.9, "$y'$", color=AZUL)
    c.texto(7.3, -0.3, "$x'$", color=AZUL)
    c.texto(3.45, 2.9, "S'", weight="bold", fontsize=12, color=AZUL)
    c.texto(3, -0.3, "$O'$", color=AZUL)
    c.flecha((3.1, 2.2), (4.5, 2.2), AZUL, 2.2)
    c.texto(4.75, 2.2, "$v$: velocidad de S' vista desde S", ha="left", color=AZUL)
    bola(c, 5.2, 1.05, "$m$", col=NARANJA, relleno=NARANJA_SUAVE)
    c.flecha((5.46, 1.05), (6.6, 1.05), NARANJA, 2.2)
    c.texto(6.75, 1.05, "$u$ (desde S)\n$u'$ (desde S')", ha="left", color=NARANJA, fontsize=9)
    return _fin()


def gamma():
    fig, ax = plt.subplots(figsize=(6.4, 3))
    b = np.linspace(0, 0.9965, 500)
    ax.plot(b, 1 / np.sqrt(1 - b ** 2), color=AZUL)
    ax.axvline(1, color=GRIS, ls="--", lw=1)
    ax.text(1.01, 7.2, "$c$", color=GRIS)
    ax.axvspan(0, 0.1, color=GRIS, alpha=0.18, lw=0)
    ax.text(0.015, 2.3, "Newton\nalcanza", fontsize=8.5, color=GRIS)
    for v, dx in ((0.6, -0.02), (0.8, -0.02), (0.99, -0.02)):
        g = 1 / np.sqrt(1 - v ** 2)
        ax.plot(v, g, "o", color=NARANJA)
        ax.text(v + dx, g + 0.25, f"({v:g}; {g:.2f})".replace(".", ","), ha="right", fontsize=9, color=NARANJA)
    ax.set(xlabel="$u/c$", ylabel="$\\gamma$", xlim=(0, 1.05), ylim=(0, 8))
    return _fin()


# ---------------------------------------------------------------- momento
def choque_simetrico():
    c = Lienzo((0, 12.6), (-0.3, 4.2), 0.66)
    for y, s, vi, vd, vf in ((3.0, "S'", "0,6c", "0,6c", "quieta"), (0.8, "S", "0,882c", "quieta", "0,6c")):
        c.texto(0.4, y, s, weight="bold", fontsize=13)
        bola(c, 2, y, "$m$")
        c.flecha((2.3, y), (3.4, y), AZUL, 2)
        c.texto(2.85, y + 0.32, vi, color=AZUL)
        bola(c, 5.6, y, "$m$")
        if vd != "quieta":
            c.flecha((5.3, y), (4.2, y), AZUL, 2)
            c.texto(4.75, y + 0.32, vd, color=AZUL)
        else:
            c.texto(5.6, y + 0.5, vd, color=GRIS, fontsize=9)
        separador(c, 7.2, y - 0.8, y + 0.8)
        bola(c, 9, y, "$M$", 0.4, NARANJA, NARANJA_SUAVE, 11)
        if vf != "quieta":
            c.flecha((9.4, y), (10.6, y), NARANJA, 2)
            c.texto(10.0, y + 0.32, vf, color=NARANJA)
        else:
            c.texto(9, y + 0.65, vf, color=GRIS, fontsize=9)
    c.texto(3.8, 4.05, "antes", color=GRIS)
    c.texto(9, 4.05, "después", color=GRIS)
    return _fin()


def momento():
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    b = np.linspace(0, 0.985, 400)
    ax.plot(b, b / np.sqrt(1 - b ** 2), color=AZUL, label="$p = \\gamma m u$")
    ax.plot([0, 1], [0, 1], "--", color=GRIS, label="$p = m u$ (Newton)")
    ax.axvline(1, color=GRIS, ls=":", lw=1)
    ax.set(xlabel="$u/c$", ylabel="$p/(mc)$", xlim=(0, 1.05), ylim=(0, 5))
    ax.legend(loc="upper left")
    return _fin()


def fuerza_constante():
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    t = np.linspace(0, 4, 300)
    ax.plot(t, t / np.sqrt(1 + t ** 2), color=AZUL, label="relativista")
    ax.plot(t, t, "--", color=GRIS, label="Newton: $u = Ft/m$")
    ax.axhline(1, color=NARANJA, ls=":", lw=1.4)
    ax.text(3.85, 1.05, "$c$", color=NARANJA)
    ax.set(xlabel="$F\\,t/(mc)$", ylabel="$u/c$", xlim=(0, 4), ylim=(0, 1.6))
    ax.legend(loc="lower right")
    return _fin()


# ---------------------------------------------------------------- energía
def energia():
    fig, ax = plt.subplots(figsize=(6.4, 3))
    b = np.linspace(0, 0.97, 400)
    ax.plot(b, 1 / np.sqrt(1 - b ** 2) - 1, color=AZUL, label="$K = (\\gamma - 1)\\,mc^2$")
    b2 = np.linspace(0, 1.9, 100)
    ax.plot(b2, b2 ** 2 / 2, "--", color=GRIS, label="$K = \\frac{1}{2} m u^2$ (Newton)")
    ax.axvline(1, color=NARANJA, ls=":", lw=1.4)
    ax.text(1.02, 1.8, "$c$", color=NARANJA)
    ax.set(xlabel="$u/c$", ylabel="$K/(mc^2)$", xlim=(0, 2), ylim=(0, 2))
    ax.legend(loc="lower right")
    return _fin()


def triangulo():
    c = Lienzo((-0.6, 12.4), (-0.9, 3.4), 0.62)
    for x, (h, a, b, tit) in ((0.3, ("$E$", "$mc^2$", "$pc$", "partícula")), (7.1, ("$|Z|$", "$R$", "$X$", "impedancia"))):
        col, rel = (AZUL, AZUL_SUAVE) if x < 1 else (GRIS, GRIS_SUAVE)
        c.ax.add_patch(Polygon([(x, 0), (x + 3.6, 0), (x + 3.6, 2.5)], closed=True, fc=rel, ec=col, lw=1.8, zorder=2))
        c.cable((x + 3.35, 0), (x + 3.35, 0.25), (x + 3.6, 0.25), color=col, lw=1)
        c.texto(x + 1.55, 1.55, h, fontsize=13)
        c.texto(x + 1.8, -0.4, a, fontsize=12)
        c.texto(x + 4.1, 1.2, b, fontsize=12)
        c.texto(x + 1.0, 3.0, tit, color=GRIS)
    return _fin()


# ---------------------------------------------------------------- fuerza y campos
def fuerza_aceleracion():
    """u = 0,8c en x; F a 45 grados. La aceleración se calcula con la fórmula."""
    F = np.array([1.0, 1.0]) * 1.7
    b = np.array([0.8, 0.0])
    a = F - (F @ b) * b
    c = Lienzo((-0.8, 5.6), (-0.7, 2.6), 0.85)
    c.flecha((0, 0), (3.8, 0), GRIS, 2)
    c.texto(4.0, 0, "$u = 0{,}8c$", color=GRIS, ha="left")
    c.flecha((0, 0), tuple(F), AZUL, 2.4)
    c.texto(F[0] + 0.15, F[1] + 0.1, "$F$ (45°)", color=AZUL, ha="left")
    c.flecha((0, 0), tuple(a), NARANJA, 2.4)
    ang = np.degrees(np.arctan2(a[1], a[0]))
    c.texto(a[0] - 0.05, a[1] + 0.3, f"$a$ ({ang:.0f}°)", color=NARANJA)
    bola(c, 0, 0, "", 0.12)
    c.texto(0, -0.38, "$m$")
    return _fin()


def _campo(c, xs, ys, hacia_afuera=False):
    for x in xs:
        for y in ys:
            c.ax.add_patch(Circle((x, y), 0.1, fc=FONDO, ec=AGUA, lw=1.1, zorder=1))
            if hacia_afuera:
                c.ax.add_patch(Circle((x, y), 0.03, color=AGUA, zorder=1))
            else:
                c.cable((x - 0.06, y - 0.06), (x + 0.06, y + 0.06), color=AGUA, lw=1)
                c.cable((x - 0.06, y + 0.06), (x + 0.06, y - 0.06), color=AGUA, lw=1)


def circular():
    """Electrón en un campo entrante: gira en sentido horario."""
    c = Lienzo((-2.6, 5.4), (-2.3, 2.3), 0.68)
    _campo(c, np.arange(-2.2, 2.3, 0.88), np.arange(-1.9, 2.0, 0.95))
    c.ax.add_patch(Circle((0, 0), 1.6, fc="none", ec=AZUL, lw=1.4, ls="--", zorder=2))
    c.cable((0, 0), (-1.13, -1.13), color=GRIS, lw=1.2)
    c.texto(-0.4, -0.75, "$R$", color=GRIS)
    c.flecha((0, 1.6), (0, 0.55), NARANJA, 2.2)
    c.texto(-0.28, 1.05, "$F$", color=NARANJA)
    c.flecha((0, 1.6), (1.35, 1.6), AZUL, 2.2)
    c.texto(1.55, 1.6, "$u$", color=AZUL)
    bola(c, 0, 1.6, "$e^-$", 0.24)
    c.texto(2.9, 0.9, "$F$ es perpendicular a $u$:\n$F\\cdot u = 0$", ha="left", color=NARANJA)
    c.texto(2.9, -0.4, "la rapidez no cambia,\nentonces $\\gamma$ tampoco", ha="left", color=AZUL)
    c.texto(2.9, -1.5, "× : $B$ entra en la hoja", ha="left", color=AGUA)
    return _fin()


def neumann():
    """Selector de velocidades y arco de circunferencia fuera de las placas."""
    c = Lienzo((-0.6, 11.4), (-2.4, 2.6), 0.66)
    _campo(c, np.arange(0.2, 8.2, 1.0), (-1.4, 1.4))
    c.cable((1.2, 0.35), (4.2, 0.35), lw=3)
    c.cable((1.2, -0.35), (4.2, -0.35), lw=3)
    c.texto(2.7, 0.75, "$V$ entre placas, separación $d$", fontsize=9)
    c.cable((0.2, 0), (4.2, 0), color=AZUL, lw=1.8)
    bola(c, 0.1, 0, "$e^-$", 0.24)
    r, L = 4.6, 3.6
    x = np.linspace(0, L, 80)
    y = -(r - np.sqrt(r ** 2 - x ** 2))
    c.ax.plot(4.2 + x, y, color=AZUL, lw=1.8)
    c.cable((4.2, 0), (7.8, 0), color=GRIS, lw=1, ls="--")
    c.cable((7.8, -2.1), (7.8, 1.8), lw=2.6)
    c.texto(7.8, 2.15, "placa", fontsize=9)
    c.flecha((6.0, 0.35), (7.75, 0.35), GRIS, 1)
    c.flecha((6.0, 0.35), (4.25, 0.35), GRIS, 1)
    c.texto(6.0, 0.62, "$\\ell$", color=GRIS)
    c.flecha((8.1, -0.9), (8.1, 0), NARANJA, 1.4)
    c.flecha((8.1, -0.9), (8.1, y[-1]), NARANJA, 1.4)
    c.texto(8.4, -0.85, "$y$", color=NARANJA, fontsize=12)
    c.texto(8.9, 1.3, "adentro: $E$ y $B$", ha="left", fontsize=9)
    c.texto(8.9, 0.8, "afuera: solo $B$", ha="left", fontsize=9)
    c.texto(2.7, -0.85, "va derecho", color=AZUL, fontsize=9)
    c.texto(5.6, -1.0, "arco de radio $r$", color=AZUL, fontsize=9)
    return _fin()


# ---------------------------------------------------------------- choques y desintegraciones
def choque_pegado():
    c = Lienzo((0, 11.4), (-0.9, 1.3), 0.7)
    bola(c, 0.9, 0, "$m_0$", 0.32)
    c.flecha((1.25, 0), (2.5, 0), AZUL, 2)
    c.texto(1.9, 0.35, "$K = 2m_0c^2$", color=AZUL, fontsize=9)
    bola(c, 4.2, 0, "$2m_0$", 0.42)
    c.texto(4.2, -0.68, "quieta", color=GRIS, fontsize=9)
    separador(c, 5.7, -0.8, 1.0)
    bola(c, 7.4, 0, "$M$", 0.5, NARANJA, NARANJA_SUAVE, 11)
    c.flecha((7.95, 0), (9.3, 0), NARANJA, 2)
    c.texto(9.5, 0, "$K_M$, $p_M$ = ?", color=NARANJA, ha="left")
    c.texto(2.6, 1.1, "antes", color=GRIS)
    c.texto(8.2, 1.1, "después", color=GRIS)
    return _fin()


def meson():
    c = Lienzo((0, 12.4), (-1.5, 4.0), 0.64)
    for y in (3.0, 0.0):
        bola(c, 1.5, y, "$\\pi^0$", 0.32)
        c.flecha((1.85, y), (3.1, y), AZUL, 2)
        separador(c, 4.4, y - 0.9, y + 0.8)
    c.texto(0.4, 3.0, "a)", weight="bold")
    c.texto(0.4, 0.0, "b)", weight="bold")
    foton(c, (7.6, 3), (10.4, 3), "$E_1$")
    foton(c, (7.2, 3), (5.6, 3), "$E_2$")
    c.cable((6, 0), (10.6, 0), color=GRIS, lw=1, ls="--")
    foton(c, (6, 0), (9.4, 1.2), "$E_1$", dy=0.4)
    foton(c, (6, 0), (9.4, -1.2), "$E_2$", dy=-0.4)
    c.ax.add_patch(Arc((6, 0), 3.2, 3.2, theta1=0, theta2=19.4, color=GRIS))
    c.ax.add_patch(Arc((6, 0), 3.2, 3.2, theta1=-19.4, theta2=0, color=GRIS))
    c.texto(7.85, 0.28, "$\\theta$", fontsize=9)
    c.texto(7.85, -0.28, "$\\theta$", fontsize=9)
    return _fin()


def pion():
    c = Lienzo((0, 11.4), (-0.9, 1.3), 0.7)
    bola(c, 2.2, 0, "$\\pi^-$", 0.38)
    c.texto(2.2, -0.68, "quieto", color=GRIS, fontsize=9)
    separador(c, 4.4, -0.8, 1.0)
    foton(c, (7.0, 0), (5.2, 0), "$\\bar{\\nu}$", dy=0.38)
    bola(c, 8.0, 0, "$\\mu^-$", 0.34, NARANJA, NARANJA_SUAVE)
    c.flecha((8.4, 0), (9.8, 0), NARANJA, 2)
    c.texto(9.1, 0.38, "$p_\\mu = p_\\nu$", color=NARANJA)
    c.texto(2.2, 1.1, "antes", color=GRIS)
    c.texto(7.6, 1.1, "después", color=GRIS)
    return _fin()


def umbral():
    c = Lienzo((0, 13.6), (-1.0, 4.4), 0.64)
    for y, s in ((3.0, "laboratorio"), (0.2, "centro\nde masa")):
        c.texto(0.9, y, s, weight="bold")
        separador(c, 7.0, y - 0.9, y + 0.9)
    bola(c, 2.8, 3, "$p$", 0.3)
    c.flecha((3.15, 3), (4.5, 3), AZUL, 2)
    c.texto(3.8, 3.35, "$K_u$", color=AZUL)
    bola(c, 5.8, 3, "$p$", 0.3)
    bola(c, 2.8, 0.2, "$p$", 0.3)
    c.flecha((3.15, 0.2), (4.1, 0.2), AZUL, 2)
    bola(c, 5.8, 0.2, "$p$", 0.3)
    c.flecha((5.45, 0.2), (4.5, 0.2), AZUL, 2)
    for y in (3.0, 0.2):
        for dx, dy, s in ((-0.31, 0.31, "$p$"), (0.31, 0.31, "$p$"), (-0.31, -0.31, "$p$"), (0.31, -0.31, "$\\bar{p}$")):
            bola(c, 9.2 + dx, y + dy, s, 0.29, NARANJA, NARANJA_SUAVE)
    c.flecha((9.95, 3), (11.3, 3), NARANJA, 2)
    c.texto(11.5, 3, "los 4 juntos,\ncon la misma $u$", ha="left", color=NARANJA, fontsize=9)
    c.texto(10.2, 0.2, "los 4 quietos", ha="left", color=NARANJA, fontsize=9)
    c.texto(4.3, 4.25, "antes", color=GRIS)
    c.texto(9.2, 4.25, "después", color=GRIS)
    return _fin()


def recorrido():
    """Mapa del capítulo en dos filas."""
    c = Lienzo((-0.1, 14.5), (-2.4, 0.8), 0.66)
    fila1 = [("Dos sistemas", "S, S' y γ"), ("Momento", "p = γmu"), ("Energía", "E, K y mc²"), ("Triángulo", "E² = (pc)² + (mc²)²")]
    fila2 = [("Fuerza", "F ya no es ma"), ("Otro sistema", "p y E de S a S'"), ("Choques", "conservar p y E"), ("Umbral", "crear partículas")]
    w, sep = 3.2, 0.55
    for fila, y in ((fila1, 0), (fila2, -1.7)):
        for k, (t, s) in enumerate(fila):
            x = w / 2 + k * (w + sep)
            fin = y < 0 and k >= 2
            bloque(c, x, y, w, 1.1, t, s, NARANJA_SUAVE if fin else AZUL_SUAVE, NARANJA if fin else AZUL)
            if k < 3:
                c.flecha((x + w / 2, y), (x + w / 2 + sep, y))
    xf = w / 2 + 3 * (w + sep)
    c.cable((xf, -0.55), (xf, -0.85), (w / 2, -0.85))
    c.flecha((w / 2, -0.85), (w / 2, -1.15))
    return _fin()
