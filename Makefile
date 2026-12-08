# Barbarossa – driftskommandoer
.PHONY: up down logs seed load export backup restore test build-static psql

up:            ; [ -f .env ] || ./scripts/init-env.sh; docker compose up -d --build
down:          ; docker compose down
logs:          ; docker compose logs -f api web
seed:          ; python3 data/build/build_seed.py
load: seed     ; docker compose cp data/seed/barbarossa_seed.json api:/tmp/seed.json && docker compose exec api python -m app.cli load /tmp/seed.json
export:        ; docker compose exec -T api python -m app.cli export /tmp/export.json && docker compose cp api:/tmp/export.json data/export_$$(date +%Y%m%d).json
backup:        ; ./scripts/backup.sh
restore:       ; ./scripts/restore.sh $(FILE)
psql:          ; docker compose exec db psql -U $${POSTGRES_USER:-barbarossa} $${POSTGRES_DB:-barbarossa}
test:          ; cd api && pytest -q && cd ../web && npm test
build-static:  ; cd web && npm run build:static
