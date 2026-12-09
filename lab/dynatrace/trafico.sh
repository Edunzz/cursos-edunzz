#!/usr/bin/env bash
# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Business Events: genera tráfico de clientes sintéticos contra la tienda de la VM
# compartida, con la cabecera x-alumno=<tu alias>. Así tus reglas de captura
# solo atrapan TUS eventos.
#   bash lab/dynatrace/trafico.sh start [visitas_por_segundo]   (por defecto 1)
#   bash lab/dynatrace/trafico.sh stop
#   bash lab/dynatrace/trafico.sh estado
#   bash lab/dynatrace/trafico.sh prueba     una compra manual y su respuesta

source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
load_dt_env

NAME="trafico-${ALUMNO}"
IMAGE="obs-lab/tienda:local"

ensure_image() {
    if ! docker image inspect "${IMAGE}" >/dev/null 2>&1; then
        info "Construyendo la imagen de la tienda..."
        docker build -q -t "${IMAGE}" "${LAB_DIR}/app" >/dev/null
    fi
}

case "${1:-}" in
    start)
        ensure_image
        docker rm -f "${NAME}" >/dev/null 2>&1 || true
        if ! curl -fsS -m 5 "${TIENDA_URL}/health" >/dev/null; then
            fail "La tienda no responde en ${TIENDA_URL}. Revisa TIENDA_URL o avisa al instructor."
            exit 1
        fi
        docker run -d --name "${NAME}" --restart unless-stopped \
            -e TIENDA_URL="${TIENDA_URL}" -e ALUMNO="${ALUMNO}" -e VISITS_PER_SECOND="${2:-1}" \
            "${IMAGE}" node src/loadgen.js >/dev/null
        ok "Tráfico iniciado hacia ${TIENDA_URL} como x-alumno=${ALUMNO} (${2:-1} visitas/s)." ;;
    stop)
        docker rm -f "${NAME}" >/dev/null 2>&1 && ok "Tráfico detenido a las $(date +%H:%M:%S)." || warn "No había tráfico corriendo." ;;
    estado)
        if docker ps --format '{{.Names}}' | grep -qx "${NAME}"; then
            ok "Tráfico corriendo. Último resumen:"
            docker logs "${NAME}" 2>&1 | grep 'resumen' | tail -1 || echo "  (el primer resumen sale a los 30 s)"
        else
            warn "No hay tráfico corriendo."
        fi ;;
    prueba)
        curl -sS -X POST "${TIENDA_URL}/api/checkout" -H 'content-type: application/json' -H "x-alumno: ${ALUMNO}" \
            -d '{"sesion":"S-prueba","cliente":{"nombre":"Ana Quispe","email":"ana.quispe@example.com","tier":"gold"},"pago":{"marca":"visa","tarjeta":"4111 1111 1111 1111"},"carrito":{"items":[{"sku":"SKU-103","cantidad":1}],"total":149,"moneda":"PEN"},"canal":"web"}'
        echo ;;
    *)
        sed -n '5,12p' "$0" | sed 's/^# \{0,1\}//'
        exit 1 ;;
esac
