#!/usr/bin/env bash
# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Funciones comunes de los scripts del laboratorio. Se carga con `source`.

set -Eeuo pipefail

LAB_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPO_DIR="$(cd "${LAB_DIR}/.." && pwd)"
ENV_FILE="${LAB_DIR}/.env"
STATE_DIR="${LAB_DIR}/.state"
COMPOSE=(docker compose -f "${LAB_DIR}/compose.yaml")

ok()   { printf '\033[32m[OK]\033[0m %s\n' "$*"; }
warn() { printf '\033[33m[!!]\033[0m %s\n' "$*"; }
fail() { printf '\033[31m[XX]\033[0m %s\n' "$*"; }
info() { printf '\033[36m[..]\033[0m %s\n' "$*"; }

# Valor de una clave de lab/.env (vacío si no existe).
env_get() {
    grep -E "^$1=" "${ENV_FILE}" 2>/dev/null | head -1 | cut -d= -f2- || true
}

# URL del puerto en el navegador: la de Codespaces o localhost.
public_url() {
    local port="$1"
    if [[ -n "${CODESPACE_NAME:-}" && -n "${GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN:-}" ]]; then
        printf 'https://%s-%s.%s/\n' "${CODESPACE_NAME}" "${port}" "${GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN}"
    else
        printf 'http://localhost:%s/\n' "${port}"
    fi
}

# Espera al daemon de Docker (feature docker-in-docker).
wait_docker() {
    local i
    for i in $(seq 1 60); do
        docker info >/dev/null 2>&1 && return 0
        sleep 2
    done
    fail "Docker no responde. Reinicia el Codespace (Codespaces: Rebuild Container)."
    return 1
}

# Espera a que una URL responda 2xx. wait_http <url> <segundos>
wait_http() {
    local url="$1" timeout="${2:-120}" waited=0
    until curl -fsS -o /dev/null "${url}" 2>/dev/null; do
        sleep 3
        waited=$((waited + 3))
        if (( waited >= timeout )); then return 1; fi
    done
}

require_env() {
    if [[ ! -f "${ENV_FILE}" ]]; then
        fail "Falta lab/.env. Ejecuta: bash lab/scripts/setup.sh"
        exit 1
    fi
}
