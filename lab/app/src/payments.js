// Desarrollado por Jose Eduardo Romero Jimenez
// https://github.com/Edunzz
'use strict';

/**
 * payments: simula la autorización con el banco (puerto 8082).
 *
 * Aquí se inyectan las fallas de las sesiones 5 y 7 (latencia, errores 5xx y
 * escenarios «sorpresa»). La caída de dependencia se simula deteniendo el
 * contenedor (`falla.sh caida`).
 *
 * OJO (agentes IA, sesión 2): telemetría POCO amigable a propósito. El span
 * manual se llama «doWork», no tiene atributos y compose.yaml publica este
 * servicio como «svc-pay-01». Solución: lab/solutions/s2/payments.js.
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
  await tracer.startActiveSpan('doWork', async (span) => {
    try {
      const { pedido, monto, tier, marca } = req.body || {};
      const fault = faults.current();

      // Tiempo normal de autorización con el banco.
      let delay = randomInt(40, 120);
      if (fault.latencyMs > 0 && Math.random() < fault.latencyRatio) delay += fault.latencyMs;
      if (fault.scenario === 'gold-lento' && tier === 'gold') delay += randomInt(2200, 2800);
      await sleep(delay);

      if (Math.random() < fault.errorRate) {
        throw new HttpError(503, 'timeout del banco autorizador');
      }
      if (fault.scenario === 'amex-rechazo' && marca === 'amex') {
        throw new HttpError(503, 'emisor no disponible');
      }

      const autorizacion = `AUT-${randomUUID().slice(0, 6).toUpperCase()}`;
      logger.info(`cobro ok ${pedido} ${monto}`);
      res.json({ pedido, autorizacion, estado: 'aprobado' });
    } catch (err) {
      span.recordException(err);
      span.setStatus({ code: SpanStatusCode.ERROR, message: err.message });
      throw err;
    } finally {
      span.end();
    }
  });
});

app.use(errorHandler);

app.listen(PORT, () => logger.info(`payments escuchando en :${PORT}`));
