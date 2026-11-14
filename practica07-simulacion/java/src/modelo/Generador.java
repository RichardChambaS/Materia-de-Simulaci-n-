package modelo;

public class Generador {
    private long estado;
    private static final long MODULO = 2147483647L;

    public Generador(long semilla) {
        if (semilla < 1 || semilla >= MODULO) {
            throw new IllegalArgumentException("La semilla debe estar entre 1 y 2147483646.");
        }
        estado = semilla;
    }

    public double siguiente() {
        estado = (16807L * estado) % MODULO;
        return (double) estado / MODULO;
    }
}
