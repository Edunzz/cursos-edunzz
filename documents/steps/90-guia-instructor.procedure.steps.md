---
title: "Guía del instructor"
description: "Preparación, seguridad, dinámica y logística para dictar los dos cursos sin perder la hora en instalaciones."
slug: "guia-instructor"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["instructor", "preparacion", "logistica"]
links:
  - label: "Repositorio"
    url: "{{repo_url}}"
    icon: "github"
---

# {{ title }}

:::step id="calendario" title="Calendario de preparación"
![Preparación del instructor: de 10 días antes al día de clase](../images/instructor-preparacion.drawio.png)

- [ ] Fijaste las fechas: 2 sesiones por semana, unas 6 semanas para los dos cursos.
- [ ] El Curso 1 va primero y el Curso 2 después.
:::

:::step id="entorno" title="Entorno: un solo comando"
El Codespace se levanta solo (`postStartCommand` → `lab/scripts/up.sh`). Para que la primera sesión no se vaya en esperas:

- [ ] Hiciste un **ensayo completo** en un Codespace recién creado (sesiones 1 a 7).
- [ ] Opcional: configuraste un **prebuild** de Codespaces en el repositorio (Settings → Codespaces) para que el contenedor arranque ya construido.
- [ ] Revisaste la cuota de Codespaces de los alumnos (máquina de 4 núcleos).
- [ ] Pediste a los alumnos completar «Preparar tu Codespace» antes de la sesión 1.
:::

:::step id="mcp" title="Prueba previa del agente"
- [ ] Probaste los servidores MCP con **VS Code + Copilot**, el cliente que usará el equipo (sesión 3 completa).
- [ ] Confirmaste que la organización permite Copilot en modo agente y servidores MCP.
- [ ] Comprobaste que `--disable-write` impide crear dashboards.
:::

:::step id="fallas" title="Fallas listas"
Las fallas están en `lab/scripts/falla.sh` (latencia, errores, caída y sorpresa).

- [ ] Probaste las tres fallas de la sesión 5 y que `falla.sh reset` las quita.
- [ ] Elegiste la **semilla** de la sesión 7 (`falla.sh sorpresa <semilla>`) y probaste qué falla produce con `falla.sh revelar`.
:::

:::step id="tenant" title="Tenant de laboratorio (Curso 2)"
Sigue el procedimiento **«Preparar la VM y el tenant del Curso 2»**.

- [ ] VM con OneAgent Full-Stack y la tienda arriba.
- [ ] Tokens `bizevents.ingest` y permisos de los alumnos creados.
- [ ] Lista de alias de alumnos (minúsculas y números).
:::

:::step id="seguridad" title="Seguridad"
- [ ] El agente usa **tokens de solo lectura** (Viewer + `--disable-write`).
- [ ] Solo hay **datos sintéticos** o enmascarados: la telemetría que lee el agente se envía al LLM.
- [ ] Validaste con las políticas internas qué herramientas de IA están permitidas.
:::

:::step id="dinamica" title="Dinámica de las sesiones"
- **Rotación de roles:** parejas con piloto (teclado) y validador (verifica al agente); rotan en cada laboratorio.
- **Evidencia:** exige siempre las consultas que usó el agente (PromQL, LogQL, TraceQL o DQL) y que el validador las repita.
- **Repositorio:** los prompts y consultas útiles se guardan en `entregables/` y se suben al repositorio del equipo.
- **Grabaciones:** graba las sesiones para quienes no puedan asistir.

- [ ] Las parejas están armadas antes de la sesión 1.
- [ ] La grabación está configurada.
:::

:::step id="cierre" title="Cierre de cada curso"
- [ ] Hiciste una retro corta al final de cada curso.
- [ ] Anotaste los ajustes para la siguiente edición (guías, tiempos, fallas).
- [ ] Recordaste a los alumnos detener (o borrar) sus Codespaces.
:::

:::step id="problemas" title="Problemas frecuentes"
| Síntoma | Causa probable | Solución |
|---|---|---|
| `verificar.sh` sin métricas | Pasó menos de 1 minuto | Esperar y repetir |
| Grafana no abre | El stack aún arranca | `bash lab/scripts/up.sh` y revisar `docker compose -f lab/compose.yaml logs grafana` |
| MCP grafana no arranca | Falta `.vscode/.env.mcp` o venció el token | `bash lab/scripts/token-grafana.sh` y reiniciar el servidor |
| El Collector no arranca tras la sesión 2 | Error de OTTL (barras invertidas) | Revisar el log o `bash lab/scripts/solucion.sh s2` |
| Curso 2 sin eventos | Alias distinto en la regla y en `.env`, o tráfico detenido | `trafico.sh estado` y revisar la regla |
| 401/403 al enviar eventos | Token sin `bizevents.ingest` | Pedir un token nuevo |

- [ ] Tienes esta tabla a mano durante las sesiones.
:::
