#!/usr/bin/env python3
"""Motor común de los documentos del área con el formato de sus instructivos técnicos (plantilla en plantilla/,
tomada del instructivo hidrometeorológico del área; el formato se describe en plantilla/FORMATO.md).

Cada documento es un script que define su función contenido(d) y llama a construir(...). Ver instructivo_monitoreo.py,
instructivo_instalacion.py y propuesta_piloto.py.
"""
import os
import re
import struct
import zipfile
from xml.sax.saxutils import escape

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLANTILLA = os.path.join(RAIZ, 'plantilla')
FIG = os.path.join(RAIZ, 'figuras')
DOCUMENTOS = os.path.join(RAIZ, 'documentos')

TITULO = 'INSTRUCTIVO TÉCNICO DE OPERACIÓN'
SUBTITULO = 'Monitoreo de parcelas permanentes en áreas de restauración por nucleación'
ENCABEZADO = 'Instructivo técnico de operación · Monitoreo de parcelas de restauración · Recurso Hídrico, Aguas de Manizales'

# ---------------------------------------------------------------------------------------------------------------
# Piezas del formato (copiadas del XML de la plantilla original)
# ---------------------------------------------------------------------------------------------------------------
TABS = '<w:tabs>' + ''.join(f'<w:tab w:val="clear" w:pos="{p}"/>' for p in (566, 1133, 1700, 2267, 2834, 3401, 3968, 4535, 5102, 5669, 6236, 6803)) + '</w:tabs>'
AUTO = '<w:autoSpaceDE/><w:autoSpaceDN/><w:adjustRightInd/>'


def rpr(sz=22, b=False, i=False, color='000000', lang='es-US', u=False):
    return ('<w:rPr><w:rFonts w:eastAsia="Arial"/>' + ('<w:b/><w:bCs/>' if b else '') + ('<w:i/><w:iCs/>' if i else '')
            + f'<w:color w:val="{color}"/><w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>' + ('<w:u w:val="single"/>' if u else '')
            + f'<w:lang w:val="{lang}"/></w:rPr>')


RPR_P = rpr()  # rPr de párrafo del cuerpo


class Doc:
    def __init__(self, titulo=TITULO, subtitulo=SUBTITULO):
        self.titulo_txt, self.subtitulo_txt = titulo, subtitulo
        self.partes = []
        self.rels = []        # (id, tipo, destino, externo)
        self.medios = []      # (nombre, ruta)
        self.nums = []        # numId nuevos para listas numeradas que reinician
        self.n_rel = 100
        self.n_num = 100
        self.n_fig = 0
        self.n_pic = 10

    # ---------- texto en línea: **negrita**, *cursiva*, [texto](url) ----------
    def runs(self, texto, sz=22, b=False, lang='es-US'):
        out = []
        for m in re.finditer(r'\*\*(.+?)\*\*|\*(.+?)\*|\[(.+?)\]\((.+?)\)|([^*\[]+|\*|\[)', texto):
            if m.group(1) is not None:
                out.append(f'<w:r>{rpr(sz, True, lang=lang)}<w:t xml:space="preserve">{escape(m.group(1))}</w:t></w:r>')
            elif m.group(2) is not None:
                out.append(f'<w:r>{rpr(sz, b, True, lang=lang)}<w:t xml:space="preserve">{escape(m.group(2))}</w:t></w:r>')
            elif m.group(3) is not None:
                rid = self.rel('hyperlink', m.group(4), externo=True)
                out.append(f'<w:hyperlink r:id="{rid}" w:history="1"><w:r>{rpr(sz, color="0563C1", u=True)}<w:t xml:space="preserve">{escape(m.group(3))}</w:t></w:r></w:hyperlink>')
            else:
                out.append(f'<w:r>{rpr(sz, b, lang=lang)}<w:t xml:space="preserve">{escape(m.group(5))}</w:t></w:r>')
        return ''.join(out)

    def rel(self, tipo, destino, externo=False):
        self.n_rel += 1
        rid = f'rId{self.n_rel}'
        self.rels.append((rid, tipo, destino, externo))
        return rid

    def add(self, xml):
        self.partes.append(xml)

    # ---------- bloques ----------
    def titulo(self):
        self.add(f'<w:p><w:pPr><w:spacing w:after="80"/><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:eastAsia="Arial"/><w:b/><w:bCs/><w:sz w:val="30"/><w:szCs w:val="30"/></w:rPr><w:t>{escape(self.titulo_txt)}</w:t></w:r></w:p>')
        self.add(f'<w:p><w:pPr><w:spacing w:after="240"/><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:rFonts w:eastAsia="Arial"/><w:b/><w:bCs/></w:rPr><w:t>{escape(self.subtitulo_txt)}</w:t></w:r></w:p>')

    def h1(self, t):
        self.add(f'<w:p><w:pPr><w:pStyle w:val="Subtitulo"/></w:pPr><w:r><w:t>{escape(t)}</w:t></w:r></w:p>')

    def h2(self, t):
        self.add(f'<w:p><w:pPr><w:pStyle w:val="Subtitulo2"/></w:pPr><w:r><w:t xml:space="preserve">{escape(t)}</w:t></w:r></w:p>')

    def h3(self, t):
        self.add(f'<w:p><w:pPr><w:pStyle w:val="Subttulo3"/></w:pPr><w:r><w:t>{escape(t)}</w:t></w:r></w:p>')

    def p(self, t, sig=False, antes=None):
        sp = f'<w:spacing w:before="{antes}"/>' if antes is not None else '<w:spacing w:before="0"/>'
        self.add(f'<w:p><w:pPr>{"<w:keepNext/>" if sig else ""}{TABS}{AUTO}{sp}{RPR_P}</w:pPr>{self.runs(t)}</w:p>')

    def etiqueta(self, t):
        """Rótulo en negrita que precede una lista: «Pasos operativos:», «Recomendaciones…»."""
        self.add(f'<w:p><w:pPr><w:keepNext/>{TABS}{AUTO}<w:spacing w:after="80"/><w:jc w:val="left"/>{RPR_P}</w:pPr><w:r>{rpr(b=True)}<w:t xml:space="preserve">{escape(t)}</w:t></w:r></w:p>')

    def _item(self, t, num_id):
        self.add(f'<w:p><w:pPr><w:numPr><w:ilvl w:val="0"/><w:numId w:val="{num_id}"/></w:numPr>{TABS}{AUTO}<w:spacing w:before="0" w:after="80"/><w:jc w:val="left"/>{RPR_P}</w:pPr>{self.runs(t)}</w:p>')

    def vinetas(self, items):
        for t in items:
            self._item(t, 16)

    def pasos(self, items):
        self.n_num += 1
        self.nums.append(self.n_num)
        for t in items:
            self._item(t, self.n_num)

    def nota(self, rotulo, t):
        """Recuadro gris de una celda: «Importante:» o «Criterio técnico:»."""
        borde = ''.join(f'<w:{l} w:val="single" w:sz="6" w:space="0" w:color="808080"/>' for l in ('top', 'left', 'bottom', 'right'))
        self.add('<w:tbl>' + TBLPR + '<w:tblGrid><w:gridCol w:w="8838"/></w:tblGrid><w:tr><w:trPr><w:cantSplit/></w:trPr><w:tc><w:tcPr><w:tcW w:w="8838" w:type="dxa"/>'
                 f'<w:tcBorders>{borde}</w:tcBorders><w:shd w:val="clear" w:color="auto" w:fill="F2F2F2"/><w:tcMar><w:top w:w="100" w:type="dxa"/><w:left w:w="160" w:type="dxa"/><w:bottom w:w="100" w:type="dxa"/><w:right w:w="160" w:type="dxa"/></w:tcMar></w:tcPr>'
                 f'<w:p><w:pPr>{TABS}{AUTO}<w:spacing w:before="0" w:after="0"/>{RPR_P}</w:pPr><w:r>{rpr(b=True)}<w:t>{escape(rotulo)}</w:t></w:r>{self.runs(" " + t)}</w:p></w:tc></w:tr></w:tbl>')
        self.espacio()

    def espacio(self):
        self.add(f'<w:p><w:pPr>{TABS}{AUTO}<w:spacing w:before="0" w:after="60"/><w:jc w:val="left"/>{RPR_P}</w:pPr></w:p>')

    def tabla(self, anchos, filas):
        """Primera fila = encabezado gris. Texto de 10 pt, como en la plantilla."""
        borde = ''.join(f'<w:{l} w:val="single" w:sz="6" w:space="0" w:color="808080"/>' for l in ('top', 'left', 'bottom', 'right'))
        x = ['<w:tbl>', TBLPR.replace('8838', str(sum(anchos))), '<w:tblGrid>', ''.join(f'<w:gridCol w:w="{a}"/>' for a in anchos), '</w:tblGrid>']
        for k, fila in enumerate(filas):
            x.append('<w:tr><w:trPr>' + ('<w:tblHeader/>' if k == 0 else '<w:cantSplit/>') + '</w:trPr>')
            for a, celda in zip(anchos, fila):
                sombra = '<w:shd w:val="clear" w:color="auto" w:fill="D9D9D9"/>' if k == 0 else ''
                x.append(f'<w:tc><w:tcPr><w:tcW w:w="{a}" w:type="dxa"/><w:tcBorders>{borde}</w:tcBorders>{sombra}<w:tcMar><w:top w:w="60" w:type="dxa"/><w:left w:w="110" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/><w:right w:w="110" w:type="dxa"/></w:tcMar></w:tcPr>'
                         f'<w:p><w:pPr>{TABS}{AUTO}<w:spacing w:before="0" w:after="0"/><w:jc w:val="left"/>{RPR_P}</w:pPr>{self.runs(celda, sz=20, b=(k == 0))}</w:p></w:tc>')
            x.append('</w:tr>')
        x.append('</w:tbl>')
        self.add(''.join(x))
        self.espacio()

    def figura(self, archivo, leyenda, ancho_cm=15.5):
        ruta = os.path.join(FIG, archivo)
        w, h = tam_imagen(ruta)
        cx = int(ancho_cm / 2.54 * 914400)
        cy = int(cx * h / w)
        nombre = f'image{len(self.medios) + 1}{os.path.splitext(archivo)[1]}'
        self.medios.append((nombre, ruta))
        rid = self.rel('image', f'media/{nombre}')
        self.n_fig += 1
        self.n_pic += 1
        desc = escape(f'Figura {self.n_fig}. {leyenda}', {'"': '&quot;'})
        self.add(f'<w:p><w:pPr><w:keepNext/>{TABS}{AUTO}<w:spacing w:after="60" w:line="240" w:lineRule="auto"/><w:jc w:val="center"/>{RPR_P}</w:pPr>'
                 f'<w:r><w:rPr><w:rFonts w:eastAsia="Arial"/><w:noProof/><w:color w:val="000000"/><w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="es-US"/></w:rPr>'
                 f'<w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
                 f'<wp:docPr id="{self.n_pic}" name="{nombre}" descr="{desc}" title="{desc}"/><wp:cNvGraphicFramePr><a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/></wp:cNvGraphicFramePr>'
                 f'<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
                 f'<pic:nvPicPr><pic:cNvPr id="0" name="{nombre}"/><pic:cNvPicPr><a:picLocks noChangeAspect="1" noChangeArrowheads="1"/></pic:cNvPicPr></pic:nvPicPr>'
                 f'<pic:blipFill><a:blip r:embed="{rid}"/><a:srcRect/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
                 f'<pic:spPr bwMode="auto"><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>')
        self.add(f'<w:p><w:pPr>{TABS}{AUTO}<w:spacing w:before="0" w:after="160"/><w:jc w:val="center"/>{RPR_P}</w:pPr>'
                 f'<w:r>{rpr(18, True)}<w:t>Figura {self.n_fig}.</w:t></w:r>{self.runs(" " + leyenda, sz=18)}</w:p>')
        return self.n_fig

    def referencia(self, t):
        self.add(f'<w:p><w:pPr>{TABS}{AUTO}<w:spacing w:before="0"/><w:ind w:left="709" w:hanging="709"/><w:jc w:val="left"/>{RPR_P}</w:pPr>{self.runs(t)}</w:p>')

    def anexo(self, t):
        self.add(f'<w:p><w:pPr><w:keepNext/>{TABS}{AUTO}<w:spacing w:before="280" w:after="140"/><w:jc w:val="left"/><w:outlineLvl w:val="0"/>'
                 f'<w:rPr><w:rFonts w:eastAsia="Arial"/><w:b/><w:bCs/><w:color w:val="000000"/><w:lang w:val="es-US"/></w:rPr></w:pPr>'
                 f'<w:r><w:rPr><w:rFonts w:eastAsia="Arial"/><w:b/><w:bCs/><w:color w:val="000000"/><w:lang w:val="es-US"/></w:rPr><w:t>{escape(t)}</w:t></w:r></w:p>')

    def anexo_sub(self, t):
        r = '<w:rPr><w:rFonts w:eastAsia="Arial"/><w:b/><w:bCs/><w:color w:val="262626"/><w:sz w:val="21"/><w:szCs w:val="21"/><w:lang w:val="es-US"/></w:rPr>'
        self.add(f'<w:p><w:pPr><w:keepNext/>{TABS}{AUTO}<w:spacing w:before="180" w:after="100"/><w:jc w:val="left"/><w:outlineLvl w:val="2"/>{r}</w:pPr><w:r>{r}<w:t>{escape(t)}</w:t></w:r></w:p>')

    def salto_pagina(self):
        self.add('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')


TBLPR = ('<w:tblPr><w:tblW w:w="8838" w:type="dxa"/><w:tblBorders>'
         + ''.join(f'<w:{l} w:val="single" w:sz="4" w:space="0" w:color="auto"/>' for l in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
         + '</w:tblBorders><w:tblCellMar><w:left w:w="10" w:type="dxa"/><w:right w:w="10" w:type="dxa"/></w:tblCellMar>'
         '<w:tblLook w:val="0000" w:firstRow="0" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" w:noHBand="0" w:noVBand="0"/></w:tblPr>')


def tam_imagen(ruta):
    with open(ruta, 'rb') as f:
        d = f.read()
    if d[:8] == b'\x89PNG\r\n\x1a\n':
        return struct.unpack('>II', d[16:24])
    i = 2  # JPEG: buscar el marcador SOF
    while i < len(d):
        if d[i] != 0xFF:
            i += 1
            continue
        m = d[i + 1]
        if m in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack('>HH', d[i + 5:i + 9])
            return w, h
        i += 2 + struct.unpack('>H', d[i + 2:i + 4])[0]
    raise ValueError(ruta)


# ---------------------------------------------------------------------------------------------------------------
# Contenido
# ---------------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------------
def construir(contenido, salida, titulo=TITULO, subtitulo=SUBTITULO, encabezado=ENCABEZADO):
    """Arma un documento con el formato del área. Otros scripts lo usan con su propio contenido y títulos."""
    d = Doc(titulo, subtitulo)
    contenido(d)
    leer = lambda p: open(os.path.join(PLANTILLA, p), encoding='utf8').read()
    partes = {}
    for raiz, _, archivos in os.walk(PLANTILLA):
        for a in archivos:
            rel = os.path.relpath(os.path.join(raiz, a), PLANTILLA)
            if rel.endswith('.md'):
                continue
            partes[rel.replace(os.sep, '/')] = leer(rel)
    partes['word/document.xml'] = partes['word/document.xml'].replace('{{CUERPO}}', ''.join(d.partes))
    partes['word/header1.xml'] = partes['word/header1.xml'].replace('{{ENCABEZADO}}', escape(encabezado))
    partes['docProps/core.xml'] = partes['docProps/core.xml'].replace('{{TITULO}}', escape(f'{titulo.capitalize()}: {subtitulo}'))
    rels = ''.join(
        f'<Relationship Id="{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/{t}" Target="{escape(dst, {chr(34): "&quot;"})}"' + (' TargetMode="External"' if ext else '') + '/>'
        for i, t, dst, ext in d.rels)
    partes['word/_rels/document.xml.rels'] = partes['word/_rels/document.xml.rels'].replace('{{RELACIONES}}', rels)
    nums = ''.join(f'<w:num w:numId="{n}"><w:abstractNumId w:val="7"/><w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num>' for n in d.nums)
    partes['word/numbering.xml'] = partes['word/numbering.xml'].replace('{{NUMEROS}}', nums)
    if any(n.endswith('.jpg') for n, _ in d.medios) and 'Extension="jpg"' not in partes['[Content_Types].xml']:
        partes['[Content_Types].xml'] = partes['[Content_Types].xml'].replace('<Default Extension="png"', '<Default Extension="jpg" ContentType="image/jpeg"/><Default Extension="png"')
    for k, v in partes.items():
        assert '{{' not in v, f'marcador sin reemplazar en {k}'
    orden = ['[Content_Types].xml', '_rels/.rels'] + sorted(k for k in partes if k not in ('[Content_Types].xml', '_rels/.rels'))
    with zipfile.ZipFile(salida, 'w', zipfile.ZIP_DEFLATED) as z:
        for k in orden:
            z.writestr(k, partes[k])
        for nombre, ruta in d.medios:
            z.write(ruta, f'word/media/{nombre}')
    print(f'documento: {os.path.relpath(salida, RAIZ)} · {d.n_fig} figuras · {len(d.nums)} listas numeradas')
