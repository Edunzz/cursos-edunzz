# KPIs de negocio del caso de cliente

> Business Events, sesión 1. Antes de capturar un solo evento, define qué decisiones de negocio quieres apoyar.

## Caso

- Cliente / industria:
- Proceso de negocio (p. ej. compra en línea):
- Quién usará los datos (rol) y para qué decisión:

## Embudo

| Paso | Evento (`event.type`) | Fuente de captura | Campos de negocio |
|---|---|---|---|
| 1. Ver producto | `tienda.producto.visto` | OneAgent (GET `/api/productos/:sku`) | sku |
| 2. Agregar al carrito | `tienda.carrito.agregado` | OneAgent (POST `/api/carrito`) | sku, cantidad |
| 3. Checkout | `tienda.checkout` | OneAgent (POST `/api/checkout`) | total, moneda, tier, marca, canal |
| 4. Entrega | `tienda.entrega.completada` | API de ingesta (sistema externo) | pedido, monto, región |

## KPIs

| KPI | Fórmula | Umbral de alerta | Dueño |
|---|---|---|---|
| Conversión | checkouts / visitas × 100 | | |
| Abandono de carrito | (carritos − checkouts) / carritos × 100 | | |
| Ingresos por hora | suma de `total` de checkouts | | |
| Ticket promedio | ingresos / checkouts | | |
| Pedidos entregados | conteo de `tienda.entrega.completada` | | |

## Datos que NO vamos a capturar

- Email, nombre completo, número de tarjeta (PII): no van en el evento.
