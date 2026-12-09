# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Imagen base del Codespace (Debian 12). Añade jq (los scripts leen JSON de
# las APIs) y unzip (instalación de logcli).
FROM mcr.microsoft.com/devcontainers/base:bookworm

# Si la imagen trae el repositorio APT de Yarn con una llave vencida, el
# `apt-get update` falla; el laboratorio no usa Yarn, así que se quita.
RUN for f in /etc/apt/sources.list.d/*; do \
        if grep -q 'dl.yarnpkg.com' "$f" 2>/dev/null; then rm -f "$f"; fi; \
    done \
    && apt-get update \
    && apt-get install -y --no-install-recommends jq unzip \
    && rm -rf /var/lib/apt/lists/*
