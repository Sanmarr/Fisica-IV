"""Colores y estilo común de las figuras.
Cada capítulo lo carga en su primera celda con: from estilo import *"""
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

TINTA = "#191919"      # texto y cables
GRIS = "#666666"       # texto secundario
GRILLA = "#e7e7e7"
EJE = "#c2c2c2"
FONDO = "#ffffff"

AZUL = "#257de0"
NARANJA = "#f47230"
AGUA = "#00b894"
VIOLETA = "#6a4ce2"

AZUL_SUAVE = "#e3effc"
NARANJA_SUAVE = "#fdeadf"
GRIS_SUAVE = "#f1f1f1"


def aplicar():
    mpl.rcParams.update({
        "figure.dpi": 110,
        "savefig.bbox": "tight",
        "savefig.facecolor": FONDO,
        "figure.facecolor": FONDO,
        "svg.fonttype": "path",
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "text.color": TINTA,
        "axes.edgecolor": EJE,
        "axes.labelcolor": GRIS,
        "axes.titlesize": 11,
        "axes.titlelocation": "left",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": GRILLA,
        "grid.linewidth": 0.8,
        "xtick.color": GRIS,
        "ytick.color": GRIS,
        "lines.linewidth": 2,
        "legend.frameon": False,
        "mathtext.fontset": "dejavusans",
    })


aplicar()
