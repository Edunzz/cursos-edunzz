// Desarrollado por Jose Eduardo Romero Jimenez
// https://github.com/Edunzz
'use strict';

/**
 * loadgen: simula clientes recorriendo el embudo de la tienda.
 *
 *   ver producto (100 %) → agregar al carrito (~45 %) → checkout (~65 % de los carritos)
 *
 * Variables:
 *   TIENDA_URL           base del frontend (por defecto http://localhost:8080)
 *   VISITS_PER_SECOND    visitas nuevas por segundo (por defecto 2)
 *   ALUMNO               si existe, se envía en la cabecera x-alumno (Business Events:
 *                        separa el tráfico de cada alumno en la VM compartida)
 *
 * Todos los clientes y tarjetas son sintéticos (example.com y números de
 * prueba públicos de las marcas). No uses datos reales.
 */

const BASE = (process.env.TIENDA_URL || 'http://localhost:8080').replace(/\/$/, '');
const VISITS_PER_SECOND = Math.max(0.2, Number(process.env.VISITS_PER_SECOND || 2));
const ALUMNO = (process.env.ALUMNO || '').trim();
const SKUS = ['SKU-101', 'SKU-102', 'SKU-103', 'SKU-104', 'SKU-105', 'SKU-106', 'SKU-107', 'SKU-108'];

const NOMBRES = ['Ana', 'Luis', 'María', 'Jorge', 'Lucía', 'Carlos', 'Rosa', 'Diego', 'Elena', 'Pedro'];
const APELLIDOS = ['Quispe', 'Flores', 'Rojas', 'Torres', 'Vargas', 'Castillo', 'Ramos', 'Mendoza'];
const TARJETAS = [
  { marca: 'visa', tarjeta: '4111 1111 1111 1111', peso: 55 },
  { marca: 'mastercard', tarjeta: '5555 5555 5555 4444', peso: 35 },
  { marca: 'amex', tarjeta: '3782 822463 10005', peso: 10 },
];

const pick = (list) => list[Math.floor(Math.random() * list.length)];
const weighted = (list) => {
  let r = Math.random() * list.reduce((s, x) => s + x.peso, 0);
  for (const x of list) {
    r -= x.peso;
    if (r <= 0) return x;
  }
  return list[list.length - 1];
};
const sinTildes = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();

// 40 clientes fijos: 60 % bronze, 30 % silver, 10 % gold.
const CLIENTES = Array.from({ length: 40 }, (_, i) => {
  const nombre = NOMBRES[i % NOMBRES.length];
  const apellido = APELLIDOS[i % APELLIDOS.length];
  const tier = i % 10 === 0 ? 'gold' : i % 10 <= 3 ? 'silver' : 'bronze';
  return { nombre: `${nombre} ${apellido}`, email: `${sinTildes(nombre)}.${sinTildes(apellido)}${i}@example.com`, tier };
});

const PRECIOS = {};
const stats = { visitas: 0, carritos: 0, checkoutsOk: 0, checkoutsError: 0, fallosRed: 0 };

async function request(method, path, body) {
  const headers = { 'content-type': 'application/json' };
  if (ALUMNO) headers['x-alumno'] = ALUMNO;
  const response = await fetch(`${BASE}${path}`, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
    signal: AbortSignal.timeout(10000),
  });
  const data = await response.json().catch(() => ({}));
  return { ok: response.ok, status: response.status, data };
}

async function visit() {
  stats.visitas += 1;
  const sesion = `S-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 6)}`;
  const vistos = Array.from({ length: 1 + Math.floor(Math.random() * 3) }, () => pick(SKUS));
  for (const sku of vistos) {
    const r = await request('GET', `/api/productos/${sku}`);
    if (r.ok) PRECIOS[sku] = r.data.precio;
  }
  if (Math.random() > 0.45) return; // abandona sin carrito

  const items = [];
  for (const sku of vistos.slice(0, 1 + Math.floor(Math.random() * 2))) {
    const cantidad = 1 + Math.floor(Math.random() * 2);
    await request('POST', '/api/carrito', { sesion, sku, cantidad });
    items.push({ sku, cantidad });
  }
  stats.carritos += 1;
  if (Math.random() > 0.65) return; // abandona el carrito

  const cliente = pick(CLIENTES);
  const pago = weighted(TARJETAS);
  const total = Math.round(items.reduce((s, it) => s + (PRECIOS[it.sku] || 0) * it.cantidad, 0) * 100) / 100;
  const r = await request('POST', '/api/checkout', {
    sesion,
    cliente,
    pago: { marca: pago.marca, tarjeta: pago.tarjeta },
    carrito: { items, total, moneda: 'PEN' },
    canal: pick(['web', 'web', 'app']),
  });
  if (r.ok) stats.checkoutsOk += 1;
  else stats.checkoutsError += 1;
}

function tick() {
  visit().catch(() => {
    stats.fallosRed += 1;
  });
}

setInterval(tick, Math.round(1000 / VISITS_PER_SECOND));
setInterval(() => {
  console.log(JSON.stringify({ msg: 'resumen loadgen', destino: BASE, alumno: ALUMNO || null, ...stats }));
}, 30000);
console.log(`loadgen → ${BASE} a ${VISITS_PER_SECOND} visitas/s${ALUMNO ? ` (x-alumno: ${ALUMNO})` : ''}`);
