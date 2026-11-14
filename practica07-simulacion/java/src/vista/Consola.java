package vista;

import java.util.List;
import java.util.Locale;
import modelo.MonteCarlo.Resultado;

public class Consola {
    public static void mostrar(List<Resultado> resultados) {
        System.out.println("\nDardos Monte Carlo — Java");
        System.out.printf("%10s %10s %14s %16s %14s%n",
            "N", "Dentro", "Pi estimado", "Error absoluto", "Tiempo (ms)");
        for (Resultado r : resultados) {
            System.out.printf(Locale.ROOT, "%10d %10d %14.8f %16.8f %14.3f%n",
                r.n, r.dentro, r.piEstimado, r.errorAbsoluto, r.tiempoMs);
        }
    }
}
