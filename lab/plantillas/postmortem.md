# Postmortem: <título corto del incidente>

> Entregable del curso de agentes IA (sesión 6). Enfoque sin culpables. Marca con [VALIDAR] lo que el agente redactó y una persona aún no confirmó.

| Campo | Valor |
|---|---|
| Fecha | AAAA-MM-DD |
| Severidad | SEV1 / SEV2 / SEV3 |
| Inicio / detección / mitigación | HH:MM / HH:MM / HH:MM |
| Duración del impacto | N minutos |
| Autores | equipo + agente (Copilot) |

## Resumen

Dos o tres líneas: qué falló, a quién afectó y cómo se resolvió.

## Impacto

- Checkouts fallidos: N (consulta: `sum(increase(tienda_checkouts_total{estado!="confirmado"}[Nm]))`).
- Ingresos no realizados estimados: S/ N (datos sintéticos).
- Usuarios o segmentos afectados: (p. ej. solo tier gold, solo amex).

## Línea de tiempo

| Hora | Evento |
|---|---|
| HH:MM | Inicio de la falla |
| HH:MM | Primera señal en el dashboard / alerta |
| HH:MM | Hipótesis del agente |
| HH:MM | Causa confirmada por el equipo |
| HH:MM | Mitigación |

## Causa raíz

Qué pasó y por qué. Confianza: alta / media / baja.

## Evidencia

| Consulta | Fuente | Resultado |
|---|---|---|
| | Prometheus / Loki / Tempo | |

## Qué funcionó y qué no

- Funcionó:
- No funcionó:
- Dónde el agente acertó / se equivocó:

## Acciones

| Acción | Tipo (prevenir / detectar / mitigar) | Responsable | Fecha |
|---|---|---|---|
| Alerta creada: <nombre> | detectar | | |
