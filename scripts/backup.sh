#!/usr/bin/env bash
# Full sikkerhetskopi av databasen (custom-format pg_dump) til backups/
set -euo pipefail
cd "$(dirname "$0")/.."
source .env 2>/dev/null || true
mkdir -p backups
f="backups/barbarossa_$(date +%Y%m%d_%H%M%S).dump"
docker compose exec -T db pg_dump -U "${POSTGRES_USER:-barbarossa}" -Fc "${POSTGRES_DB:-barbarossa}" > "$f"
echo "Skrev $f"
