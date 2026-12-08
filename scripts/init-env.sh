#!/bin/sh
# Lager .env med tilfeldige hemmeligheter og riktig PostGIS-image for denne maskinen.
# Bruk: ./scripts/init-env.sh   (rører ikke en .env som finnes fra før)
set -eu
cd "$(dirname "$0")/.."

if [ -f .env ]; then
  echo ".env finnes allerede – lar den være. Slett den først hvis du vil lage en ny."
  exit 0
fi

rand() { tr -dc 'A-Za-z0-9' </dev/urandom | head -c 32; }

arch=$(uname -m)
case "$arch" in
  x86_64|amd64) img="postgis/postgis:16-3.4" ;;
  aarch64|arm64) img="imresamu/postgis:16-3.4" ;;
  *) echo "Arkitekturen $arch støttes ikke: PostGIS-imagene krever 64-bit (x86_64 eller aarch64)." >&2; exit 1 ;;
esac

umask 077
sed -e "s|^POSTGRES_PASSWORD=.*|POSTGRES_PASSWORD=$(rand)|" \
    -e "s|^ADMIN_TOKEN=.*|ADMIN_TOKEN=$(rand)|" \
    -e "s|^DB_IMAGE=.*|DB_IMAGE=$img|" .env.example > .env

echo "Laget .env for $arch (PostGIS-image: $img)."
echo "Passord og ADMIN_TOKEN står i .env. Start med: docker compose up -d --build"
