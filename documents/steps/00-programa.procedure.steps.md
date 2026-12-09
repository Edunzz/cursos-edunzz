---
title: "Empieza aquí: el programa de observabilidad"
description: "Qué vas a aprender en los dos cursos, cómo es cada sesión, qué entregas y las reglas de seguridad del laboratorio."
slug: "programa"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["programa", "inicio", "codespaces"]
links:
  - label: "Abrir el laboratorio en Codespaces"
    url: "https://codespaces.new/{{repo}}?quickstart=1"
    icon: "github"
    highlight: true
  - label: "Repositorio"
    url: "{{repo_url}}"
    icon: "github"
---

# {{ title }}

Dos cursos prácticos, **12 horas en total**, pensados para consultores y desarrolladores que ya conocen OpenTelemetry (OTCA) y quieren llevarlo al siguiente nivel:

| Curso | Sesiones | Duración | De qué trata |
|---|---|---|---|
| **1. Observabilidad open source analizada con agentes IA** | 7 | 7 h | Un agente IA (Copilot) conectado por MCP o CLI analiza logs, trazas y métricas y te ayuda a diagnosticar incidentes. |
| **2. Business Events con Dynatrace** | 5 | 5 h | Capturar, procesar, analizar y alertar sobre eventos de negocio en Dynatrace. |

:::step id="ruta" title="Conoce la ruta"
Dos sesiones por semana durante seis semanas: primero el Curso 1 y luego el Curso 2.

![Ruta del programa: 12 sesiones en 6 semanas, con los entregables de cada curso](../images/programa-ruta.drawio.png)

- [ ] Ubicaste en qué semana está cada sesión.
- [ ] Sabes cuáles son los entregables de cada curso.
:::

:::step id="formato" title="Cómo es cada sesión"
Cada sesión dura **1 hora**: 10-15 minutos de explicación y el resto, laboratorio en parejas dentro de tu Codespace. Las guías de este sitio tienen casillas: marca cada una cuando veas el resultado que describe (tu avance se guarda en tu navegador).

![Formato de una sesión de 60 minutos y los roles de piloto y validador](../images/sesion-formato.drawio.png)

**Roles en pareja:**

- **Piloto:** maneja el teclado y conversa con el agente.
- **Validador:** exige la evidencia (las consultas exactas) y la repite para confirmar. Rotan en cada laboratorio.

- [ ] Tienes pareja asignada.
- [ ] Acordaron quién empieza como piloto.
:::

:::step id="entorno" title="Dónde se trabaja: GitHub Codespaces"
No instalas nada en tu equipo. El repositorio trae un *devcontainer*: al abrirlo en Codespaces se levanta la tienda de práctica y todo el stack de observabilidad.

![Entorno del laboratorio: VS Code con Copilot, servidores MCP y el stack dentro del Codespace](../images/entorno-codespaces.drawio.png)

Sigue el procedimiento **«Preparar tu Codespace»** antes de la primera sesión.

- [ ] Leíste el procedimiento «Preparar tu Codespace».
:::

:::step id="seguridad" title="Reglas de seguridad"
![Seguridad del laboratorio: accesos mínimos, datos sintéticos y políticas](../images/seguridad.drawio.png)

> [!IMPORTANT]
> Lo que el agente lee de la telemetría **se envía al modelo de IA**. En el laboratorio todos los datos son sintéticos. Nunca conectes el agente a un entorno con datos reales sin la aprobación de tu organización.

- **Accesos del agente:** solo lectura (rol Viewer en Grafana y `--disable-write` en el servidor MCP).
- **Datos:** clientes `@example.com` y números de tarjeta de prueba públicos; la PII se enmascara en el Collector.
- **Tokens:** nunca en el repositorio (`lab/.env`, `.vscode/.env.mcp` y `lab/dynatrace/.env` están en `.gitignore`).
- **Políticas:** usa solo herramientas de IA aprobadas por tu empresa.

- [ ] Entiendes qué datos viajan al modelo de IA.
- [ ] Confirmaste que Copilot está permitido para ti.
:::

:::step id="entregables" title="Qué vas a entregar"
| Curso | Entregable | Sesión | Plantilla |
|---|---|---|---|
| 1 | Guía de prompts del equipo | 4 | `lab/plantillas/guia-prompts.md` |
| 1 | Una alerta creada en Grafana | 6 | - |
| 1 | Postmortem asistido | 6 | `lab/plantillas/postmortem.md` |
| 2 | Dashboard de negocio | 5 | - |
| 2 | Una alerta sobre un KPI | 5 | - |
| 2 | Demo del flujo completo | 5 | `lab/plantillas/kpis-negocio.md` |

Al final de cada curso hay una **prueba de práctica** en este sitio para repasar.

- [ ] Sabes dónde están las plantillas.
:::
