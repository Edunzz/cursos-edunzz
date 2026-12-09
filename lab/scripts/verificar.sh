#!/usr/bin/env bash
# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Sesión 1: comprueba que el stack está arriba y que llegan las 3 señales.
#   bash lab/scripts/verificar.sh
# Sale con código 0 solo si todo está bien.

source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"

errors=0
check() { if "$@"; then :; else errors=$((errors + 1)); fi; }

echo "== Contenedores"
running="$("${COMPOSE[@]}" ps --status running --format '{{.Service}}' 2>/dev/null | sort | tr '\n' ' ')"
for svc in frontend orders payments loadgen otel-collector prometheus loki tempo grafana; do
    if [[ " ${running} " == *" ${svc} "* ]]; then ok "${svc}"; else fail "${svc} no está corriendo"; errors=$((errors + 1)); fi
done

echo "== Aplicación"
if curl -fsS http://localhost:8080/api/productos | jq -e 'length > 0' >/dev/null 2>&1; then
    ok "La tienda responde en :8080"
else
    fail "La tienda no responde en :8080"; errors=$((errors + 1))
fi

echo "== Métricas (Prometheus)"
services="$(curl -fsS -G http://localhost:9090/api/v1/query \
    --data-urlencode 'query=count by (service_name) (traces_span_metrics_calls_total)' 2>/dev/null \
    | jq -r '[.data.result[].metric.service_name] | sort | join(", ")' 2>/dev/null || true)"
if [[ -n "${services}" ]]; then ok "Métricas RED de: ${services}"; else fail "Sin métricas RED (espera 1 minuto y repite)"; errors=$((errors + 1)); fi
checkouts="$(curl -fsS -G http://localhost:9090/api/v1/query --data-urlencode 'query=sum(tienda_checkouts_total)' 2>/dev/null | jq -r '.data.result[0].value[1] // empty' 2>/dev/null || true)"
if [[ -n "${checkouts}" ]]; then ok "Métrica de negocio tienda_checkouts_total = ${checkouts}"; else warn "Aún no hay tienda_checkouts_total"; fi

echo "== Logs (Loki)"
logs="$(curl -fsS -G http://localhost:3100/loki/api/v1/query \
    --data-urlencode 'query=sum by (service_name) (count_over_time({service_namespace="tienda"}[5m]))' 2>/dev/null \
    | jq -r '[.data.result[] | "\(.metric.service_name)=\(.value[1])"] | join(", ")' 2>/dev/null || true)"
if [[ -n "${logs}" ]]; then ok "Logs de los últimos 5 min: ${logs}"; else fail "Sin logs en Loki"; errors=$((errors + 1)); fi

echo "== Trazas (Tempo)"
traces="$(curl -fsS -G http://localhost:3200/api/search \
    --data-urlencode 'q={resource.service.namespace="tienda"}' --data-urlencode 'limit=20' 2>/dev/null \
    | jq -r '.traces | length' 2>/dev/null || true)"
if [[ "${traces:-0}" -gt 0 ]]; then
    example="$(curl -fsS -G http://localhost:3200/api/search --data-urlencode 'q={resource.service.namespace="tienda"}' --data-urlencode 'limit=1' | jq -r '.traces[0].traceID')"
    ok "Trazas encontradas: ${traces} (ejemplo: ${example})"
else
    fail "Sin trazas en Tempo"; errors=$((errors + 1))
fi

echo
if (( errors == 0 )); then
    ok "Todo listo: llegan métricas, logs y trazas."
else
    fail "${errors} comprobaciones fallaron. Mira: docker compose -f lab/compose.yaml logs --tail=50 <servicio>"
    exit 1
fi
