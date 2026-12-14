import os
from pathlib import Path

# Directorio base (punto actual: ejecutar dentro de D:\ITBA\itba-tx-info)
BASE_DIR = Path(".")

carpetas = [
    "00-programa-y-planificacion/src-latex",
    "apuntes-teoria/pdf",
    "apuntes-teoria/latex/capitulos",
    "apuntes-teoria/latex/figuras",
    "presentaciones-clases/pdf",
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

# Archivos temporales de Office / Sistema operativo
~$*.ppt*
~$*.doc*
~$*.xls*
.DS_Store
Thumbs.db
.vscode/
"""

slides_md_content = """# Presentaciones de Clase — 25.26 Transmisión de la Información

Acceso directo a las presentaciones interactivas en **Google Slides** (actualizadas en tiempo real) y a sus versiones exportadas en **PDF** dentro de la subcarpeta [`pdf/`](./pdf/).

| Clase | Unidad | Tema Principal | Google Slides | Respaldo PDF |
| :---: | :---: | :--- | :---: | :---: |
| **01** | Unidad 0 | Modelo de Shannon (1948) e Interfaces Biológicas (Audio, Voz y Video) | [Abrir Slides](https://docs.google.com/presentation/d/REEMPLAZAR_ID_CLASE_01) | [Ver PDF](./pdf/clase-01-modelo-shannon-interfaces.pdf) |
| **02** | Unidad 1 | Transformada Continua de Fourier, Parseval y DFT/FFT | [Abrir Slides](https://docs.google.com/presentation/d/REEMPLAZAR_ID_CLASE_02) | [Ver PDF](./pdf/clase-02-analisis-espectral-fourier.pdf) |
| **03** | Unidad 1 | Densidad Espectral de Potencia (PSD), Wiener-Khinchin y Ancho de Banda | [Abrir Slides](https://docs.google.com/presentation/d/REEMPLAZAR_ID_CLASE_03) | [Ver PDF](./pdf/clase-03-psd-ancho-banda.pdf) |
| **04** | Unidad 2 | Ruido Físico (Johnson-Nyquist), Figura de Ruido y Cascada de Friis | [Abrir Slides](https://docs.google.com/presentation/d/REEMPLAZAR_ID_CLASE_04) | [Ver PDF](./pdf/clase-04-ruido-cascada-friis.pdf) |
| **05** | Unidad 3 | Entropía de Shannon, Cadenas de Markov y Codificación de Fuente | [Abrir Slides](https://docs.google.com/presentation/d/REEMPLAZAR_ID_CLASE_05) | [Ver PDF](./pdf/clase-05-teoria-informacion-fuente.pdf) |
| **06** | Unidad 4 | Capacidad de Canal (Shannon-Hartley) y Códigos Correctores (FEC / LDPC) | [Abrir Slides](https://docs.google.com/presentation/d/REEMPLAZAR_ID_CLASE_06) | [Ver PDF](./pdf/clase-06-capacidad-codificacion-canal.pdf) |
| **07** | Unidad 5 | Modulaciones Analógicas Continuas (AM, DSB-SC, SSB y FM) | [Abrir Slides](https://docs.google.com/presentation/d/REEMPLAZAR_ID_CLASE_07) | [Ver PDF](./pdf/clase-07-modulaciones-analogicas.pdf) |
| **08** | Unidad 6 | Digitalización PCM, Códigos de Línea, ISI y Filtro Adaptado | [Abrir Slides](https://docs.google.com/presentation/d/REEMPLAZAR_ID_CLASE_08) | [Ver PDF](./pdf/clase-08-banda-base-pcm-isi.pdf) |
| **09** | Unidad 7 | Modulaciones Digitales Pasabanda: GFSK y QAM de Alto Orden (1024/4096-QAM) | [Abrir Slides](https://docs.google.com/presentation/d/REEMPLAZAR_ID_CLASE_09) | [Ver PDF](./pdf/clase-09-modulacion-digital-qam-gfsk.pdf) |
| **10** | Unidad 8 | Acceso al Medio, Espectro Ensanchado (DSSS/FHSS), OFDM y MIMO | [Abrir Slides](https://docs.google.com/presentation/d/REEMPLAZAR_ID_CLASE_10) | [Ver PDF](./pdf/clase-10-acceso-ofdm-mimo.pdf) |
| **11** | Unidad 9 | Medios Guiados, Redes Ópticas Pasivas (GPON), Radioenlaces y RAMATEL | [Abrir Slides](https://docs.google.com/presentation/d/REEMPLAZAR_ID_CLASE_11) | [Ver PDF](./pdf/clase-11-gpon-radioenlaces-ramatel.pdf) |
| **12** | Unidad 10 | Fundamentos de Criptografía, Secreto de Shannon, AES, PKI y Seguridad | [Abrir Slides](https://docs.google.com/presentation/d/REEMPLAZAR_ID_CLASE_12) | [Ver PDF](./pdf/clase-12-criptografia-seguridad.pdf) |

> **Nota para estudiantes:** Recordá que para visualizar las presentaciones en Google Slides sin solicitar permisos adicionales, los enlaces deben estar configurados en modo *"Cualquier persona con el enlace puede leer"*.
"""

readme_content = """# ITBA — 25.26 Transmisión de la Información

Material teórico, apuntes en LuaLaTeX, presentaciones de clase, cuadernos interactivos en Google Colab y prácticas de laboratorio para la asignatura **25.26 Transmisión de la Información** (Departamento de Sistemas Digitales y Datos, Ingeniería Electrónica — ITBA).

## Estructura del Repositorio

* `00-programa-y-planificacion/`: Programa analítico actualizado y cronograma cuatrimestral.
* `apuntes-teoria/`: Apuntes compilados en PDF y código fuente modular en LuaLaTeX.
* `presentaciones-clases/`: Índice con enlaces directos a Google Slides (`enlaces-google-slides.md`) y respaldos exportados en `pdf/`.
* `cuadernos-colab/`: Ejemplos resueltos y guías de ejercicios propuestos por unidad temática.
* `laboratorios/`: Trabajos prácticos de simulación (Python) y hardware (ESP32-S3, DAC PCM5102A, RTL-SDR).
* `actividades-integradoras/`: Consignas, plantillas y rúbricas de las instancias de integración.
* `datasets-y-capturas/`: Señales de prueba, audios y capturas de espectro/tramas.
"""

def crear_estructura():
    for carpeta in carpetas:
        ruta = BASE_DIR / carpeta
        ruta.mkdir(parents=True, exist_ok=True)
        gitkeep = ruta / ".gitkeep"
        if not any(ruta.iterdir()):
            gitkeep.touch()

    # Crear el archivo índice de Google Slides dentro de presentaciones-clases/
    slides_md_path = BASE_DIR / "presentaciones-clases" / "enlaces-google-slides.md"
    if not slides_md_path.exists():
        slides_md_path.write_text(slides_md_content.strip() + "\n", encoding="utf-8")

    # Crear/actualizar .gitignore y README.md si no existen
    gitignore_path = BASE_DIR / ".gitignore"
    if not gitignore_path.exists():
        gitignore_path.write_text(gitignore_content.strip() + "\n", encoding="utf-8")

    readme_path = BASE_DIR / "README.md"
    if not readme_path.exists():
        readme_path.write_text(readme_content.strip() + "\n", encoding="utf-8")

    print(f"Estructura actualizada con éxito en: {BASE_DIR.resolve()}")
    print(" -> Creada carpeta 'presentaciones-clases/pdf/' y 'presentaciones-clases/enlaces-google-slides.md'")

if __name__ == "__main__":
    crear_estructura()