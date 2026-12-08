# Barbarossa – driftskommandoer
.PHONY: up update down logs seed load export backup restore test build-static psql

up:            ; [ -f .env ] || ./scripts/init-env.sh; docker compose up -d --build
update:        ; docker compose build --pull && docker compose up -d && docker image prune -f
down:          ; docker compose down
logs:          ; docker compose logs -f api web
seed:          ; python3 data/build/build_seed.py
load: seed     ; docker compose exec -T api python -m app.cli load /dev/stdin < data/seed/barbarossa_seed.json
export:        ; docker compose exec -T api python -m app.cli export /dev/stdout > data/export_$$(date +%Y%m%d).json
backup:        ; ./scripts/backup.sh
restore:       ; ./scripts/restore.sh $(FILE)
psql:          ; docker compose exec db psql -U $${POSTGRES_USER:-barbarossa} $${POSTGRES_DB:-barbarossa}
test:          ; cd api && pytest -q && cd ../web && npm test
build-static:  ; cd web && npm run build:static
