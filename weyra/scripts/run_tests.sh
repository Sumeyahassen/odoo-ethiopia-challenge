#!/usr/bin/env bash
# Runs every test tagged "weyra" in a fresh database, in Docker.
# Used by `make test` and by CI. Exits non-zero when a test fails.
set -euo pipefail
cd "$(dirname "$0")/.."

MODULES="${TEST_MODULES:-$(ls addons | grep '^weyra' | paste -sd, -)}"
DB="weyra_test_$$"
LOG="$(mktemp)"

echo ">>> Testing modules: ${MODULES}"
docker compose up -d db
docker compose run --rm -T odoo odoo -d "$DB" -i "$MODULES" \
  --test-enable --test-tags=weyra --without-demo=all --stop-after-init \
  --log-level=test 2>&1 | tee "$LOG"
status=${PIPESTATUS[0]}

docker compose exec -T db dropdb -U "${POSTGRES_USER:-odoo}" --if-exists "$DB" || true

if [ "$status" -ne 0 ] || grep -Eq "(FAIL|ERROR): Test|CRITICAL" "$LOG"; then
  echo "!!! Tests FAILED"; exit 1
fi
echo ">>> Tests passed"
