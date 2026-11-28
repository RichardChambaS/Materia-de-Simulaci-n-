# Práctica 08: Transformada inversa

Generación de 10 000 uniformes U(0,1) y variables exponenciales mediante
`X = -ln(1-U) / lambda`, para tasas 0.5, 1 y 2.

## Instalación y ejecución

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

La consola muestra las estadísticas uniformes, los primeros 10 valores
exponenciales de cada tasa y una tabla comparativa con errores porcentuales.
Cada ejecución guarda también `resultados/comparacion.csv`, con una fila para
la uniforme y una por cada tasa exponencial. Incluye cantidad, semilla, medias
y varianzas teóricas y experimentales, y errores porcentuales. La columna
`lambda` queda vacía para la uniforme. El CSV usa comas como separadores y
puntos decimales, y se reemplaza al ejecutar nuevamente el programa.
Matplotlib abre tres figuras y también las guarda en `graficas/`:

- `uniformes.png`: histograma uniforme y densidad teórica.
- `exponencial.png`: histograma para lambda 0.5 y densidad teórica.
- `comparacion_lambda.png`: comparación de las tres tasas con ejes comunes.

En un entorno sin interfaz gráfica se pueden generar los PNG con:

```bash
MPLBACKEND=Agg python main.py
```

## Organización MVC

- `modelo/transformada_inversa.py`: generación y cálculos estadísticos.
- `vista/resultados.py`: salida por consola y gráficas.
- `controlador/controlador_transformada_inversa.py`: coordinación de la práctica.
- `main.py`: inicio del programa.

La cantidad, las tasas y la semilla se pueden cambiar al inicio de
`ejecutar_practica()`. La semilla 42 permite reproducir los resultados.
Se reutilizan los mismos uniformes para comparar las tasas. La varianza
experimental usa `np.var` con `ddof=0`.

## Preguntas de control

1. **¿Por qué generar uniformes primero?** La transformación parte de valores
   equiprobables entre 0 y 1, que representan probabilidades acumuladas.
2. **¿Qué relación existe entre la acumulada y su inversa?** La acumulada
   convierte un valor en una probabilidad; su inversa obtiene el valor asociado
   a esa probabilidad.
3. **¿Por qué hay más valores exponenciales cerca de cero?** Su densidad
   `lambda * exp(-lambda * x)` es máxima en cero y disminuye al aumentar x.
4. **¿Qué pasa cuando aumenta lambda?** Disminuyen la media `1/lambda` y la
   varianza `1/lambda²`; los valores se concentran más cerca de cero.
5. **¿Por qué difieren las estadísticas experimentales y teóricas?** La muestra
   es finita y está sujeta a variación aleatoria. Una muestra mayor suele
   aproximarse mejor a los valores teóricos, sin garantizarlo en cada ejecución.
6. **¿Qué ventajas tiene la transformada inversa?** Permite obtener la
   distribución deseada desde uniformes con una fórmula explícita y facilita
   entender y comprobar el proceso. Requiere disponer de la inversa de la
   acumulada; un generador de biblioteca puede emplear otros métodos eficientes.
7. **¿Dónde se aplica la exponencial?** En tiempos entre llegadas de un proceso
   de Poisson con tasa constante, como llegadas a una cola, o tiempos de fallo
   de componentes cuando se supone una tasa de fallo constante.
