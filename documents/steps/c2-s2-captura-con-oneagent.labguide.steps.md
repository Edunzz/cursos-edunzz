---
title: "Curso 2 - Sesión 2: captura con OneAgent"
description: "Crea reglas de captura con disparadores y campos de datos para convertir las peticiones de la tienda en business events: checkout con su monto, producto visto y carrito."
slug: "c2-s2-captura-con-oneagent"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-2", "dynatrace", "oneagent", "business-events"]
duration: "60 minutos"
level: "intermediate"
objectives:
  - "Crear una regla de captura con disparadores y campos de datos."
  - "Capturar el evento de checkout con su monto."
  - "Capturar los pasos del embudo (producto visto y carrito)."
  - "Verificar los eventos capturados con DQL."
prerequisites:
  - "Sesión 1 completada: `lab/dynatrace/.env` configurado."
  - "Permisos en el tenant para crear reglas de business events."
links:
  - label: "Documentación: captura con OneAgent"
    url: "https://docs.dynatrace.com/docs/observe/business-observability/bo-events-capturing"
    icon: "book-open"
---

# {{ title }}

:::step id="anatomia" title="Explicación (10 min): anatomía de una regla"
![Una regla de captura: disparadores, campos de datos y evento resultante](../images/c2-s2-regla-captura.drawio.png)

- **Disparadores:** fuente (path, método, cabecera, cuerpo…), operador y valor. Todos deben cumplirse (AND).
- **Campos de datos:** qué valor sacar y de dónde (por ejemplo, `carrito.total` del cuerpo de la petición).
- **Evento:** `event.provider` y `event.type` son obligatorios; `event.category` es opcional.

> [!IMPORTANT]
> El tenant es compartido: tu regla **siempre** lleva el disparador de la cabecera `x-alumno` con tu alias. Sin él, capturas el tráfico de todos.

- [ ] Conoces las 3 partes de una regla.
:::

:::step id="servicios" title="Comprueba que OneAgent ve la tienda"
1. En el tenant, abre **Services** y busca los servicios de la tienda (frontend, orders y payments en la VM).
2. Comprueba que tu tráfico sigue corriendo:

```bash
bash lab/dynatrace/trafico.sh estado
```

- [ ] Ves los servicios de la tienda con peticiones recientes.
- [ ] Tu tráfico está corriendo.
:::

:::step id="checkout" title="Regla 1: checkout con su monto"
Ve a **Settings → Collect and capture → Business events → Incoming → Add new incoming rule**.

| Campo | Valor |
|---|---|
| Nombre de la regla | `tu-alias-checkout` |
| Disparador 1 | Request - Path / equals / `/api/checkout` |
| Disparador 2 | Request - HTTP Method / equals / `POST` |
| Disparador 3 | Request - HTTP Header `x-alumno` / equals / tu alias |
| `event.provider` | `tienda.<alumno>` (valor fijo, con tu alias) |
| `event.type` | `tienda.checkout` |
| `event.category` | `ventas` |

Campos de datos (**Add data field**):

| Nombre | Fuente | Ruta |
|---|---|---|
| `total` | Request - Body | `carrito.total` |
| `moneda` | Request - Body | `carrito.moneda` |
| `tier` | Request - Body | `cliente.tier` |
| `marca` | Request - Body | `pago.marca` |
| `canal` | Request - Body | `canal` |
| `sesion` | Request - Body | `sesion` |
| `alumno` | Request - HTTP Header | `x-alumno` |

Guarda la regla y comprueba que quede **Enabled**.

- [ ] La regla está creada y habilitada.
- [ ] No capturaste `cliente.email` ni `pago.tarjeta`.
:::

:::step id="embudo" title="Reglas 2 y 3: el resto del embudo"
Crea dos reglas más con el mismo patrón (siempre con el disparador de `x-alumno`):

| Regla | Disparadores | `event.type` | Campos de datos |
|---|---|---|---|
| `tu-alias-producto` | Path / starts with / `/api/productos/` y Method / equals / `GET` | `tienda.producto.visto` | `alumno` (cabecera) |
| `tu-alias-carrito` | Path / equals / `/api/carrito` y Method / equals / `POST` | `tienda.carrito.agregado` | `sku`, `cantidad`, `sesion` (cuerpo) y `alumno` (cabecera) |

> [!WARNING]
> Nunca uses `/` como valor de un disparador de path: capturaría casi todo.

- [ ] Las 3 reglas están habilitadas.
:::

:::step id="verificar" title="Verifica los eventos"
Espera 2-3 minutos. En tu notebook:

```dql
fetch bizevents, from: now() - 15m
| filter event.provider == "tienda.<alumno>"
| summarize eventos = count(), by: { event.type }
```

```dql
fetch bizevents, from: now() - 15m
| filter event.provider == "tienda.<alumno>" and event.type == "tienda.checkout"
| fields timestamp, total, moneda, tier, marca, canal
| limit 20
```

> [!TIP]
> Si no aparece nada: revisa que el tráfico corre, que el alias de la regla es igual al de `lab/dynatrace/.env` y la columna **Status** de la regla (eventos de las últimas 6 horas).

- [ ] Ves los 3 tipos de evento.
- [ ] Los checkouts traen `total`, `tier` y `marca`.
:::

:::step id="cierre" title="Cierre (5 min)"
- [ ] Puedes explicar por qué cada regla filtra por tu cabecera `x-alumno`.
- [ ] Deja el tráfico corriendo para la sesión 3.
:::
