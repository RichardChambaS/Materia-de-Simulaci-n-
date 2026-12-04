# Práctica 10 · Distribuciones de probabilidad

**Autor:** Richard Ariel Chamba Santin  
**Asignatura:** Simulación · Universidad Nacional de Loja

El programa genera 10 000 observaciones para cada una de nueve distribuciones de probabilidad: uniforme, beta, Erlang, triangular, exponencial, gamma, Poisson, Johnson SB y normal. Compara la media, la varianza y la desviación estándar de cada muestra con sus valores teóricos.

## Ejecutar

Requiere Python 3.10 o posterior. Desde la carpeta de la práctica, en Windows:

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe Main.py

En Linux o macOS:

    python3 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    .venv/bin/python Main.py

La ejecución muestra una tabla en la consola y abre nueve histogramas con la densidad o función de masa teórica y las líneas de ambas medias.

## Estructura

| Ruta | Función |
| --- | --- |
| Main.py | Inicia la simulación. |
| Model/ | Define las distribuciones y el escenario. |
| Factory/ | Crea la distribución solicitada. |
| Controller/ | Coordina el muestreo y la evaluación. |
| Service/ | Implementa los métodos de generación y el cálculo de estadísticas. |
| Views/ | Presenta los resultados en consola y gráficas. |

El escenario se configura en `Model/Escenario/escenario.py`. El controlador usa una semilla base de 42 y suma el índice de cada distribución. El programa principal utiliza la transformada inversa. La implementación de Johnson SB también incluye una rutina de aceptación-rechazo.
