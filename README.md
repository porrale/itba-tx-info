# 25.26 — Transmisión de la Información (ITBA)

[![ITBA](https://img.shields.io/badge/ITBA-Ingenier%C3%ADa%20Electr%C3%B3nica-005293?style=flat-square)](https://www.itba.edu.ar/)
[![Asignatura](https://img.shields.io/badge/C%C3%B3digo-25.26-00B4D8?style=flat-square)]()
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/porrale/itba-tx-info)

Repositorio oficial de materiales teóricos, cuadernos interactivos de simulación en Python (**Google Colab**), guías de trabajos prácticos de laboratorio y plantillas de investigación de la asignatura **25.26 — Transmisión de la Información**, correspondiente a la carrera de **Ingeniería Electrónica** del **Instituto Tecnológico de Buenos Aires (ITBA)**.

---

## 📋 Descripción de la Asignatura

La materia aborda los fundamentos físico-matemáticos, el modelado estadístico y el diseño de sistemas de telecomunicaciones modernos, articulando el rigor analítico de la teoría de señales y la teoría de la información de Shannon con la experimentación computacional e instrumental:

* **Carga horaria:** 102 horas reloj (17 semanas / 34 clases de 3 horas) bajo modalidad **aula-laboratorio integrada**.
* **Ejes principales:** Modelo de comunicación e interfaces biológicas, análisis espectral (Fourier/PSD), teoría de la información y codificación de fuente, capacidad de canal y control de errores, modulaciones analógicas y digitales contemporáneas (hasta 1024/4096-QAM, OFDM, MIMO), redes ópticas pasivas (GPON/XGS-PON), radiocomunicaciones, marco regulatorio RAMATEL (ENACOM) y fundamentos de criptografía.

---

## 📂 Estructura del Repositorio

```text
itba-tx-info/
├── apuntes/                 # Apuntes de cátedra en formato libro (LaTeX / PDF)
│   └── libro-u0-u1-transmision.tex
├── unidad-00/               # Modelo de Shannon e Interfaces Biológicas (Audio y Video)
│   ├── clase01-ejemplos-resueltos.ipynb
│   └── clase01-ejercicios-propuestos.ipynb
├── unidad-01/               # Transformada de Fourier, PSD, DFT/FFT y Ancho de Banda
│   ├── clase02-ejemplos-resueltos.ipynb
│   ├── clase02-ejercicios-propuestos.ipynb
│   ├── clase03-ejemplos-resueltos.ipynb
│   └── clase03-ejercicios-propuestos.ipynb
├── laboratorios/            # Guías de Trabajos Prácticos de Laboratorio (Python / SDR / Banco)
│   └── tp01-analisis-espectral-ruido.ipynb
├── templates/               # Plantillas LaTeX institucionales (Paper ISO 690 y Libro)
└── README.md
```

---

## 🚀 Cuadernos Interactivos (Google Colab)

Todos los cuadernos pueden ejecutarse directamente en la nube sin instalación local haciendo clic en los enlaces de **Google Colab**:

### Unidad 0 — Modelo General de Comunicación e Interfaces Biológicas
* **Ejemplos Resueltos (Adquisición, Voz y Espectrogramas):**  
  [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/porrale/itba-tx-info/blob/main/unidad-00/clase01-ejemplos-resueltos.ipynb)  
  *Análisis temporal y espectrograma de voz con `scipy.signal` y `librosa`; filtrado telefónico ITU-T G.712 ($300\text{--}3400\text{ Hz}$) y efecto psicoacústico del residuo armónico.*
* **Guía de Ejercicios Propuestos:**  
  [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/porrale/itba-tx-info/blob/main/unidad-00/clase01-ejercicios-propuestos.ipynb)  
  *Modelado del canal telefónico, rango dinámico en bits e impacto de la distorsión de fase en pulsos e imágenes.*

### Unidad 1 — Análisis Espectral y Criterios de Ancho de Banda
* **Clase 02 — Transformada de Fourier, Parseval, DFT/FFT y Ventaneo:**  
  * [Ejemplos Resueltos](https://colab.research.google.com/github/porrale/itba-tx-info/blob/main/unidad-01/clase02-ejemplos-resueltos.ipynb) — Verificación numérica de Parseval, par pulso rectangular–$\text{sinc}$, *zero-padding* vs. resolución real $\Delta f = 1/T_0$ y fuga espectral.
  * [Ejercicios Propuestos](https://colab.research.google.com/github/porrale/itba-tx-info/blob/main/unidad-01/clase02-ejercicios-propuestos.ipynb) — Discriminación de tonos cercanos, filtrado LTI en frecuencia y energía en banda pasante.
* **Clase 03 — Densidad Espectral de Potencia (PSD), Wiener-Khinchin y Ancho de Banda:**  
  * [Ejemplos Resueltos](https://colab.research.google.com/github/porrale/itba-tx-info/blob/main/unidad-01/clase03-ejemplos-resueltos.ipynb) — Estimación espectral mediante Periodograma y Welch, y algoritmos de medición de $B_{3\text{dB}}$, $B_{\text{nulo}}$ y $B_{99\%}$ (FCC).
  * [Ejercicios Propuestos](https://colab.research.google.com/github/porrale/itba-tx-info/blob/main/unidad-01/clase03-ejercicios-propuestos.ipynb) — Validación del Teorema de Wiener-Khinchin mediante autocorrelación empírica y escalamiento espectral con la tasa de bits.

---

## 🔬 Plan de Trabajos Prácticos de Laboratorio

| TP | Título | Eje Temático | Enlace / Modalidad |
| :--- | :--- | :--- | :--- |
| **TP 1** | **Espectro, Ancho de Banda y Ruido (AWGN)** | Transformada de Fourier y Ruido | [Abrir en Colab](https://colab.research.google.com/github/porrale/itba-tx-info/blob/main/laboratorios/tp01-analisis-espectral-ruido.ipynb) / Instrumental |
| **TP 2** | **Entropía, Compresión y Capacidad de Canal** | Teoría de la Información | Simulación en Python |
| **TP 3** | **Modulación Analógica (AM, DSB-SC y FM)** | Modulación de Amplitud y Argumento | SDR (RTL-SDR / Pluto) o Banco |
| **TP 4** | **Banda Base, Códigos de Línea e ISI** | Comunicaciones Digitales (Banda Base) | Osciloscopio + Filtro RC / Python |
| **TP 5** | **Modulaciones Digitales (PSK/QAM) y Curvas de BER** | Comunicaciones Digitales (Pasabanda) | GNU Radio / Python / SDR |
| **TP 6** | **Control de Errores, Enlace FSK y Presupuesto Óptico GPON** | Codificación y Medios Guiados | Raspberry Pi + Python / Simulación |

---

## 📝 Actividad Integradora: Trabajo de Investigación y Microclase

Tras completar las unidades de Teoría de la Información y Capacidad de Canal, los equipos de **3 integrantes** desarrollan un trabajo de investigación aplicada sobre uno de los siguientes retos tecnológicos contemporáneos:

1. **Compresión sin pérdidas DEFLATE y árboles de Huffman** en código fuente.
2. **Modelos predictivos de texto mediante Cadenas de Markov** y entropía condicional.
3. **Detección temprana de ataques DDoS** mediante caída de entropía en tráfico de red.
4. **Pérdida de paquetes en streaming multimedia en tiempo real** modelada como Canal Binario con Borrado (BEC).
5. **Análisis de capacidad límite de Shannon-Hartley** en redes de acceso modernas (FTTH, Wi-Fi 6 y constelaciones satelitales LEO).
6. **Compresión perceptual de audio digital (MP3/AAC)** y umbral de enmascaramiento acústico.

**Entregables:**
* **Informe Escrito:** Formato *paper* científico en $\LaTeX$ con citas bajo norma **ISO 690:2021** (plantilla disponible en `/templates`).
* **Exposición Oral:** Defensa grupal en la *Jornada de Microclases* (30 minutos por equipo; 10 minutos por integrante).

---

## 🛠️ Ejecución Local (Python y LaTeX)

### Entorno Python
Para correr los cuadernos o scripts localmente:

```bash
git clone https://github.com/porrale/itba-tx-info.git
cd itba-tx-info
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install numpy scipy matplotlib jupyter librosa
```

### Compilación de Apuntes y Templates $\LaTeX$
Los documentos fuente utilizan la clase `memoir` y requieren **LuaLaTeX** y **Biber**:

```bash
lualatex libro-u0-u1-transmision.tex
biber libro-u0-u1-transmision
lualatex libro-u0-u1-transmision.tex
lualatex libro-u0-u1-transmision.tex
```

---

## 📚 Bibliografía Principal

* **Shannon, Claude E.** *"A Mathematical Theory of Communication"*. The Bell System Technical Journal, vol. 27, pp. 379–423 y 623–656, 1948.
* **Couch, León W. II.** *Sistemas de Comunicación Digitales y Analógicos*. 7.ª ed. México D.F.: Pearson Educación, 2008.
* **Lathi, B. P. y Ding, Zhi.** *Modern Digital and Analog Communication Systems*. 4.ª ed. Nueva York: Oxford University Press, 2009.
* **Carlson, A. Bruce y Crilly, Paul B.** *Sistemas de Comunicación: Una introducción a las señales y el ruido en la transmisión eléctrica*. 5.ª ed. México: McGraw-Hill, 2010.
* **Haykin, Simon.** *Communication Systems*. 4.ª ed. Nueva York: John Wiley & Sons, 2001.
* **Proakis, John G. y Salehi, Masoud.** *Communication Systems Engineering*. 2.ª ed. Upper Saddle River: Prentice Hall, 2002.
* **Abramson, Norman.** *Teoría de la Información y Codificación*. Madrid: Paraninfo, 1986.
* **Agrawal, Govind P.** *Fiber-Optic Communication Systems*. 5.ª ed. Wiley, 2021.

---

**Departamento de Sistemas Digitales y Datos — Instituto Tecnológico de Buenos Aires (ITBA)**  
*Buenos Aires, República Argentina*