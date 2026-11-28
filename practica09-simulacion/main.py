"""Punto de entrada: python main.py --help."""

import argparse
from pathlib import Path


def entero_positivo(texto: str) -> int:
    valor = int(texto)
    if valor <= 0:
        raise argparse.ArgumentTypeError("Debe ser un entero mayor que cero.")
    return valor


def main() -> None:
    parser = argparse.ArgumentParser(description="Práctica 9: aceptación-rechazo de Von Neumann.")
    parser.add_argument("--candidatos", nargs="+", type=entero_positivo,
                        default=[1000, 5000, 10000], metavar="N",
                        help="Cantidad de intentos por simulación (predeterminado: 1000 5000 10000).")
    parser.add_argument("--semilla", type=int, default=2026, help="Semilla reproducible (predeterminado: 2026).")
    parser.add_argument("--salida", type=Path, default=Path(__file__).resolve().parent / "resultados",
                        help="Carpeta para guardar tablas, gráficas e interpretación.")
    parser.add_argument("--mostrar", action="store_true", help="Abrir las gráficas en ventanas al finalizar.")
    args = parser.parse_args()
    if args.semilla < 0:
        parser.error("La semilla debe ser un entero mayor o igual que cero.")
    if len(set(args.candidatos)) != len(args.candidatos):
        parser.error("Los tamaños de candidatos no deben repetirse.")
    from controllers.simulacion_controller import ejecutar
    ejecutar(sorted(args.candidatos), args.semilla, args.salida, args.mostrar)


if __name__ == "__main__":
    main()
