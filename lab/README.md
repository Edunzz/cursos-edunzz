# Laboratorio de observabilidad

Bienvenido a tu Codespace. El laboratorio se levanta solo al abrirlo (la primera vez tarda 3-5 minutos). Es el mismo para los tres cursos; las guías paso a paso están en el **sitio de tu curso** (enlaces en el [README](../README.md) del repositorio).

![Entorno del laboratorio en GitHub Codespaces](img/entorno-codespaces.drawio.png)

## Qué corre aquí

| Servicio | Qué es | Dónde |
|---|---|---|
| `frontend`, `orders`, `payments` | La tienda (Node.js + OpenTelemetry) | Tienda: puerto 8080 |
| `loadgen` | Clientes sintéticos comprando sin parar | - |
| `otel-collector` | Recibe y procesa las 3 señales | interno |
| `prometheus` | Métricas (incluye RED calculado desde trazas) | 9090 |
| `loki` | Logs | 3100 (terminal) |
| `tempo` | Trazas y servidor MCP (`/api/mcp`) | 3200 (terminal) |
| `grafana` | Dashboards y exploración | 3000 (usuario `admin`, contraseña en `lab/.env`) |

## Comandos

```bash
bash lab/scripts/up.sh              # levanta (o vuelve a levantar) todo
bash lab/scripts/verificar.sh       # ¿llegan métricas, logs y trazas?
bash lab/scripts/urls.sh            # URLs de este Codespace
bash lab/scripts/token-grafana.sh   # token de solo lectura para el agente (agentes IA, sesión 3)
bash lab/scripts/falla.sh estado    # fallas: latencia | cola | errores | caida | sorpresa | revelar | reset
bash lab/scripts/solucion.sh s2     # telemetría corregida (agentes IA sesión 2 y reforzamiento R2)
docker compose -f lab/compose.yaml ps
docker compose -f lab/compose.yaml logs --tail=50 orders
```

CLI de observabilidad (ya están en el `PATH`):

```bash
promtool query instant http://localhost:9090 'sum by (service_name) (rate(traces_span_metrics_calls_total[1m]))'
logcli query '{service_name="orders"}' --since=15m --limit=20
tempo-cli query api search localhost:3200 '{status = error}' now-15m now
```

## Estructura

```text
lab/app/            la tienda (frontend, orders, payments, loadgen)
lab/otel-collector/ configuración del Collector
lab/prometheus/ lab/loki/ lab/tempo/ lab/grafana/   backends y dashboards
lab/scripts/        levantar, verificar, fallas, token del agente, soluciones
lab/img/            diagrama del entorno
lab/bin/            promtool, logcli, tempo-cli
lab/solutions/      soluciones de las sesiones
lab/plantillas/     guía de prompts, postmortem, comparación y KPIs
lab/dynatrace/      Business Events: tráfico hacia la VM, eventos por API y DQL
```

## Antes de irte

- **Detén el Codespace** al terminar la sesión (menú de Codespaces → *Stop current codespace*): las horas de uso se consumen mientras está encendido.
- Todo es **sintético**: no cargues datos reales de clientes en este entorno. La telemetría que consulta el agente se envía al modelo de IA.
