#!/usr/bin/env bash
# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Inyecta fallas controladas y reversibles (agentes IA: sesiones 5 y 7 | reforzamiento: R3, R4 y R5).
#
#   bash lab/scripts/falla.sh latencia   payments tarda +1,5 s en el 80 % de los cobros
#   bash lab/scripts/falla.sh cola       payments tarda +3 s solo en el 5 % de los cobros
#   bash lab/scripts/falla.sh errores    payments responde 503 en el 30 % de los cobros
#   bash lab/scripts/falla.sh caida      se detiene payments (caída de dependencia)
#   bash lab/scripts/falla.sh sorpresa [semilla]  UNA falla sin decir cuál (agentes IA S7 y R5)
#   bash lab/scripts/falla.sh revelar    dice qué falla sorpresa estaba activa
#   bash lab/scripts/falla.sh estado     muestra lo que está activo
#   bash lab/scripts/falla.sh reset      apaga todo y vuelve a levantar payments

source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
require_env

TOKEN="$(env_get FAULT_TOKEN)"
SECRET_FILE="${STATE_DIR}/sorpresa"
mkdir -p "${STATE_DIR}"

admin() { # admin <puerto> <método> [json]
    local port="$1" method="$2" body="${3:-}"
    curl -fsS -X "${method}" "http://127.0.0.1:${port}/admin/fault" \
        -H "x-fault-token: ${TOKEN}" -H 'content-type: application/json' \
        ${body:+-d "${body}"} >/dev/null
}

reset_all() {
    "${COMPOSE[@]}" start payments >/dev/null 2>&1 || true
    wait_http "http://127.0.0.1:8082/health" 60 || true
    admin 8082 DELETE || warn "payments no respondió al reset"
    admin 8081 DELETE || warn "orders no respondió al reset"
}

describe() {
    case "$1" in
        sku-104) echo "orders falla con 500 («regla de precio no encontrada») solo cuando el carrito incluye SKU-104." ;;
        gold-lento) echo "payments tarda ~2,5 s extra solo para clientes con tier «gold»." ;;
        amex-rechazo) echo "payments responde 503 («emisor no disponible») solo para tarjetas amex." ;;
        *) echo "desconocido: $1" ;;
    esac
}

case "${1:-}" in
    latencia)
        reset_all
        admin 8082 POST '{"latencyMs":1500,"latencyRatio":0.8}'
        ok "Falla activa: latencia en el cobro. Anota la hora: $(date +%H:%M:%S)" ;;
    cola)
        reset_all
        admin 8082 POST '{"latencyMs":3000,"latencyRatio":0.05}'
        ok "Falla activa: +3 s solo en el 5 % de los cobros. Anota la hora: $(date +%H:%M:%S)" ;;
    errores)
        reset_all
        admin 8082 POST '{"errorRate":0.3}'
        ok "Falla activa: errores 5xx en el cobro. Anota la hora: $(date +%H:%M:%S)" ;;
    caida)
        reset_all
        "${COMPOSE[@]}" stop payments >/dev/null
        ok "Falla activa: payments detenido. Anota la hora: $(date +%H:%M:%S)" ;;
    sorpresa)
        reset_all
        scenarios=(sku-104 gold-lento amex-rechazo)
        # Con semilla (falla.sh sorpresa 7) todos los Codespaces eligen la misma falla.
        if [[ "${2:-}" =~ ^[0-9]+$ ]]; then
            pick="${scenarios[$(( $2 % ${#scenarios[@]} ))]}"
        else
            pick="${scenarios[RANDOM % ${#scenarios[@]}]}"
        fi
        if [[ "${pick}" == "sku-104" ]]; then
            admin 8081 POST "{\"scenario\":\"${pick}\"}"
        else
            admin 8082 POST "{\"scenario\":\"${pick}\"}"
        fi
        printf '%s|%s\n' "$(date +%H:%M:%S)" "${pick}" | base64 >"${SECRET_FILE}"
        ok "Falla sorpresa activada a las $(date +%H:%M:%S). No mires el código: investiga."
        info "Cuando terminen: bash lab/scripts/falla.sh revelar" ;;
    revelar)
        if [[ ! -f "${SECRET_FILE}" ]]; then warn "No hay falla sorpresa registrada."; exit 0; fi
        IFS='|' read -r since pick < <(base64 -d "${SECRET_FILE}")
        ok "Falla sorpresa (desde las ${since}): ${pick}"
        echo "   $(describe "${pick}")" ;;
    estado)
        echo "payments: $(curl -fsS -H "x-fault-token: ${TOKEN}" http://127.0.0.1:8082/admin/fault 2>/dev/null || echo 'detenido o sin respuesta')"
        echo "orders:   $(curl -fsS -H "x-fault-token: ${TOKEN}" http://127.0.0.1:8081/admin/fault 2>/dev/null || echo 'sin respuesta')" ;;
    reset)
        reset_all
        rm -f "${SECRET_FILE}"
        ok "Sin fallas activas." ;;
    *)
        sed -n '5,14p' "$0" | sed 's/^# \{0,1\}//'
        exit 1 ;;
esac
