# Cursos de Observabilidad

[![Abrir en GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/Edunzz/cursos-observabilidad?quickstart=1)

Dos cursos prácticos (**12 horas**) con laboratorios en **GitHub Codespaces**:

| Curso | Sesiones | Duración | De qué trata |
|---|---|---|---|
| **1. Observabilidad open source analizada con agentes IA** | 7 | 7 h | OpenTelemetry, Collector, Prometheus, Loki, Tempo y Grafana; un agente (Copilot) conectado por MCP o CLI diagnostica incidentes con evidencia. |
| **2. Business Events con Dynatrace** | 5 | 5 h | Captura con OneAgent, ingesta por API, OpenPipeline, DQL, dashboards y alertas sobre KPIs de negocio. |

**Sitio de los cursos (guías paso a paso, diagramas y pruebas de práctica):** <https://edunzz.github.io/cursos-observabilidad/>

![Ruta del programa: 12 sesiones en 6 semanas](documents/images/programa-ruta.drawio.png)

## Cómo empezar

1. Abre el sitio y lee **«Empieza aquí: el programa de observabilidad»**.
2. Pulsa **Abrir en GitHub Codespaces** (arriba). El laboratorio se levanta solo.
3. Sigue **«Preparar tu Codespace»** y luego las guías de cada sesión.

## Qué hay en el repositorio

```text
documents/          guías de laboratorio, procedimientos y pruebas (Markdown publicado con DocPages)
documents/images/   diagramas exportados de draw.io (PNG editables)
docs/diagrams/      fuentes .drawio y el generador de los diagramas
lab/                laboratorio: tienda instrumentada, stack OSS, scripts, plantillas y Curso 2
.devcontainer/      definición del Codespace (Docker-in-Docker, 4 núcleos / 16 GB)
.vscode/mcp.json    servidores MCP de Grafana y Tempo para Copilot
.github/            instrucciones y prompts del agente, y el skill de DocPages
```

Detalle del laboratorio: [`lab/README.md`](lab/README.md).

## Seguridad

- Todos los datos son **sintéticos** (clientes `@example.com`, tarjetas de prueba públicas).
- El agente trabaja con **solo lectura** (Grafana Viewer + `--disable-write`).
- La telemetría que lee el agente se envía al modelo de IA: no conectes el laboratorio a datos reales.
- Los tokens viven en archivos ignorados por git (`lab/.env`, `.vscode/.env.mcp`, `lab/dynatrace/.env`).

## Créditos

Desarrollado por **Jose Eduardo Romero Jimenez** - [github.com/Edunzz](https://github.com/Edunzz). Sitio construido con [DocPages](https://github.com/Edunzz/docpages). Licencia: [MIT](LICENSE).
