# Laboratorios de observabilidad

[![Abrir en GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/Edunzz/cursos-observabilidad?quickstart=1)

Laboratorio en **GitHub Codespaces** de tres cursos prácticos de observabilidad. Las guías paso a paso,
los diagramas y las pruebas de práctica están en el sitio de cada curso:

| Curso | Sesiones | Sitio del curso | Qué usa del laboratorio |
|---|---|---|---|
| **1. Observabilidad open source analizada con agentes IA** | 7 (7 h) | [Abrir el curso](https://script.google.com/macros/s/AKfycbwrCgjjh6-J63t766hgzwBJ2ydkKwnxOIv6D6fwOpL-eCKOeg9XekUdVoSDvU9MDt2X/exec) | Tienda instrumentada, stack OSS, Copilot por MCP y CLI |
| **2. Business Events con Dynatrace** | 5 (5 h) | [Abrir el curso](https://script.google.com/macros/s/AKfycbyFIWGgcNwkireyWutXDQSuHE-_BIIGXVCUoY95vGh2Hf_OpGcQkRVqQquAPhL3_nQG/exec) | `lab/dynatrace`: tráfico hacia la VM del instructor, eventos por API y DQL |
| **3. Observabilidad: reforzamiento** | 5 (5 h) | [Abrir el curso](https://script.google.com/macros/s/AKfycbwipS1P00ub_9c2Q1hsrpsW8OfMZQckyhK2u7iv0GkeCvq20b1kP0AXleJCexasn9uHgg/exec) | Tienda instrumentada y stack OSS, sin agente |

## Cómo empezar

1. Abre el sitio de tu curso y lee el procedimiento **«Empieza aquí»**.
2. Pulsa **Abrir en GitHub Codespaces** (arriba). El laboratorio se levanta solo.
3. Sigue **«Preparar tu Codespace»** y luego las guías de cada sesión.

## Qué hay en el repositorio

```text
lab/                laboratorio: tienda instrumentada, stack OSS, scripts, fallas, plantillas y Curso 2
.devcontainer/      definición del Codespace (Docker-in-Docker, 4 núcleos / 16 GB)
.vscode/mcp.json    servidores MCP de Grafana y Tempo para Copilot (curso 1)
.github/            instrucciones y prompts del agente
```

Detalle del laboratorio: [`lab/README.md`](lab/README.md).

## Seguridad

- Todos los datos son **sintéticos** (clientes `@example.com`, tarjetas de prueba públicas).
- El agente trabaja con **solo lectura** (Grafana Viewer + `--disable-write`).
- La telemetría que lee el agente se envía al modelo de IA: no conectes el laboratorio a datos reales.
- Los tokens viven en archivos ignorados por git (`lab/.env`, `.vscode/.env.mcp`, `lab/dynatrace/.env`).

## Créditos

Desarrollado por **Jose Eduardo Romero Jimenez** - [github.com/Edunzz](https://github.com/Edunzz). Licencia: [MIT](LICENSE).
