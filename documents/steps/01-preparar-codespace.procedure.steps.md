---
title: "Preparar tu Codespace"
description: "Crea tu Codespace, comprueba que el laboratorio está arriba y deja Copilot listo. Hazlo antes de la primera sesión: toma unos 15 minutos."
slug: "preparar-codespace"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["codespaces", "inicio", "copilot"]
links:
  - label: "Abrir en Codespaces"
    url: "https://codespaces.new/{{repo}}?quickstart=1"
    icon: "github"
    highlight: true
  - label: "Repositorio"
    url: "{{repo_url}}"
    icon: "github"
---

# {{ title }}

:::step id="requisitos" title="Revisa los requisitos"
- Cuenta de GitHub con acceso a **Codespaces** (la cuenta personal incluye horas gratis al mes).
- Licencia de **GitHub Copilot** activa (la usarás en el Curso 1).
- Un navegador moderno (Chrome o Edge). No necesitas nada instalado.

> [!NOTE]
> El Codespace usa una máquina de **4 núcleos y 16 GB**: consume las horas gratis el doble de rápido que la de 2 núcleos. Con 12 sesiones de 1 hora te alcanza de sobra, siempre que lo **detengas** al terminar.

- [ ] Tienes acceso a Codespaces.
- [ ] Tienes Copilot activo.
:::

:::step id="crear" title="Crea el Codespace"
1. Pulsa **Abrir en Codespaces** (arriba) o, en el repositorio: **Code → Codespaces → Create codespace on main**.
2. Elige la máquina de **4 núcleos** si te lo pregunta.
3. Espera: la primera vez construye el contenedor (2-3 minutos) y luego levanta el laboratorio (3-5 minutos). Verás el avance en la terminal.

- [ ] El Codespace abrió VS Code en el navegador.
- [ ] La terminal terminó mostrando «Laboratorio listo» con las URLs.
:::

:::step id="verificar" title="Comprueba que todo funciona"
En la terminal del Codespace:

```bash
bash lab/scripts/verificar.sh
```

Debe terminar con `[OK] Todo listo: llegan métricas, logs y trazas.` Si algo falla, espera un minuto (las métricas tardan en aparecer) y repite.

- [ ] `verificar.sh` termina sin errores.
:::

:::step id="grafana" title="Abre Grafana"
1. Abre la pestaña **PORTS** de VS Code y pulsa el globo del puerto **3000 (Grafana)**.
2. Entra con el usuario `admin`. La contraseña está en `lab/.env`:

```bash
grep GF_SECURITY_ADMIN_PASSWORD lab/.env
```

3. Ve a **Dashboards → Laboratorio → Tienda - Salud del servicio (RED)**.

- [ ] Ves el dashboard con datos en todos los paneles.
- [ ] Abriste también la tienda (puerto 8080) y ves el catálogo.
:::

:::step id="copilot" title="Deja Copilot listo"
1. Abre el chat de Copilot (icono de chat en la barra lateral o `Ctrl+Alt+I`).
2. Cambia el modo a **Agent** (selector debajo del cuadro de texto).
3. Escribe: `¿Qué contiene la carpeta lab/scripts y para qué sirve cada script?`

> [!TIP]
> El repositorio trae instrucciones para el agente en `.github/copilot-instructions.md` y prompts reutilizables en `.github/prompts/` (los usarás desde la sesión 4 escribiendo `/diagnostico`, `/alerta` o `/postmortem` en el chat).

- [ ] Copilot responde en modo agente.
:::

:::step id="detener" title="Detén el Codespace al terminar"
Las horas se consumen mientras el Codespace está encendido, aunque no lo uses.

- En VS Code: menú **≡ → Codespaces: Stop Current Codespace**.
- O en <https://github.com/codespaces>: **⋯ → Stop codespace**.

Al volver a abrirlo, el laboratorio se levanta solo (más rápido que la primera vez).

- [ ] Sabes cómo detener tu Codespace.
:::
