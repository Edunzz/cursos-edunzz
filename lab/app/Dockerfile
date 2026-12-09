# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
#
# Imagen única de la tienda del laboratorio: frontend, orders, payments y
# loadgen comparten código; compose.yaml elige el servicio con `command`.
# Debian (glibc) a propósito: es la variante que usa OneAgent en el curso de Business Events.
FROM node:24-bookworm-slim

ENV NODE_ENV=production
WORKDIR /app

COPY package.json package-lock.json ./
RUN npm ci --omit=dev --no-audit --no-fund && npm cache clean --force

COPY src ./src

USER node
EXPOSE 8080 8081 8082
CMD ["node", "src/frontend.js"]
