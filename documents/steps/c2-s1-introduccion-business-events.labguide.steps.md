---
title: "Curso 2 - Sesión 1: introducción a Business Events"
description: "Qué son los business events, sus casos de uso y fuentes de captura. Configuras tu acceso al laboratorio y defines los KPIs de un caso de cliente."
slug: "c2-s1-introduccion-business-events"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-2", "dynatrace", "business-events", "kpi"]
duration: "60 minutos"
level: "beginner"
objectives:
  - "Explicar qué es un business event y en qué se diferencia de un log o una métrica."
  - "Reconocer las fuentes de captura y los casos de uso."
  - "Configurar tu alias, la tienda y el tenant en el Codespace."
  - "Definir los KPIs de un caso de cliente."
prerequisites:
  - "Conocimiento básico de OneAgent y servicios en Dynatrace."
  - "Acceso al tenant de laboratorio (te lo da el instructor)."
  - "Procedimiento «Preparar tu Codespace» completado."
links:
  - label: "Plantilla: KPIs de negocio"
    url: "{{repo_url}}/blob/main/lab/plantillas/kpis-negocio.md"
    icon: "file-text"
  - label: "Documentación: Business events"
    url: "https://docs.dynatrace.com/docs/observe/business-observability/bo-events-capturing"
    icon: "book-open"
---

# {{ title }}

:::step id="que-son" title="Explicación (15 min): qué son los business events"
Un **business event** es un registro con datos de negocio (un pedido, su monto, el tipo de cliente) guardado en Grail. A diferencia de una métrica, conserva cada evento con todos sus campos; a diferencia de un log, tiene estructura pensada para análisis de negocio.

![Fuentes de business events, OpenPipeline, Grail y consumidores](../images/c2-s1-fuentes.drawio.png)

Casos de uso típicos: **embudos de conversión**, **ingresos en tiempo real**, **detección de fraude** y **SLA de negocio** (por ejemplo, pedidos entregados a tiempo).

- [ ] Puedes explicar la diferencia entre un business event, un log y una métrica.
- [ ] Conoces las 3 fuentes que usaremos: OneAgent, API y OpenPipeline para procesarlas.
:::

:::step id="entorno" title="El entorno del curso"
La tienda corre en una **VM compartida** con OneAgent Full-Stack (requisito de Dynatrace para capturar business events con OneAgent). Tú trabajas desde tu Codespace: generas tráfico con tu alias y envías eventos por API.

![Entorno del curso 2: Codespace, VM compartida y tenant de laboratorio](../images/c2-entorno.drawio.png)

- [ ] Entiendes por qué la tienda no corre en tu Codespace para este curso.
:::

:::step id="configurar" title="Configura tu acceso"
```bash
cp lab/dynatrace/.env.example lab/dynatrace/.env
```

Edita `lab/dynatrace/.env` con lo que te da el instructor:

| Variable | Qué es |
|---|---|
| `ALUMNO` | Tu alias: solo minúsculas y números (por ejemplo `jromero`). |
| `TIENDA_URL` | URL de la tienda en la VM, por ejemplo `http://203.0.113.10:8080`. |
| `DT_ENV_URL` | URL del tenant, sin barra final. |
| `DT_API_TOKEN` | Token con el scope `bizevents.ingest` (solo ingesta). |

```bash
bash lab/dynatrace/trafico.sh prueba
```

- [ ] La prueba responde con `"estado":"confirmado"` y un número de pedido.
:::

:::step id="datos" title="Mira los datos que vas a capturar"
El cuerpo de una compra (lo envía el generador de tráfico):

```json
{
  "sesion": "S-mf3k-a1b2",
  "cliente": { "nombre": "Ana Quispe", "email": "ana.quispe0@example.com", "tier": "gold" },
  "pago": { "marca": "visa", "tarjeta": "4111 1111 1111 1111" },
  "carrito": { "items": [{ "sku": "SKU-103", "cantidad": 1 }], "total": 149, "moneda": "PEN" },
  "canal": "web"
}
```

- [ ] Identificaste los campos útiles para el negocio (`total`, `tier`, `marca`, `canal`).
- [ ] Identificaste los campos que **no** deben capturarse (email y tarjeta).
:::

:::step id="kpis" title="Define los KPIs de un caso de cliente (taller)"
![Embudo de la tienda y sus KPIs](../images/c2-s1-embudo.drawio.png)

```bash
mkdir -p entregables && cp lab/plantillas/kpis-negocio.md entregables/kpis-negocio.md
```

En parejas, completa la plantilla para la tienda **o** para un cliente real que conozcan (sin datos confidenciales): proceso, embudo, KPIs con fórmula, umbral y dueño.

- [ ] Definieron al menos 4 KPIs con fórmula.
- [ ] Cada KPI tiene un umbral de alerta propuesto.
- [ ] Listaron los datos que no se van a capturar.
:::

:::step id="tenant" title="Entra al tenant"
1. Inicia sesión en el tenant de laboratorio.
2. Abre **Notebooks** y crea uno llamado `tu alias - tienda`.
3. Ejecuta:

```dql
fetch bizevents, from: now() - 1h
| summarize eventos = count(), by: { event.provider }
```

- [ ] El notebook ejecuta la consulta (aunque todavía no haya eventos tuyos).
:::

:::step id="cierre" title="Cierre (5 min)"
```bash
bash lab/dynatrace/trafico.sh start
```

Deja el tráfico corriendo: en la sesión 2 lo vas a capturar.

- [ ] El tráfico está corriendo (`trafico.sh estado`).
:::
