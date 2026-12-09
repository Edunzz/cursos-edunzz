---
title: "Curso 1 - Sesión 1: stack listo"
description: "Levanta la tienda instrumentada con OpenTelemetry y el stack open source (Collector, Prometheus, Loki, Tempo y Grafana) y valida que llegan las 3 señales."
slug: "c1-s1-stack-listo"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-1", "opentelemetry", "grafana", "prometheus", "loki", "tempo"]
duration: "60 minutos"
level: "intermediate"
objectives:
  - "Levantar todo el entorno con un solo comando."
  - "Comprobar que llegan métricas, logs y trazas."
  - "Saltar de un log a su traza y de una traza a sus logs."
  - "Consultar las 3 señales desde la terminal (promtool, logcli, tempo-cli)."
prerequisites:
  - "Procedimiento «Preparar tu Codespace» completado."
  - "OTCA o conocimiento equivalente de OpenTelemetry."
  - "Docker básico."
links:
  - label: "Abrir en Codespaces"
    url: "https://codespaces.new/{{repo}}?quickstart=1"
    icon: "github"
    highlight: true
  - label: "Código de la tienda"
    url: "{{repo_url}}/tree/main/lab/app/src"
    icon: "github"
---

# {{ title }}

:::step id="arquitectura" title="Explicación (10 min): el stack"
La tienda (tres servicios Node.js) emite trazas, métricas y logs con el SDK de OpenTelemetry. El **Collector** los recibe por OTLP y los reparte: trazas a **Tempo**, métricas a **Prometheus** y logs a **Loki**. **Grafana** lee las tres fuentes y las correlaciona.

![Stack de la sesión 1: tienda, Collector, Tempo, Prometheus, Loki y Grafana](../images/c1-s1-stack.drawio.png)

Además, el Collector calcula métricas **RED** (rate, errores y duración) a partir de las trazas con el *connector* `spanmetrics`: no hace falta instrumentar métricas a mano para saber cómo está cada servicio.

- [ ] Sabes a qué backend va cada señal.
- [ ] Sabes de dónde salen las métricas RED.
:::

:::step id="levantar" title="Levanta (o confirma) el entorno"
El Codespace lo levanta solo al arrancar. Para confirmarlo o volver a levantarlo:

```bash
bash lab/scripts/up.sh
docker compose -f lab/compose.yaml ps
```

- [ ] Los 9 servicios aparecen como `running` (`frontend`, `orders`, `payments`, `loadgen`, `otel-collector`, `prometheus`, `loki`, `tempo`, `grafana`).
:::

:::step id="verificar" title="Valida que llegan las 3 señales"
```bash
bash lab/scripts/verificar.sh
```

- [ ] Hay métricas RED de `frontend`, `orders` y `svc-pay-01`.
- [ ] Hay logs de los tres servicios en Loki.
- [ ] Hay trazas en Tempo y el script muestra un `traceID` de ejemplo.

> [!NOTE]
> ¿`svc-pay-01`? Es el servicio de pagos con un nombre poco claro **a propósito**. Lo corregirás en la sesión 2.
:::

:::step id="metricas" title="Métricas en Prometheus"
Abre el puerto **9090** (pestaña PORTS) y ejecuta:

```promql
sum by (service_name) (rate(traces_span_metrics_calls_total{span_kind="SPAN_KIND_SERVER"}[1m]))
```

Luego la métrica de negocio:

```promql
sum by (estado) (rate(tienda_checkouts_total[5m])) * 60
```

- [ ] Ves la tasa de peticiones por servicio.
- [ ] Ves los checkouts por minuto por estado (`confirmado`, `rechazado`, `error`).
:::

:::step id="trazas" title="Una compra, una traza"
En Grafana: **Explore → Tempo → TraceQL** y ejecuta:

```traceql
{ resource.service.name = "frontend" && span.http.route = "/api/checkout" }
```

Abre una traza. Verás la cascada de spans de los tres servicios, todos con el mismo `trace_id`:

![Una compra genera una traza con spans en frontend, orders y payments](../images/c1-s1-flujo.drawio.png)

- [ ] La traza tiene spans de `frontend`, `orders` y `svc-pay-01`.
- [ ] Encontraste el span manual `process` de orders.
- [ ] Identificaste cuál span dura más.
:::

:::step id="logs" title="De un log a su traza"
En **Explore → Loki**:

```logql
{service_name="orders"}
```

Abre un log y busca el campo `trace_id`. Pulsa **Ver traza**: Grafana abre la traza en Tempo. Desde la traza, el botón de logs de cada span hace el camino inverso.

- [ ] Saltaste de un log a su traza.
- [ ] Saltaste de un span a sus logs.
- [ ] Notaste que los logs de orders muestran el **email y la tarjeta** del cliente (anótalo para la sesión 2).
:::

:::step id="cli" title="Las 3 señales desde la terminal"
El agente también podrá usar estos CLI (sesión 3). Pruébalos:

```bash
promtool query instant http://localhost:9090 'sum by (service_name) (rate(traces_span_metrics_calls_total[1m]))'
logcli query '{service_name="orders"}' --since=5m --limit=5
tempo-cli query api search localhost:3200 '{ resource.service.name = "frontend" }' now-5m now
```

- [ ] Los tres comandos devuelven datos.
:::

:::step id="cierre" title="Cierre (5 min)"
- [ ] Puedes explicar el recorrido de una compra en las 3 señales.
- [ ] Anotaste 2 problemas de la telemetría que te costó entender (nombres, falta de datos, PII).

> [!TIP]
> Si algo no levanta: `docker compose -f lab/compose.yaml logs --tail=50 <servicio>`. Al terminar, **detén el Codespace**.
:::
