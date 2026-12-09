---
title: "Curso 2 - Sesión 5: dashboard, alerta y caso integrador"
description: "Construye el dashboard de negocio, crea una alerta sobre un KPI con un detector de anomalías y presenta la demo del flujo de negocio completo."
slug: "c2-s5-dashboard-alerta-demo"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-2", "dynatrace", "dashboards", "alertas", "davis"]
duration: "60 minutos"
level: "intermediate"
objectives:
  - "Construir un dashboard de negocio con DQL."
  - "Crear un detector de anomalías sobre la métrica de ingresos."
  - "Probar la alerta bajando el tráfico."
  - "Presentar el flujo completo: captura, procesamiento, análisis y alerta."
prerequisites:
  - "Sesiones 1 a 4 completadas."
  - "Métrica `bizevents.<alumno>.checkout_total` con datos (sesión 3)."
links:
  - label: "Consultas de referencia"
    url: "{{repo_url}}/tree/main/lab/dynatrace/dql"
    icon: "github"
---

# {{ title }}

:::step id="explicacion" title="Explicación (10 min): del dato a la decisión"
![La métrica alimenta la alerta y las consultas DQL alimentan el dashboard](../images/c2-s5-dashboard-alerta.drawio.png)

- El **dashboard** responde «¿cómo va el negocio?» con las consultas de la sesión 4.
- La **alerta** avisa cuando un KPI se degrada: un detector de anomalías (Davis) evalúa una consulta `timeseries` sobre la métrica que extrajiste en OpenPipeline.

- [ ] Sabes qué alimenta el dashboard y qué alimenta la alerta.
:::

:::step id="dashboard" title="Construye el dashboard de negocio (entregable)"
En **Dashboards**, crea `tu alias - Negocio` con estos mosaicos (copia las consultas de tu notebook):

| Mosaico | Consulta | Visualización |
|---|---|---|
| Ingresos de la última hora | `fetch bizevents, from: now() - 1h` + filtro de checkout + `summarize ingresos = sum(toDouble(total))` | Valor único |
| Embudo | consulta de conversión de la sesión 4 | Tabla |
| Ingresos en el tiempo | `makeTimeseries` de la sesión 4 | Línea |
| Segmentos | consulta por `tier` y `marca` | Barras |
| Entregas por región | `summarize count(), by: { region }` sobre `logistica.<alumno>` | Barras |

- [ ] El dashboard tiene los 5 mosaicos con datos.
- [ ] Cada mosaico tiene un título de negocio (no técnico).
:::

:::step id="umbral" title="Calcula el umbral con datos"
```dql
timeseries ingresos = sum(bizevents.<alumno>.checkout_total), interval: 1m, from: now() - 30m
```

Mira el valor normal por minuto con tu tráfico actual. Tu umbral será **la mitad** de ese valor.

- [ ] Anotaste el valor normal y el umbral.
:::

:::step id="alerta" title="Crea la alerta sobre el KPI (entregable)"
Abre la app **Anomaly Detection** y crea un detector:

| Campo | Valor |
|---|---|
| Nombre | `tu alias - Ingresos bajos` |
| Consulta | `timeseries ingresos = sum(bizevents.<alumno>.checkout_total), interval: 1m` |
| Modelo | Umbral estático |
| Condición | por debajo de tu umbral |
| Muestras | 3 de 5 minutos fuera del umbral |
| Título del evento | `Ingresos bajos en la tienda (tu alias)` |

- [ ] El detector está creado y activo.
:::

:::step id="probar" title="Prueba la alerta"
Baja el tráfico (no lo detengas: sin datos, el detector no tiene qué evaluar):

```bash
bash lab/dynatrace/trafico.sh start 0.2
date +%H:%M
```

Espera unos 5 minutos y revisa los eventos de Davis (app **Problems** o la vista del detector). Luego restablece el tráfico:

```bash
bash lab/dynatrace/trafico.sh start
```

- [ ] La alerta se disparó con el tráfico bajo.
- [ ] Se cerró al restablecer el tráfico.
:::

:::step id="demo" title="Demo del flujo completo (entregable)"
Cada pareja presenta en **3 minutos**:

1. El KPI y la decisión de negocio que apoya (plantilla de la sesión 1).
2. La regla de captura y qué datos **no** capturaron.
3. El pipeline: qué normaliza y qué métrica extrae.
4. El dashboard en vivo.
5. La alerta disparándose.

- [ ] Presentaron la demo.
:::

:::step id="cierre" title="Cierre y retro del curso (10 min)"
```bash
bash lab/dynatrace/trafico.sh stop
```

Cada persona responde: algo que repetiría, algo que cambiaría y un caso de cliente donde aplicaría business events.

- [ ] Detuviste el tráfico.
- [ ] Hiciste la prueba de práctica del Curso 2.
:::
