---
title: "Curso 2 - Sesión 4: análisis con DQL"
description: "Consulta los business events con DQL: fetch bizevents, filtros, summarize y series de tiempo. Calcula conversión, abandono, ingresos y segmentos."
slug: "c2-s4-analisis-con-dql"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-2", "dynatrace", "dql", "business-events"]
duration: "60 minutos"
level: "intermediate"
objectives:
  - "Explorar los eventos con fetch, filter y summarize."
  - "Calcular conversión y abandono del embudo."
  - "Construir series de tiempo de ingresos con makeTimeseries."
  - "Segmentar por tipo de cliente y medio de pago."
prerequisites:
  - "Sesiones 2 y 3 completadas: eventos capturados y normalizados."
links:
  - label: "Consultas de referencia"
    url: "{{repo_url}}/tree/main/lab/dynatrace/dql"
    icon: "github"
---

# {{ title }}

:::step id="explicacion" title="Explicación (10 min): una consulta es una tubería"
![Comandos DQL encadenados: fetch, filter, summarize, fieldsAdd y makeTimeseries](../images/c2-s4-dql.drawio.png)

Reglas para consultas rápidas y baratas: **acota el tiempo** (`from:`), **filtra temprano** y trae solo los campos que necesitas.

Las consultas de hoy están en `lab/dynatrace/dql/`. Reemplaza `<alumno>` por tu alias.

- [ ] Sabes por qué filtrar temprano.
:::

:::step id="explorar" title="Explora tus eventos"
```dql
fetch bizevents, from: now() - 30m
| filter event.provider == "tienda.<alumno>" or event.provider == "logistica.<alumno>"
| summarize eventos = count(), by: { event.provider, event.type }
| sort eventos desc
```

- [ ] Ves los 4 tipos de evento (3 de OneAgent y 1 de la API).
:::

:::step id="embudo" title="Conversión y abandono"
```dql
fetch bizevents, from: now() - 1h
| filter event.provider == "tienda.<alumno>"
| summarize vistas = countIf(event.type == "tienda.producto.visto"),
            carritos = countIf(event.type == "tienda.carrito.agregado"),
            checkouts = countIf(event.type == "tienda.checkout")
| fieldsAdd conversion_pct = round(100.0 * checkouts / vistas, decimals: 1),
            abandono_carrito_pct = round(100.0 * (carritos - checkouts) / carritos, decimals: 1)
```

Por **sesión** (más preciso que por evento):

```dql
fetch bizevents, from: now() - 1h
| filter event.provider == "tienda.<alumno>"
| filter event.type == "tienda.carrito.agregado" or event.type == "tienda.checkout"
| summarize sesiones = countDistinct(sesion), by: { event.type }
```

- [ ] Calculaste la conversión del embudo.
- [ ] Calculaste el abandono de carrito por sesión y lo comparaste con el de eventos.
:::

:::step id="series" title="Ingresos en el tiempo"
```dql
fetch bizevents, from: now() - 2h
| filter event.provider == "tienda.<alumno>" and event.type == "tienda.checkout"
| makeTimeseries ingresos = sum(toDouble(total)), pedidos = count(), interval: 5m
```

Cambia la visualización a **línea**.

- [ ] Ves la serie de ingresos y de pedidos.
:::

:::step id="segmentos" title="Segmentos: quién compra y con qué paga"
```dql
fetch bizevents, from: now() - 1h
| filter event.provider == "tienda.<alumno>" and event.type == "tienda.checkout"
| summarize pedidos = count(),
            ingresos = sum(toDouble(total)),
            ticket_promedio = avg(toDouble(total)),
            by: { tier, marca }
| sort ingresos desc
```

- [ ] Identificaste el segmento con más ingresos.
:::

:::step id="reto" title="Reto en parejas (15 min)"
Escribe tus propias consultas para responder:

1. ¿Qué **canal** (`web` o `app`) tiene el ticket promedio más alto?
2. ¿Cuántas **entregas por región** reportó logística en la última hora?
3. ¿Qué porcentaje de los ingresos viene de clientes `gold`?

Guarda las tres consultas en tu notebook con un título claro.

- [ ] Respondiste las 3 preguntas con DQL.
- [ ] El validador revisó que cada consulta acota el tiempo y filtra por tu alias.
:::

:::step id="cierre" title="Cierre (5 min)"
- [ ] Tu notebook tiene las consultas del embudo, la serie de ingresos y los segmentos: las usarás en el dashboard de la sesión 5.
:::
