#!/usr/bin/env bash
# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Business Events, sesión 3: simula el sistema externo de LOGÍSTICA, que reporta
# entregas por la API de business events. Los datos llegan «sucios» a
# propósito (monto como texto con «S/» y coma decimal, región sin formato y un
# email que no debería estar) para normalizarlos en OpenPipeline.
#   bash lab/dynatrace/enviar-eventos.sh [cantidad]   (por defecto 20)
#
# API: POST {DT_ENV_URL}/api/v2/bizevents/ingest
#      Authorization: Api-Token <token con scope bizevents.ingest>

source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
load_dt_env

if [[ -z "${DT_ENV_URL:-}" || -z "${DT_API_TOKEN:-}" ]]; then
    fail "Completa DT_ENV_URL y DT_API_TOKEN en lab/dynatrace/.env"
    exit 1
fi

COUNT="${1:-20}"
REGIONES=("lima norte" "LIMA SUR" " Arequipa" "trujillo " "Lima Centro" "cusco")
COURIERS=("RapiEnvios" "Olva" "Chazki")
sent=0
failed=0

for i in $(seq 1 "${COUNT}"); do
    soles=$((RANDOM % 900 + 20))
    centimos=$((RANDOM % 100))
    payload="$(jq -n \
        --arg tipo "tienda.entrega.completada" \
        --arg proveedor "logistica.${ALUMNO}" \
        --arg alumno "${ALUMNO}" \
        --arg pedido "PED-$(printf '%08X' $((RANDOM * RANDOM)))" \
        --arg monto "$(printf 'S/ %d,%02d' "${soles}" "${centimos}")" \
        --arg region "${REGIONES[RANDOM % ${#REGIONES[@]}]}" \
        --arg courier "${COURIERS[RANDOM % ${#COURIERS[@]}]}" \
        --arg email "cliente${i}@example.com" \
        --arg entregado "$(date -u +'%d/%m/%Y %H:%M')" \
        '{"event.type": $tipo, "event.provider": $proveedor, "alumno": $alumno,
          "pedido": $pedido, "monto": $monto, "region": $region, "courier": $courier,
          "cliente_email": $email, "entregado_en": $entregado}')"
    code="$(curl -sS -o /dev/null -w '%{http_code}' -X POST "${DT_ENV_URL%/}/api/v2/bizevents/ingest" \
        -H "Authorization: Api-Token ${DT_API_TOKEN}" \
        -H 'Content-Type: application/json' \
        -d "${payload}")"
    if [[ "${code}" =~ ^2 ]]; then sent=$((sent + 1)); else failed=$((failed + 1)); last="${code}"; fi
done

ok "Eventos enviados: ${sent} (proveedor logistica.${ALUMNO})"
if (( failed > 0 )); then
    fail "Fallidos: ${failed} (último código HTTP: ${last}). 401/403: revisa el token y su scope bizevents.ingest."
    exit 1
fi
