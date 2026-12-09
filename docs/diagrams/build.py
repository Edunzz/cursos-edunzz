# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
"""Genera los diagramas .drawio de los cursos (docs/diagrams/*.drawio).

    python docs/diagrams/build.py

Luego se exportan a PNG con draw.io desktop (ver docs/diagrams/README.md).
"""

from pathlib import Path

from drawio_lib import Diagram

OUT = Path(__file__).resolve().parent
DIAGRAMS = []


def diagram(fn):
    DIAGRAMS.append(fn)
    return fn


# ─────────────────────────────── Programa ───────────────────────────────
@diagram
def programa_ruta():
    d = Diagram("programa-ruta", 1280, 600, "Ruta del programa: 12 sesiones en 6 semanas",
                "2 sesiones por semana - 1 hora cada una - primero el Curso 1 y luego el Curso 2")
    x0, step, w = 150, 92, 86
    sx = lambda i: x0 + i * step
    for k in range(6):
        d.box(f"w{k}", f"**Semana {k + 1}**", sx(2 * k), 95, step + w, 34, kind="neutral", size=13)
    d.group("lane1", "", 20, 140, 1240, 130, kind="app", fill="#f4f8fd")
    d.group("lane2", "", 20, 285, 1240, 130, kind="dt", fill="#f2fbfc")
    d.card("l1", "Curso 1", "Observabilidad OSS\ncon agentes IA\n7 h", 30, 155, 110, 100, kind="app", size=14)
    d.card("l2", "Curso 2", "Business Events\ncon Dynatrace\n5 h", 30, 300, 110, 100, kind="dt", size=14)
    c1 = ["Stack listo", "Telemetría para IA", "Conectar el agente", "Prompts de análisis",
          "Troubleshooting", "Del hallazgo a la acción", "Caso integrador + retro"]
    for i, t in enumerate(c1):
        d.card(f"c1s{i + 1}", f"S{i + 1}", t, sx(i), 160, w, 90, kind="app", size=13)
    c2 = ["Intro Business Events", "Captura con OneAgent", "Ingesta y OpenPipeline",
          "Análisis con DQL", "Dashboard, alerta y demo + retro"]
    for i, t in enumerate(c2):
        d.card(f"c2s{i + 1}", f"S{i + 1}", t, sx(7 + i), 305, w, 90, kind="dt", size=13)
    d.edge("e1", "c1s7", "c2s1", "luego", exit=(1, 0.75), entry=(0.5, 0))
    d.card("d1", "Entregables del Curso 1", "guía de prompts del equipo | una alerta creada | postmortem asistido",
           sx(0), 440, 6 * step + w, 64, kind="ai", size=14)
    d.card("d2", "Entregables del Curso 2", "dashboard de negocio | alerta sobre un KPI | demo del flujo completo",
           sx(7), 440, 4 * step + w, 64, kind="dt", size=14)
    d.note("n1", "Cada sesión: 10-15 min de explicación y el resto laboratorio, todo en GitHub Codespaces. Se graba para quien no pueda asistir.",
           30, 530, 1220, 44, kind="neutral", size=13, align="center")
    return d


@diagram
def entorno_codespaces():
    d = Diagram("entorno-codespaces", 1240, 700, "El entorno: todo corre dentro de tu Codespace",
                "Sin instalar nada en tu equipo: abres el repositorio en GitHub Codespaces y el laboratorio se levanta solo")
    d.card("user", "Tú", "en el navegador", 30, 300, 150, 80, kind="neutral")
    d.group("cs", "GitHub Codespace (4 núcleos / 16 GB)", 210, 90, 1010, 590, kind="neutral")
    d.card("vscode", "VS Code + Copilot Chat", "modo agente", 235, 135, 230, 70, kind="ai")
    d.card("mcp", "Servidores MCP", "grafana: contenedor, token Viewer\ntempo: HTTP `/api/mcp`", 235, 235, 230, 90, kind="ai")
    d.card("cli", "CLI en la terminal", "`promtool` | `logcli` | `tempo-cli`", 235, 355, 230, 70, kind="ai")
    d.card("scripts", "Scripts del lab", "`up` | `verificar` | `falla`\n`token-grafana`", 235, 455, 230, 80, kind="neutral")
    d.group("dind", "Docker-in-Docker (lab/compose.yaml, red obs-lab)", 500, 125, 700, 535, kind="app", fill="#f7faff")
    d.card("loadgen", "loadgen", "clientes sintéticos", 520, 170, 130, 60, kind="neutral", size=13)
    d.card("front", "frontend", ":8080", 685, 170, 140, 60, kind="app")
    d.card("orders", "orders", ":8081", 855, 170, 140, 60, kind="app")
    d.card("pay", "payments", ":8082", 1025, 170, 150, 60, kind="app")
    d.card("col", "OpenTelemetry Collector", "OTLP :4317 / :4318", 760, 295, 260, 60, kind="otel")
    d.card("prom", "Prometheus", ":9090", 540, 410, 180, 60, kind="store")
    d.card("loki", "Loki", ":3100", 800, 410, 180, 60, kind="store")
    d.card("tempo", "Tempo", ":3200 + MCP", 990, 410, 190, 60, kind="store")
    d.card("graf", "Grafana", ":3000", 790, 560, 200, 60, kind="viz")
    d.edge("e_lg", "loadgen", "front")
    d.edge("e_fo", "front", "orders")
    d.edge("e_op", "orders", "pay")
    d.edge("e_fc", "front", "col", exit=(0.5, 1), entry=(0.2, 0))
    d.edge("e_oc", "orders", "col", "OTLP", exit=(0.5, 1), entry=(0.5, 0))
    d.edge("e_pc", "pay", "col", exit=(0.5, 1), entry=(0.8, 0))
    d.edge("e_cp", "col", "prom", exit=(0.15, 1), entry=(0.5, 0))
    d.edge("e_cl", "col", "loki", exit=(0.5, 1), entry=(0.5, 0))
    d.edge("e_ct", "col", "tempo", exit=(0.85, 1), entry=(0.5, 0))
    d.edge("e_pg", "prom", "graf", exit=(0.5, 1), entry=(0, 0.5))
    d.edge("e_lg2", "loki", "graf", exit=(0.5, 1), entry=(0.5, 0))
    d.edge("e_tg", "tempo", "graf", exit=(0.5, 1), entry=(1, 0.5))
    d.edge("e_uv", "user", "vscode", "VS Code web", exit=(1, 0.25), entry=(0, 0.5))
    d.edge("e_ug", "user", "graf", "puertos 3000 y 8080 (reenvío privado)", exit=(0.5, 1), entry=(0, 0.75),
           points=[(105, 605)])
    return d


@diagram
def sesion_formato():
    d = Diagram("sesion-formato", 1100, 500, "Cómo es cada sesión de 1 hora",
                "Poca teoría, mucho laboratorio, y siempre con evidencia")
    for cid, t, x in (("t0", "0'", 40), ("t15", "15'", 270), ("t50", "50'", 830), ("t60", "60'", 1040)):
        d.text(cid, f"<b>{t}</b>", x - 10, 84, 40, 20, size=12, align="center")
    d.card("s1", "Explicación", "10-15 min", 40, 110, 230, 64, kind="app")
    d.card("s2", "Laboratorio en parejas", "35-40 min", 270, 110, 560, 64, kind="store")
    d.card("s3", "Cierre", "5-10 min", 830, 110, 230, 64, kind="viz")
    d.note("d1", "Concepto con el diagrama de la sesión\nDemo corta del instructor\nQué vas a lograr hoy", 40, 195, 230, 110)
    d.note("d2", "Guía con casillas en el sitio de los cursos\nEl piloto maneja el teclado y el agente\nEl validador exige y repite las consultas\nTodo en tu Codespace", 270, 195, 560, 110)
    d.note("d3", "Qué aprendimos\nEntregable al repo del equipo\nDetener el Codespace", 830, 195, 230, 110)
    d.card("pil", "Piloto", "teclado + agente", 300, 360, 200, 70, kind="ai")
    d.card("val", "Validador", "verifica cada afirmación", 600, 360, 200, 70, kind="ai")
    d.edge("e_pv", "pil", "val", "rotan en cada laboratorio", both=True)
    return d


# ─────────────────────────────── Curso 1 ────────────────────────────────
@diagram
def c1_s1_stack():
    d = Diagram("c1-s1-stack", 1240, 500, "Sesión 1: el stack de observabilidad open source",
                "La tienda emite las 3 señales con OpenTelemetry; el Collector las reparte y Grafana las une")
    d.group("apps", "Tienda (Node.js + SDK OTel)", 30, 100, 240, 310, kind="app", fill="#f7faff")
    d.card("f", "frontend", None, 60, 140, 180, 50, kind="app")
    d.card("o", "orders", None, 60, 205, 180, 50, kind="app")
    d.card("p", "payments", None, 60, 270, 180, 50, kind="app")
    d.card("lg", "loadgen", "genera compras", 60, 340, 180, 50, kind="neutral", size=13)
    d.card("col", "OpenTelemetry Collector", "receivers → processors → exporters\n+ spanmetrics: RED desde trazas", 340, 185, 250, 130, kind="otel")
    d.card("tempo", "Tempo", "trazas (TraceQL)", 680, 110, 210, 70, kind="store")
    d.card("prom", "Prometheus", "métricas (PromQL)", 680, 215, 210, 70, kind="store")
    d.card("loki", "Loki", "logs (LogQL)", 680, 320, 210, 70, kind="store")
    d.card("graf", "Grafana", "dashboards, Explore y\ncorrelación traza ↔ log", 980, 185, 230, 130, kind="viz")
    d.edge("e1", "apps", "col", "OTLP/HTTP :4318", exit=(1, 0.5), entry=(0, 0.5))
    d.edge("e2", "col", "tempo", "trazas", exit=(1, 0.2), entry=(0, 0.5))
    d.edge("e3", "col", "prom", "métricas", exit=(1, 0.5), entry=(0, 0.5))
    d.edge("e4", "col", "loki", "logs", exit=(1, 0.8), entry=(0, 0.5))
    d.edge("e5", "tempo", "graf", exit=(1, 0.5), entry=(0, 0.2))
    d.edge("e6", "prom", "graf", exit=(1, 0.5), entry=(0, 0.5))
    d.edge("e7", "loki", "graf", exit=(1, 0.5), entry=(0, 0.8))
    d.note("n", "Validación de la sesión: `bash lab/scripts/verificar.sh` confirma que llegan métricas, logs y trazas.",
           30, 435, 1180, 44, kind="neutral", size=13, align="center")
    return d


@diagram
def c1_s1_flujo():
    d = Diagram("c1-s1-flujo", 1240, 580, "Sesión 1: una compra, una traza",
                "El contexto (traceparent) viaja entre servicios: los 3 spans comparten el mismo trace_id")
    d.card("lg", "loadgen", "cliente sintético", 30, 100, 160, 60, kind="neutral")
    d.card("f", "frontend", "POST /api/checkout", 270, 100, 210, 60, kind="app")
    d.card("o", "orders", "POST /orders", 570, 100, 210, 60, kind="app")
    d.card("p", "payments", "POST /charge", 870, 100, 210, 60, kind="app")
    d.edge("e1", "lg", "f", "HTTP")
    d.edge("e2", "f", "o", "traceparent")
    d.edge("e3", "o", "p", "traceparent")
    d.group("wf", "Vista de la traza en Grafana (cascada de spans)", 30, 200, 1180, 240, kind="neutral")
    d.box("b1", "**frontend** POST /api/checkout", 270, 245, 820, 32, kind="app", size=13, align="left")
    d.box("b2", "**orders** POST /orders", 310, 290, 740, 32, kind="app", size=13, align="left")
    d.box("b3", "**orders** span manual «process»", 330, 335, 680, 32, kind="otel", size=13, align="left")
    d.box("b4", "**payments** POST /charge", 430, 380, 540, 32, kind="app", size=13, align="left")
    d.text("tl", "<b>trace_id</b><br>4bf92f35…", 50, 245, 180, 50, size=13)
    d.note("log", "**Log de orders** «nuevo pedido…»\n`trace_id=4bf92f35…` `span_id=00f067aa…`", 30, 470, 640, 70, kind="neutral", size=13)
    d.note("n", "**Correlación:** desde un log saltas a su traza (y al revés) con un clic en Grafana.", 720, 470, 490, 70, kind="ai", size=13)
    d.edge("e4", "log", "b3", "mismo trace_id", exit=(0.15, 0), entry=(0, 0.5), points=[(126, 351)], dashed=True, color="#9673a6")
    return d


@diagram
def c1_s2_telemetria_ia():
    d = Diagram("c1-s2-telemetria-ia", 1200, 640, "Sesión 2: telemetría amigable para IA",
                "Un agente solo puede razonar con lo que la telemetría dice. Nombres claros, atributos de negocio y cero PII")
    d.card("ha", "Antes", "cómo viene la tienda", 210, 95, 430, 46, kind="bad")
    d.card("hd", "Después", "lo que dejas al final de la sesión", 720, 95, 450, 46, kind="store")
    rows = [
        ("Nombre del servicio", "`svc-pay-01`", "`payments` (dice qué hace)"),
        ("Nombre del span", "`process`, `doWork`", "`orders.create`, `payments.authorize`"),
        ("Atributos", "ninguno de negocio", "`app.order.id`, `app.order.total`, `app.customer.tier`, `app.product.skus`, `app.payment.brand`"),
        ("Logs", "texto libre con email y tarjeta", "mensaje corto + campos; PII enmascarada en el Collector"),
        ("Correlación", "trace_id en los logs (ya viene)", "trace_id + los mismos atributos en logs y spans"),
    ]
    for i, (name, before, after) in enumerate(rows):
        y = 155 + i * 85
        d.box(f"r{i}", f"**{name}**", 30, y, 170, 70, kind="neutral", size=13)
        d.box(f"a{i}", before, 210, y, 430, 70, kind="white", size=13)
        d.box(f"b{i}", after, 720, y, 450, 70, kind="white", size=13)
        d.edge(f"e{i}", f"a{i}", f"b{i}", color="#82b366", width=2)
    d.note("q", "**Pregunta guía:** ¿podría un agente filtrar por cliente, pedido o producto sin leer el código?",
           30, 590, 1140, 40, kind="ai", size=13, align="center")
    return d


@diagram
def c1_s2_pipeline():
    d = Diagram("c1-s2-pipeline", 1240, 620, "Sesión 2: el pipeline del Collector",
                "Tres pipelines (traces, metrics, logs). En esta sesión agregas transform/pii a trazas y logs")
    d.card("apps", "Apps", "OTLP", 20, 240, 110, 90, kind="app")
    d.group("col", "OpenTelemetry Collector (lab/otel-collector/config.yaml)", 150, 90, 830, 450, kind="otel", fill="#fffdf3")
    for cid, t, y in (("lt", "pipeline traces", 120), ("lm", "pipeline metrics", 265), ("ll", "pipeline logs", 410)):
        d.text(cid, f"<b>{t}</b>", 868, y - 28, 110, 22, size=12, align="center")
    # traces
    d.box("t_r", "`otlp`", 250, 125, 120, 50, kind="white", size=13)
    d.box("t_m", "`memory_limiter`", 400, 125, 140, 50, kind="white", size=13)
    d.box("t_x", "**`transform/pii`**\nnuevo en S2", 570, 120, 150, 60, kind="bad", size=13, dashed=True)
    d.box("t_b", "`batch`", 750, 125, 110, 50, kind="white", size=13)
    # metrics
    d.box("m_s", "`spanmetrics`", 250, 245, 120, 40, kind="otel", size=13)
    d.box("m_r", "`otlp`", 250, 300, 120, 40, kind="white", size=13)
    d.box("m_m", "`memory_limiter`", 400, 270, 140, 50, kind="white", size=13)
    d.box("m_b", "`batch`", 750, 270, 110, 50, kind="white", size=13)
    # logs
    d.box("l_r", "`otlp`", 250, 415, 120, 50, kind="white", size=13)
    d.box("l_m", "`memory_limiter`", 400, 415, 140, 50, kind="white", size=13)
    d.box("l_x", "**`transform/pii`**\nnuevo en S2", 570, 410, 150, 60, kind="bad", size=13, dashed=True)
    d.box("l_b", "`batch`", 750, 415, 110, 50, kind="white", size=13)
    # destinos
    d.card("tempo", "Tempo", "`otlp/tempo`", 1020, 120, 190, 60, kind="store")
    d.card("prom", "Prometheus", "`prometheus` :8889", 1020, 265, 190, 60, kind="store")
    d.card("loki", "Loki", "`otlphttp/loki`", 1020, 410, 190, 60, kind="store")
    for a, b in (("t_r", "t_m"), ("t_m", "t_x"), ("t_x", "t_b"), ("m_m", "m_b"),
                 ("l_r", "l_m"), ("l_m", "l_x"), ("l_x", "l_b")):
        d.edge(f"e_{a}_{b}", a, b)
    d.edge("e_ts", "t_b", "tempo")
    d.edge("e_ms", "m_b", "prom")
    d.edge("e_ls", "l_b", "loki")
    d.edge("e_sm", "m_s", "m_m", exit=(1, 0.5), entry=(0, 0.3))
    d.edge("e_rm", "m_r", "m_m", exit=(1, 0.5), entry=(0, 0.7))
    d.edge("e_conn", "t_b", "m_s", "connector: RED (rate, errores, duración) desde las trazas", exit=(0.5, 1), entry=(0.5, 0),
           points=[(805, 212), (310, 212)], dashed=True, color="#d6b656")
    d.edge("e_at", "apps", "t_r", exit=(1, 0.2), entry=(0, 0.5))
    d.edge("e_am", "apps", "m_r", exit=(1, 0.6), entry=(0, 0.5))
    d.edge("e_al", "apps", "l_r", exit=(1, 0.9), entry=(0, 0.5))
    d.note("n", "`transform/pii` enmascara email y tarjeta en los logs y quita `cliente.email` de los spans **antes** de exportar: el dato nunca llega a los backends ni al LLM.",
           150, 555, 1060, 50, kind="bad", size=13, align="center")
    return d


@diagram
def c1_s3_agente_mcp():
    d = Diagram("c1-s3-agente-mcp", 1240, 580, "Sesión 3: conectar el agente",
                "Copilot (modo agente) consulta la telemetría por MCP o, como alternativa, por los CLI de la terminal")
    d.card("user", "Tú", "preguntas en el chat", 30, 215, 140, 70, kind="neutral")
    d.card("agent", "Copilot Chat", "modo agente en VS Code\nlee `.github/copilot-instructions.md`", 210, 195, 230, 110, kind="ai")
    d.card("mg", "MCP grafana", "contenedor `grafana/mcp-grafana`\n`--disable-write` + token Viewer", 500, 95, 260, 85, kind="ai")
    d.card("mt", "MCP tempo", "HTTP `localhost:3200/api/mcp`", 500, 225, 260, 70, kind="ai")
    d.card("cli", "Terminal (alternativa)", "`promtool` | `logcli` | `tempo-cli`", 500, 345, 260, 80, kind="ai")
    d.card("graf", "Grafana", "3 datasources", 810, 95, 180, 85, kind="viz")
    d.group("be", "Backends", 1030, 85, 190, 360, kind="store", fill="#f6fbf4")
    d.card("prom", "Prometheus", None, 1045, 115, 160, 50, kind="store")
    d.card("tempo", "Tempo", None, 1045, 235, 160, 50, kind="store")
    d.card("loki", "Loki", None, 1045, 360, 160, 50, kind="store")
    d.edge("e_ua", "user", "agent")
    d.edge("e_am", "agent", "mg", exit=(1, 0.2), entry=(0, 0.5))
    d.edge("e_at", "agent", "mt", exit=(1, 0.5), entry=(0, 0.5))
    d.edge("e_ac", "agent", "cli", exit=(1, 0.8), entry=(0, 0.5))
    d.edge("e_mg", "mg", "graf")
    d.edge("e_gb", "graf", "prom", exit=(1, 0.5), entry=(0, 0.5))
    d.edge("e_mt", "mt", "tempo", "TraceQL", exit=(1, 0.5), entry=(0, 0.5))
    d.edge("e_cb", "cli", "loki", "APIs HTTP", exit=(1, 0.5), entry=(0, 0.5))
    d.note("n", "**Solo lectura:** rol Viewer + `--disable-write`; Tempo MCP solo consulta. **Ojo:** lo que lee el agente viaja al LLM, por eso el lab usa datos sintéticos y PII enmascarada.",
           30, 480, 1190, 60, kind="neutral", size=13, align="center")
    return d


@diagram
def c1_s4_anatomia_prompt():
    d = Diagram("c1-s4-anatomia-prompt", 1200, 640, "Sesión 4: anatomía de un prompt de análisis",
                "Siete piezas. Las que más cambian la calidad de la respuesta: ventana, alcance y evidencia")
    rows = [
        ("Rol", "Actúa como SRE de guardia de la tienda."),
        ("Contexto", "Desde las 10:05 los checkouts se sienten lentos; lo reportó soporte."),
        ("Ventana", "Entre 10:00 y 10:20 (hora del Codespace). Compara con los 15 minutos anteriores."),
        ("Alcance", "frontend POST /api/checkout y sus dependencias (orders, payments)."),
        ("Tarea", "Encuentra en qué span se va el tiempo y por qué."),
        ("Evidencia", "Muestra cada PromQL, LogQL y TraceQL que uses, su fuente y el resultado."),
        ("Formato", "Tabla de evidencia + causa probable con confianza (alta, media o baja)."),
    ]
    for i, (k, v) in enumerate(rows):
        y = 100 + i * 64
        kind = "otel" if k in ("Ventana", "Alcance", "Evidencia") else "ai"
        d.box(f"k{i}", f"**{k}**", 30, y, 190, 54, kind=kind, size=14)
        d.box(f"v{i}", v, 235, y, 935, 54, kind="white", size=14, align="left")
    d.note("n1", "Sin ventana ni alcance → respuestas genéricas", 30, 560, 560, 44, kind="bad", size=14, align="center")
    d.note("n2", "Sin evidencia → la respuesta no se acepta", 610, 560, 560, 44, kind="store", size=14, align="center")
    return d


@diagram
def c1_s5_troubleshooting():
    d = Diagram("c1-s5-troubleshooting", 1240, 520, "Sesión 5: troubleshooting con el agente",
                "Del síntoma a la causa raíz, siempre bajando de métricas a trazas y de trazas a logs")
    d.card("s1", "1. Síntoma", "dashboard o alerta:\n«checkouts lentos»", 30, 100, 250, 80, kind="bad")
    d.card("s2", "2. Métricas (RED)", "¿qué servicio? rate, errores, p95", 330, 100, 250, 80, kind="store")
    d.card("s3", "3. Trazas", "¿dónde? el span lento o con error", 630, 100, 250, 80, kind="store")
    d.card("s4", "4. Logs", "¿por qué? el error por trace_id", 930, 100, 250, 80, kind="store")
    d.card("s5", "5. Hipótesis del agente", "con consultas y confianza", 930, 300, 250, 80, kind="ai")
    d.diamond("s6", "**6. ¿La evidencia\nla respalda?**", 600, 280, 260, 120, kind="otel")
    d.card("s7", "7. Causa raíz confirmada", "el equipo la valida y la documenta", 30, 300, 300, 80, kind="store", bold_border=True)
    d.edge("e12", "s1", "s2")
    d.edge("e23", "s2", "s3")
    d.edge("e34", "s3", "s4")
    d.edge("e45", "s4", "s5", exit=(0.5, 1), entry=(0.5, 0))
    d.edge("e56", "s5", "s6", exit=(0, 0.5), entry=(1, 0.5))
    d.edge("e67", "s6", "s7", "sí", exit=(0, 0.5), entry=(1, 0.5))
    d.edge("e62", "s6", "s2", "no: nueva consulta", exit=(0.5, 0), entry=(0.5, 1), points=[(730, 230), (455, 230)])
    d.note("n", "**Regla:** cada paso deja una consulta (PromQL, TraceQL o LogQL) que otra persona puede repetir y obtener lo mismo.",
           30, 440, 1150, 46, kind="neutral", size=13, align="center")
    return d


@diagram
def c1_s5_fallas():
    d = Diagram("c1-s5-fallas", 1240, 580, "Sesiones 5 y 7: fallas controladas",
                "Se inyectan con un script, son reversibles y no tocan el código")
    d.card("f", "frontend", None, 220, 100, 200, 60, kind="app")
    d.card("o", "orders", None, 520, 100, 200, 60, kind="app")
    d.card("p", "payments", None, 820, 100, 220, 60, kind="app")
    d.edge("e1", "f", "o")
    d.edge("e2", "o", "p")
    d.group("gp", "Fallas en payments (S5)", 800, 200, 260, 250, kind="bad", fill="#fdf3f3")
    d.card("lat", "latencia", "+1,5 s en el 80 % de cobros", 815, 240, 230, 55, kind="bad", size=13)
    d.card("err", "errores", "503 en el 30 % de cobros", 815, 310, 230, 55, kind="bad", size=13)
    d.card("down", "caída", "contenedor detenido", 815, 380, 230, 55, kind="bad", size=13)
    d.card("sor", "sorpresa (S7)", "una al azar en orders o payments:\nni el alumno sabe cuál", 500, 230, 240, 90, kind="bad", dashed=True, size=13)
    d.edge("e3", "gp", "p", "inyecta", exit=(0.5, 0), entry=(0.5, 1), dashed=True, color="#b85450")
    d.edge("e4", "sor", "o", exit=(0.5, 0), entry=(0.5, 1), dashed=True, color="#b85450")
    d.note("see", "**Qué deberías ver**\nlatencia: el p95 sube en payments, orders y frontend\nerrores: 503 en payments y 502 aguas arriba\ncaída: orders no conecta (502) y payments deja de reportar",
           30, 220, 440, 140, kind="neutral", size=13)
    d.note("cmd", "`bash lab/scripts/falla.sh latencia | errores | caida | sorpresa | revelar | estado | reset` (anota la hora al inyectar)",
           30, 480, 1180, 50, kind="neutral", size=13, align="center")
    return d


@diagram
def c1_s6_hallazgo_accion():
    d = Diagram("c1-s6-hallazgo-accion", 1240, 520, "Sesión 6: del hallazgo a la acción",
                "El agente propone; una persona revisa y aplica. Nada se crea sin revisión humana")
    d.card("h", "Hallazgo", "causa raíz confirmada\n(sesión 5)", 30, 200, 170, 90, kind="store")
    d.card("a", "El agente propone", "`/alerta` y `/postmortem`", 240, 200, 180, 90, kind="ai")
    d.card("p1", "Regla de alerta", "PromQL + umbral + `for`", 470, 100, 230, 80, kind="ai", dashed=True)
    d.card("p2", "Panel nuevo", "consulta + visualización", 470, 205, 230, 80, kind="ai", dashed=True)
    d.card("p3", "Borrador de postmortem", "plantilla + marcas [VALIDAR]", 470, 310, 230, 80, kind="ai", dashed=True)
    d.card("g", "Revisión humana", "¿mide impacto en el usuario?\n¿umbral con datos reales?\n¿sin PII?", 750, 100, 160, 290, kind="neutral", bold_border=True)
    d.card("r1", "Grafana Alerting", "regla creada por la persona", 960, 100, 250, 80, kind="viz")
    d.card("r2", "Dashboard tienda-red", "panel agregado", 960, 205, 250, 80, kind="viz")
    d.card("r3", "postmortem.md", "en el repositorio del equipo", 960, 310, 250, 80, kind="neutral")
    d.note("t", "Prueba: `falla.sh errores` → ¿se dispara la alerta?", 960, 420, 250, 60, kind="otel", size=13)
    d.edge("e1", "h", "a")
    d.edge("e2", "a", "p1", exit=(1, 0.2), entry=(0, 0.5))
    d.edge("e3", "a", "p2", exit=(1, 0.5), entry=(0, 0.5))
    d.edge("e4", "a", "p3", exit=(1, 0.8), entry=(0, 0.5))
    d.edge("e5", "p1", "g", exit=(1, 0.5), entry=(0, 0.14))
    d.edge("e6", "p2", "g", exit=(1, 0.5), entry=(0, 0.5))
    d.edge("e7", "p3", "g", exit=(1, 0.5), entry=(0, 0.86))
    d.edge("e8", "g", "r1", exit=(1, 0.14), entry=(0, 0.5))
    d.edge("e9", "g", "r2", exit=(1, 0.5), entry=(0, 0.5))
    d.edge("e10", "g", "r3", exit=(1, 0.86), entry=(0, 0.5))
    d.edge("e11", "t", "r1", "verifica", exit=(1, 0.5), entry=(1, 0.5), points=[(1228, 450), (1228, 140)], dashed=True)
    return d


@diagram
def c1_s7_integrador():
    d = Diagram("c1-s7-integrador", 1240, 560, "Sesión 7: caso integrador, equipo vs. agente",
                "Misma falla sorpresa, mismo reloj, dos formas de investigar. Gana la evidencia, no la velocidad")
    d.card("s", "Falla sorpresa", "`falla.sh sorpresa`\nreloj en marcha", 30, 215, 170, 100, kind="bad")
    d.group("la", "Equipo sin agente", 240, 90, 570, 175, kind="neutral")
    d.card("a1", "Dashboard", "tienda-red", 260, 135, 165, 100, kind="viz", size=13)
    d.card("a2", "Explore", "PromQL, LogQL y TraceQL a mano", 440, 135, 165, 100, kind="viz", size=13)
    d.card("a3", "Hipótesis", "con sus consultas", 620, 135, 165, 100, kind="neutral", size=13)
    d.group("lb", "Pareja con agente", 240, 290, 570, 175, kind="ai", fill="#faf6fc")
    d.card("b1", "`/diagnostico`", "prompt con ventana y alcance", 260, 335, 165, 100, kind="ai", size=13)
    d.card("b2", "Evidencia", "consultas del agente", 440, 335, 165, 100, kind="ai", size=13)
    d.card("b3", "Validación", "el validador repite las consultas", 620, 335, 165, 100, kind="neutral", size=13)
    d.card("c", "Comparar", "tiempo | acierto |\nevidencia | alucinaciones", 850, 215, 170, 100, kind="otel", size=13)
    d.card("r", "`falla.sh revelar`", "¿quién acertó?", 1060, 140, 160, 80, kind="bad", size=13)
    d.card("rt", "Retro final", "ajustar la guía de prompts", 1060, 310, 160, 80, kind="store", size=13)
    d.edge("e1", "s", "a1", exit=(1, 0.25), entry=(0, 0.5))
    d.edge("e2", "s", "b1", exit=(1, 0.75), entry=(0, 0.5))
    d.edge("e3", "a1", "a2")
    d.edge("e4", "a2", "a3")
    d.edge("e5", "b1", "b2")
    d.edge("e6", "b2", "b3")
    d.edge("e7", "a3", "c", exit=(1, 0.5), entry=(0, 0.25))
    d.edge("e8", "b3", "c", exit=(1, 0.5), entry=(0, 0.75))
    d.edge("e9", "c", "r", exit=(1, 0.25), entry=(0, 0.5))
    d.edge("e10", "r", "rt", exit=(0.5, 1), entry=(0.5, 0))
    d.note("n", "**Límites a vigilar:** inventa métricas o atributos | confunde correlación con causa | se queda en el síntoma | ignora la ventana de tiempo",
           30, 490, 1190, 46, kind="bad", size=13, align="center")
    return d


# ─────────────────────────────── Curso 2 ────────────────────────────────
@diagram
def c2_s1_fuentes():
    d = Diagram("c2-s1-fuentes", 1240, 540, "Curso 2, sesión 1: qué son los Business Events",
                "Eventos con datos de negocio (montos, productos, clientes) que se analizan con DQL, junto a la telemetría técnica")
    d.card("oa", "OneAgent", "reglas de captura sobre HTTP", 30, 100, 240, 70, kind="dt")
    d.card("api", "API de ingesta", "`POST /api/v2/bizevents/ingest`", 30, 190, 240, 70, kind="dt")
    d.card("rum", "RUM (navegador)", "`dynatrace.sendBizEvent()`", 30, 280, 240, 70, kind="dt")
    d.card("oth", "Otras integraciones", "según el caso del cliente", 30, 370, 240, 70, kind="neutral")
    d.card("op", "OpenPipeline", "ruteo, parseo, enriquecimiento,\nenmascaramiento y métricas", 340, 170, 240, 160, kind="dt", bold_border=True)
    d.card("grail", "Grail", "`bizevents`\n+ métricas extraídas", 650, 190, 200, 120, kind="store")
    d.card("nb", "Notebooks y DQL", "análisis ad hoc", 930, 90, 280, 70, kind="viz")
    d.card("db", "Dashboards", "KPIs del negocio", 930, 180, 280, 70, kind="viz")
    d.card("al", "Alertas (Davis)", "anomalías del KPI", 930, 270, 280, 70, kind="viz")
    d.card("wf", "Workflows", "notificar o automatizar", 930, 360, 280, 70, kind="viz")
    for i, (src, ey) in enumerate((("oa", 0.15), ("api", 0.38), ("rum", 0.62), ("oth", 0.85))):
        d.edge(f"es{i}", src, "op", exit=(1, 0.5), entry=(0, ey))
    d.edge("e_og", "op", "grail")
    for i, (dst, ex) in enumerate((("nb", 0.15), ("db", 0.38), ("al", 0.62), ("wf", 0.85))):
        d.edge(f"ec{i}", "grail", dst, exit=(1, ex), entry=(0, 0.5))
    d.note("n", "**Casos de uso:** embudos de conversión | ingresos en tiempo real | detección de fraude | SLA de negocio",
           30, 470, 1180, 46, kind="neutral", size=13, align="center")
    return d


@diagram
def c2_s1_embudo():
    d = Diagram("c2-s1-embudo", 1200, 560, "Curso 2, sesión 1: del embudo a los KPIs",
                "Primero el KPI y la decisión de negocio; después la regla de captura")
    steps = [
        ("1. Producto visto", "todas las visitas | GET /api/productos/:sku", 620, "dt"),
        ("2. Agregado al carrito", "~45 % de las visitas | POST /api/carrito", 500, "dt"),
        ("3. Checkout", "~29 % de las visitas | POST /api/checkout", 380, "dt"),
        ("4. Entrega completada", "sistema externo | API de ingesta", 300, "neutral"),
    ]
    cx = 360
    for i, (t, s, w, kind) in enumerate(steps):
        d.card(f"f{i}", t, s, cx - w // 2, 100 + i * 90, w, 76, kind=kind, size=14)
    for i in range(3):
        d.edge(f"e{i}", f"f{i}", f"f{i + 1}", exit=(0.5, 1), entry=(0.5, 0))
    kpis = [
        ("Conversión", "checkouts / vistas", "store"),
        ("Abandono de carrito", "carritos sin checkout", "bad"),
        ("Ingresos por hora", "suma de `total` de los checkouts", "store"),
        ("Ticket promedio", "ingresos / checkouts", "store"),
    ]
    for i, (t, s, kind) in enumerate(kpis):
        d.card(f"k{i}", t, s, 760, 100 + i * 90, 410, 76, kind=kind)
    d.note("n", "Datos sintéticos del laboratorio: las tasas son ilustrativas. En un cliente real, cada KPI tiene un dueño y un umbral.",
           30, 480, 1140, 46, kind="neutral", size=13, align="center")
    return d


@diagram
def c2_entorno():
    d = Diagram("c2-entorno", 1240, 600, "Curso 2: el entorno del laboratorio",
                "Tu Codespace genera tráfico y envía eventos; la tienda corre en una VM compartida con OneAgent Full-Stack")
    d.group("cs", "Tu Codespace", 30, 90, 330, 420, kind="neutral")
    d.card("tr", "`trafico.sh start`", "clientes sintéticos\ncabecera `x-alumno`", 55, 135, 280, 85, kind="app")
    d.card("ev", "`enviar-eventos.sh`", "entregas de logística (API)", 55, 255, 280, 80, kind="app")
    d.card("dq", "`lab/dynatrace/dql/`", "consultas de referencia", 55, 375, 280, 80, kind="neutral")
    d.group("vm", "VM compartida (instructor)", 420, 90, 350, 300, kind="neutral")
    d.card("oa", "OneAgent Full-Stack", "requisito para capturar business events", 440, 135, 310, 55, kind="dt", size=13)
    d.card("f", "frontend", ":8080", 440, 210, 95, 60, kind="app", size=13)
    d.card("o", "orders", None, 548, 210, 95, 60, kind="app", size=13)
    d.card("p", "payments", None, 656, 210, 95, 60, kind="app", size=13)
    d.note("vmn", "`compose.vm.yaml` sin OpenTelemetry: OneAgent instrumenta Node.js por sí solo", 440, 295, 310, 75, size=12)
    d.group("dt", "Tenant de laboratorio Dynatrace", 830, 90, 380, 420, kind="dt", fill="#f2fbfc")
    d.card("cr", "Reglas de captura", "una por paso del embudo, con tu alias", 850, 135, 340, 60, kind="dt", size=13)
    d.card("op", "OpenPipeline", "tu ruta y tu pipeline", 850, 215, 340, 60, kind="dt", size=13)
    d.card("gr", "Grail: bizevents", None, 850, 295, 340, 60, kind="store", size=13)
    d.card("co", "Notebooks | Dashboards | Alertas", None, 850, 375, 340, 100, kind="viz", size=13)
    d.edge("e1", "tr", "f", "HTTP :8080", exit=(1, 0.5), entry=(0, 0.5))
    d.edge("e2", "f", "o")
    d.edge("e3", "o", "p")
    d.edge("e4", "oa", "cr", "eventos\ncapturados", exit=(1, 0.5), entry=(0, 0.5), dashed=True, color="#1b9aaa", label_offset=(0, -24))
    d.edge("e5", "cr", "op", exit=(0.5, 1), entry=(0.5, 0))
    d.edge("e6", "op", "gr", exit=(0.5, 1), entry=(0.5, 0))
    d.edge("e7", "gr", "co", exit=(0.5, 1), entry=(0.5, 0))
    d.edge("e8", "ev", "op", "HTTPS: API de ingesta (Api-Token)", exit=(1, 0.5), entry=(0, 0.5),
           points=[(395, 295), (395, 470), (812, 470), (812, 245)], label_offset=(0, 0))
    d.note("n", "Tu alias (`ALUMNO`) separa tus eventos: `event.provider` = `tienda.<alumno>` (OneAgent) y `logistica.<alumno>` (API).",
           30, 535, 1180, 46, kind="neutral", size=13, align="center")
    return d


@diagram
def c2_s2_regla_captura():
    d = Diagram("c2-s2-regla-captura", 1240, 620, "Curso 2, sesión 2: anatomía de una regla de captura",
                "Settings > Collect and capture > Business events > Incoming: disparadores + campos de datos = evento")
    nb = "\u00a0"
    body = ("**Petición HTTP entrante en frontend**\n`POST /api/checkout`\n`x-alumno: jromero`\n\n"
            "`{`\n"
            f"`{nb*2}\"sesion\": \"S-mf3k-a1b2\",`\n"
            f"`{nb*2}\"cliente\": {{ \"tier\": \"gold\",`\n"
            f"`{nb*4}\"email\": \"ana…@example.com\" }},`\n"
            f"`{nb*2}\"pago\": {{ \"marca\": \"visa\",`\n"
            f"`{nb*4}\"tarjeta\": \"4111 …\" }},`\n"
            f"`{nb*2}\"carrito\": {{ \"items\": […],`\n"
            f"`{nb*4}\"total\": 149, \"moneda\": \"PEN\" }},`\n"
            f"`{nb*2}\"canal\": \"web\"`\n"
            "`}`")
    d.box("req", body, 30, 100, 360, 440, kind="neutral", size=13, align="left", valign="top")
    d.card("trg", "1. Disparadores (todos se cumplen)",
           "Request - Path = `/api/checkout`\nRequest - HTTP Method = `POST`\nRequest - HTTP Header `x-alumno` = `<alumno>`",
           440, 100, 370, 160, kind="otel", size=14)
    d.card("fld", "2. Campos de datos",
           "`total` ← Body `carrito.total`\n`moneda` ← Body `carrito.moneda`\n`tier` ← Body `cliente.tier`\n`marca` ← Body `pago.marca`\n`canal` ← Body `canal`\n`sesion` ← Body `sesion`\n`alumno` ← Header `x-alumno`",
           440, 290, 370, 250, kind="store", size=14)
    d.card("evt", "3. Evento de negocio",
           "`event.provider` = `tienda.<alumno>`\n`event.type` = `tienda.checkout`\n`event.category` = `ventas`\n+ los campos de datos",
           860, 100, 350, 200, kind="dt", size=14, bold_border=True)
    d.card("no", "No se captura", "`cliente.email` y `pago.tarjeta`:\nes PII y el KPI no la necesita", 860, 340, 350, 130, kind="bad", size=14)
    d.edge("e1", "req", "trg", exit=(1, 0.18), entry=(0, 0.5))
    d.edge("e2", "req", "fld", exit=(1, 0.65), entry=(0, 0.5))
    d.edge("e3", "trg", "evt", exit=(1, 0.5), entry=(0, 0.3))
    d.edge("e4", "fld", "evt", exit=(1, 0.3), entry=(0, 0.8), points=[(835, 365), (835, 260)])
    d.note("n", "Mismo patrón para `tienda.producto.visto` (GET) y `tienda.carrito.agregado` (POST /api/carrito).",
           860, 490, 350, 50, kind="neutral", size=12)
    return d


@diagram
def c2_s3_openpipeline():
    d = Diagram("c2-s3-openpipeline", 1240, 650, "Curso 2, sesión 3: ingesta y procesamiento con OpenPipeline",
                "Settings > Process and contextualize > OpenPipeline > Business events: una ruta lleva tus eventos a tu pipeline")
    d.card("in1", "Eventos de OneAgent", "`tienda.<alumno>`", 30, 120, 230, 70, kind="dt")
    d.card("in2", "Eventos por API", "`logistica.<alumno>`\n(`enviar-eventos.sh`)", 30, 230, 230, 80, kind="dt")
    d.card("rt", "Ruta dinámica", "condición:\n`event.provider` es\n`tienda.<alumno>` o\n`logistica.<alumno>`", 310, 150, 220, 130, kind="otel")
    d.group("pl", "Pipeline «<alumno>»", 580, 90, 400, 440, kind="dt", fill="#f2fbfc")
    d.card("p1", "1. DQL: monto a número", "`\"S/ 534,20\"` → `534.2`", 600, 135, 360, 70, kind="otel", size=13)
    d.card("p2", "2. DQL: región normalizada", "`\" Arequipa\"` → `\"AREQUIPA\"`", 600, 220, 360, 70, kind="otel", size=13)
    d.card("p3", "3. Quitar PII", "`fieldsRemove cliente_email`", 600, 305, 360, 70, kind="bad", size=13)
    d.card("p4", "4. Extraer métrica", "`bizevents.<alumno>.checkout_total`\nvalor `total` (solo `tienda.checkout`)", 600, 390, 360, 80, kind="store", size=13)
    d.card("gr", "Grail", "bizevents limpios\n+ métrica", 1020, 230, 190, 110, kind="store")
    d.edge("e1", "in1", "rt", exit=(1, 0.5), entry=(0, 0.3))
    d.edge("e2", "in2", "rt", exit=(1, 0.5), entry=(0, 0.75))
    d.edge("e3", "rt", "p1", exit=(1, 0.3), entry=(0, 0.5))
    d.edge("e4", "p1", "p2", exit=(0.5, 1), entry=(0.5, 0))
    d.edge("e5", "p2", "p3", exit=(0.5, 1), entry=(0.5, 0))
    d.edge("e6", "p3", "p4", exit=(0.5, 1), entry=(0.5, 0))
    d.edge("e7", "pl", "gr", exit=(1, 0.42), entry=(0, 0.5))
    d.note("bef", "**Antes:** `{\"monto\": \"S/ 534,20\", \"region\": \" Arequipa\", \"cliente_email\": \"cliente7@example.com\"}`",
           30, 555, 580, 64, kind="bad", size=13)
    d.note("aft", "**Después:** `{\"monto\": 534.2, \"region\": \"AREQUIPA\"}`", 630, 555, 580, 64, kind="store", size=13)
    return d


@diagram
def c2_s4_dql():
    d = Diagram("c2-s4-dql", 1240, 480, "Curso 2, sesión 4: análisis con DQL",
                "Una consulta es una tubería: cada comando recibe el resultado del anterior")
    d.card("fe", "fetch bizevents", "`from: now() - 1h`", 30, 160, 250, 80, kind="dt")
    d.card("fi", "filter", "`event.provider ==`\n`\"tienda.<alumno>\"`", 320, 160, 250, 80, kind="dt")
    d.card("su", "summarize", "`countIf(...)` por paso\no `by: { tier, marca }`", 620, 95, 280, 90, kind="store")
    d.card("fa", "fieldsAdd", "conversión y abandono (%)", 940, 95, 270, 90, kind="store")
    d.card("mt", "makeTimeseries", "`sum(toDouble(total))`\n`interval: 5m`", 620, 235, 280, 90, kind="viz")
    d.card("ch", "Gráfico", "ingresos y pedidos en el tiempo", 940, 235, 270, 90, kind="viz")
    d.edge("e1", "fe", "fi", "|")
    d.edge("e2", "fi", "su", "|", exit=(1, 0.3), entry=(0, 0.5))
    d.edge("e3", "fi", "mt", "|", exit=(1, 0.7), entry=(0, 0.5))
    d.edge("e4", "su", "fa", "|")
    d.edge("e5", "mt", "ch")
    d.note("n", "Filtra temprano y acota el tiempo: la consulta es más rápida y lee menos datos (y cuesta menos).",
           30, 380, 1180, 46, kind="neutral", size=13, align="center")
    return d


@diagram
def c2_s5_dashboard_alerta():
    d = Diagram("c2-s5-dashboard-alerta", 1240, 520, "Curso 2, sesión 5: dashboard, alerta y demo",
                "La métrica extraída en OpenPipeline alimenta la alerta; las consultas DQL alimentan el dashboard")
    d.card("q", "DQL sobre bizevents", "embudo, segmentos, entregas", 30, 95, 230, 90, kind="dt")
    d.card("m", "Métrica extraída", "`bizevents.<alumno>.checkout_total`", 30, 220, 230, 90, kind="dt")
    d.group("db", "Dashboard de negocio", 320, 90, 420, 230, kind="viz", fill="#fffaf3")
    d.card("t1", "Embudo", "conversión y abandono", 340, 135, 185, 75, kind="viz", size=13)
    d.card("t2", "Ingresos", "serie de tiempo", 540, 135, 185, 75, kind="viz", size=13)
    d.card("t3", "Segmentos", "tier y marca", 340, 225, 185, 75, kind="viz", size=13)
    d.card("t4", "Entregas", "por región", 540, 225, 185, 75, kind="viz", size=13)
    d.card("det", "Detector de anomalías", "umbral estático:\ningresos < X durante 5 min", 320, 370, 240, 100, kind="otel", size=13)
    d.card("ev", "Evento Davis", "KPI degradado", 610, 370, 180, 100, kind="bad", size=13)
    d.card("nt", "Notificación", "workflow (opcional)", 840, 370, 180, 100, kind="neutral", size=13)
    d.card("demo", "Demo del flujo completo",
           "1. tráfico → eventos capturados\n2. OpenPipeline → métrica\n3. dashboard en vivo\n4. `trafico.sh stop` → ingresos caen\n5. la alerta se dispara",
           800, 90, 410, 230, kind="store", size=14)
    d.edge("e1", "q", "db", exit=(1, 0.5), entry=(0, 0.25))
    d.edge("e2", "m", "db", exit=(1, 0.5), entry=(0, 0.72))
    d.edge("e3", "m", "det", exit=(0.5, 1), entry=(0, 0.5), points=[(145, 420)])
    d.edge("e4", "det", "ev")
    d.edge("e5", "ev", "nt")
    return d


# ─────────────────────────────── Transversales ──────────────────────────
@diagram
def seguridad():
    d = Diagram("seguridad", 1240, 540, "Seguridad del laboratorio",
                "Mínimo privilegio, datos sintéticos y conciencia de que el agente envía telemetría al modelo")
    d.card("p1", "Accesos mínimos",
           "Grafana: rol Viewer + `--disable-write`\nTempo MCP: solo consultas\nDynatrace: token solo `bizevents.ingest`\nTokens con vencimiento y fuera del repo",
           30, 100, 370, 170, kind="ai", size=14)
    d.card("p2", "Datos sintéticos",
           "clientes `@example.com`\ntarjetas de prueba públicas\nPII enmascarada en el Collector\ny en OpenPipeline",
           435, 100, 370, 170, kind="store", size=14)
    d.card("p3", "Políticas",
           "herramientas de IA aprobadas por la empresa\nla telemetría que lee el agente viaja al LLM\nnada de datos reales en el laboratorio",
           840, 100, 370, 170, kind="otel", size=14)
    d.group("out", "Sale del Codespace", 930, 300, 280, 140, kind="bad", fill="#fdf3f3")
    d.card("app", "App", None, 30, 345, 150, 60, kind="app")
    d.card("col", "Collector", "enmascara PII", 220, 340, 190, 70, kind="otel")
    d.card("be", "Backends", None, 450, 345, 170, 60, kind="store")
    d.card("mcp", "MCP / CLI", "solo lectura", 660, 340, 180, 70, kind="ai")
    d.card("llm", "Modelo de IA", "lo que el agente lee", 960, 340, 220, 80, kind="neutral", dashed=True)
    d.edge("e1", "app", "col")
    d.edge("e2", "col", "be")
    d.edge("e3", "be", "mcp")
    d.edge("e4", "mcp", "llm", exit=(1, 0.5), entry=(0, 0.5))
    d.note("n", "**Regla:** si un dato no debe verlo el LLM, no debe llegar al backend sin enmascarar.",
           30, 470, 1180, 46, kind="neutral", size=13, align="center")
    return d


@diagram
def instructor_preparacion():
    d = Diagram("instructor-preparacion", 1240, 480, "Preparación del instructor",
                "Lo que debe estar listo antes de la primera sesión para no gastar la hora en instalaciones")
    items = [
        ("t10", "10 días antes", "sitio publicado\nprebuild de Codespaces (opcional)\ncuota de Codespaces revisada", "neutral"),
        ("t5", "5 días antes", "tenant de laboratorio\nVM + OneAgent Full-Stack\n`compose.vm.yaml` arriba\ntokens `bizevents.ingest`", "dt"),
        ("t2", "2 días antes", "ensayo en un Codespace limpio\nMCP probado con Copilot\nfallas de S5 y S7 probadas", "ai"),
        ("t1", "1 día antes", "enlace del sitio enviado\nalias de alumnos y parejas\ngrabación lista", "otel"),
        ("t0", "Día de clase", "Codespaces encendidos\n10 min antes\ndemo corta + laboratorio\nretro y detener Codespaces", "store"),
    ]
    for i, (cid, t, s, kind) in enumerate(items):
        d.card(cid, t, s, 30 + i * 240, 110, 215, 200, kind=kind, size=14)
        if i:
            d.edge(f"e{i}", items[i - 1][0], cid)
    d.note("n", "**Políticas:** confirma que Copilot (y el envío de telemetría sintética al modelo) está permitido en la organización de los alumnos.",
           30, 360, 1175, 50, kind="bad", size=13, align="center")
    return d


if __name__ == "__main__":
    for fn in DIAGRAMS:
        d = fn()
        (OUT / f"{d.name}.drawio").write_text(d.xml(), encoding="utf-8", newline="\n")
        print(d.name)
