# Práctica 9: aceptación-rechazo de Von Neumann

Implementación en **Python con arquitectura MVC**, basada en la Guía de Actividades Práctico-Experimentales Nro. 009. Genera variables aleatorias con las densidades `f(x) = 2x` y `f(x) = 3x²` sobre `[0, 1]`, usando una propuesta uniforme. Incluye simulaciones, tablas, gráficas y conclusiones.

## 1. Requisitos

- Python **3.10 o superior**, con pip y soporte para entornos virtuales.
- NumPy y Matplotlib, instalados mediante `requirements.txt`.
- Internet para descargar las dependencias la primera vez.

No requiere Jupyter, Java ni SciPy: los cálculos de esta práctica se resuelven con NumPy y las gráficas con Matplotlib.

Todos los comandos siguientes se ejecutan en una **terminal**, dentro de la carpeta del proyecto, donde están `main.py` y `requirements.txt`.

## 2. Ejecutar en Linux

Abre una terminal en la carpeta del proyecto. En este equipo puedes entrar con:

```bash
cd "/home/richardchamba/Documentos/Practicas/practica09-simulacion"
```

Si copiaste la carpeta a otra ubicación, sustituye esa ruta por la tuya. Crea el entorno, actívalo, instala las dependencias y ejecuta:

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

En Ubuntu/Debian, si falta Python, pip o el módulo `venv`, instala los paquetes y vuelve a ejecutar los comandos anteriores:

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

**Las siguientes veces**, solo necesitas:

```bash
cd "/home/richardchamba/Documentos/Practicas/practica09-simulacion"
source .venv/bin/activate
python main.py
```

Para salir del entorno virtual: `deactivate`.

## 3. Ejecutar en Windows

Instala Python 3.10 o superior desde [python.org](https://www.python.org/downloads/windows/). Si el instalador ofrece **Add Python to PATH**, activa esa opción. Abre una terminal nueva después de instalarlo.

### Opción recomendada: PowerShell, sin activar el entorno

Abre PowerShell en la carpeta del proyecto. Por ejemplo, si lo guardaste en Documentos:

```powershell
cd "$HOME\Documents\practica09-simulacion"
py --version
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

La ruta es un ejemplo: usa la ubicación real de tu carpeta. Esta forma utiliza directamente Python del entorno y no necesita cambiar la política de ejecución de PowerShell.

**Las siguientes veces**, abre PowerShell en el proyecto y ejecuta:

```powershell
.\.venv\Scripts\python.exe main.py
```

Si `py` no se reconoce, prueba `python --version`. Si corresponde a Python 3.10 o superior, utiliza `python -m venv .venv` para crear el entorno.

### Alternativa: Símbolo del sistema (CMD)

Abre CMD en la carpeta del proyecto:

```bat
py -3 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python main.py
```

Para salir del entorno activado: `deactivate`. Crea un entorno nuevo en cada sistema; no copies `.venv` entre Linux y Windows.

## 4. Qué ocurre al ejecutar

```bash
python main.py
```

Se ejecutan **seis simulaciones**: dos distribuciones, cada una con **1.000, 5.000 y 10.000 candidatos**. Se usa la semilla `2026`. La terminal muestra una tabla y el programa guarda los resultados en `resultados/`, junto a `main.py`.

**N representa intentos generados, no el número final de muestras aceptadas.** Por ejemplo, con 1.000 candidatos en el caso lineal se esperan alrededor de 500 aceptados, pero el número exacto depende del azar.

Por defecto, las gráficas se guardan sin abrir ventanas. Esto permite ejecutar también en un servidor o terminal Linux sin escritorio.

| Archivo o carpeta | Contenido |
|---|---|
| `resultados/tablas/resumen.csv` | Seis filas con conteos, eficiencias, medias y varianzas |
| `resultados/tablas/candidatos_*.csv` | Los pares X, U, la probabilidad de aceptación y la decisión para cada intento |
| `resultados/graficas/lineal_n*.png` | Tres figuras del caso principal |
| `resultados/graficas/cuadratica_n*.png` | Tres figuras del caso complementario |
| `resultados/graficas/comparacion_eficiencias.png` | Comparación de eficiencias para ambos casos |
| `resultados/interpretacion.md` | Tablas y conclusiones de la ejecución |
| `resultados/configuracion.json` | Semilla, tamaños, versión de NumPy y convenciones utilizadas |

Los CSV pueden abrirse en Excel o LibreOffice Calc. Selecciona coma como separador y UTF-8 como codificación si el programa lo pregunta. En los CSV, el separador decimal es el punto; una celda vacía en las estadísticas indica que no hubo suficientes muestras aceptadas.

Al repetir una ejecución en la misma carpeta se reemplazan los archivos con el mismo nombre. Para conservar experimentos distintos, usa una carpeta de salida diferente.

### Opciones

```bash
python main.py --help
python main.py --mostrar
python main.py --semilla 42 --salida resultados_semilla42
python main.py --candidatos 1000 5000 10000 --semilla 2026
```

En PowerShell sustituye `python` por `.\.venv\Scripts\python.exe` si no activaste el entorno.

`--mostrar` abre las siete figuras y espera a que cierres sus ventanas. Requiere escritorio y un backend gráfico de Matplotlib. Si no hay soporte gráfico, ejecuta sin esa opción y abre los PNG guardados. En Ubuntu/Debian, `sudo apt install python3-tk` puede proporcionar el soporte de ventanas Tk para Python del sistema.

La misma semilla, los mismos tamaños y el mismo entorno NumPy permiten repetir los resultados. Cada combinación de caso y tamaño usa un flujo independiente del generador. Cambiar la semilla cambia las muestras. Para reproducir exactamente el entorno, consulta la versión registrada en `configuracion.json`.

## 5. Organización MVC

```text
practica09-simulacion/
├── main.py                         # Argumentos y punto de entrada
├── models/
│   ├── distribuciones.py           # Densidades, M y momentos teóricos
│   └── aceptacion_rechazo.py       # Generación, selección y estadísticas
├── controllers/
│   └── simulacion_controller.py    # Coordina casos y exporta resultados
├── views/
│   ├── consola.py                  # Tabla en terminal
│   └── graficas.py                 # Histograma, dispersión y comparación
├── tests/
│   └── test_simulacion.py          # Verificación del método
├── resultados/                     # Archivos generados
├── requirements.txt
└── README.md
```

Los archivos `__init__.py` identifican las carpetas de código como paquetes de Python. El modelo no depende de las vistas; el controlador conecta el cálculo con su presentación. Ejecuta siempre `main.py`, no los módulos internos por separado.

## 6. Fundamento matemático y algoritmo

El método necesita una densidad objetivo normalizada `f`, una densidad propuesta `g` fácil de muestrear y una constante `M` tal que:

```text
f(x) ≤ M g(x) para todo x del soporte objetivo.
```

La propuesta debe cubrir todo el soporte donde la densidad objetivo sea positiva. En esta práctica `g(x) = 1` sobre `[0,1]`.

1. Generar un candidato `X ~ Uniforme(0,1)`.
2. Generar otro valor independiente `U ~ Uniforme(0,1)`.
3. Calcular `R = f(X) / (M g(X))`.
4. Aceptar X si `U ≤ R`; rechazarlo en caso contrario.
5. Repetir exactamente N veces y calcular las estadísticas de los aceptados.

El código realiza estas operaciones mediante arreglos NumPy; cada fila contiene un par independiente `(X, U)`. El resultado equivale a aplicar la decisión candidato por candidato.

| Propiedad | Caso principal | Caso complementario |
|---|---|---|
| Densidad objetivo en [0,1] | f(x) = 2x | f(x) = 3x² |
| Propuesta | g(x) = 1 | g(x) = 1 |
| M = máximo de f/g | 2 | 3 |
| Regla de aceptación | U ≤ X | U ≤ X² |
| Eficiencia teórica | 50 % | 33,333… % |
| Media teórica | 2/3 | 3/4 |
| Varianza teórica | 1/18 | 3/80 |

La probabilidad total de aceptación es la integral de `g(x) f(x)/(M g(x))`, es decir, `1/M`, porque la integral de f es 1. La densidad de X condicionada a ser aceptado resulta ser precisamente f.

```text
Eficiencia experimental (%) = 100 × aceptados / N
Eficiencia teórica (%)      = 100 / M
Diferencia (pp)             = eficiencia experimental - eficiencia teórica
```

La diferencia usa **puntos porcentuales**, no error relativo. La media y la varianza se calculan sobre los **aceptados**. La varianza muestral usa divisor `n_aceptados - 1`; no se calcula si hay menos de dos aceptados.

## 7. Cómo interpretar las gráficas y resultados

Cada figura por caso y tamaño contiene dos paneles:

- **Histograma y curva:** el histograma tiene densidad normalizada, por lo que su área total es 1. La curva representa f(x). Se espera una forma creciente para 2x y una mayor concentración cerca de 1 para 3x².
- **Aceptados y rechazados:** el eje horizontal contiene X y el vertical U. Los puntos aceptados quedan bajo la frontera `f(x)/(M g(x))`, y los rechazados encima. Esta frontera es X o X²; no es la curva de densidad del primer panel.

La figura de comparación muestra las tasas observadas junto a sus referencias teóricas. Ambas distribuciones utilizan la misma propuesta uniforme. Con M=3 se esperan más rechazos que con M=2: aproximadamente tres intentos por aceptado frente a dos.

Un mayor N reduce la fluctuación típica y permite observar mejor la distribución objetivo. **No garantiza una mejora monótona en cada ejecución**: una muestra de 5.000 puede estar más cerca de la eficiencia teórica que una de 10.000 por variación aleatoria. La coincidencia visual del histograma tampoco sustituye una prueba estadística formal.

La comparación de esta práctica cambia la distribución objetivo, manteniendo g uniforme. Para una misma f, elegir una propuesta más parecida a ella puede reducir el M necesario y aumentar la eficiencia, siempre que sea sencillo generar candidatos de esa propuesta.

Consulta `resultados/interpretacion.md` para las cifras efectivamente obtenidas; se actualiza con cada ejecución.

## 8. Respuestas a las preguntas de control

**1. ¿Cuál es el fundamento matemático del método?**  
Seleccionar candidatos de g con probabilidad `f(x)/(M g(x))`. Esa selección hace que la densidad de los valores aceptados sea f, siempre que se cumplan la cobertura del soporte y la cota `f ≤ M g`.

**2. ¿Por qué es necesaria la constante M?**  
Construye una envolvente que domina a f y garantiza una probabilidad de aceptación entre 0 y 1. Una M demasiado pequeña invalida el método; una M válida pero innecesariamente grande desperdicia candidatos.

**3. ¿Qué representa la variable uniforme U?**  
Es un valor auxiliar independiente que permite ejecutar la decisión aleatoria de aceptación. Compararla con R produce una aceptación con probabilidad R.

**4. ¿Por qué se rechazan algunos candidatos?**  
Porque no todos deben conservarse con la misma probabilidad. El rechazo corrige la diferencia entre g y f; aquí los valores pequeños de X tienen menor probabilidad de ser aceptados.

**5. ¿Qué relación existe entre M y la eficiencia?**  
Para densidades normalizadas, la eficiencia teórica es `100/M` por ciento. A mayor M, menor proporción de aceptados y mayor costo promedio por muestra.

**6. ¿Qué ocurre si la propuesta difiere mucho de la objetivo?**  
Puede necesitarse una M grande y producir muchos rechazos. Si la propuesta no cubre el soporte objetivo, o no existe una cota finita apropiada, esa combinación no permite aplicar correctamente el método.

**7. ¿Qué sucede cuando aumenta el número de muestras?**  
Las estimaciones suelen estabilizarse y el histograma representa mejor la densidad. Para observaciones independientes con varianza finita, el error típico de la media disminuye como `1/sqrt(n_aceptados)`. No desaparece el azar ni se garantiza una mejora en cada muestra concreta.

**8. ¿Cuándo conviene frente a la transformada inversa?**  
Cuando evaluar la densidad y construir una buena propuesta es sencillo, pero calcular o evaluar la inversa de la distribución acumulada resulta difícil. En estos dos ejemplos sí existen inversas fáciles (`sqrt(U)` y `U**(1/3)`); se utiliza aceptación-rechazo para estudiar el método solicitado.

## 9. Comprobaciones

Desde la carpeta del proyecto, con las dependencias instaladas:

```bash
python -m unittest discover -s tests -v
```

En PowerShell sin activar el entorno:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Se comprueban el criterio de aceptación, la conservación de conteos, la reproducibilidad, los datos inválidos, los momentos teóricos y la aproximación estadística con una muestra grande y semilla fija.

## 10. Problemas frecuentes

| Mensaje o situación | Solución |
|---|---|
| `No module named numpy` o `matplotlib` | Instala con el mismo Python que ejecutará el programa: `python -m pip install -r requirements.txt`; en Windows usa la ruta del entorno indicada arriba. |
| No se encuentra `main.py` | Entra en la carpeta del proyecto antes de ejecutar. |
| No se abren ventanas | Es normal por defecto. Abre los PNG de `resultados/graficas/` o usa `--mostrar` con soporte gráfico. |
| PowerShell bloquea `Activate.ps1` | Usa directamente `.\.venv\Scripts\python.exe`; no es necesario activar el entorno. |
| La eficiencia no es exactamente 50 % o 33,33 % | Es esperable en muestras finitas; consulta la diferencia en pp y prueba otra semilla. |
| N o semilla inválidos | N debe ser positivo; la semilla debe ser no negativa. Los tamaños N no deben repetirse. |

Fuente de la actividad: **Guía de Actividades Práctico-Experimentales Nro. 009**, asignatura Simulación, docente José O. Guamán Q., 26 y 27 de noviembre de 2026, material docente de la asignatura.

## 11. Reporte de la práctica

El informe está disponible en [Practica9.pdf](Practica9.pdf). Incluye metodología, resultados, gráficas, preguntas de control y referencias IEEE con DOI.

Las tablas y gráficas del programa se generan al ejecutar `main.py`; no se incluyen en el repositorio. La guía docente, el proyecto LaTeX y el entorno virtual tampoco se incluyen.
