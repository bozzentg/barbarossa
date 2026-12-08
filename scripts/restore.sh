#!/usr/bin/env bash
# Gjenoppretter en sikkerhetskopi: scripts/restore.sh backups/barbarossa_YYYYMMDD_HHMMSS.dump
set -euo pipefail
cd "$(dirname "$0")/.."
source .env 2>/dev/null || true
[ -f "${1:-}" ] || { echo "Bruk: $0 <fil.dump>"; exit 1; }
docker compose exec -T db pg_restore -U "${POSTGRES_USER:-barbarossa}" -d "${POSTGRES_DB:-barbarossa}" --clean --if-exists < "$1"
echo "Gjenopprettet fra $1"
