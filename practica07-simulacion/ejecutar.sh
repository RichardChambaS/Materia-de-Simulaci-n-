#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
SEMILLA_MC="${1:-12345}"
mkdir -p java/bin
javac -encoding UTF-8 -d java/bin java/src/Main.java java/src/modelo/*.java java/src/controlador/*.java java/src/vista/*.java
java -cp java/bin Main "$SEMILLA_MC" resultados
python3 python/main.py --semilla "$SEMILLA_MC"
