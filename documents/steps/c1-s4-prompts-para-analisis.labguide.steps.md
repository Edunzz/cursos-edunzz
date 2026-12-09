---
title: "Curso 1 - Sesión 4: prompts para análisis"
description: "Aprende a pedir diagnósticos al agente: acotar tiempo y servicio, exigir evidencia y definir el formato. Sales con la guía de prompts del equipo."
slug: "c1-s4-prompts-para-analisis"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-1", "prompts", "agentes-ia", "copilot"]
duration: "60 minutos"
level: "intermediate"
objectives:
  - "Comparar un prompt vago con uno estructurado sobre el mismo problema."
  - "Exigir y verificar la evidencia del agente."
  - "Usar prompts reutilizables (/diagnostico)."
  - "Escribir la guía de prompts del equipo (entregable)."
prerequisites:
  - "Sesión 3 completada: servidores MCP funcionando."
links:
  - label: "Plantilla: guía de prompts"
    url: "{{repo_url}}/blob/main/lab/plantillas/guia-prompts.md"
    icon: "file-text"
  - label: "Prompts reutilizables"
    url: "{{repo_url}}/tree/main/.github/prompts"
    icon: "github"
---

# {{ title }}

:::step id="anatomia" title="Explicación (10 min): anatomía de un prompt"
![Siete piezas de un prompt de análisis](../images/c1-s4-anatomia-prompt.drawio.png)

Las tres piezas que más cambian la calidad: **ventana de tiempo** (exacta), **alcance** (servicio, endpoint, atributo) y **evidencia** (las consultas y su resultado).

- [ ] Puedes nombrar las 7 piezas.
:::

:::step id="preparar" title="Prepara un problema real"
El piloto inyecta latencia y anota la hora:

```bash
bash lab/scripts/falla.sh latencia
date +%H:%M
```

Espera 2 minutos para que se note en las métricas.

- [ ] La falla está activa y anotaste la hora.
:::

:::step id="vago" title="Ronda 1: el prompt vago"
```text
¿Qué pasa con el sistema?
```

- [ ] Anotaste qué respondió y qué le faltó (tiempo, servicio, evidencia).
:::

:::step id="estructurado" title="Ronda 2: el prompt estructurado"
Reemplaza `HH:MM` por tus horas:

```text
Rol: actúa como SRE de guardia de la tienda.
Contexto: desde las HH:MM los checkouts se sienten lentos.
Ventana: de HH:MM a HH:MM; compárala con los 15 minutos anteriores.
Alcance: frontend POST /api/checkout y sus dependencias.
Tarea: encuentra en qué span se va el tiempo y por qué.
Evidencia: muestra cada PromQL, TraceQL y LogQL que uses, su fuente y el resultado.
Formato: tabla de evidencia y causa probable con confianza (alta, media o baja).
```

- [ ] El agente señaló a `payments` (o al span `payments.authorize`) como origen de la latencia.
- [ ] La respuesta trae una tabla con las consultas.
- [ ] El validador repitió una consulta y obtuvo lo mismo.
:::

:::step id="evidencia" title="Ronda 3: cuando falta la evidencia"
Si alguna afirmación no trae consulta, repregunta:

```text
¿Qué consulta exacta respalda que «el banco autorizador está lento»?
Si no ejecutaste ninguna, dilo y ejecútala ahora.
```

- [ ] Encontraste al menos una afirmación sin evidencia y la hiciste respaldar (o descartar).
:::

:::step id="reutilizables" title="Prompts reutilizables"
El repositorio trae prompts en `.github/prompts/`. En el chat escribe `/diagnostico` y completa los campos que te pide (síntoma, ventana, servicio).

- [ ] Usaste `/diagnostico` y comparaste su respuesta con la de la ronda 2.
- [ ] Revisaste `/alerta` y `/postmortem` (los usarás en la sesión 6).
:::

:::step id="guia" title="Escribe la guía de prompts del equipo (entregable)"
```bash
mkdir -p entregables && cp lab/plantillas/guia-prompts.md entregables/guia-prompts.md
```

Completa al menos **5 prompts probados** en la tabla, con lo que aprendiste en cada ronda. Súbela al repositorio de tu equipo (un *fork* de este o uno interno).

- [ ] La guía tiene 5 prompts probados.
- [ ] La guía incluye los antipatrones que vieron hoy.
:::

:::step id="cierre" title="Cierre (5 min)"
```bash
bash lab/scripts/falla.sh reset
```

- [ ] Quitaste la falla.
- [ ] Puedes explicar por qué «muéstrame la consulta» es la pregunta más importante.
:::
