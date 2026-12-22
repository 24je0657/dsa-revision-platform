#!/bin/sh
# Loads DB_PASSWORD from the repo-root .env (works with "KEY = value" spacing), then runs pytest.
DB_PASSWORD="$(grep -E '^DB_PASSWORD[[:space:]]*=' ../.env | head -1 | sed -E 's/^[^=]*=[[:space:]]*//; s/[[:space:]]+$//')"
export DB_PASSWORD
exec pytest "$@"
