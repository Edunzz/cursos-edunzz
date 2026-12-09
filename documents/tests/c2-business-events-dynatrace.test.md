---
title: "Prueba de práctica - Curso 2: Business Events con Dynatrace"
description: "Repaso de captura con OneAgent, ingesta por API, OpenPipeline, DQL, dashboards y alertas sobre KPIs."
slug: "prueba-curso-2"
type: "test"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-2", "repaso", "dynatrace"]
passingScore: 70
feedback: "immediate"
shuffle: true
---

# {{ title }}

:::question type="single"
¿Qué modo de OneAgent exige Dynatrace en el host para capturar business events con OneAgent?
- [x] Full-Stack
- [ ] Infrastructure
- [ ] Discovery
- [ ] Application-only
:::explanation
Por eso la tienda del curso corre en una VM con OneAgent Full-Stack y no dentro de los Codespaces.
:::
:::

:::question type="multiple" points="2"
¿Qué partes tiene una regla de captura de OneAgent?
- [x] Disparadores (fuente, operador y valor)
- [x] Campos de datos
- [x] `event.provider` y `event.type`
- [ ] Un dashboard asociado
:::

:::question type="true-false" answer="true"
Los disparadores de una misma regla de captura se combinan con AND: todos deben cumplirse.
:::

:::question type="text" answer="/api/v2/bizevents/ingest|api/v2/bizevents/ingest"
¿Qué ruta de la API de Dynatrace recibe business events por POST?
:::

:::question type="text" answer="bizevents.ingest|ingest bizevents"
¿Qué scope necesita un token clásico para enviar business events por la API?
:::

:::question type="true-false" answer="false"
Conviene capturar el email y el número de tarjeta en el evento para poder segmentar a los clientes.
:::explanation
Es PII y el KPI no la necesita. Se segmenta por campos como `tier` o `marca`; si la PII llega por API, se quita en OpenPipeline.
:::
:::

:::question type="match"
Relaciona cada necesidad con la pieza de OpenPipeline que la resuelve:

- Convertir `"S/ 534,20"` en un número :: Procesador DQL
- Llevar tus eventos a tu pipeline :: Ruta dinámica
- Tener ingresos por minuto para una alerta :: Extracción de métrica
- Que el email nunca se guarde :: fieldsRemove en el pipeline
:::

:::question type="order"
Ordena los comandos de una consulta DQL de conversión:

1. fetch bizevents
2. filter
3. summarize
4. fieldsAdd
:::

:::question type="single"
¿Qué función de DQL cuenta solo los eventos que cumplen una condición?
- [x] `countIf`
- [ ] `count`
- [ ] `countDistinct`
- [ ] `sum`
:::

:::question type="number" answer="29" tolerance="0.1"
Hubo 2000 vistas de producto y 580 checkouts. ¿Cuál es la conversión en porcentaje?
:::

:::question type="single"
¿Sobre qué evalúa un detector de anomalías de Davis en el laboratorio?
- [x] Una consulta `timeseries` sobre la métrica extraída en OpenPipeline
- [ ] Un mosaico del dashboard
- [ ] Un notebook guardado
- [ ] La regla de captura de OneAgent
:::

:::question type="single"
Para probar la alerta de «ingresos bajos», ¿por qué se baja el tráfico en lugar de detenerlo?
- [x] Sin datos, el detector no tiene valores que comparar con el umbral
- [ ] Porque detener el tráfico borra los eventos
- [ ] Porque OneAgent se desinstala
- [ ] No hay diferencia
:::
