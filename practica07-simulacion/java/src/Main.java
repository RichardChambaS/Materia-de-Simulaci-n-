import java.nio.file.Path;
import controlador.SimulacionControlador;
import vista.Consola;

public class Main {
    public static void main(String[] args) throws Exception {
        try {
            if (args.length > 2) {
                throw new IllegalArgumentException("Uso: Main [semilla] [carpeta_resultados]");
            }
            long semilla = args.length > 0 ? Long.parseLong(args[0]) : 12345;
            Path carpeta = Path.of(args.length > 1 ? args[1] : "resultados");
            Consola.mostrar(SimulacionControlador.ejecutar(semilla, carpeta));
            System.out.println("\nResultados guardados en: " + carpeta.toAbsolutePath());
        } catch (IllegalArgumentException error) {
            System.err.println("Error: " + error.getMessage());
            System.exit(1);
        }
    }
}
