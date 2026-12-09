#!/usr/bin/env bash
# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Muestra las URLs del laboratorio en este Codespace.

source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"

cat <<EOF

  Laboratorio listo. Abre en el navegador (pestaña PORTS de VS Code):

    Grafana     $(public_url 3000)   (usuario admin, contraseña en lab/.env)
    Tienda      $(public_url 8080)
    Prometheus  $(public_url 9090)

  Desde la terminal del Codespace:
    Loki   http://localhost:3100     Tempo  http://localhost:3200 (MCP: /api/mcp)

  Comandos útiles:
    bash lab/scripts/verificar.sh       ¿llegan las 3 señales?
    bash lab/scripts/falla.sh estado    fallas activas
    bash lab/scripts/token-grafana.sh   token de solo lectura para el agente (sesión 3)

EOF
