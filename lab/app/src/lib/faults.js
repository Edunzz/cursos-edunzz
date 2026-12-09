// Desarrollado por Jose Eduardo Romero Jimenez
// https://github.com/Edunzz
'use strict';

/**
 * faults.js: estado de fallas controladas y su API de administración.
 *
 * Solo lab/scripts/falla.sh debería tocar esta API (puertos publicados en
 * 127.0.0.1 del Codespace y protegidos con FAULT_TOKEN). Todo es reversible
 * con `falla.sh reset`.
 *
 * Estado:
 *   latencyMs     milisegundos extra por petición
 *   latencyRatio  fracción de peticiones afectadas por la latencia (0-1)
 *   errorRate     fracción de peticiones que fallan con 503 (0-1)
 *   scenario      escenario «sorpresa» (lo interpreta cada servicio)
 */

const express = require('express');
const { logger } = require('./common');

const EMPTY = Object.freeze({ latencyMs: 0, latencyRatio: 0, errorRate: 0, scenario: null });
let state = { ...EMPTY };

const clamp01 = (n) => Math.min(1, Math.max(0, Number(n) || 0));

function current() {
  return state;
}

function adminRouter() {
  const router = express.Router();
  router.use((req, res, next) => {
    const expected = process.env.FAULT_TOKEN;
    if (expected && req.get('x-fault-token') !== expected) {
      return res.status(401).json({ error: 'Token de fallas inválido' });
    }
    return next();
  });
  router.get('/fault', (_req, res) => res.json(state));
  router.post('/fault', (req, res) => {
    const body = req.body || {};
    state = {
      latencyMs: Math.max(0, Number(body.latencyMs) || 0),
      latencyRatio: clamp01(body.latencyRatio ?? (body.latencyMs ? 1 : 0)),
      errorRate: clamp01(body.errorRate),
      scenario: typeof body.scenario === 'string' && body.scenario ? body.scenario : null,
    };
    // Sin detalles del escenario en el log: la sesión 7 es a ciegas.
    logger.info({ admin: true }, 'Configuración de fallas actualizada');
    res.json(state);
  });
  router.delete('/fault', (_req, res) => {
    state = { ...EMPTY };
    logger.info({ admin: true }, 'Fallas desactivadas');
    res.json(state);
  });
  return router;
}

module.exports = { current, adminRouter };
