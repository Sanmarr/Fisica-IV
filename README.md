# Física IV: apuntes para el final

Apuntes hechos con [Quarto](https://quarto.org/). Son dos libros:

| Carpeta | Qué es |
|:--|:--|
| `Teoria/` | el resumen, para leer y consultar |
| `Practica/` | ejercicios de las guías y finales, con el progreso de cada uno (todavía no está) |

Cada libro tiene lo mismo adentro:

| Ruta | Qué hay |
|:--|:--|
| `index.qmd` | la portada |
| `_quarto.yml` | la lista de capítulos |
| `capitulos/` | un `.qmd` por tema, por guía o por examen |
| `soporte/` | figuras y estilo; no hace falta tocarla |

## Instalación (Ubuntu 24.04), una sola vez

**1. Quarto.** Bajá el `.deb` de [su página](https://quarto.org/docs/get-started/) e instalalo:

```bash
sudo apt install python3-venv unzip
cd "$(xdg-user-dir DOWNLOAD)"
sudo apt install ./quarto-*-linux-amd64.deb
```

**2. Entorno de Python**, desde la raíz del repo. Lo usan los dos libros:

```bash
cd Teoria
python3 -m venv .venv
source .venv/bin/activate
pip install -r soporte/requirements.txt
```

Cloná el repo en una ruta sin espacios ni acentos. Si movés o renombrás la carpeta, borrá el `.venv` y repetí este paso.

## Compilar

```bash
cd Teoria
source .venv/bin/activate
quarto render
xdg-open _book/index.html
```

```bash
cd Practica
source ../Teoria/.venv/bin/activate
quarto render
xdg-open _book/index.html
```

| Quiero | Comando, desde la carpeta del libro |
|:--|:--|
| compilar todo, ejecutando solo los capítulos que cambiaron | `quarto render` |
| forzar un capítulo | `quarto render capitulos/01-dinamica-relativista.qmd --to html` |
| ver los cambios mientras edito | `quarto preview` |

Quarto solo mira si cambió el `.qmd`. Si editaste algo de `soporte/`, forzá el capítulo.

## Si algo falla

| Síntoma | Arreglo |
|:--|:--|
| `No module named 'matplotlib'` o `externally-managed-environment` | activá el entorno: `source .venv/bin/activate` |
| `No module named 'diagramas'` | falta un archivo en `soporte/` |
| El libro muestra código o figuras viejas | forzá el capítulo |
| Las fórmulas se ven como `$...$` | abriste el libro sin internet |
