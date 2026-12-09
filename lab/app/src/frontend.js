// Desarrollado por Jose Eduardo Romero Jimenez
// https://github.com/Edunzz
'use strict';

/**
 * frontend: puerta de entrada de la tienda (puerto 8080).
 *
 *   GET  /                      página simple con el catálogo
 *   GET  /api/productos         catálogo
 *   GET  /api/productos/:sku    detalle (evento de negocio «producto visto»)
 *   POST /api/carrito           agrega al carrito («carrito agregado»)
 *   POST /api/checkout          compra («checkout») → orders → payments
 *
 * El cuerpo de /api/checkout es el que se captura como business event en el
 * Business Events: { sesion, cliente{nombre,email,tier}, pago{marca,tarjeta},
 *            carrito{items[{sku,cantidad}], total, moneda} }
 */

const { createApp, errorHandler, callJson, HttpError, logger, PRODUCTS, findProduct } = require('./lib/common');

process.env.SERVICE_ROLE = process.env.SERVICE_ROLE || 'frontend';
const PORT = Number(process.env.PORT || 8080);
const ORDERS_URL = process.env.ORDERS_URL || 'http://localhost:8081';

const app = createApp();
const carts = new Map(); // sesion → [{ sku, cantidad }]

app.get('/', (_req, res) => {
  const rows = PRODUCTS.map((p) => `<tr><td>${p.sku}</td><td>${p.nombre}</td><td>S/ ${p.precio.toFixed(2)}</td></tr>`).join('');
  res.type('html').send(`<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Tienda del laboratorio</title>
<style>body{font-family:system-ui,sans-serif;margin:2rem;color:#1f2937}table{border-collapse:collapse}td,th{padding:.4rem .8rem;border-bottom:1px solid #e5e7eb;text-align:left}</style>
</head><body><h1>Tienda del laboratorio</h1><p>Datos sintéticos. El generador de carga compra sin parar.</p>
<table><tr><th>SKU</th><th>Producto</th><th>Precio</th></tr>${rows}</table>
<p>API: <code>GET /api/productos</code> | <code>GET /api/productos/:sku</code> | <code>POST /api/carrito</code> | <code>POST /api/checkout</code></p></body></html>`);
});

app.get('/api/productos', (_req, res) => res.json(PRODUCTS));

app.get('/api/productos/:sku', (req, res) => {
  const product = findProduct(req.params.sku);
  if (!product) throw new HttpError(404, `Producto ${req.params.sku} no existe`);
  res.json(product);
});

app.post('/api/carrito', (req, res) => {
  const { sesion, sku, cantidad = 1 } = req.body || {};
  if (!sesion || !findProduct(sku)) throw new HttpError(400, 'Se requiere sesion y un sku válido');
  const items = carts.get(sesion) || [];
  items.push({ sku, cantidad: Number(cantidad) || 1 });
  carts.set(sesion, items);
  if (carts.size > 5000) carts.delete(carts.keys().next().value); // memoria acotada
  res.status(201).json({ sesion, items });
});

app.post('/api/checkout', async (req, res) => {
  const body = req.body || {};
  if (!body.cliente || !body.carrito || !Array.isArray(body.carrito.items) || body.carrito.items.length === 0) {
    throw new HttpError(400, 'Checkout incompleto: faltan cliente o carrito');
  }
  const order = await callJson(`${ORDERS_URL}/orders`, body);
  if (body.sesion) carts.delete(body.sesion);
  logger.info({ pedido: order.pedido, estado: order.estado }, `Checkout ${order.estado}: pedido ${order.pedido}`);
  res.status(201).json(order);
});

app.use(errorHandler);

app.listen(PORT, () => logger.info(`frontend escuchando en :${PORT} (orders: ${ORDERS_URL})`));
