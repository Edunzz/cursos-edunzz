// Desarrollado por Jose Eduardo Romero Jimenez
// https://github.com/Edunzz
'use strict';

/**
 * common.js: piezas compartidas por los servicios de la tienda.
 *
 * - logger: pino en JSON. La instrumentación de OpenTelemetry le añade
 *   trace_id/span_id y lo envía a Loki.
 * - createApp: Express con /health, JSON y manejo de errores uniforme.
 * - callJson: llamada HTTP entre servicios (fetch instrumentado: propaga el
 *   contexto W3C traceparent).
 * - Catálogo de productos (datos sintéticos, precios en soles).
 */

const express = require('express');
const pino = require('pino');

const SERVICE = process.env.OTEL_SERVICE_NAME || process.env.SERVICE_ROLE || 'tienda';

const logger = pino({
  level: process.env.LOG_LEVEL || 'info',
  base: { servicio: process.env.SERVICE_ROLE || SERVICE },
  messageKey: 'msg',
  timestamp: pino.stdTimeFunctions.isoTime,
});

/** Error HTTP con código de estado. */
class HttpError extends Error {
  constructor(status, message, extra = {}) {
    super(message);
    this.status = status;
    Object.assign(this, extra);
  }
}

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

/** Entero aleatorio entre min y max (incluidos). */
const randomInt = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;

function createApp() {
  const app = express();
  app.disable('x-powered-by');
  app.use(express.json({ limit: '100kb' }));
  app.get('/health', (_req, res) => res.json({ estado: 'ok', servicio: SERVICE }));
  return app;
}

/** Manejador de errores final: responde JSON y deja el detalle en el log. */
function errorHandler(err, req, res, _next) {
  const status = err.status || 500;
  const level = status >= 500 ? 'error' : 'warn';
  logger[level]({ ruta: req.originalUrl, status, error: err.message }, `Error en ${req.method} ${req.originalUrl}: ${err.message}`);
  res.status(status).json({ error: err.message });
}

/**
 * POST JSON a otro servicio. Lanza HttpError 502 si el destino no responde
 * (caída de dependencia) o si responde con error.
 */
async function callJson(url, body, { headers = {}, timeoutMs = 5000 } = {}) {
  let response;
  try {
    response = await fetch(url, {
      method: 'POST',
      headers: { 'content-type': 'application/json', ...headers },
      body: JSON.stringify(body),
      signal: AbortSignal.timeout(timeoutMs),
    });
  } catch (err) {
    const reason = err.cause && err.cause.code ? err.cause.code : err.name;
    throw new HttpError(502, `Dependencia no disponible: ${new URL(url).host} (${reason})`, { dependencia: new URL(url).host });
  }
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    throw new HttpError(502, `La dependencia ${new URL(url).host} respondió ${response.status}: ${data.error || 'sin detalle'}`, {
      dependencia: new URL(url).host,
      upstreamStatus: response.status,
    });
  }
  return data;
}

/** Catálogo sintético (precios en PEN). */
const PRODUCTS = Object.freeze([
  { sku: 'SKU-101', nombre: 'Taza de cerámica', precio: 29.9 },
  { sku: 'SKU-102', nombre: 'Polo de algodón', precio: 59.9 },
  { sku: 'SKU-103', nombre: 'Mochila urbana', precio: 149.0 },
  { sku: 'SKU-104', nombre: 'Audífonos inalámbricos', precio: 219.0 },
  { sku: 'SKU-105', nombre: 'Lámpara de escritorio', precio: 89.5 },
  { sku: 'SKU-106', nombre: 'Botella térmica', precio: 45.0 },
  { sku: 'SKU-107', nombre: 'Teclado mecánico', precio: 329.0 },
  { sku: 'SKU-108', nombre: 'Cuaderno A5', precio: 15.9 },
]);

const findProduct = (sku) => PRODUCTS.find((p) => p.sku === sku);

module.exports = { SERVICE, logger, HttpError, sleep, randomInt, createApp, errorHandler, callJson, PRODUCTS, findProduct };
