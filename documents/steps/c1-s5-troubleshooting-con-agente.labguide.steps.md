---
title: "Curso 1 - Sesión 5: troubleshooting con el agente"
description: "Tres fallas inyectadas (latencia, errores y caída de dependencia): el agente encuentra la causa raíz y el equipo la valida con evidencia."
slug: "c1-s5-troubleshooting-con-agente"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-1", "troubleshooting", "causa-raiz", "agentes-ia"]
duration: "60 minutos"
level: "intermediate"
objectives:
  - "Aplicar el método síntoma → métricas → trazas → logs con el agente."
  - "Encontrar la causa raíz de tres fallas distintas."
  - "Validar cada hipótesis del agente antes de aceptarla."
prerequisites:
  - "Sesión 4 completada: guía de prompts empezada."
links:
  - label: "Script de fallas"
    url: "{{repo_url}}/blob/main/lab/scripts/falla.sh"
    icon: "github"
---

# {{ title }}

:::step id="metodo" title="Explicación (10 min): el método"
![Método de troubleshooting: síntoma, métricas, trazas, logs, hipótesis y validación](../images/c1-s5-troubleshooting.drawio.png)

Las fallas de hoy se inyectan con un script, son reversibles y no tocan el código:

![Fallas controladas en payments y la falla sorpresa](../images/c1-s5-fallas.drawio.png)

Por cada ronda: el **piloto** inyecta y conversa con el agente; el **validador** cronometra y repite las consultas. Cambien de rol en cada ronda.

- [ ] Conoces el método y los roles.
:::

:::step id="registro" title="Prepara el registro"
Copia esta tabla en `entregables/troubleshooting.md` y llénala en cada ronda:

```markdown
| Ronda | Inyección (hora) | Primera hipótesis (hora) | Causa raíz | Consultas clave | ¿Confirmada? |
|---|---|---|---|---|---|
| Latencia | | | | | |
| Errores | | | | | |
| Caída | | | | | |
```

- [ ] Tienes el registro listo.
:::

:::step id="latencia" title="Ronda 1: latencia"
```bash
bash lab/scripts/falla.sh latencia
```

Espera 2 minutos y usa `/diagnostico` con el síntoma «checkouts lentos».

- [ ] El agente identificó el servicio y el span donde se va el tiempo.
- [ ] El validador confirmó el p95 con una PromQL y vio la traza lenta en Tempo.
- [ ] Registraste la ronda.
:::

:::step id="errores" title="Ronda 2: errores 5xx"
```bash
bash lab/scripts/falla.sh errores
```

Síntoma para el agente: «aumentan los checkouts fallidos».

- [ ] El agente distinguió dónde nace el error (503 en payments) y dónde se propaga (502 en orders y frontend).
- [ ] Trajo el mensaje de error de los logs por `trace_id`.
- [ ] Registraste la ronda.
:::

:::step id="caida" title="Ronda 3: caída de dependencia"
```bash
bash lab/scripts/falla.sh caida
```

Síntoma: «nadie puede comprar».

> [!TIP]
> Con el servicio caído, `payments` **deja de emitir** telemetría. Un buen diagnóstico nota la ausencia de datos, no solo los errores de orders. Si el agente no lo menciona, pregúntale: «¿qué servicios dejaron de reportar en los últimos 5 minutos?».

- [ ] El agente encontró errores de conexión en orders.
- [ ] El agente (o tú) notó que payments dejó de reportar.
- [ ] Registraste la ronda.
:::

:::step id="cierre" title="Cierre (5 min)"
```bash
bash lab/scripts/falla.sh reset
```

- [ ] Sin fallas activas (`falla.sh estado`).
- [ ] Anotaste en tu guía de prompts lo que funcionó mejor hoy.
:::
