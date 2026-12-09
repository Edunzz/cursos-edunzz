#!/usr/bin/env bash
# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Aplica la solución de una sesión para que puedas seguir aunque no la hayas
# terminado. Guarda una copia de tus archivos en lab/.state/backup-<sesión>/.
#   bash lab/scripts/solucion.sh s2

source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"

case "${1:-}" in
    s2)
        backup="${STATE_DIR}/backup-s2-$(date +%H%M%S)"
        mkdir -p "${backup}"
        cp "${LAB_DIR}/app/src/orders.js" "${LAB_DIR}/app/src/payments.js" "${LAB_DIR}/otel-collector/config.yaml" "${LAB_DIR}/compose.yaml" "${backup}/"
        cp "${LAB_DIR}/solutions/s2/orders.js" "${LAB_DIR}/app/src/orders.js"
        cp "${LAB_DIR}/solutions/s2/payments.js" "${LAB_DIR}/app/src/payments.js"
        cp "${LAB_DIR}/solutions/s2/otel-collector.yaml" "${LAB_DIR}/otel-collector/config.yaml"
        sed -i 's/OTEL_SERVICE_NAME: svc-pay-01/OTEL_SERVICE_NAME: payments/' "${LAB_DIR}/compose.yaml"
        info "Reconstruyendo orders y payments y reiniciando el Collector..."
        "${COMPOSE[@]}" up -d --build orders payments
        "${COMPOSE[@]}" up -d --force-recreate otel-collector
        ok "Solución de la sesión 2 aplicada. Tus archivos anteriores: ${backup#"${REPO_DIR}"/}" ;;
    *)
        echo "Uso: bash lab/scripts/solucion.sh s2"
        exit 1 ;;
esac
