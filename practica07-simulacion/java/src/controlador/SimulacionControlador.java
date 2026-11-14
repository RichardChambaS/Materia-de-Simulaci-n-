package controlador;

import java.io.IOException;
import java.io.PrintWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import modelo.MonteCarlo;
import modelo.MonteCarlo.Resultado;

public class SimulacionControlador {
    private static final int[] TAMANOS = {1000, 10000, 100000, 1000000};
    private static volatile int calentamiento;

    public static List<Resultado> ejecutar(long semilla, Path carpeta) throws IOException {
        List<Resultado> resultados = new ArrayList<>();
        for (int i = 0; i < 5; i++) {
            calentamiento = MonteCarlo.simular(100000, semilla).dentro;
        }
        for (int n : TAMANOS) {
            long inicio = System.nanoTime();
            Resultado r = MonteCarlo.simular(n, semilla);
            r.tiempoMs = (System.nanoTime() - inicio) / 1000000.0;
            resultados.add(r);
        }
        Files.createDirectories(carpeta);
        try (PrintWriter archivo = new PrintWriter(Files.newBufferedWriter(
                carpeta.resolve("java.csv"), StandardCharsets.UTF_8))) {
            archivo.println("n,semilla,dentro,pi_estimado,error_absoluto,tiempo_ms");
            for (Resultado r : resultados) {
                archivo.printf(Locale.ROOT, "%d,%d,%d,%.17g,%.17g,%.9f%n",
                    r.n, r.semilla, r.dentro, r.piEstimado, r.errorAbsoluto, r.tiempoMs);
            }
            if (archivo.checkError()) {
                throw new IOException("No se pudo escribir java.csv.");
            }
        }
        return resultados;
    }
}
