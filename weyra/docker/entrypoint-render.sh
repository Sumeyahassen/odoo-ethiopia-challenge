#!/usr/bin/env bash
# Entry point for the Render demo.
# Why a custom script: Render injects PORT for the web port, but the official Odoo image
# also reads PORT as the *database* port. We therefore build our own config from DB_* variables.
set -euo pipefail

: "${DB_HOST:?DB_HOST is required}"
: "${DB_USER:?DB_USER is required}"
: "${DB_PASSWORD:?DB_PASSWORD is required}"
: "${DB_NAME:?DB_NAME is required}"
: "${ADMIN_PASSWD:?ADMIN_PASSWD is required}"

CONF=/tmp/odoo.conf
cat > "$CONF" <<CONF_EOF
[options]
addons_path = /mnt/extra-addons
db_host = ${DB_HOST}
db_port = ${DB_PORT:-5432}
db_user = ${DB_USER}
db_password = ${DB_PASSWORD}
db_sslmode = ${DB_SSLMODE:-prefer}
admin_passwd = ${ADMIN_PASSWD}
http_port = ${PORT:-8069}
proxy_mode = True
list_db = False
workers = 0
log_level = info
CONF_EOF

export PGPASSWORD="$DB_PASSWORD"
initialised=$(psql -h "$DB_HOST" -p "${DB_PORT:-5432}" -U "$DB_USER" -d "$DB_NAME" -tAc \
  "SELECT 1 FROM information_schema.tables WHERE table_name = 'ir_module_module'" || true)

if [ "$initialised" != "1" ]; then
  echo ">>> Empty database: installing ${INIT_MODULES:-weyra_ethcal}"
  odoo -c "$CONF" -d "$DB_NAME" -i "${INIT_MODULES:-weyra_ethcal}" \
    --without-demo="${WITHOUT_DEMO:-all}" --stop-after-init
elif [ -n "${UPDATE_MODULES:-}" ]; then
  echo ">>> Updating modules: ${UPDATE_MODULES}"
  odoo -c "$CONF" -d "$DB_NAME" -u "${UPDATE_MODULES}" --stop-after-init
fi

exec odoo -c "$CONF" -d "$DB_NAME" "$@"
