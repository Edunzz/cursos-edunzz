# Guía de prompts del equipo

> Entregable del curso de agentes IA (sesión 4). Cópiala a tu carpeta de equipo y complétala. Cada prompt debe haberse probado en el laboratorio al menos una vez.

## Reglas de oro

1. Acota **tiempo** (ventana exacta) y **alcance** (servicio, endpoint, cliente).
2. Pide **evidencia**: las consultas exactas (PromQL, LogQL, TraceQL) y su resultado.
3. Pide que separe **hechos** de **hipótesis** y que diga su **confianza**.
4. Define el **formato** de la respuesta (tabla, pasos, resumen ejecutivo).
5. Nunca pidas que cambie el sistema: el agente propone, la persona aplica.

## Plantilla base

```text
Rol: actúa como SRE de guardia de la tienda.
Contexto: <qué observas, desde cuándo, quién lo reportó>.
Ventana: <desde HH:MM hasta HH:MM | últimos N minutos>.
Alcance: <servicio / endpoint / atributo>.
Tarea: <qué quieres saber>.
Evidencia: muestra cada consulta (PromQL/LogQL/TraceQL), su fuente y el resultado.
Formato: <tabla | pasos | resumen de 3 líneas>. Separa hechos de hipótesis.
```

## Prompts del equipo

| # | Situación | Prompt | ¿Funcionó? | Ajuste aprendido |
|---|---|---|---|---|
| 1 | Estado general | | | |
| 2 | Latencia de un endpoint | | | |
| 3 | Errores 5xx | | | |
| 4 | De un log a su traza | | | |
| 5 | Comparar con la hora anterior | | | |
| 6 | Proponer una alerta | | | |

## Antipatrones que vimos

- «¿Qué pasa con el sistema?» (sin tiempo ni alcance): respuestas genéricas.
- Aceptar un número sin la consulta que lo produjo.
- Pedir una causa raíz sin haber mirado trazas ni logs.
