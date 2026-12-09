---
title: "Curso 1 - Sesión 6: del hallazgo a la acción"
description: "El agente propone una alerta, un panel y el borrador del postmortem; el equipo los revisa, crea la alerta en Grafana, la prueba y cierra el postmortem asistido."
slug: "c1-s6-del-hallazgo-a-la-accion"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-1", "alertas", "grafana", "postmortem", "agentes-ia"]
duration: "60 minutos"
level: "intermediate"
objectives:
  - "Convertir un hallazgo en una alerta accionable."
  - "Crear y probar una regla de alerta en Grafana."
  - "Agregar al dashboard el panel que propone el agente."
  - "Redactar un postmortem asistido sin culpables (entregable)."
prerequisites:
  - "Sesión 5 completada."
links:
  - label: "Plantilla: postmortem"
    url: "{{repo_url}}/blob/main/lab/plantillas/postmortem.md"
    icon: "file-text"
---

# {{ title }}

:::step id="explicacion" title="Explicación (10 min): el agente propone, la persona decide"
![Del hallazgo a la acción con revisión humana](../images/c1-s6-hallazgo-accion.drawio.png)

Una buena alerta: **mide impacto en el usuario** (no CPU), tiene un **umbral basado en datos** reales, una **duración** (`for`) que evita el ruido y un texto que dice qué hacer.

- [ ] Conoces los criterios de una alerta accionable.
:::

:::step id="hallazgo" title="Reproduce el hallazgo"
```bash
bash lab/scripts/falla.sh errores
date +%H:%M
```

- [ ] La falla está activa y anotaste la hora de inicio.
:::

:::step id="proponer" title="El agente propone la alerta"
En el chat: `/alerta` con el hallazgo «payments responde 503 en el 30 % de los cobros».

Revisa la propuesta con el validador:

- [ ] La consulta usa métricas que existen (compruébala en Explore).
- [ ] El umbral se justifica con los valores normales que mostró el agente.
- [ ] Tiene `for` (duración) y una descripción con qué hacer.
:::

:::step id="crear" title="Crea la alerta en Grafana"
Inicia sesión como `admin`. En **Alerting → Alert rules → New alert rule**:

1. **Nombre:** `Pagos con errores`.
2. **Consulta** (Prometheus), la que aprobaste; por ejemplo:

```promql
100 * sum(rate(traces_span_metrics_calls_total{service_name="payments", span_kind="SPAN_KIND_SERVER", status_code="STATUS_CODE_ERROR"}[2m]))
  / sum(rate(traces_span_metrics_calls_total{service_name="payments", span_kind="SPAN_KIND_SERVER"}[2m]))
```

3. **Condición:** umbral `IS ABOVE 5`.
4. **Evaluación:** carpeta `Laboratorio`, grupo `tienda` cada `1m`, *pending period* `2m`.
5. **Etiquetas:** `severity=warning`, `service=payments`. Agrega el resumen y la descripción propuestos.
6. Guarda.

- [ ] La regla aparece en la lista.
- [ ] Con la falla activa, pasa a **Pending** y luego a **Firing** (unos 3 minutos).
:::

:::step id="probar" title="Prueba que se recupera"
```bash
bash lab/scripts/falla.sh reset
```

- [ ] En 2-3 minutos la alerta vuelve a **Normal**.
- [ ] Anotaste la hora de detección y de recuperación para el postmortem.
:::

:::step id="panel" title="El panel propuesto"
Pide al agente un panel que habría ayudado a detectar el problema antes (consulta, tipo de visualización y título). Agrégalo en Grafana a una **copia** del dashboard: **Tienda - Salud del servicio (RED) → Save as → «Tienda - RED (equipo)»**.

- [ ] El panel nuevo está en la copia del dashboard.
:::

:::step id="postmortem" title="Postmortem asistido (entregable)"
En el chat: `/postmortem` con las horas de inicio, detección y mitigación.

```bash
cp lab/plantillas/postmortem.md entregables/postmortem.md
```

Pega el borrador y revisa cada **[VALIDAR]**: el validador confirma cada número con su consulta.

- [ ] El postmortem tiene línea de tiempo, impacto con consultas y acciones.
- [ ] No quedan marcas [VALIDAR] sin revisar.
- [ ] Está en el repositorio del equipo.
:::

:::step id="cierre" title="Cierre (5 min)"
- [ ] Tienes los dos entregables de esta sesión: la alerta creada y el postmortem.
:::
