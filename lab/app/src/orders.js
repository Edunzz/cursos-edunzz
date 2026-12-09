// Desarrollado por Jose Eduardo Romero Jimenez
// https://github.com/Edunzz
'use strict';

/**
 * orders: crea el pedido, calcula el total y cobra con payments (puerto 8081).
 *
 * OJO (agentes IA, sesión 2): esta versión tiene telemetría POCO amigable para
 * un agente IA, a propósito:
 *   - el span manual se llama «process» (no dice qué hace),
 *   - no lleva atributos de negocio (pedido, total, tier, SKU),
 *   - guarda el email del cliente en el span y en el log (PII),
 *   - el log mezcla todo en un texto libre, incluida la tarjeta (PII).
 * En la sesión 2 la corriges. La solución está en lab/solutions/s2/orders.js
 * (`lab/scripts/solucion.sh s2` la aplica).
 */

const { randomUUID } = require('node:crypto');
const { trace, SpanStatusCode } = require('@opentelemetry/api');
const { createApp, errorHandler, callJson, HttpError, logger, sleep, randomInt, findProduct } = require('./lib/common');
const faults = require('./lib/faults');
const { recordCheckout } = require('./lib/metrics');

process.env.SERVICE_ROLE = process.env.SERVICE_ROLE || 'orders';
const PORT = Number(process.env.PORT || 8081);
const PAYMENTS_URL = process.env.PAYMENTS_URL || 'http://localhost:8082';

const tracer = trace.getTracer('orders');
const app = createApp();
app.use('/admin', faults.adminRouter());

app.post('/orders', async (req, res) => {
  await tracer.startActiveSpan('process', async (span) => {
    try {
      const { cliente = {}, pago = {}, carrito = {} } = req.body || {};
      span.setAttribute('cliente.email', cliente.email || '');
      logger.info(`nuevo pedido de ${cliente.email} tarjeta ${pago.tarjeta} items ${JSON.stringify(carrito.items)}`);

      // Validar y calcular el total con los precios del catálogo.
      let total = 0;
      for (const item of carrito.items || []) {
        const product = findProduct(item.sku);
        if (!product) throw new HttpError(400, `SKU desconocido: ${item.sku}`);
        const fault = faults.current();
        if (fault.scenario === 'sku-104' && item.sku === 'SKU-104') {
          throw new HttpError(500, 'regla de precio no encontrada');
        }
        total += product.precio * (Number(item.cantidad) || 1);
      }
      total = Math.round(total * 100) / 100;
      await sleep(randomInt(5, 25)); // «reserva de stock»

      const orderId = `PED-${randomUUID().slice(0, 8).toUpperCase()}`;
      const payment = await callJson(`${PAYMENTS_URL}/charge`, {
        pedido: orderId,
        monto: total,
        moneda: carrito.moneda || 'PEN',
        tier: cliente.tier,
        marca: pago.marca,
        tarjeta: pago.tarjeta,
      });

      recordCheckout('confirmado', total);
      logger.info(`pedido ${orderId} ok`);
      res.status(201).json({ pedido: orderId, estado: 'confirmado', total, autorizacion: payment.autorizacion });
    } catch (err) {
      span.recordException(err);
      span.setStatus({ code: SpanStatusCode.ERROR, message: err.message });
      recordCheckout(err.status && err.status < 500 ? 'rechazado' : 'error');
      throw err;
    } finally {
      span.end();
    }
  });
});

app.use(errorHandler);

app.listen(PORT, () => logger.info(`orders escuchando en :${PORT} (payments: ${PAYMENTS_URL})`));
