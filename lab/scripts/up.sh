#!/usr/bin/env bash
# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Levanta el laboratorio completo con un solo comando (postStartCommand del
# devcontainer: corre solo cada vez que el Codespace arranca).
#   bash lab/scripts/up.sh

source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"

bash "${LAB_DIR}/scripts/setup.sh" >/dev/null
info "Esperando a Docker..."
wait_docker

info "Construyendo y levantando el stack (la primera vez tarda 3-5 minutos)..."
"${COMPOSE[@]}" up -d --build

info "Esperando a Grafana..."
if wait_http "http://localhost:3000/api/health" 240; then
    ok "Grafana responde"
else
    warn "Grafana aún no responde. Revisa: docker compose -f lab/compose.yaml logs grafana"
fi

# Imágenes que se usan más adelante (MCP y CLI): se descargan en segundo plano.
(
    for image in grafana/mcp-grafana:2.7.0 grafana/logcli:3.7.11 grafana/tempo-cli:2.10.10; do
        docker pull -q "${image}" >/dev/null 2>&1 || true
    done
) &

bash "${LAB_DIR}/scripts/urls.sh"
