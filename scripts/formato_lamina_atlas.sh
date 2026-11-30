#!/bin/zsh
# Deja una lámina generada en el formato del Atlas Biomagnético: JPG de 1000 px de ancho,
# respetando la proporción (3:2 -> 1000x667, 4:3 -> 1000x750; las dos medidas que ya usa
# data/pair_visuals/atlas/). Nunca deforma la imagen.
# Uso: scripts/formato_lamina_atlas.sh <entrada.png> <salida.jpg>
set -e
[[ -f "$1" && -n "$2" ]] || { echo "Uso: $0 <entrada.png> <salida.jpg>"; exit 1; }
sips -s format jpeg -s formatOptions 88 --resampleWidth 1000 "$1" --out "$2" >/dev/null
sips -g pixelWidth -g pixelHeight "$2" | awk '/Width/{w=$2}/Height/{h=$2}END{print w"x"h}'
