"""Figuras del libro.

Primero, un mini kit para dibujar circuitos (Lienzo). Después, una función
por figura. Desde el .qmd se usa así:

    import diagramas as DG
    DG.circuito_rc()

Cada función devuelve una figura ya cerrada, así Jupyter la muestra una sola vez.
Este archivo solo crece: se agregan funciones, no se cambian las que ya usa un capítulo.
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle

from estilo import (AGUA, AZUL, AZUL_SUAVE, FONDO, GRIS, GRIS_SUAVE, NARANJA,
                    NARANJA_SUAVE, TINTA, VIOLETA)

LW = 1.6


# ---------------------------------------------------------------- kit básico
class Lienzo:
    """Ejes sin marco donde 1 unidad mide lo mismo en x que en y."""

    def __init__(self, xlim, ylim, escala=0.62, ax=None):
        if ax is None:
            ancho = (xlim[1] - xlim[0]) * escala
            alto = (ylim[1] - ylim[0]) * escala
            _, ax = plt.subplots(figsize=(ancho, alto))
        self.ax = ax
        ax.set(xlim=xlim, ylim=ylim)
        ax.set_aspect("equal")
        ax.axis("off")

    # -- trazos
    def cable(self, *puntos, color=TINTA, lw=LW, ls="-"):
        xs, ys = zip(*puntos)
        self.ax.plot(xs, ys, color=color, lw=lw, ls=ls,
                     solid_capstyle="round", solid_joinstyle="round", zorder=2)

    def nudo(self, x, y, color=TINTA):
        self.ax.add_patch(Circle((x, y), 0.06, color=color, zorder=4))

    def borne(self, x, y):
        self.ax.add_patch(Circle((x, y), 0.07, fc=FONDO, ec=TINTA, lw=LW, zorder=4))

    def texto(self, x, y, s, ha="center", va="center", **k):
        k.setdefault("color", TINTA)
        k.setdefault("fontsize", 10)
        self.ax.text(x, y, s, ha=ha, va=va, zorder=6, **k)

    def flecha(self, p, q, color=TINTA, lw=LW, curva=0.0):
        self.ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=12,
                                          color=color, lw=lw, shrinkA=0, shrinkB=0,
                                          connectionstyle=f"arc3,rad={curva}", zorder=5))

    # -- alimentación
    def vdd(self, x, y, s="$V_{DD}$"):
        self.cable((x - 0.28, y), (x + 0.28, y), lw=2.2)
        self.texto(x, y + 0.24, s)

    def gnd(self, x, y):
        for k, w in enumerate((0.28, 0.18, 0.08)):
            self.cable((x - w, y - 0.1 * k), (x + w, y - 0.1 * k))

    # -- componentes verticales, centrados en (x, y); terminales en y ± 0.6
    def mos(self, x, y, tipo, nombre="", color=TINTA):
        """Devuelve (arriba, abajo, gate)."""
        self.cable((x, y + 0.6), (x, y + 0.28), (x - 0.2, y + 0.28), color=color)
        self.cable((x, y - 0.6), (x, y - 0.28), (x - 0.2, y - 0.28), color=color)
        self.cable((x - 0.2, y + 0.36), (x - 0.2, y - 0.36), color=color, lw=2.4)
        self.cable((x - 0.34, y + 0.28), (x - 0.34, y - 0.28), color=color, lw=2.4)
        if tipo == "p":
            self.ax.add_patch(Circle((x - 0.43, y), 0.08, fc=FONDO, ec=color,
                                     lw=LW, zorder=4))
            self.cable((x - 0.51, y), (x - 0.8, y), color=color)
        else:
            self.cable((x - 0.34, y), (x - 0.8, y), color=color)
        if nombre:
            self.texto(x + 0.14, y, nombre, ha="left", fontsize=9, color=GRIS)
        return (x, y + 0.6), (x, y - 0.6), (x - 0.8, y)

    def llave(self, x, y, cerrada, color=TINTA):
        self.cable((x, y + 0.6), (x, y + 0.26), color=color)
        self.cable((x, y - 0.6), (x, y - 0.26), color=color)
        fin = (x, y + 0.26) if cerrada else (x + 0.32, y + 0.2)
        self.cable((x, y - 0.26), fin, color=color, lw=2.2)
        self.nudo(x, y + 0.26, color)
        self.nudo(x, y - 0.26, color)

    def resistencia(self, x, y, nombre="", color=TINTA, lado="der"):
        self.cable((x, y + 0.6), (x, y + 0.36), color=color)
        self.cable((x, y - 0.6), (x, y - 0.36), color=color)
        self.ax.add_patch(Rectangle((x - 0.13, y - 0.36), 0.26, 0.72, fc=FONDO,
                                    ec=color, lw=LW, zorder=3))
        if nombre:
            d = 0.24 if lado == "der" else -0.24
            self.texto(x + d, y, nombre, ha="left" if d > 0 else "right", fontsize=9.5)

    def resistencia_h(self, x, y, nombre=""):
        self.cable((x - 0.6, y), (x - 0.36, y))
        self.cable((x + 0.6, y), (x + 0.36, y))
        self.ax.add_patch(Rectangle((x - 0.36, y - 0.13), 0.72, 0.26, fc=FONDO,
                                    ec=TINTA, lw=LW, zorder=3))
        self.texto(x, y + 0.34, nombre, fontsize=9.5)

    def capacitor(self, x, y, nombre="", color=TINTA):
        self.cable((x, y + 0.6), (x, y + 0.08), color=color)
        self.cable((x, y - 0.6), (x, y - 0.08), color=color)
        self.cable((x - 0.26, y + 0.08), (x + 0.26, y + 0.08), color=color, lw=2.4)
        self.cable((x - 0.26, y - 0.08), (x + 0.26, y - 0.08), color=color, lw=2.4)
        if nombre:
            self.texto(x + 0.36, y, nombre, ha="left", fontsize=9.5)

    def bobina(self, x, y, nombre="", color=TINTA, horizontal=False):
        t = np.linspace(0, 1, 160)
        largo = 0.8 * t - 0.4
        panza = 0.15 * np.abs(np.sin(4 * np.pi * t))
        if horizontal:
            self.cable((x - 0.6, y), (x - 0.4, y), color=color)
            self.cable((x + 0.6, y), (x + 0.4, y), color=color)
            self.ax.plot(x + largo, y + panza, color=color, lw=LW, zorder=3)
            self.texto(x, y + 0.36, nombre, fontsize=9.5)
        else:
            self.cable((x, y + 0.6), (x, y + 0.4), color=color)
            self.cable((x, y - 0.6), (x, y - 0.4), color=color)
            self.ax.plot(x + panza, y + largo, color=color, lw=LW, zorder=3)
            self.texto(x + 0.3, y, nombre, ha="left", fontsize=9.5)

    def fuente(self, x, y, nombre=""):
        self.cable((x, y + 0.6), (x, y + 0.3))
        self.cable((x, y - 0.6), (x, y - 0.3))
        self.ax.add_patch(Circle((x, y), 0.3, fc=FONDO, ec=TINTA, lw=LW, zorder=3))
        self.texto(x, y + 0.13, "+", fontsize=9)
        self.texto(x, y - 0.14, "−", fontsize=9)
        if nombre:
            self.texto(x + 0.42, y, nombre, ha="left", fontsize=9.5)

    # -- compuertas: (x, y) es el centro del borde izquierdo del cuerpo
    def compuerta(self, tipo, x, y, n=2, nombre="", relleno=AZUL_SUAVE):
        """tipo: not, buf, and, or, nand, nor, xor, xnor.
        Devuelve (lista de entradas, salida)."""
        a = 0.4                                     # media altura
        t = np.linspace(-np.pi / 2, np.pi / 2, 50)
        base = {"nand": "and", "nor": "or", "xnor": "xor", "not": "buf"}.get(tipo, tipo)
        if base == "buf":
            pts, punta = [(x, y + a), (x + 0.7, y), (x, y - a)], x + 0.7
        elif base == "and":
            arco = [(x + 0.5 + a * np.cos(k), y + a * np.sin(k)) for k in t]
            pts, punta = [(x, y - a)] + arco + [(x, y + a)], x + 0.9
        else:
            s = np.linspace(0, 1, 40)
            arriba = [(x + 1.0 * k, y + a * (1 - k ** 2.4)) for k in s]
            abajo = [(x + 1.0 * k, y - a * (1 - k ** 2.4)) for k in s[::-1]]
            atras = [(x + 0.2 * (1 - (q / a) ** 2), y + q) for q in np.linspace(-a, a, 30)]
            pts, punta = arriba + abajo + atras, x + 1.0
        self.ax.add_patch(Polygon(pts, closed=True, fc=relleno, ec=TINTA, lw=LW,
                                  joinstyle="round", zorder=3))
        if base == "xor":
            q = np.linspace(-a, a, 30)
            self.ax.plot(x - 0.14 + 0.2 * (1 - (q / a) ** 2), y + q, color=TINTA,
                         lw=LW, zorder=3)
        if tipo in ("not", "nand", "nor", "xnor"):
            self.ax.add_patch(Circle((punta + 0.08, y), 0.08, fc=FONDO, ec=TINTA,
                                     lw=LW, zorder=4))
            punta += 0.16
        ys = [y] if n == 1 else list(y + np.linspace(0.2, -0.2, n))
        entradas = []
        for yy in ys:
            fondo = 0.0
            if base in ("or", "xor"):
                fondo = 0.2 * (1 - ((yy - y) / a) ** 2) - (0.14 if base == "xor" else 0)
            self.cable((x - 0.3, yy), (x + fondo, yy))
            entradas.append((x - 0.3, yy))
        self.cable((punta, y), (punta + 0.3, y))
        if nombre:
            self.texto(x + (0.43 if base == "and" else 0.52), y, nombre, fontsize=7)
        return entradas, (punta + 0.3, y)


def _fin():
    fig = plt.gcf()
    plt.close(fig)
    return fig


# ---------------------------------------------------------------- piezas generales
def bloque(c, x, y, w, h, titulo="", texto="", relleno=AZUL_SUAVE, borde=AZUL):
    """Caja redondeada centrada en (x, y), con título en negrita y texto abajo."""
    c.ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, fc=relleno, ec=borde, lw=1.5,
                                  boxstyle="round,pad=0,rounding_size=0.12", zorder=3))
    c.texto(x, y + (0.2 if texto else 0), titulo, weight="bold")
    if texto:
        c.texto(x, y - 0.22, texto, fontsize=8.5, color=GRIS)


def mapa(pasos, w=3.0, sep=0.6):
    """Recorrido del capítulo. pasos: lista de (título, texto). El último va en naranja."""
    n = len(pasos)
    c = Lienzo((-0.1, n * w + (n - 1) * sep + 0.1), (-0.7, 0.7))
    for k, (titulo, texto) in enumerate(pasos):
        x = w / 2 + k * (w + sep)
        fin = k == n - 1
        bloque(c, x, 0, w, 1.1, titulo, texto, NARANJA_SUAVE if fin else AZUL_SUAVE, NARANJA if fin else AZUL)
        if not fin:
            c.flecha((x + w / 2, 0), (x + w / 2 + sep, 0))
    return _fin()


def comparar(izq, der):
    """Dos ideas enfrentadas. Cada una es (título, texto); el texto puede tener \\n."""
    c = Lienzo((0, 10.4), (0, 2.6))
    for x, (titulo, texto), col, borde in ((2.4, izq, AZUL_SUAVE, AZUL), (8.0, der, NARANJA_SUAVE, NARANJA)):
        bloque(c, x, 1.3, 4.6, 2.3, relleno=col, borde=borde)
        c.texto(x, 2.05, titulo, weight="bold")
        c.texto(x, 1.1, texto, fontsize=9)
    return _fin()


def circuito_rc():
    """Ejemplo de circuito con el kit: fuente, R en serie y C a masa."""
    c = Lienzo((-1.2, 4.2), (-0.6, 2.2))
    c.fuente(0, 0.8, "$v_i$")
    c.cable((0, 1.4), (0, 1.7), (0.9, 1.7))
    c.resistencia_h(1.5, 1.7, "$R$")
    c.cable((2.1, 1.7), (3, 1.7), (3, 1.4))
    c.capacitor(3, 0.8, "$C$")
    c.texto(3.9, 0.8, "$v_C$", color=NARANJA)
    c.cable((0, 0.2), (0, 0), (3, 0), (3, 0.2))
    c.nudo(1.5, 0)
    c.cable((1.5, 0), (1.5, -0.2))
    c.gnd(1.5, -0.2)
    return _fin()


def recorrido(filas, w=3.2, sep=0.55, tam=0.66):
    """Mapa de un capítulo en varias filas. Cada paso es (título, texto, se_tomó)."""
    n = max(len(f) for f in filas)
    alto = 1.7
    c = Lienzo((-0.1, n * w + (n - 1) * sep + 0.1), (-alto * (len(filas) - 1) - 0.7, 0.7), tam)
    for i, fila in enumerate(filas):
        y = -alto * i
        for k, (t, s, toma) in enumerate(fila):
            x = w / 2 + k * (w + sep)
            bloque(c, x, y, w, 1.1, t, s, NARANJA_SUAVE if toma else AZUL_SUAVE, NARANJA if toma else AZUL)
            if k < len(fila) - 1:
                c.flecha((x + w / 2, y), (x + w / 2 + sep, y))
        if i < len(filas) - 1:
            xf = w / 2 + (len(fila) - 1) * (w + sep)
            c.cable((xf, y - 0.55), (xf, y - 0.85), (w / 2, y - 0.85))
            c.flecha((w / 2, y - 0.85), (w / 2, y - 1.15))
    return _fin()
