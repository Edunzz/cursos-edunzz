---
title: "Curso 1 - Sesión 7: caso integrador"
description: "Incidente sorpresa: un equipo investiga sin agente y otro con agente. Comparan tiempo, acierto y evidencia, discuten límites y alucinaciones y cierran con una retro."
slug: "c1-s7-caso-integrador"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-1", "caso-integrador", "agentes-ia", "retro"]
duration: "60 minutos"
level: "advanced"
objectives:
  - "Resolver un incidente desconocido con y sin agente."
  - "Comparar los resultados con criterios objetivos."
  - "Reconocer los límites y las alucinaciones del agente."
  - "Cerrar el curso con una retro."
prerequisites:
  - "Sesiones 1 a 6 completadas."
links:
  - label: "Plantilla: comparación"
    url: "{{repo_url}}/blob/main/lab/plantillas/comparacion-s7.md"
    icon: "file-text"
---

# {{ title }}

:::step id="reglas" title="Explicación (5 min): reglas del juego"
![Caso integrador: equipo sin agente contra pareja con agente](../images/c1-s7-integrador.drawio.png)

- Grupos de 4: una **pareja sin agente** (solo Grafana y CLI) y una **pareja con agente**.
- **25 minutos** de investigación. Prohibido leer el código o el script de fallas.
- Gana la causa raíz **correcta y con evidencia**, no la más rápida.

- [ ] Los grupos y las parejas están definidos.
:::

:::step id="inyectar" title="Inyecta la falla sorpresa"
El instructor anuncia una **semilla** (un número). Cada pareja la usa en su Codespace para que todos tengan la misma falla:

```bash
bash lab/scripts/falla.sh sorpresa <semilla>
cp lab/plantillas/comparacion-s7.md entregables/comparacion-s7.md
```

- [ ] La falla está activa y anotaron la hora de inicio.
:::

:::step id="investigar" title="Investiguen (25 min)"
**Sin agente:** dashboard → Explore (PromQL, TraceQL, LogQL) → hipótesis.

**Con agente:** `/diagnostico` → evidencia → el validador repite cada consulta.

> [!TIP]
> Esta falla no afecta a todas las compras. Busquen qué tienen en común las trazas afectadas: los atributos `app.*` son su mejor pista.

- [ ] Cada pareja tiene una causa raíz con sus consultas.
- [ ] Registraron las horas de primera hipótesis y de confirmación.
:::

:::step id="revelar" title="Revela y compara"
```bash
bash lab/scripts/falla.sh revelar
```

Completen la tabla de `entregables/comparacion-s7.md`.

- [ ] Saben quién acertó y con cuánta evidencia.
- [ ] Contaron las afirmaciones del agente sin evidencia.
:::

:::step id="limites" title="Límites y alucinaciones (10 min)"
Discutan en grupo:

- ¿El agente **inventó** alguna métrica, etiqueta o atributo?
- ¿Confundió **correlación con causa** (por ejemplo, culpar a frontend por un error que nace en payments)?
- ¿Se quedó en el **síntoma** sin bajar a trazas y logs?
- ¿Respetó la **ventana de tiempo**?
- ¿Qué habría pasado si la telemetría no tuviera los atributos de la sesión 2?

- [ ] Anotaron al menos un límite real que observaron.
:::

:::step id="retro" title="Retro final del curso (10 min)"
```bash
bash lab/scripts/falla.sh reset
```

Cada persona responde en una línea:

1. Algo que repetiría.
2. Algo que cambiaría en la guía de prompts.
3. Algo que cambiaría en la telemetría.

- [ ] Actualizaron la guía de prompts con lo aprendido.
- [ ] Hicieron la prueba de práctica del Curso 1.
:::
