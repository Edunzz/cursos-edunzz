// Desarrollado por Jose Eduardo Romero Jimenez
// https://github.com/Edunzz
'use strict';

/**
 * payments (SOLUCIÓN de la sesión 2).
 *
 * Cambios frente a la versión original:
 *   1. El span se llama «payments.authorize».
 *   2. Atributos útiles para diagnosticar: pedido, monto, marca, tier y el
 *      tiempo de respuesta del banco simulado (app.bank.latency_ms).
 *   3. Logs estructurados con los mismos campos.
 *   4. En compose.yaml el servicio pasa de «svc-pay-01» a «payments».
 *
 * Aplícala con: lab/scripts/solucion.sh s2
 */

const { randomUUID } = require('node:crypto');
const { trace, SpanStatusCode } = require('@opentelemetry/api');
const { createApp, errorHandler, HttpError, logger, sleep, randomInt } = require('./lib/common');
const faults = require('./lib/faults');

process.env.SERVICE_ROLE = process.env.SERVICE_ROLE || 'payments';
const PORT = Number(process.env.PORT || 8082);

const tracer = trace.getTracer('payments');
const app = createApp();
app.use('/admin', faults.adminRouter());

app.post('/charge', async (req, res) => {
  await tracer.startActiveSpan('payments.authorize', async (span) => {
    const { pedido, monto, tier, marca } = req.body || {};
    const ctx = {
      'app.order.id': pedido,
      'app.payment.amount': Number(monto) || 0,
      'app.payment.brand': marca || 'desconocida',
      'app.customer.tier': tier || 'desconocido',
    };
    span.setAttributes(ctx);
    try {
      const fault = faults.current();
      let delay = randomInt(40, 120);
      if (fault.latencyMs > 0 && Math.random() < fault.latencyRatio) delay += fault.latencyMs;
      if (fault.scenario === 'gold-lento' && tier === 'gold') delay += randomInt(2200, 2800);
      span.setAttribute('app.bank.latency_ms', delay);
      await sleep(delay);

      if (Math.random() < fault.errorRate) {
        throw new HttpError(503, 'Timeout del banco autorizador');
      }
      if (fault.scenario === 'amex-rechazo' && marca === 'amex') {
        throw new HttpError(503, `Emisor no disponible para la marca ${marca}`);
      }

      const autorizacion = `AUT-${randomUUID().slice(0, 6).toUpperCase()}`;
      logger.info({ ...ctx, autorizacion, 'app.bank.latency_ms': delay }, 'Cobro aprobado');
      res.json({ pedido, autorizacion, estado: 'aprobado' });
    } catch (err) {
      span.recordException(err);
      span.setStatus({ code: SpanStatusCode.ERROR, message: err.message });
      logger.error({ ...ctx, error: err.message }, 'Cobro fallido');
      throw err;
    } finally {
      span.end();
    }
  });
});

app.use(errorHandler);

app.listen(PORT, () => logger.info(`payments escuchando en :${PORT}`));
