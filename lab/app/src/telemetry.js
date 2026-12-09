// Desarrollado por Jose Eduardo Romero Jimenez
// https://github.com/Edunzz
'use strict';

/**
 * telemetry.js: arranca OpenTelemetry ANTES que la aplicación.
 *
 * Se carga con `node --require ./src/telemetry.js src/<servicio>.js` (en
 * compose.yaml va en NODE_OPTIONS). Exporta las tres señales por OTLP/HTTP al
 * Collector:
 *   - trazas  → Tempo
 *   - métricas → Prometheus
 *   - logs (pino) → Loki, con trace_id y span_id para correlacionar
 *
 * Variables de entorno que usa (las define compose.yaml):
 *   OTEL_SERVICE_NAME              nombre del servicio (sesión 2: ¡cuídalo!)
 *   OTEL_EXPORTER_OTLP_ENDPOINT    p. ej. http://otel-collector:4318
 *   OTEL_RESOURCE_ATTRIBUTES       service.namespace, deployment.environment.name…
 *   OTEL_METRIC_EXPORT_INTERVAL    milisegundos entre exportaciones de métricas
 *   OTEL_SDK_DISABLED=true         apaga todo (se usa con OneAgent en el curso de Business Events)
 */

const { NodeSDK } = require('@opentelemetry/sdk-node');
const { getNodeAutoInstrumentations } = require('@opentelemetry/auto-instrumentations-node');
const { OTLPTraceExporter } = require('@opentelemetry/exporter-trace-otlp-http');
const { OTLPMetricExporter } = require('@opentelemetry/exporter-metrics-otlp-http');
const { OTLPLogExporter } = require('@opentelemetry/exporter-logs-otlp-http');
const { PeriodicExportingMetricReader } = require('@opentelemetry/sdk-metrics');
const { BatchLogRecordProcessor } = require('@opentelemetry/sdk-logs');
const { envDetector, hostDetector } = require('@opentelemetry/resources');

const sdk = new NodeSDK({
  // Solo variables de entorno y host: evita etiquetas largas (argumentos del
  // proceso, PID…) que inflan la cardinalidad en Prometheus.
  resourceDetectors: [envDetector, hostDetector],
  traceExporter: new OTLPTraceExporter(),
  metricReaders: [
    new PeriodicExportingMetricReader({
      exporter: new OTLPMetricExporter(),
      exportIntervalMillis: Number(process.env.OTEL_METRIC_EXPORT_INTERVAL || 10000),
    }),
  ],
  // En el SDK 3.x el procesador recibe un objeto de opciones, no el exportador.
  logRecordProcessors: [new BatchLogRecordProcessor({ exporter: new OTLPLogExporter() })],
  instrumentations: [
    getNodeAutoInstrumentations({
      // Ruido que no aporta al diagnóstico del laboratorio.
      '@opentelemetry/instrumentation-fs': { enabled: false },
      '@opentelemetry/instrumentation-dns': { enabled: false },
      '@opentelemetry/instrumentation-net': { enabled: false },
    }),
  ],
});

sdk.start();

const shutdown = () => {
  sdk
    .shutdown()
    .catch(() => {})
    .finally(() => process.exit(0));
};
process.once('SIGTERM', shutdown);
process.once('SIGINT', shutdown);
