---
title: "Curso 2 - Sesión 3: ingesta y procesamiento"
description: "Envía eventos externos por la API de business events y normalízalos con OpenPipeline: parseo, normalización, enmascaramiento de PII y extracción de una métrica."
slug: "c2-s3-ingesta-y-openpipeline"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-2", "dynatrace", "openpipeline", "api", "business-events"]
duration: "60 minutos"
level: "intermediate"
objectives:
  - "Enviar business events desde un sistema externo por la API."
  - "Crear una ruta dinámica y un pipeline propio en OpenPipeline."
  - "Normalizar datos y quitar PII con procesadores DQL."
  - "Extraer una métrica de ingresos para las alertas."
prerequisites:
  - "Sesión 2 completada: reglas de captura funcionando."
  - "`DT_ENV_URL` y `DT_API_TOKEN` en `lab/dynatrace/.env`."
links:
  - label: "Script de eventos externos"
    url: "{{repo_url}}/blob/main/lab/dynatrace/enviar-eventos.sh"
    icon: "github"
  - label: "Documentación: ingesta por API"
    url: "https://docs.dynatrace.com/docs/observe/business-observability/bo-events-capturing"
    icon: "book-open"
---

# {{ title }}

:::step id="explicacion" title="Explicación (10 min): API y OpenPipeline"
Muchos eventos de negocio no pasan por una petición HTTP que OneAgent vea: una entrega, un pago conciliado, un reclamo. Esos sistemas los envían por la **API de ingesta** (`POST /api/v2/bizevents/ingest`, token con scope `bizevents.ingest`).

Todos los eventos pasan por **OpenPipeline**: una **ruta dinámica** los lleva a un **pipeline** cuyos procesadores los limpian, enriquecen y convierten en métricas.

![Ruta dinámica y pipeline con 4 procesadores](../images/c2-s3-openpipeline.drawio.png)

- [ ] Sabes cuándo usar la API en lugar de OneAgent.
:::

:::step id="enviar" title="Envía eventos externos (sucios)"
```bash
bash lab/dynatrace/enviar-eventos.sh 20
```

Míralos en tu notebook:

```dql
fetch bizevents, from: now() - 15m
| filter event.provider == "logistica.<alumno>"
| fields timestamp, pedido, monto, region, courier, cliente_email
```

- [ ] Llegaron los 20 eventos.
- [ ] Ves los problemas: `monto` es texto (`S/ 534,20`), `region` sin formato y hay un email.
:::

:::step id="pipeline" title="Crea tu pipeline"
Ve a **Settings → Process and contextualize → OpenPipeline → Business events → Pipelines** y crea el pipeline `tu-alias`. En **Processing**, agrega estos procesadores DQL en orden (cada uno con su condición):

| # | Nombre | Condición | Definición DQL |
|---|---|---|---|
| 1 | Total a número | `event.type == "tienda.checkout"` | `fieldsAdd total = toDouble(total)` |
| 2 | Monto a número | `event.provider == "logistica.<alumno>"` | `fieldsAdd monto = toDouble(replaceString(replaceString(monto, "S/ ", ""), ",", "."))` |
| 3 | Región normalizada | `event.provider == "logistica.<alumno>"` | `fieldsAdd region = upper(trim(region))` |
| 4 | Quitar PII | `event.provider == "logistica.<alumno>"` | `fieldsRemove cliente_email` |

En **Metric extraction**, agrega una métrica de valor (*Value metric*):

| Campo | Valor |
|---|---|
| Condición | `event.type == "tienda.checkout"` |
| Campo | `total` |
| Clave de la métrica | `bizevents.<alumno>.checkout_total` |
| Dimensiones | `tier`, `marca` |

> [!NOTE]
> Si el formulario exige otro prefijo para la clave, respétalo y usa esa clave en la sesión 5.

- [ ] El pipeline tiene los 4 procesadores y la métrica.
:::

:::step id="ruta" title="Crea tu ruta dinámica"
En **Business events → Dynamic routing**, agrega una ruta:

- **Nombre:** `tu-alias`
- **Condición:** `event.provider == "tienda.<alumno>" or event.provider == "logistica.<alumno>"`
- **Pipeline:** `tu-alias`

Guarda. Las rutas se evalúan en orden: la primera que coincide gana.

- [ ] La ruta está activa y apunta a tu pipeline.
:::

:::step id="comprobar" title="Comprueba el resultado"
OpenPipeline procesa los eventos **nuevos** (no reprocesa los anteriores). Envía otra tanda:

```bash
bash lab/dynatrace/enviar-eventos.sh 20
```

```dql
fetch bizevents, from: now() - 5m
| filter event.provider == "logistica.<alumno>"
| fields timestamp, pedido, monto, region, cliente_email
```

```dql
timeseries ingresos = sum(bizevents.<alumno>.checkout_total), interval: 1m
```

- [ ] `monto` es un número y `region` está en mayúsculas.
- [ ] `cliente_email` ya no aparece en los eventos nuevos.
- [ ] La métrica de ingresos muestra datos.
:::

:::step id="cierre" title="Cierre (5 min)"
- [ ] Puedes explicar la diferencia entre una ruta y un pipeline.
- [ ] Sabes que el enmascaramiento en OpenPipeline protege los datos antes de guardarlos en Grail.
:::
