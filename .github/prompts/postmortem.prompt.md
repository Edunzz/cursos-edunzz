---
description: "Redactar el borrador de un postmortem sin culpables"
---

Redacta el borrador del postmortem del incidente que acabamos de investigar, con la plantilla `lab/plantillas/postmortem.md`.

- Hora de inicio (la que anotamos al inyectar la falla): ${input:inicio:HH:MM}
- Hora de detección y de mitigación: ${input:deteccion:HH:MM / HH:MM}

Reglas:

- Usa solo hechos que puedas respaldar con consultas; cítalas en la sección «Evidencia».
- Calcula el impacto con métricas reales: checkouts fallidos (`tienda_checkouts_total`) e ingresos no realizados (`tienda_ingresos_total`) frente a la hora previa.
- Línea de tiempo con horas exactas.
- Enfoque sin culpables: habla de sistemas y procesos, no de personas.
- Marca con «[VALIDAR]» todo lo que la persona debe confirmar.
