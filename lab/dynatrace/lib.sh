#!/usr/bin/env bash
# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Funciones comunes de los scripts del curso de Business Events. Se carga con `source`.

source "$(dirname "${BASH_SOURCE[0]}")/../scripts/lib.sh"

DT_DIR="${LAB_DIR}/dynatrace"
DT_ENV_FILE="${DT_DIR}/.env"

load_dt_env() {
    if [[ ! -f "${DT_ENV_FILE}" ]]; then
        fail "Falta lab/dynatrace/.env. Ejecuta: cp lab/dynatrace/.env.example lab/dynatrace/.env y complétalo."
        exit 1
    fi
    set -a
    # shellcheck disable=SC1090
    source "${DT_ENV_FILE}"
    set +a
    if [[ ! "${ALUMNO:-}" =~ ^[a-z0-9]{3,20}$ ]]; then
        fail "ALUMNO debe tener de 3 a 20 minúsculas o números (ahora: «${ALUMNO:-}»)."
        exit 1
    fi
}
