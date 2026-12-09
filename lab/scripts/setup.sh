#!/usr/bin/env bash
# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Prepara el Codespace (postCreateCommand del devcontainer):
#   1. Crea lab/.env desde lab/.env.example y genera los secretos (no los imprime).
#   2. Calcula la URL pública de Grafana en este Codespace.
#   3. Deja ejecutables los scripts y los CLI de lab/bin.
# Es idempotente: puedes ejecutarlo cuantas veces quieras.

source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"

gen_secret() { openssl rand -hex 16 2>/dev/null || head -c 16 /dev/urandom | od -An -tx1 | tr -d ' \n'; }

set_env() {
    local key="$1" value="$2"
    if grep -qE "^${key}=" "${ENV_FILE}"; then
        sed -i "s|^${key}=.*|${key}=${value}|" "${ENV_FILE}"
    else
        printf '%s=%s\n' "${key}" "${value}" >>"${ENV_FILE}"
    fi
}

if [[ ! -f "${ENV_FILE}" ]]; then
    cp "${LAB_DIR}/.env.example" "${ENV_FILE}"
    info "Creado lab/.env"
fi
chmod 600 "${ENV_FILE}"

for key in GF_SECURITY_ADMIN_PASSWORD FAULT_TOKEN; do
    current="$(env_get "${key}")"
    if [[ -z "${current}" || "${current}" == "CAMBIAR" ]]; then
        set_env "${key}" "$(gen_secret)"
    fi
done
set_env GF_SERVER_ROOT_URL "$(public_url 3000)"

# logcli: binario oficial de la release de Loki (misma versión que compose.yaml).
LOKI_VERSION="3.7.11"
if [[ ! -x "${STATE_DIR}/bin/logcli" ]]; then
    mkdir -p "${STATE_DIR}/bin"
    tmp="$(mktemp -d)"
    if curl -fsSL -o "${tmp}/logcli.zip" "https://github.com/grafana/loki/releases/download/v${LOKI_VERSION}/logcli-linux-amd64.zip"         && unzip -q -o "${tmp}/logcli.zip" -d "${tmp}"         && mv "${tmp}/logcli-linux-amd64" "${STATE_DIR}/bin/logcli"; then
        chmod +x "${STATE_DIR}/bin/logcli"
        info "logcli ${LOKI_VERSION} instalado"
    else
        warn "No se pudo instalar logcli (sin red?). Vuelve a ejecutar este script más tarde."
    fi
    rm -rf "${tmp}"
fi

chmod +x "${LAB_DIR}"/scripts/*.sh "${LAB_DIR}"/bin/* "${LAB_DIR}"/dynatrace/*.sh 2>/dev/null || true
mkdir -p "${STATE_DIR}"

ok "Codespace preparado. La contraseña de Grafana (usuario admin) está en lab/.env"
