---
title: "Prueba de práctica - Curso 1: observabilidad con agentes IA"
description: "Repaso de las 7 sesiones: stack OSS, telemetría amigable para IA, MCP, prompts, troubleshooting, alertas y límites del agente."
slug: "prueba-curso-1"
type: "test"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-1", "repaso"]
passingScore: 70
feedback: "immediate"
shuffle: true
---

# {{ title }}

:::question type="match"
Relaciona cada señal con el backend que la guarda en el laboratorio:

- Trazas :: Tempo
- Métricas :: Prometheus
- Logs :: Loki
:::

:::question type="single"
¿Qué componente calcula en el laboratorio las métricas RED (rate, errores y duración) a partir de las trazas?
- [ ] Grafana
- [x] El connector `spanmetrics` del OpenTelemetry Collector
- [ ] Las reglas de grabación de Prometheus
- [ ] Loki
:::explanation
El connector `spanmetrics` sale del pipeline de trazas y entra al de métricas: genera `traces_span_metrics_calls_total` y el histograma de duración sin instrumentar métricas a mano.
:::
:::

:::question type="text" answer="trace_id|traceid|trace id"
¿Qué campo de los logs permite saltar a su traza en Grafana?
:::hint
Es el mismo identificador que comparten todos los spans de una compra.
:::
:::

:::question type="multiple" points="2"
¿Qué hace que la telemetría sea amigable para un agente IA?
- [x] Nombres de servicio que dicen qué hacen (`payments`)
- [x] Atributos de negocio con prefijo propio (`app.order.id`, `app.customer.tier`)
- [ ] Poner el ID del pedido dentro del nombre del span
- [x] Dejar la PII fuera de la telemetría
:::explanation
Un ID en el nombre del span dispara la cardinalidad y no ayuda a agrupar: va como atributo.
:::
:::

:::question type="single"
En una sentencia OTTL del Collector, ¿cómo se escribe la clase de dígito de una expresión regular?
- [ ] `\d`
- [x] `\\d`
- [ ] `$d`
- [ ] `[:d:]`
:::explanation
Dentro de las cadenas de OTTL la barra invertida se escapa: `\\d` llega al motor de expresiones como `\d`.
:::
:::

:::question type="true-false" answer="true"
Con un token de rol Viewer y la opción `--disable-write`, el servidor MCP de Grafana no puede crear dashboards.
:::

:::question type="true-false" answer="false"
Lo que el agente lee por MCP se queda dentro del Codespace.
:::explanation
El agente envía al modelo de IA la telemetría que consulta. Por eso el laboratorio usa datos sintéticos y enmascara la PII.
:::
:::

:::question type="single"
Un prompt pregunta «¿qué pasa con todo el sistema?». ¿Qué pieza le falta sobre todo para evitar una respuesta genérica?
- [ ] Rol
- [x] Alcance (servicio, endpoint o atributo)
- [ ] Formato
- [ ] Contexto
:::

:::question type="order"
Ordena el método de troubleshooting con el agente:

1. Síntoma
2. Métricas RED
3. Trazas
4. Logs
5. Hipótesis con evidencia
6. Validación humana
:::

:::question type="single"
Con `falla.sh caida`, ¿qué señal suele pasar desapercibida en el diagnóstico?
- [x] Que payments dejó de emitir telemetría
- [ ] La latencia de frontend
- [ ] Los logs de error de orders
- [ ] Los checkouts fallidos
:::explanation
Un servicio caído no reporta errores: simplemente desaparece. Hay que preguntar por la ausencia de datos.
:::
:::

:::question type="multiple"
¿Qué tiene una alerta accionable?
- [x] Mide el impacto en el usuario
- [x] Un umbral basado en datos reales
- [x] Una duración (`for` o *pending period*) para evitar ruido
- [ ] Se dispara con cualquier pico de CPU
:::

:::question type="number" answer="2" tolerance="0"
Una regla de Grafana evalúa cada 1 minuto con un *pending period* de 2 minutos. ¿Cuántos minutos, como mínimo, debe mantenerse la condición para pasar a Firing?
:::

:::question type="true-false" answer="false"
Si la respuesta del agente suena razonable, se puede aceptar aunque no traiga la consulta que la respalda.
:::
