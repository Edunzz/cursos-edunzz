---
description: "Proponer una alerta accionable a partir de un hallazgo"
---

A partir de este hallazgo: ${input:hallazgo:p. ej. «payments responde 503 en el 30 % de los cobros»}

Propón UNA regla de alerta para Grafana Alerting:

1. **Consulta PromQL** que la dispare (usa solo métricas que existan: compruébalo antes) y por qué mide el impacto en el usuario.
2. **Umbral y duración (`for`)**, justificados con los valores normales de la última hora (muéstralos).
3. **Etiquetas** (`severity`, `service`) y **resumen/descripción** con el enlace al dashboard `tienda-red`.
4. **Cómo probarla:** qué falla de `lab/scripts/falla.sh` la dispararía y en cuánto tiempo.
5. **Riesgo de ruido:** cuándo podría dispararse sin un problema real.

No la crees tú: entrega el texto para que la persona la configure en Grafana.
