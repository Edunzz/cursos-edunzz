# Desarrollado por Jose Eduardo Romero Jimenez
# https://github.com/Edunzz
"""Mini librería para escribir diagramas .drawio con un estilo uniforme.

Marcado de los textos (se convierte a HTML de draw.io):
  **negrita**   `código`   salto de línea con \\n
"""

import html
import re
from xml.sax.saxutils import escape

FONT = "Helvetica"
INK = "#1f2937"
MUTED = "#4b5563"

PALETTE = {
    "app": ("#dae8fc", "#6c8ebf"),      # servicios de la tienda
    "otel": ("#fff2cc", "#d6b656"),     # Collector / procesamiento
    "store": ("#d5e8d4", "#82b366"),    # backends de datos
    "viz": ("#ffe6cc", "#d79b00"),      # Grafana / visualización
    "ai": ("#e1d5e7", "#9673a6"),       # agente IA / MCP
    "bad": ("#f8cecc", "#b85450"),      # fallas / riesgos
    "neutral": ("#f5f5f5", "#666666"),  # personas / infraestructura
    "dt": ("#d4f1f4", "#1b9aaa"),       # Dynatrace
    "white": ("#ffffff", "#9ca3af"),
}


def md(text):
    """Marcado mínimo → HTML de draw.io."""
    out = html.escape(text, quote=False)
    out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)
    out = re.sub(r"`(.+?)`", r'<font face="Courier New">\1</font>', out)
    return out.replace("\n", "<br>")


def label(title, sub=None, sub_size=12):
    value = f"<b>{md(title)}</b>" if title else ""
    if sub:
        sep = "<br>" if title else ""
        value += f'{sep}<font style="font-size:{sub_size}px" color="{MUTED}">{md(sub)}</font>'
    return value


class Diagram:
    def __init__(self, name, width, height, title=None, subtitle=None):
        self.name = name
        self.width = width
        self.height = height
        self.cells = []
        self.ids = set()
        if title:
            self.text("title", f"<b>{md(title)}</b>", 30, 18, width - 60, 34, size=22)
        if subtitle:
            self.text("subtitle", md(subtitle), 30, 52, width - 60, 24, size=14, color=MUTED)

    # ── Formas ──────────────────────────────────────────────────────────
    def _add(self, cid, xml):
        assert cid not in self.ids and cid not in ("0", "1"), f"id repetido: {cid}"
        self.ids.add(cid)
        self.cells.append(xml)
        return cid

    def box(self, cid, value, x, y, w, h, kind="app", size=14, rounded=True, dashed=False,
            align="center", valign="middle", bold_border=False, extra="", parent="1", raw=False):
        fill, stroke = PALETTE[kind]
        style = (f"rounded={1 if rounded else 0};absoluteArcSize=1;arcSize=16;whiteSpace=wrap;html=1;fillColor={fill};"
                 f"strokeColor={stroke};fontColor={INK};fontSize={size};fontFamily={FONT};"
                 f"strokeWidth={2.5 if bold_border else 1.5};align={align};verticalAlign={valign};"
                 f"spacing=8;{'dashed=1;' if dashed else ''}{extra}")
        v = value if raw else md(value)
        return self._add(cid, f'<mxCell id="{cid}" value="{escape(v, {chr(34): "&quot;"})}" style="{style}" vertex="1" parent="{parent}">'
                              f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')

    def card(self, cid, title, sub, x, y, w, h, kind="app", size=14, **kw):
        return self.box(cid, label(title, sub), x, y, w, h, kind=kind, size=size, raw=True, **kw)

    def group(self, cid, title, x, y, w, h, kind="neutral", fill=None, dashed=True, size=13):
        _, stroke = PALETTE[kind]
        fill = fill or "#fbfbfb"
        style = (f"rounded=1;absoluteArcSize=1;arcSize=20;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};"
                 f"fontColor={INK};fontSize={size};fontFamily={FONT};strokeWidth=1.5;align=left;"
                 f"verticalAlign=top;spacingLeft=12;spacingTop=6;{'dashed=1;dashPattern=6 4;' if dashed else ''}"
                 f"container=0;")
        return self._add(cid, f'<mxCell id="{cid}" value="{escape("<b>" + md(title) + "</b>", {chr(34): "&quot;"})}" style="{style}" vertex="1" parent="1">'
                              f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')

    def text(self, cid, value, x, y, w, h, size=13, color=INK, align="left", valign="middle", raw=True):
        v = value if raw else md(value)
        style = (f"text;html=1;whiteSpace=wrap;fontFamily={FONT};fontSize={size};fontColor={color};"
                 f"align={align};verticalAlign={valign};strokeColor=none;fillColor=none;")
        return self._add(cid, f'<mxCell id="{cid}" value="{escape(v, {chr(34): "&quot;"})}" style="{style}" vertex="1" parent="1">'
                              f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')

    def note(self, cid, value, x, y, w, h, kind="neutral", size=12, align="left"):
        return self.box(cid, value, x, y, w, h, kind=kind, size=size, align=align, rounded=True)

    def badge(self, cid, number, x, y, kind="ai", d=30):
        fill, stroke = PALETTE[kind]
        style = (f"ellipse;whiteSpace=wrap;html=1;fillColor={stroke};strokeColor={stroke};fontColor=#ffffff;"
                 f"fontSize=14;fontStyle=1;fontFamily={FONT};")
        return self._add(cid, f'<mxCell id="{cid}" value="{escape(str(number))}" style="{style}" vertex="1" parent="1">'
                              f'<mxGeometry x="{x}" y="{y}" width="{d}" height="{d}" as="geometry"/></mxCell>')

    def diamond(self, cid, value, x, y, w, h, kind="otel", size=13):
        fill, stroke = PALETTE[kind]
        style = (f"rhombus;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};fontColor={INK};"
                 f"fontSize={size};fontFamily={FONT};strokeWidth=1.5;")
        return self._add(cid, f'<mxCell id="{cid}" value="{escape(md(value), {chr(34): "&quot;"})}" style="{style}" vertex="1" parent="1">'
                              f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')

    # ── Conectores ──────────────────────────────────────────────────────
    def edge(self, cid, source, target, value="", exit=None, entry=None, points=None, dashed=False,
             color="#4b5563", straight=False, both=False, size=12, width=1.5, label_offset=None):
        style = ("edgeStyle=none;" if straight else "edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;")
        style += (f"html=1;strokeColor={color};strokeWidth={width};endArrow=block;endFill=1;fontSize={size};"
                  f"fontFamily={FONT};fontColor={INK};labelBackgroundColor=#ffffff;")
        if both:
            style += "startArrow=block;startFill=1;"
        if dashed:
            style += "dashed=1;dashPattern=6 4;"
        if exit:
            style += f"exitX={exit[0]};exitY={exit[1]};exitDx=0;exitDy=0;"
        if entry:
            style += f"entryX={entry[0]};entryY={entry[1]};entryDx=0;entryDy=0;"
        pts = ""
        if points:
            pts = '<Array as="points">' + "".join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in points) + "</Array>"
        off = ""
        if label_offset:
            off = f'<mxPoint x="{label_offset[0]}" y="{label_offset[1]}" as="offset"/>'
        return self._add(cid, f'<mxCell id="{cid}" value="{escape(md(value), {chr(34): "&quot;"})}" style="{style}" edge="1" parent="1" source="{source}" target="{target}">'
                              f'<mxGeometry relative="1" as="geometry">{pts}{off}</mxGeometry></mxCell>')

    # ── Salida ──────────────────────────────────────────────────────────
    def xml(self):
        body = "\n        ".join(self.cells)
        return f"""<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="drawio" version="26.0.0">
  <diagram name="{escape(self.name)}" id="{escape(self.name)}">
    <mxGraphModel dx="{self.width}" dy="{self.height}" grid="0" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{self.width}" pageHeight="{self.height}" background="#ffffff" math="0" shadow="0">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        {body}
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
"""
