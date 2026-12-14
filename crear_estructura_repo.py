import os
from pathlib import Path

# Directorio base (punto actual: ejecutar dentro de D:\ITBA\itba-tx-info)
BASE_DIR = Path(".")

carpetas = [
    "00-programa-y-planificacion/src-latex",
    "apuntes-teoria/pdf",
    "apuntes-teoria/latex/capitulos",
    "apuntes-teoria/latex/figuras",
    "cuadernos-colab/unidad-00-modelo-shannon-interfaces",
    "cuadernos-colab/unidad-01-analisis-espectral",
    "cuadernos-colab/unidad-02-ruido",
    "cuadernos-colab/unidad-03-teoria-informacion",
    "cuadernos-colab/unidad-04-capacidad-codificacion",
    "cuadernos-colab/unidad-05-modulacion-analogica",
    "cuadernos-colab/unidad-06-banda-base-pcm",
    "cuadernos-colab/unidad-07-modulacion-digital-qam",
    "cuadernos-colab/unidad-08-acceso-ofdm-mimo",
    "cuadernos-colab/unidad-09-gpon-radioenlaces-ramatel",
    "cuadernos-colab/unidad-10-criptografia-seguridad",
    "laboratorios/tp01-espectro-ruido",
    "laboratorios/tp02-entropia-huffman-shannon",
    "laboratorios/tp03-modulacion-analogica-sdr",
    "laboratorios/tp04-banda-base-ojo-esp32/firmware-esp32s3",
    "laboratorios/tp05-constelaciones-qam-amc/firmware-esp32s3",
    "laboratorios/tp06-ofdm-gpon-ramatel",
    "actividades-integradoras/mitad-cuatrimestre-paper-microclase",
    "actividades-integradoras/cierre-desafio-criptografia-ia",
    "datasets-y-capturas",
]

gitignore_content = """# Auxiliares de compilación LaTeX / LuaLaTeX
*.aux
*.fdb_latexmk
*.fls
*.log
*.out
*.synctex.gz
*.toc
*.lof
*.lot
*.bbl
*.blg

# Jupyter / Google Colab
.ipynb_checkpoints/

# Python
__pycache__/
*.py[cod]
.venv/
venv/

# ESP-IDF (ESP32-S3)
build/
sdkconfig.old

# Sistema operativo y editores
.DS_Store
Thumbs.db
.vscode/
"""

readme_content = """# ITBA — 25.26 Transmisión de la Información

Material teórico, apuntes en LuaLaTeX, cuadernos interactivos en Google Colab y prácticas de laboratorio para la asignatura **25.26 Transmisión de la Información** (Departamento de Sistemas Digitales y Datos, Ingeniería Electrónica — ITBA).

## Estructura del Repositorio

* `00-programa-y-planificacion/`: Programa analítico actualizado y cronograma cuatrimestral.
* `apuntes-teoria/`: Apuntes compilados en PDF y código fuente modular en LuaLaTeX.
* `cuadernos-colab/`: Ejemplos resueltos y guías de ejercicios propuestos por unidad temática.
* `laboratorios/`: Trabajos prácticos de simulación (Python) y hardware (ESP32-S3, DAC PCM5102A, RTL-SDR).
* `actividades-integradoras/`: Consignas, plantillas y rúbricas de las instancias de integración.
* `datasets-y-capturas/`: Señales de prueba, audios y capturas de espectro/tramas.
"""

def crear_estructura():
    for carpeta in carpetas:
        ruta = BASE_DIR / carpeta
        ruta.mkdir(parents=True, exist_ok=True)
        # Agregamos .gitkeep para que Git rastree las carpetas que aún están vacías
        gitkeep = ruta / ".gitkeep"
        if not any(ruta.iterdir()):
            gitkeep.touch()

    gitignore_path = BASE_DIR / ".gitignore"
    if not gitignore_path.exists():
        gitignore_path.write_text(gitignore_content.strip() + "\n", encoding="utf-8")

    readme_path = BASE_DIR / "README.md"
    if not readme_path.exists():
        readme_path.write_text(readme_content.strip() + "\n", encoding="utf-8")

    print(f"Estructura creada con éxito ({len(carpetas)} directorios) en: {BASE_DIR.resolve()}")

if __name__ == "__main__":
    crear_estructura()
