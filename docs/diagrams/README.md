# Diagramas

Fuentes `.drawio` de los diagramas del sitio. Los PNG de `documents/images/*.drawio.png` llevan el diagrama incrustado: se pueden abrir y editar directamente en draw.io.

## Regenerar

```bash
python docs/diagrams/build.py          # escribe docs/diagrams/*.drawio
```

Exportar con draw.io desktop (Windows):

```bash
for f in docs/diagrams/*.drawio; do
  n="$(basename "${f%.drawio}")"
  "/c/Program Files/draw.io/draw.io.exe" -x -f png -e -s 1.5 -b 10 -o "documents/images/$n.drawio.png" "$f"
done
```

`build.py` usa `drawio_lib.py`: una paleta fija (azul = tienda, amarillo = Collector, verde = backends, naranja = Grafana, morado = agente IA, rojo = fallas y riesgos, turquesa = Dynatrace) para que todos los diagramas se lean igual.
