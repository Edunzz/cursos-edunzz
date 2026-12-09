---
title: "Preparar la VM y el tenant del Curso 2"
description: "Para el instructor: VM con OneAgent Full-Stack que ejecuta la tienda, captura de business events habilitada, tokens y permisos de los alumnos."
slug: "preparar-vm-curso2"
type: "steps"
version: "1.0.0"
updated: "2026-12-09"
author: "Jose Eduardo Romero Jimenez"
tags: ["instructor", "dynatrace", "oneagent", "vm"]
links:
  - label: "compose de la VM"
    url: "{{repo_url}}/blob/main/lab/dynatrace/vm/compose.vm.yaml"
    icon: "github"
  - label: "Documentación: captura con OneAgent"
    url: "https://docs.dynatrace.com/docs/observe/business-observability/bo-events-capturing"
    icon: "book-open"
---

# {{ title }}

> [!IMPORTANT]
> Según la documentación de Dynatrace, **OneAgent debe estar en modo Full-Stack** en el host donde se capturan business events. Por eso la tienda del Curso 2 corre en una VM y no en los Codespaces (que no admiten un OneAgent Full-Stack).

:::step id="vm" title="Crea la VM"
- Linux (por ejemplo Ubuntu 24.04 LTS), 2 vCPU y 4 GB de RAM bastan para un grupo de hasta 20 alumnos.
- Docker Engine con el plugin `docker compose`.
- Puerto **8080** abierto hacia internet **solo durante las sesiones** (los Codespaces no tienen IP fija). Ciérralo al terminar.

- [ ] La VM está creada y `docker compose version` responde.
:::

:::step id="oneagent" title="Instala OneAgent Full-Stack"
En el tenant: **Deploy OneAgent → Linux**, copia y ejecuta en la VM el comando que genera el asistente (incluye la descarga firmada y tu token). Instálalo **antes** de levantar la tienda para que OneAgent inyecte en los procesos Node.js al arrancar.

- [ ] El host aparece en el tenant en modo **Full-Stack**.
:::

:::step id="feature" title="Habilita la captura de business events"
En **Settings → Collect and Capture → General monitoring settings → OneAgent features**, filtra por «Business events» y habilita la de **Node.js**. Requiere OneAgent 1.259 o superior.

- [ ] La función de business events para Node.js está habilitada.
:::

:::step id="tienda" title="Levanta la tienda"
```bash
git clone {{clone_url}}
cd {{repo_name}}
docker compose -f lab/dynatrace/vm/compose.vm.yaml up -d --build
curl -fsS http://localhost:8080/health
```

> [!NOTE]
> Si instalaste OneAgent después de levantar la tienda o acabas de habilitar la función, reinicia los contenedores: `docker compose -f lab/dynatrace/vm/compose.vm.yaml restart`.

- [ ] `/health` responde `{"estado":"ok"}`.
- [ ] En **Services** aparecen los servicios de la tienda.
:::

:::step id="tokens" title="Tokens y permisos de los alumnos"
1. **Token de ingesta:** en **Access tokens**, crea un token clásico con el scope **Ingest bizevents** (`bizevents.ingest`) y vencimiento al final del curso. Es el `DT_API_TOKEN` que reparte el instructor.
2. **Usuarios:** cada alumno necesita poder leer y escribir configuración de business events y OpenPipeline (`settings:objects:read`, `settings:objects:write`, `settings:schemas:read`), leer bizevents (`storage:bizevents:read`) y crear notebooks, dashboards y detectores de anomalías.

- [ ] El token de ingesta está creado y guardado fuera del repositorio.
- [ ] Los alumnos tienen acceso con los permisos indicados.
:::

:::step id="prueba" title="Prueba de punta a punta"
Desde un Codespace, con tu propio alias:

```bash
cp lab/dynatrace/.env.example lab/dynatrace/.env   # completa los 4 valores
bash lab/dynatrace/trafico.sh prueba
bash lab/dynatrace/enviar-eventos.sh 5
```

Luego crea una regla de checkout (sesión 2) y comprueba en un notebook que llegan los eventos.

- [ ] La compra de prueba responde `confirmado`.
- [ ] Los eventos por API llegan (códigos 2xx).
- [ ] La regla de prueba captura eventos con `total`.
:::

:::step id="despues" title="Después del curso"
- [ ] Cerraste el puerto 8080 o apagaste la VM.
- [ ] Revocaste el token de ingesta.
- [ ] Borraste las reglas, rutas y pipelines de prueba si el tenant se reutiliza.
:::
