// Desarrollado por Jose Eduardo Romero Jimenez
// https://github.com/Edunzz
'use strict';

/**
 * orders (SOLUCIÓN de la sesión 2): telemetría amigable para un agente IA.
 *
 * Cambios frente a la versión original:
 *   1. El span se llama «orders.create»: dice qué operación es.
 *   2. Atributos de negocio con prefijo propio (app.*): pedido, total, tier,
 *      SKU y cantidad de ítems. El agente puede filtrar y agrupar por ellos.
 *   3. Sin PII en el span (ni email ni tarjeta).
 *   4. Logs estructurados: el mensaje es corto y los datos van en campos.
 *      El email sigue en el mensaje A PROPÓSITO para comprobar que el
 *      procesador transform/pii del Collector lo enmascara (red de seguridad).
 *      En un sistema real, lo correcto es no registrarlo.
 *
 * Aplícala con: lab/scripts/solucion.sh s2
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
  await tracer.startActiveSpan('orders.create', async (span) => {
    const { cliente = {}, pago = {}, carrito = {} } = req.body || {};
    const items = Array.isArray(carrito.items) ? carrito.items : [];
    const orderId = `PED-${randomUUID().slice(0, 8).toUpperCase()}`;
    const ctx = {
      'app.order.id': orderId,
      'app.customer.tier': cliente.tier || 'desconocido',
      'app.order.items': items.length,
      'app.product.skus': items.map((i) => i.sku).join(','),
      'app.payment.brand': pago.marca || 'desconocida',
    };
    span.setAttributes(ctx);
    logger.info({ ...ctx, 'cliente.email': cliente.email }, `Pedido recibido de ${cliente.email}`);

    try {
      let total = 0;
      for (const item of items) {
        const product = findProduct(item.sku);
        if (!product) throw new HttpError(400, `SKU desconocido: ${item.sku}`);
        const fault = faults.current();
        if (fault.scenario === 'sku-104' && item.sku === 'SKU-104') {
          throw new HttpError(500, `Regla de precio no encontrada para ${item.sku}`, { sku: item.sku });
        }
        total += product.precio * (Number(item.cantidad) || 1);
      }
      total = Math.round(total * 100) / 100;
      span.setAttribute('app.order.total', total);
      await sleep(randomInt(5, 25)); // reserva de stock

      const payment = await callJson(`${PAYMENTS_URL}/charge`, {
        pedido: orderId,
        monto: total,
        moneda: carrito.moneda || 'PEN',
        tier: cliente.tier,
        marca: pago.marca,
        tarjeta: pago.tarjeta,
      });

      recordCheckout('confirmado', total);
      logger.info({ ...ctx, 'app.order.total': total }, 'Pedido confirmado');
      res.status(201).json({ pedido: orderId, estado: 'confirmado', total, autorizacion: payment.autorizacion });
    } catch (err) {
      span.recordException(err);
      span.setStatus({ code: SpanStatusCode.ERROR, message: err.message });
      if (err.dependencia) span.setAttribute('app.dependency', err.dependencia);
      recordCheckout(err.status && err.status < 500 ? 'rechazado' : 'error');
      logger.error({ ...ctx, error: err.message, dependencia: err.dependencia }, 'Pedido fallido');
      throw err;
    } finally {
      span.end();
    }
  });
});

app.use(errorHandler);

app.listen(PORT, () => logger.info(`orders escuchando en :${PORT} (payments: ${PAYMENTS_URL})`));
