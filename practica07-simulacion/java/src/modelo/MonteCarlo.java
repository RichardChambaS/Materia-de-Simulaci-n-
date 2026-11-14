package modelo;

public class MonteCarlo {
    public static class Resultado {
        public final int n;
        public final long semilla;
        public final int dentro;
        public final double piEstimado;
        public final double errorAbsoluto;
        public double tiempoMs;

        public Resultado(int n, long semilla, int dentro) {
            this.n = n;
            this.semilla = semilla;
            this.dentro = dentro;
            this.piEstimado = 4.0 * dentro / n;
            this.errorAbsoluto = Math.abs(piEstimado - Math.PI);
        }
    }

    public static Resultado simular(int n, long semilla) {
        if (n <= 0) {
            throw new IllegalArgumentException("El número de dardos debe ser positivo.");
        }
        Generador generador = new Generador(semilla);
        int dentro = 0;
        for (int i = 0; i < n; i++) {
            double x = 2 * generador.siguiente() - 1;
            double y = 2 * generador.siguiente() - 1;
            if (x * x + y * y <= 1) {
                dentro++;
            }
        }
        return new Resultado(n, semilla, dentro);
    }
}
