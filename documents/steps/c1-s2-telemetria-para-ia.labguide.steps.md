---
title: "Curso 1 - Sesión 2: telemetría amigable para IA"
description: "Corrige nombres de servicios y spans, agrega atributos de negocio y enmascara la PII en el Collector para que un agente pueda razonar con la telemetría."
slug: "c1-s2-telemetria-para-ia"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-1", "opentelemetry", "collector", "ottl", "pii"]
duration: "60 minutos"
level: "intermediate"
objectives:
  - "Dar nombres claros a servicios y spans."
  - "Agregar atributos de negocio a los spans y logs."
  - "Enmascarar PII en el Collector con el procesador transform (OTTL)."
  - "Comprobar el antes y el después con consultas."
prerequisites:
  - "Sesión 1 completada."
links:
  - label: "Solución de la sesión"
    url: "{{repo_url}}/tree/main/lab/solutions/s2"
    icon: "github"
---

# {{ title }}

:::step id="por-que" title="Explicación (10 min): un agente solo ve lo que la telemetría dice"
Un agente no lee el código: razona con nombres, atributos y mensajes. Si el servicio se llama `svc-pay-01` y el span `process`, el agente adivina. Si además hay PII en los logs, esa PII viaja al modelo de IA.

![Antes y después: nombres, atributos, logs y correlación](../images/c1-s2-telemetria-ia.drawio.png)

Buenas prácticas:

- **Nombres de servicio** que digan qué hacen (`payments`), estables entre entornos.
- **Nombres de span** con verbo y objeto (`orders.create`), sin IDs dentro (alta cardinalidad).
- **Atributos de negocio** con prefijo propio (`app.order.id`, `app.customer.tier`), siguiendo las convenciones semánticas para lo estándar (`http.*`).
- **Correlación** por `trace_id` en los logs (ya viene) y los mismos atributos en logs y spans.
- **PII** fuera de la telemetría; el Collector es la red de seguridad.

- [ ] Puedes nombrar 3 problemas de la telemetría actual.
:::

:::step id="servicio" title="Renombra el servicio de pagos"
En `lab/compose.yaml`, servicio `payments`, cambia:

```yaml
OTEL_SERVICE_NAME: svc-pay-01
```

por:

```yaml
OTEL_SERVICE_NAME: payments
```

```bash
docker compose -f lab/compose.yaml up -d payments
```

- [ ] En 1-2 minutos, `verificar.sh` muestra métricas de `payments`.
:::

:::step id="spans" title="Spans con nombre y atributos de negocio"
Abre `lab/app/src/orders.js`. Haz estos cambios (compáralos con la solución si te atoras):

1. Renombra el span `process` a `orders.create`.
2. Quita `span.setAttribute('cliente.email', …)`: es PII.
3. Agrega los atributos de negocio al inicio del span:

```js
const ctx = {
  'app.order.id': orderId,
  'app.customer.tier': cliente.tier || 'desconocido',
  'app.order.items': items.length,
  'app.product.skus': items.map((i) => i.sku).join(','),
  'app.payment.brand': pago.marca || 'desconocida',
};
span.setAttributes(ctx);
```

4. Cambia los logs de texto libre por logs estructurados: `logger.info({ ...ctx }, 'Pedido confirmado')`.

Haz lo mismo en `payments.js`: span `payments.authorize` con `app.order.id`, `app.payment.amount`, `app.payment.brand` y `app.customer.tier`.

```bash
diff lab/app/src/orders.js lab/solutions/s2/orders.js     # cuánto te falta
docker compose -f lab/compose.yaml up -d --build orders payments
```

- [ ] orders y payments se reconstruyeron sin errores.
- [ ] En Tempo, la traza nueva tiene los spans `orders.create` y `payments.authorize`.
- [ ] Los spans muestran los atributos `app.*`.
:::

:::step id="pii" title="Enmascara la PII en el Collector"
![Pipeline del Collector con el procesador transform/pii en trazas y logs](../images/c1-s2-pipeline.drawio.png)

En `lab/otel-collector/config.yaml`, dentro de `processors:`, agrega:

```yaml
  transform/pii:
    error_mode: ignore
    log_statements:
      - 'replace_pattern(log.body, "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}", "[EMAIL]")'
      - 'replace_pattern(log.body, "\\b(?:\\d[ -]?){11,15}\\d\\b", "[TARJETA]")'
      - 'set(log.attributes["cliente.email"], "[EMAIL]") where log.attributes["cliente.email"] != nil'
      - 'delete_key(log.attributes, "pago.tarjeta")'
    trace_statements:
      - 'delete_key(span.attributes, "cliente.email")'
```

Y agrégalo a los pipelines de `traces` y `logs`, entre `memory_limiter` y `batch`:

```yaml
      processors: [memory_limiter, transform/pii, batch]
```

```bash
docker compose -f lab/compose.yaml up -d --force-recreate otel-collector
docker compose -f lab/compose.yaml logs --tail=20 otel-collector
```

> [!WARNING]
> En OTTL la barra invertida se escribe doble (`\\d`, `\\.`). Si el Collector no arranca, el log dice en qué sentencia está el error.

- [ ] El Collector arrancó sin errores.
:::

:::step id="comprobar" title="Comprueba el antes y el después"
En Grafana (Explore → Loki), con el rango de los **últimos 2 minutos**:

```logql
{service_namespace="tienda"} |= "@example.com"
```

```logql
{service_name="orders"} |= "[EMAIL]"
```

En Tempo:

```traceql
{ span.app.customer.tier = "gold" }
```

- [ ] La primera consulta no devuelve logs nuevos (sin emails en claro).
- [ ] La segunda muestra los emails enmascarados.
- [ ] Puedes filtrar trazas por tier de cliente.
:::

:::step id="atajo" title="¿No terminaste? Aplica la solución"
Para llegar a la sesión 3 con todo listo:

```bash
bash lab/scripts/solucion.sh s2
```

Guarda tus archivos en `lab/.state/backup-s2-…` y aplica la solución completa.

- [ ] Tu entorno tiene la solución de la sesión 2 (propia o aplicada).
:::

:::step id="cierre" title="Cierre (5 min)"
- [ ] Puedes explicar por qué `app.customer.tier` ayuda a un agente y `cliente.email` no.
- [ ] Sabes que el enmascaramiento en el Collector es la red de seguridad, no la solución: lo correcto es no registrar PII.
:::
