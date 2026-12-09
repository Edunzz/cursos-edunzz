// Desarrollado por Jose Eduardo Romero Jimenez
// https://github.com/Edunzz
'use strict';

/**
 * metrics.js: métricas de negocio de la tienda (OpenTelemetry Metrics API).
 *
 * En Prometheus aparecen como:
 *   tienda_checkouts_total{estado="confirmado|rechazado|error"}
 *   tienda_ingresos_total            (soles de pedidos confirmados)
 */

const { metrics } = require('@opentelemetry/api');

const meter = metrics.getMeter('tienda');

const checkouts = meter.createCounter('tienda.checkouts', {
  description: 'Checkouts procesados por estado',
  unit: '{checkout}',
});

const ingresos = meter.createCounter('tienda.ingresos', {
  description: 'Ingresos de pedidos confirmados, en soles',
  unit: '{PEN}',
});

function recordCheckout(estado, total = 0) {
  checkouts.add(1, { estado });
  if (estado === 'confirmado' && total > 0) ingresos.add(total);
}

module.exports = { recordCheckout };
