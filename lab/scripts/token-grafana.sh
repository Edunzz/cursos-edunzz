#!/usr/bin/env bash
# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Sesión 3: crea una cuenta de servicio de Grafana con rol Viewer (SOLO
# LECTURA) para el agente IA y guarda su token en .vscode/.env.mcp, que lee
# el servidor MCP de Grafana (.vscode/mcp.json). El token nunca se imprime y
# .vscode/.env.mcp no se sube al repositorio.
#   bash lab/scripts/token-grafana.sh

source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
require_env

GRAFANA="http://localhost:3000"
PASS="$(env_get GF_SECURITY_ADMIN_PASSWORD)"
OUT="${REPO_DIR}/.vscode/.env.mcp"
SA_NAME="agente-ia"

wait_http "${GRAFANA}/api/health" 120 || { fail "Grafana no responde en :3000"; exit 1; }

api() { curl -fsS -u "admin:${PASS}" -H 'content-type: application/json' "$@"; }

sa_id="$(api "${GRAFANA}/api/serviceaccounts/search?query=${SA_NAME}" | jq -r --arg n "${SA_NAME}" '.serviceAccounts[] | select(.name==$n) | .id' | head -1)"
if [[ -z "${sa_id}" ]]; then
    sa_id="$(api -X POST "${GRAFANA}/api/serviceaccounts" -d "{\"name\":\"${SA_NAME}\",\"role\":\"Viewer\",\"isDisabled\":false}" | jq -r '.id')"
    ok "Cuenta de servicio «${SA_NAME}» creada con rol Viewer"
else
    ok "Cuenta de servicio «${SA_NAME}» ya existe (id ${sa_id})"
fi

role="$(api "${GRAFANA}/api/serviceaccounts/${sa_id}" | jq -r '.role')"
if [[ "${role}" != "Viewer" ]]; then
    fail "La cuenta tiene rol ${role}; el agente debe ser de solo lectura (Viewer)."
    exit 1
fi

token="$(api -X POST "${GRAFANA}/api/serviceaccounts/${sa_id}/tokens" -d "{\"name\":\"mcp-$(date +%Y%m%d%H%M%S)\",\"secondsToLive\":604800}" | jq -r '.key')"
if [[ -z "${token}" || "${token}" == "null" ]]; then
    fail "No se pudo crear el token"
    exit 1
fi

mkdir -p "$(dirname "${OUT}")"
umask 077
printf 'GRAFANA_SERVICE_ACCOUNT_TOKEN=%s\n' "${token}" >"${OUT}"
ok "Token guardado en .vscode/.env.mcp (vence en 7 días, rol Viewer)."
info "En VS Code: abre .vscode/mcp.json y pulsa «Start» sobre el servidor «grafana» (o «Restart» si ya estaba)."
