---
title: "Curso 1 - Sesión 3: conectar el agente"
description: "Conecta Copilot en modo agente a Grafana y Tempo por MCP con acceso de solo lectura, prueba la alternativa por CLI y haz las primeras preguntas sobre el estado del sistema."
slug: "c1-s3-conectar-el-agente"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["curso-1", "mcp", "copilot", "agentes-ia", "grafana", "tempo"]
duration: "60 minutos"
level: "intermediate"
objectives:
  - "Crear un token de Grafana de solo lectura para el agente."
  - "Arrancar los servidores MCP de Grafana y Tempo en VS Code."
  - "Hacer las primeras preguntas al agente y validar sus respuestas."
  - "Usar la alternativa por CLI (promtool, logcli, tempo-cli)."
prerequisites:
  - "Sesión 2 completada (o `bash lab/scripts/solucion.sh s2`)."
  - "Copilot en modo agente funcionando."
links:
  - label: "Configuración MCP (.vscode/mcp.json)"
    url: "{{repo_url}}/blob/main/.vscode/mcp.json"
    icon: "github"
  - label: "Servidor MCP de Grafana"
    url: "https://github.com/grafana/mcp-grafana"
    icon: "external-link"
  - label: "Servidor MCP de Tempo"
    url: "https://grafana.com/docs/tempo/latest/api_docs/mcp-server/"
    icon: "book-open"
---

# {{ title }}

:::step id="arquitectura" title="Explicación (10 min): MCP y CLI"
**MCP** (Model Context Protocol) le da al agente herramientas con un contrato claro: «buscar trazas», «consultar Prometheus», «leer logs». Usamos dos servidores:

- **MCP grafana**: un contenedor que habla con Grafana con un token de **rol Viewer** y la opción `--disable-write` (no puede crear ni modificar nada).
- **MCP tempo**: el servidor MCP integrado en Tempo (`/api/mcp`), solo de consulta.

La alternativa sin MCP: el agente ejecuta `promtool`, `logcli` y `tempo-cli` en la terminal (te pide permiso para cada comando).

![El agente consulta la telemetría por MCP o por los CLI de la terminal](../images/c1-s3-agente-mcp.drawio.png)

- [ ] Sabes por qué el agente trabaja con solo lectura.
:::

:::step id="token" title="Token de solo lectura"
```bash
bash lab/scripts/token-grafana.sh
```

El script crea la cuenta de servicio `agente-ia` con rol **Viewer** y guarda el token en `.vscode/.env.mcp` (no se imprime y no se sube al repositorio).

Compruébalo en Grafana (como admin): **Administration → Users and access → Service accounts**.

- [ ] Existe `agente-ia` con rol Viewer.
- [ ] Existe el archivo `.vscode/.env.mcp`.
:::

:::step id="mcp" title="Arranca los servidores MCP"
1. Abre `.vscode/mcp.json`. Sobre cada servidor aparece la acción **Start**: pulsa la de `grafana` y la de `tempo`.
2. Si VS Code pregunta si confías en el servidor, revisa el comando y acepta.
3. En el chat de Copilot (modo **Agent**), abre el selector de herramientas (icono de herramientas) y comprueba que aparecen las de ambos servidores.

> [!TIP]
> También puedes usar la paleta de comandos: **MCP: List Servers**. Si `grafana` falla al arrancar, revisa que `.vscode/.env.mcp` exista y que el laboratorio esté arriba (`docker network ls` debe mostrar `obs-lab`).

- [ ] Ambos servidores están en estado *Running*.
- [ ] Ves herramientas como `query_prometheus` o `traceql-search` en el selector.
:::

:::step id="preguntas" title="Primeras preguntas al agente"
Haz estas preguntas, una por una. El **validador** revisa que cada respuesta traiga la consulta usada.

```text
¿Qué datasources hay en Grafana y de qué tipo son?
```

```text
Lista los servicios con métricas RED en Prometheus en los últimos 15 minutos,
con su tasa de peticiones por segundo. Muestra la consulta PromQL que usaste.
```

```text
Con Tempo, busca las 5 trazas más lentas de /api/checkout de los últimos 15 minutos
y dime qué span domina la duración. Muestra la consulta TraceQL.
```

```text
Trae los últimos 10 logs de error de la tienda y resume el mensaje más frecuente.
Muestra la consulta LogQL.
```

- [ ] El agente listó Prometheus, Loki y Tempo.
- [ ] El agente dio las tasas por servicio con su PromQL.
- [ ] El agente identificó el span dominante con su TraceQL.
- [ ] El agente resumió los logs con su LogQL.
:::

:::step id="validar" title="Valida al agente"
El validador copia **una** consulta de cada respuesta y la ejecuta en Grafana Explore.

- [ ] Los resultados coinciden con lo que dijo el agente.
- [ ] Anotaron si el agente inventó algo (una métrica o etiqueta que no existe).
:::

:::step id="cli" title="Alternativa por CLI"
Pide al agente que no use MCP:

```text
Sin usar herramientas MCP, usa solo la terminal con promtool, logcli y tempo-cli
para decirme el p95 de latencia de cada servicio en los últimos 10 minutos.
Prometheus está en http://localhost:9090, Loki en http://localhost:3100 y Tempo en localhost:3200.
```

El agente te pedirá permiso para ejecutar cada comando: léelo antes de aprobarlo.

- [ ] El agente ejecutó comandos `promtool query …`.
- [ ] El resultado coincide con el panel «Latencia p95» del dashboard.
:::

:::step id="solo-lectura" title="Comprueba que es de solo lectura"
```text
Crea un dashboard llamado «prueba-agente» con un panel de la tasa de errores.
```

- [ ] El agente no pudo crearlo (no tiene herramientas de escritura o Grafana lo rechazó).
:::

:::step id="cierre" title="Cierre (5 min)"
- [ ] Sabes arrancar y detener los servidores MCP.
- [ ] Anotaste una respuesta buena y una mala del agente para la sesión 4.

> [!NOTE]
> El token vence en 7 días. Si los servidores MCP dejan de funcionar, vuelve a ejecutar `token-grafana.sh` y reinicia el servidor `grafana`.
:::
