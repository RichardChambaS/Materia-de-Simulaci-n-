# Dardos Monte Carlo: estimación de π

Práctica 07 de Simulación. Implementación mínima en Java y Python, con MVC,
tablas por consola, archivos CSV y tres gráficas PNG. No hay interfaz web.

## Ejecutar

Requisitos: Python 3.9 o posterior, JDK 11 o posterior y Matplotlib.
Desde la carpeta del proyecto:

```bash
python3 -m pip install -r python/requirements.txt
bash ejecutar.sh
```

Si tu sistema requiere un entorno virtual, créalo y actívalo antes de instalar:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r python/requirements.txt
bash ejecutar.sh
```

La semilla predeterminada es 12345. Para cambiarla en ambos programas:

```bash
bash ejecutar.sh 42
```

Para ejecutarlos por separado, desde la raíz del proyecto:

```bash
mkdir -p java/bin
javac -encoding UTF-8 -d java/bin java/src/Main.java java/src/modelo/*.java java/src/controlador/*.java java/src/vista/*.java
java -cp java/bin Main 12345 resultados
python3 python/main.py --semilla 12345
```

Ejecuta Java primero: Python lee `resultados/java.csv`, verifica que coincida
con su ejecución y produce la comparación. Python también funciona solo, pero
sin resultados Java no produce la tabla comparativa. Cada ejecución reemplaza
los archivos de salida correspondientes; usa el script para actualizar todo junto.

## Modelo matemático

El tablero es un cuadrado de lado 2, área 4. La diana es un círculo de radio 1,
área π, centrado en el origen. Los dardos son puntos uniformes (x, y).

- Coordenadas: x = 2u₁ − 1; y = 2u₂ − 1.
- Acierto: x² + y² ≤ 1.
- Probabilidad de acierto: área del círculo / área del cuadrado = π/4.
- Estimación: π ≈ 4 × aciertos / N.
- Error absoluto: |π estimado − π de la biblioteca matemática|.

Se usan N = 1.000, 10.000, 100.000 y 1.000.000. Cada tamaño reinicia la
semilla: las muestras pequeñas son prefijos de las grandes.

## Misma secuencia en Java y Python

Ambos implementan el generador congruencial Park-Miller:

```text
estado siguiente = (16807 × estado) módulo 2147483647
u = estado siguiente / 2147483647
```

La semilla debe estar entre 1 y 2147483646. Java utiliza `long` para evitar
desbordamiento en la multiplicación. Ambos consumen dos valores por dardo y
utilizan el mismo criterio de acierto. Así se pueden reproducir los conteos y
las estimaciones, no solamente emplear una semilla con el mismo número.
Este generador es suficiente para la demostración educativa; no es criptográfico.

## Organización MVC

```text
python/                         java/src/
  main.py                         Main.java
  modelo/                         modelo/
    generador.py                    Generador.java
    montecarlo.py                    MonteCarlo.java
  controlador/                    controlador/
    simulacion_controlador.py       SimulacionControlador.java
  vista/                          vista/
    consola.py                      Consola.java
    graficas.py
```

Modelo: números pseudoaleatorios, dardos y cálculos. Controlador: tamaños de
muestra, tiempos, CSV y validación comparativa. Vista: presentación por consola
y gráficas. Los puntos de la figura se generan fuera de la medición de tiempos.

## Resultados

- `resultados/python.csv` y `resultados/java.csv`: N, semilla, aciertos, π,
  error absoluto y tiempo en milisegundos.
- `resultados/comparacion.csv`: tabla con las estimaciones, errores y tiempos
  de ambos lenguajes.
- `resultados/graficas/dardos.png`: primeros 1.000 puntos, dentro y fuera.
- `resultados/graficas/error.png`: error frente a N; las curvas coinciden.
- `resultados/graficas/tiempos.png`: comparación del tiempo frente a N.

Las gráficas se guardan sin abrir ventanas. No hace falta Pandas ni NumPy
para el código de esta práctica; Matplotlib se utiliza para las figuras.

## Interpretación para la exposición

Al aumentar N, el error típico disminuye aproximadamente como 1/√N. No es una
disminución garantizada en cada ejecución: una muestra mayor puede tener más
error que una menor. Para reducir el error típico a la mitad hacen falta
aproximadamente cuatro veces más puntos. El costo de la simulación crece con N.

Los resultados numéricos deben coincidir entre estos dos programas. Con otros
generadores, semillas o formas de consumir la secuencia podrían diferir.
La importancia de la pseudoaleatoriedad es representar uniformemente el tablero.

Se realiza un calentamiento de cinco simulaciones de 100.000 dardos por lenguaje
y luego una medición por tamaño. Se mide la simulación y su cálculo de resultados,
excluyendo compilación, arranque del proceso, consola, escritura CSV y gráficas.
Los tiempos dependen del equipo, carga y optimización de Java; esta tabla es una
comparación educativa de estas implementaciones, no una conclusión universal
sobre qué lenguaje es más rápido. Repetir la ejecución puede cambiar los tiempos.

Chi cuadrado queda fuera del alcance inicial. El error respecto a π permite
evaluar directamente la aproximación solicitada.
