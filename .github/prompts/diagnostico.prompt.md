---
description: "Diagnóstico de un síntoma con evidencia (PromQL, LogQL y TraceQL)"
---

Actúa como SRE de guardia. Investiga este síntoma en la tienda del laboratorio: ${input:sintoma:¿Qué observas? p. ej. «checkouts lentos»}

- Ventana de tiempo: ${input:ventana:últimos 15 minutos}
- Servicio o punto de partida: ${input:servicio:frontend /api/checkout}

Sigue este orden y no te saltes pasos:

1. **Métricas (RED):** compara rate, errores y p95 por servicio en la ventana contra los 15 minutos anteriores.
2. **Trazas:** busca trazas lentas o con error del punto de partida y señala el span donde se va el tiempo o nace el error. Revisa atributos `app.*` comunes a las trazas afectadas.
3. **Logs:** trae los logs de error de esas trazas (por `trace_id`) y resume el mensaje dominante.
4. **Conclusión:** causa raíz probable, confianza y qué falta para confirmarla.

Para cada paso muestra la consulta exacta, la fuente y el resultado. Separa hechos de hipótesis. No cambies nada en el sistema.
