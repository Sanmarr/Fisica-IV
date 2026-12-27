"""Figuras de la unidad 2: fotones. Usa el kit de diagramas.py y piezas de la unidad 1."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, Rectangle

from diagramas import Lienzo, _fin, bloque
from diagramas_u1 import bola, foton, separador
from estilo import (AGUA, AZUL, AZUL_SUAVE, FONDO, GRIS, GRIS_SUAVE, NARANJA,
                    NARANJA_SUAVE, TINTA, VIOLETA)

H, C, KB = 6.626e-34, 2.998e8, 1.381e-23


def planck(lam, T):
    """Radiancia espectral del cuerpo negro, en W/m² por metro de longitud de onda."""
    return 2 * np.pi * H * C ** 2 / lam ** 5 / np.expm1(H * C / (lam * KB * T))


def coma(x, pos=None):
    return f"{x:g}".replace(".", ",")


# ---------------------------------------------------------------- mapa
def recorrido():
    c = Lienzo((-0.1, 14.5), (-2.4, 0.8), 0.66)
    fila1 = [("Cuerpo negro", "aparece h"), ("Fotoeléctrico", "la luz viene en granos"),
             ("Rayos X", "el camino inverso"), ("Compton", "el fotón tiene momento")]
    fila2 = [("Crear un par", "un fotón se hace materia"), ("Aniquilar", "materia se hace fotones"),
             ("Absorción", "cuánto frena una pared"), ("Onda y partícula", "cuándo es cada una")]
    w, sep = 3.2, 0.55
    for fila, y in ((fila1, 0), (fila2, -1.7)):
        for k, (t, s) in enumerate(fila):
            x = w / 2 + k * (w + sep)
            toma = t in ("Fotoeléctrico", "Compton", "Crear un par", "Aniquilar")
            bloque(c, x, y, w, 1.1, t, s, NARANJA_SUAVE if toma else AZUL_SUAVE, NARANJA if toma else AZUL)
            if k < 3:
                c.flecha((x + w / 2, y), (x + w / 2 + sep, y))
    xf = w / 2 + 3 * (w + sep)
    c.cable((xf, -0.55), (xf, -0.85), (w / 2, -0.85))
    c.flecha((w / 2, -0.85), (w / 2, -1.15))
    return _fin()


# ---------------------------------------------------------------- cuerpo negro
def cavidad():
    """Un rayo entra por el orificio y rebota adentro, cada vez más débil."""
    c = Lienzo((-2.9, 9.2), (-2.3, 2.3), 0.62)
    c.ax.add_patch(Circle((0, 0), 2.1, fc=GRIS_SUAVE, ec=TINTA, lw=1.4, zorder=1))
    c.ax.add_patch(Circle((0, 0), 1.6, fc=FONDO, ec=TINTA, lw=1.4, zorder=2))
    c.ax.add_patch(Rectangle((1.45, -0.16), 0.8, 0.32, fc=FONDO, ec="none", zorder=2))
    r = 1.58
    ang = np.radians([0, 168, 300, 95, 215, 40, 250])
    P = [(3.6, 0.06)] + [(r * np.cos(a), r * np.sin(a)) for a in ang[1:]]
    for k in range(len(P) - 1):
        c.ax.plot(*zip(P[k], P[k + 1]), color=NARANJA, lw=2.4 - 0.36 * k, alpha=1 - 0.13 * k, zorder=3)
    c.flecha((3.6, 0.06), (2.6, 0.04), NARANJA, 2.2)
    c.texto(3.8, 0.06, "entra luz de cualquier color", ha="left", color=NARANJA)
    c.texto(3.8, 1.4, "pared a temperatura $T$", ha="left", color=GRIS)
    c.cable((3.7, 1.4), (1.6, 1.0), color=GRIS, lw=1)
    c.texto(3.8, -1.2, "en cada rebote una parte se absorbe:\ncasi nada vuelve a encontrar la salida", ha="left")
    return _fin()


def curvas():
    fig, ax = plt.subplots(figsize=(6.6, 3.3))
    lam = np.linspace(60, 2400, 700)
    ax.axvspan(400, 700, color=AGUA, alpha=0.16, lw=0)
    ax.text(550, 113, "visible", ha="center", fontsize=9, color=AGUA)
    for T, col in ((6000, NARANJA), (5000, AZUL), (4000, VIOLETA), (3000, GRIS)):
        y = planck(lam * 1e-9, T) / 1e12
        lm = 2.898e6 / T
        ax.plot(lam, y, color=col, label=f"{T} K, máximo en {lm:.0f} nm")
        ym = planck(lm * 1e-9, T) / 1e12
        ax.plot(lm, ym, "o", color=col)
    ax.legend(loc="upper right")
    ax.set(xlabel="$\\lambda$ (nm)", ylabel="$I(\\lambda, T)$ (kW/m² por nm)", xlim=(0, 2400), ylim=(0, 111))
    return _fin()


def tres_modelos():
    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    T = 5000
    lam = np.linspace(80, 8000, 1500)
    u = H * C / (lam * 1e-9 * KB * T)
    esc = 1e12
    ax.plot(lam, planck(lam * 1e-9, T) / esc, color=AZUL, lw=2.6, label="Planck y los datos")
    ax.plot(lam, 2 * np.pi * C * KB * T / (lam * 1e-9) ** 4 / esc, "--", color=NARANJA, label="Rayleigh-Jeans")
    ax.plot(lam, 2 * np.pi * H * C ** 2 / (lam * 1e-9) ** 5 * np.exp(-u) / esc, ":", color=VIOLETA, lw=2.4, label="Wien")
    ax.set(xlabel="$\\lambda$ (nm)", ylabel="$I$ (kW/m² por nm)", yscale="log", xscale="log",
           xlim=(150, 8000), ylim=(0.05, 3000))
    ax.set_xticks([200, 500, 1000, 2000, 5000])
    ax.xaxis.set_major_formatter(coma)
    ax.xaxis.set_minor_formatter("")
    ax.yaxis.set_major_formatter(coma)
    ax.text(175, 600, "catástrofe\nultravioleta", color=NARANJA, fontsize=9)
    ax.legend(loc="upper right")
    return _fin()


def niveles():
    """Escalones de hf comparados con la energía térmica."""
    c = Lienzo((0, 12.4), (-1.0, 4.0), 0.64)
    for x, paso, tit in ((0.6, 0.3, "onda larga: $hf \\ll k_BT$"), (7.2, 2.4, "onda corta: $hf \\gg k_BT$")):
        c.ax.add_patch(Rectangle((x, 0), 3.0, 0.9, fc=NARANJA_SUAVE, ec="none", zorder=0))
        n = 0
        while n * paso <= 3.01:
            c.cable((x, n * paso), (x + 3.0, n * paso), color=AZUL, lw=1.8)
            n += 1
        c.texto(x + 1.5, 3.6, tit, weight="bold")
        c.texto(x + 3.35, 0.45, "$k_BT$", color=NARANJA, ha="left")
        c.flecha((x - 0.25, 0), (x - 0.25, 3.2), GRIS, 1.2)
        c.texto(x - 0.45, 3.0, "$E$", color=GRIS)
    c.texto(2.1, -0.55, "hay muchos escalones a mano:\nel oscilador se excita y emite", fontsize=9)
    c.texto(8.7, -0.55, "el primer escalón queda lejísimos:\nel oscilador casi nunca emite", fontsize=9)
    c.flecha((8.7, 0), (8.7, 2.4), GRIS, 1.2)
    c.texto(8.9, 1.6, "$hf$", color=GRIS, ha="left")
    return _fin()


# ---------------------------------------------------------------- fotoeléctrico
def pozo_metal():
    """Energía: el fotón paga la salida y lo que sobra es cinética."""
    c = Lienzo((-0.6, 11.6), (-0.6, 4.6), 0.66)
    c.ax.add_patch(Rectangle((0, 0), 3.4, 1.0, fc=AZUL_SUAVE, ec=AZUL, lw=1.4, zorder=1))
    c.texto(1.3, 0.35, "electrones del metal", fontsize=9)
    c.cable((3.4, 1.0), (3.4, 2.6), (8.2, 2.6), color=TINTA)
    c.texto(8.35, 2.6, "afuera, quieto ($K = 0$)", ha="left", fontsize=9)
    c.cable((3.4, 1.0), (8.2, 1.0), color=GRIS, lw=1, ls="--")
    c.cable((2.4, 4.0), (8.2, 4.0), color=GRIS, lw=1, ls="--")
    bola(c, 2.6, 1.0, "$e^-$", 0.24)
    c.flecha((2.6, 1.28), (2.6, 4.0), NARANJA, 2.4)
    c.texto(2.35, 2.9, "$hf$", color=NARANJA, ha="right", fontsize=12)
    foton(c, (0.0, 3.9), (2.2, 1.35))
    c.flecha((5.0, 1.0), (5.0, 2.6), AZUL, 2)
    c.texto(5.2, 1.8, "$\\phi$: lo que cuesta salir", ha="left", color=AZUL)
    c.flecha((5.0, 2.6), (5.0, 4.0), AGUA, 2)
    c.texto(5.2, 3.3, "$K_{máx}$: lo que sobra", ha="left", color=AGUA)
    return _fin()


def _medidor(c, x, y, s):
    c.ax.add_patch(Circle((x, y), 0.36, fc=FONDO, ec=TINTA, lw=1.6, zorder=4))
    c.texto(x, y, s, weight="bold")


def circuito():
    """Célula, amperímetro en serie, voltímetro en paralelo, fuente variable y llave inversora."""
    c = Lienzo((-1.0, 11.6), (-1.1, 5.2), 0.66)
    c.ax.add_patch(Rectangle((1.4, 3.2), 3.4, 1.5, fc=GRIS_SUAVE, ec=TINTA, lw=1.3, zorder=1))
    c.cable((1.9, 3.45), (1.9, 4.45), color=AZUL, lw=4)
    c.cable((4.3, 3.45), (4.3, 4.45), color=AZUL, lw=4)
    c.texto(1.9, 2.92, "emisor", fontsize=9, color=AZUL)
    c.texto(4.3, 2.92, "colector", fontsize=9, color=AZUL)
    foton(c, (3.5, 5.15), (2.05, 4.1))
    c.texto(3.7, 5.1, "luz de frecuencia $f$", ha="left", color=NARANJA, fontsize=9)
    bola(c, 2.75, 3.72, "$e^-$", 0.2, tam=8)
    c.flecha((2.98, 3.72), (3.9, 3.72), AZUL)
    c.cable((1.9, 3.95), (0, 3.95), (0, 0), (1.6, 0))
    c.cable((4.3, 3.95), (6.4, 3.95), (6.4, 0), (4.6, 0))
    _medidor(c, 6.4, 2.9, "A")
    c.cable((0, 1.7), (2.8, 1.7))
    c.cable((3.5, 1.7), (6.4, 1.7))
    _medidor(c, 3.15, 1.7, "V")
    c.nudo(0, 1.7)
    c.nudo(6.4, 1.7)
    bloque(c, 3.1, 0, 3.0, 1.0, "fuente variable", "con llave inversora")
    c.texto(7.2, 2.9, "cuenta los electrones que llegan", ha="left", fontsize=9)
    c.texto(7.2, 1.7, "mide $V$ entre emisor y colector", ha="left", fontsize=9)
    c.texto(7.2, 0.0, "colector (+): junta electrones\ncolector (–): los frena", ha="left", fontsize=9)
    return _fin()


def curvas_iv():
    fig, ejes = plt.subplots(1, 2, figsize=(8.2, 3.1), sharey=True)

    def curva(v, vs, i_sat):
        return np.where(v > -vs, i_sat * (1 - np.exp(-(v + vs) / 0.75)), 0)

    v = np.linspace(-3, 5, 600)
    a, b = ejes
    a.plot(v, curva(v, 1, 1), color=AZUL)
    a.plot(v, curva(v, 1, 2), color=NARANJA)
    a.text(4.9, 1.05, "$I_1$", color=AZUL, ha="right", va="bottom")
    a.text(4.9, 2.05, "$I_2 = 2I_1$", color=NARANJA, ha="right", va="bottom")
    a.annotate("mismo $-V_s$", (-1, 0), (-2.9, 0.75), fontsize=9, arrowprops=dict(arrowstyle="-|>", color=GRIS))
    a.set_title("a) misma $f$, más intensidad")
    b.plot(v, curva(v, 1, 2), color=AZUL)
    b.plot(v, curva(v, 2, 1.35), color=NARANJA)
    b.text(4.9, 2.05, "$f_1$", color=AZUL, ha="right", va="bottom")
    b.text(4.9, 1.4, "$f_2 > f_1$", color=NARANJA, ha="right", va="bottom")
    b.text(-1.0, -0.12, "$-V_{s1}$", color=AZUL, ha="center", va="top", fontsize=9)
    b.text(-2.0, -0.12, "$-V_{s2}$", color=NARANJA, ha="center", va="top", fontsize=9)
    b.set_title("b) misma intensidad, más $f$")
    for ax in ejes:
        ax.axvline(0, color=GRIS, lw=1)
        ax.axhline(0, color=GRIS, lw=1)
        ax.set(xlim=(-3, 5), ylim=(-0.45, 2.5), xlabel="$V$ (colector respecto del emisor)")
        ax.set_xticks([])
        ax.set_yticks([])
    a.set_ylabel("corriente $i$")
    fig.tight_layout()
    return _fin()


def recta_millikan():
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    for phi, col, s in ((2.46, AZUL, "sodio"), (4.31, NARANJA, "cinc")):
        fu = phi / 4.136
        f = np.linspace(fu, 1.9, 50)
        ax.plot(f, 4.136 * f - phi, color=col)
        g = np.linspace(0, fu, 50)
        ax.plot(g, 4.136 * g - phi, "--", color=col, lw=1.2)
        ax.plot(fu, 0, "o", color=col)
        ax.text(fu + 0.04, -0.55, "$f_u$", color=col)
        ax.text(*((0.02, -0.85) if s == "sodio" else (0.16, -4.4)), f"$-\\phi/e$ ({s})", color=col, fontsize=9, va="center")
    ax.text(1.02, 2.35, "sodio", color=AZUL, ha="right")
    ax.text(1.72, 2.35, "cinc", color=NARANJA)
    ax.text(1.42, 1.25, "la pendiente es $h/e$\npara todos los metales", fontsize=9, ha="left", va="top", color=GRIS)
    ax.axhline(0, color=GRIS, lw=1)
    ax.set(xlabel="$f$ ($10^{15}$ Hz)", ylabel="$V_s$ (V)", xlim=(0, 1.9), ylim=(-4.8, 3.8))
    return _fin()


def contacto():
    """Por qué lo que se mide es la función trabajo del colector."""
    c = Lienzo((-0.4, 12.6), (-0.9, 4.9), 0.66)
    c.ax.add_patch(Rectangle((0, -0.4), 2.6, 1.2, fc=AZUL_SUAVE, ec=AZUL, lw=1.4, zorder=1))
    c.ax.add_patch(Rectangle((7.4, -0.4), 2.6, 2.4, fc=NARANJA_SUAVE, ec=NARANJA, lw=1.4, zorder=1))
    c.texto(1.3, 0.1, "emisor", color=AZUL)
    c.texto(8.7, 0.2, "colector", color=NARANJA)
    c.cable((2.6, 0.8), (2.6, 2.1), (7.4, 4.0), (7.4, 2.0), color=TINTA)
    c.flecha((2.05, 0.8), (2.05, 2.1), AZUL, 1.8)
    c.cable((1.7, 2.1), (2.6, 2.1), color=GRIS, lw=1, ls="--")
    c.texto(1.8, 1.45, "$\\phi_E$", color=AZUL, ha="right", fontsize=12)
    c.cable((7.4, 4.0), (10.2, 4.0), color=GRIS, lw=1, ls="--")
    c.flecha((8.3, 2.0), (8.3, 4.0), NARANJA, 1.8)
    c.texto(8.5, 3.0, "$\\phi_C$", color=NARANJA, ha="left", fontsize=12)
    c.cable((2.6, 0.8), (11.3, 0.8), color=GRIS, lw=1, ls="--")
    c.cable((10.0, 2.0), (11.3, 2.0), color=GRIS, lw=1, ls="--")
    c.flecha((10.8, 0.8), (10.8, 2.0), VIOLETA, 1.8)
    c.texto(11.0, 1.4, "$eV_s$: la fuente", color=VIOLETA, ha="left", fontsize=9)
    c.flecha((0.6, 0.8), (0.6, 4.0), AGUA, 2.4)
    c.texto(0.4, 2.6, "$hf$", color=AGUA, ha="right", fontsize=12)
    c.cable((0.6, 4.0), (7.4, 4.0), color=AGUA, lw=1.2, ls="--")
    c.texto(4.4, 4.35, "el más rápido llega justo", color=AGUA, fontsize=9)
    c.texto(5.0, -0.55, "vacío", color=GRIS, fontsize=9)
    return _fin()


# ---------------------------------------------------------------- rayos X
def rayos_x():
    """Forma del espectro continuo (ley de Kramers, sin las líneas del material)."""
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    for kV, col in ((50, NARANJA), (35, AZUL), (20, GRIS)):
        lm = 12.4 / kV
        lam = np.linspace(lm, 2, 500)
        y = (lam / lm - 1) / lam ** 2
        ax.plot(lam, y, color=col)
        ax.plot(lm, 0, "o", color=col)
        k = np.argmax(y)
        ax.text(lam[k] + 0.06, y[k] + 0.08, f"{kV} kV: $\\lambda_{{mín}}$ = {coma(round(lm, 3))} Å", color=col, fontsize=9)
    ax.set(xlabel="$\\lambda$ (Å)", ylabel="intensidad", xlim=(0, 2), ylim=(0, 4.8))
    ax.set_yticks([])
    ax.xaxis.set_major_formatter(coma)
    return _fin()


# ---------------------------------------------------------------- Compton
def compton():
    c = Lienzo((0, 13.4), (-2.2, 2.6), 0.66)
    c.texto(2.6, 2.4, "antes", color=GRIS)
    c.texto(9.2, 2.4, "después", color=GRIS)
    foton(c, (0.3, 0), (2.9, 0), "$E_0$, $\\lambda_0$")
    bola(c, 3.5, 0, "$e^-$", 0.3)
    c.texto(3.5, -0.6, "quieto y libre", color=GRIS, fontsize=9)
    separador(c, 5.2, -2.0, 2.2)
    o = np.array([6.6, 0.0])
    c.cable(tuple(o), (12.4, 0), color=GRIS, lw=1, ls="--")
    t, f = np.radians(38), np.radians(-32)
    foton(c, o, o + 3.4 * np.array([np.cos(t), np.sin(t)]))
    c.texto(9.6, 2.0, "$E'$, $\\lambda' > \\lambda_0$", ha="left", color=NARANJA)
    q = o + 2.6 * np.array([np.cos(f), np.sin(f)])
    c.flecha(tuple(o), tuple(q), AZUL, 2.2)
    bola(c, *(q + 0.32 * np.array([np.cos(f), np.sin(f)])), "$e^-$", 0.3)
    c.texto(9.6, -1.6, "$K_e$, $p_e$", ha="left", color=AZUL)
    c.ax.add_patch(Arc(o, 3.0, 3.0, theta1=0, theta2=38, color=NARANJA, lw=1.4))
    c.ax.add_patch(Arc(o, 2.4, 2.4, theta1=-32, theta2=0, color=AZUL, lw=1.4))
    c.texto(8.35, 0.5, "$\\theta$", color=NARANJA, fontsize=12)
    c.texto(8.05, -0.38, "$\\varphi$", color=AZUL, fontsize=12)
    return _fin()


def momentos():
    """Triángulo de momentos: p0 = p' + pe."""
    c = Lienzo((-0.6, 10.6), (-0.7, 2.7), 0.7)
    a, b, d = np.array([0, 0.0]), np.array([5.2, 0.0]), np.array([2.5, 1.95])
    c.flecha(a, b, NARANJA, 2.4)
    c.flecha(a, d, NARANJA, 2.4)
    c.flecha(d, b, AZUL, 2.4)
    c.texto(2.6, -0.35, "$p_0 = E_0/c$", color=NARANJA)
    c.texto(0.95, 1.3, "$p' = E'/c$", color=NARANJA, ha="right")
    c.texto(4.15, 1.2, "$p_e$", color=AZUL, ha="left", fontsize=12)
    c.ax.add_patch(Arc(a, 1.8, 1.8, theta1=0, theta2=38, color=GRIS, lw=1.3))
    c.texto(1.15, 0.38, "$\\theta$", color=GRIS)
    c.texto(5.8, 1.0, "$p_e^2 = p_0^2 + p'^2 - 2p_0p'\\cos\\theta$", ha="left")
    c.texto(5.8, 0.35, "teorema del coseno", ha="left", color=GRIS, fontsize=9)
    return _fin()


def corrimiento():
    fig, ax = plt.subplots(figsize=(6.4, 2.8))
    t = np.linspace(0, 180, 300)
    ax.plot(t, 0.0243 * (1 - np.cos(np.radians(t))), color=AZUL)
    for x in (60, 90, 180):
        y = 0.0243 * (1 - np.cos(np.radians(x)))
        ax.plot(x, y, "o", color=NARANJA)
        s = {60: "$\\lambda_C/2$", 90: "$\\lambda_C$", 180: "$2\\lambda_C$: el máximo"}[x]
        ax.text(x - 4, y + 0.0015, s, color=NARANJA, ha="right")
    ax.set(xlabel="ángulo del fotón $\\theta$ (grados)", ylabel="$\\lambda' - \\lambda_0$ (Å)", xlim=(0, 185), ylim=(0, 0.056))
    ax.set_xticks([0, 45, 90, 135, 180])
    ax.yaxis.set_major_formatter(coma)
    return _fin()


# ---------------------------------------------------------------- pares
def pares():
    c = Lienzo((0, 14.0), (-1.1, 7.4), 0.62)
    filas = ((6.0, "junto a un\nelectrón"), (3.1, "lo mismo, en el\ncentro de masa"), (0.2, "junto a un\nnúcleo"))
    for y, s in filas:
        c.texto(1.2, y, s, weight="bold", fontsize=9)
        separador(c, 6.8, y - 0.9, y + 0.9)
        foton(c, (2.6, y), (4.6, y))
    c.texto(3.6, 6.4, "$4mc^2$", color=NARANJA)
    c.texto(3.6, 3.5, "$\\frac{4}{3}mc^2$", color=NARANJA)
    c.texto(3.6, 0.6, "$\\approx 2mc^2$", color=NARANJA)
    bola(c, 5.6, 6.0, "$e^-$", 0.3)
    bola(c, 6.1, 3.1, "$e^-$", 0.3)
    c.flecha((5.78, 3.1), (4.95, 3.1), AZUL, 2)
    bola(c, 5.6, 0.2, "N", 0.6, tam=11)
    for y in (6.0, 3.1):
        for dx, dy, s in ((-0.32, -0.2, "$e^-$"), (0.32, -0.2, "$e^-$"), (0, 0.36, "$e^+$")):
            bola(c, 8.6 + dx, y + dy, s, 0.31, NARANJA, NARANJA_SUAVE)
    c.flecha((9.4, 6.0), (10.6, 6.0), NARANJA, 2)
    c.texto(10.8, 6.0, "los tres juntos,\na 0,8c", ha="left", color=NARANJA, fontsize=9)
    c.texto(9.5, 3.1, "los tres quietos", ha="left", color=NARANJA, fontsize=9)
    bola(c, 8.3, 0.2, "N", 0.6, tam=11)
    bola(c, 9.25, 0.52, "$e^-$", 0.3, NARANJA, NARANJA_SUAVE)
    bola(c, 9.25, -0.12, "$e^+$", 0.3, NARANJA, NARANJA_SUAVE)
    c.texto(9.9, 0.2, "casi quietos: N se lleva el\nmomento sin gastar energía", ha="left", color=NARANJA, fontsize=9)
    c.texto(4.4, 7.25, "antes", color=GRIS)
    c.texto(8.6, 7.25, "después", color=GRIS)
    return _fin()


def aniquila_y_dispersa():
    """Ejercicio del 12/12/2024."""
    c = Lienzo((0, 15.2), (-1.6, 2.2), 0.6)
    bola(c, 0.6, 0, "$e^-$", 0.32)
    c.flecha((0.95, 0), (2.1, 0), AZUL, 2)
    c.texto(1.5, 0.38, "0,8c", color=AZUL)
    bola(c, 2.9, 0, "$e^+$", 0.32)
    c.texto(2.9, -0.62, "quieto", color=GRIS, fontsize=9)
    separador(c, 4.0, -1.3, 1.5)
    foton(c, (6.0, 0), (4.5, 0), "$E_2$")
    foton(c, (6.5, 0), (9.3, 0), "$E_1$, $\\lambda_1$")
    bola(c, 9.9, 0, "$e^-$", 0.32)
    c.texto(9.9, -0.62, "grafito", color=GRIS, fontsize=9)
    separador(c, 10.9, -1.3, 1.5)
    o = np.array([11.4, 0.0])
    c.cable(tuple(o), (14.6, 0), color=GRIS, lw=1, ls="--")
    foton(c, o, o + 1.9 * np.array([0.5, 0.866]))
    c.texto(12.6, 1.5, "$\\lambda' = 2\\lambda_1$", ha="left", color=NARANJA)
    c.flecha(tuple(o), tuple(o + 2.2 * np.array([0.866, -0.5])), AZUL, 2.2)
    c.texto(13.5, -1.2, "$p_e$", ha="left", color=AZUL)
    c.texto(12.15, 0.4, "$\\theta$", color=NARANJA)
    c.texto(12.75, -0.3, "$\\varphi$", color=AZUL)
    c.texto(1.8, 1.9, "1. aniquilación", color=GRIS)
    c.texto(6.9, 1.9, "2. dos fotones", color=GRIS)
    c.texto(12.6, 2.05, "3. Compton", color=GRIS)
    return _fin()


# ---------------------------------------------------------------- absorción
def absorcion():
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    x = np.linspace(0, 6, 300)
    for mu, col, s in ((0.3, AZUL, "0,3 Å"), (0.72, NARANJA, "0,5 Å")):
        ax.plot(x, np.exp(-mu * x), color=col)
        xm = np.log(2) / mu
        ax.plot(xm, 0.5, "o", color=col)
        ax.text(xm + (0.3 if mu > 0.5 else 0.12), 0.425 if mu > 0.5 else 0.53,
                "$x_{1/2}$ = " + f"{xm:.2f} mm".replace(".", ","), color=col, fontsize=9)
        ax.text(5.95, np.exp(-mu * 5.95) + 0.03, s, color=col, ha="right")
    ax.axhline(0.5, color=GRIS, ls="--", lw=1)
    ax.set(xlabel="espesor $x$ (mm)", ylabel="$I/I_0$", xlim=(0, 6), ylim=(0, 1.02))
    ax.yaxis.set_major_formatter(coma)
    return _fin()
