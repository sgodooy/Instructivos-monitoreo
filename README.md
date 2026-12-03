# Instructivos de monitoreo de parcelas de restauración

Documentos técnicos del área de Recurso Hídrico de Aguas de Manizales para planear, instalar y monitorear parcelas permanentes en las áreas de restauración ecológica por nucleación, junto con sus figuras, el diseño de muestreo y los generadores que los producen.

Los documentos oficiales son los que están en `documentos/`. Se editan desde su generador y se vuelven a producir; editar el Word a mano hace que el cambio se pierda en la siguiente generación.

## Documentos oficiales

| Documento | Para quién | Archivo |
|---|---|---|
| Instructivo de planeación e instalación de parcelas | Profesional encargado del monitoreo | `documentos/Instructivo_instalacion_parcelas.docx` y `.pdf` |
| Instructivo de monitoreo de parcelas | Profesional encargado y guardabosques (referencia técnica) | `documentos/Instructivo_monitoreo_parcelas.docx` y `.pdf` |
| Ficha de campo, versión 4 | Guardabosques (impresa) | `documentos/Ficha_campo_monitoreo_parcelas_v4.docx` y `.pdf` |
| Propuesta de prueba piloto | Coordinación del área | `documentos/Propuesta_piloto_monitoreo_parcelas.docx` y `.pdf` |

El orden de uso es: planeación e instalación, prueba piloto, línea base y monitoreo. Las decisiones vigentes y los pendientes están en `CONTEXTO.md`.

## Estructura

| Carpeta | Contenido |
|---|---|
| `documentos/` | Documentos oficiales en Word y PDF. |
| `generadores/` | Scripts que producen los documentos, las figuras y el diseño de muestreo. |
| `plantilla/` | Plantilla Word del área (estilos, numeración, márgenes y encabezado) y `FORMATO.md`, que describe el formato. |
| `figuras/` | Ilustraciones y plano de los núcleos, en SVG y PNG. |
| `marca/` | Logo del área para la ficha de campo. |
| `diseno/` | Diseño de muestreo del caso actual: predios, malla de ejemplo, descartes y máscara de vegetación. |

## Cómo se regeneran

Requisitos: Python 3, Node.js 18 o superior con la librería `docx` (`npm install`), LibreOffice para los PDF y, de forma opcional, Playwright con Chromium para exportar las figuras a PNG. La máscara de vegetación y el recorte del plano usan `numpy` y `Pillow` (`pip install -r requirements.txt`).

| Qué | Comando |
|---|---|
| Figuras | `npm run figuras` (ilustraciones, plano y recorte de sus paneles) |
| Todos los documentos | `npm run documentos` |
| Un documento | `python3 generadores/instructivo_monitoreo.py`, `instructivo_instalacion.py`, `propuesta_piloto.py` o `node generadores/ficha_campo.cjs` |
| PDF | `soffice --headless --convert-to pdf --outdir documentos documentos/<archivo>.docx` |
| Diseño de muestreo | `node generadores/diseno_parcelas.mjs <predios.kml> <n o 0> <semilla> <azimut> <dem.hgt>` |
| Máscara de vegetación densa | `python3 generadores/mascara_bosque.py` (consulta la imagen de Esri) |

Los tres instructivos comparten el motor `generadores/formato.py`. El modelo de elevación (SRTM de 1", por ejemplo `N05W076.hgt`, de https://s3.amazonaws.com/elevation-tiles-prod/skadi/) no se guarda en el repositorio.

## Diseño de muestreo del caso actual

- `diseno/predios_siembras.kml`: polígonos de los predios Barcelona y Playa Larga (273,1 ha). Todavía falta el polígono de las unas 100 ha efectivamente sembradas.
- `diseno/parcelas-diseno.geojson` y `diseno/Parcelas_monitoreo_ejemplo.kml`: malla de ejemplo sobre los predios completos, con 41 parcelas. Se regenera cuando llegue el polígono sembrado.
- `diseno/parcelas-descartes.json`: nodos quitados del diseño y su motivo.
- `diseno/bosque-mascara.json`: máscara de vegetación densa calculada sobre la imagen satelital.
- `diseno/mapa_diseno_ejemplo.jpg`: mapa del diseño de ejemplo sobre la imagen de Esri del 23 de enero de 2024.

## Relación con la app experimental

La app BitácoraCampo Plus (repositorio `sgodooy/app-guardabosques`) es un experimento y no es un documento oficial. Lee una copia de `diseno/parcelas-diseno.geojson` en su carpeta `datos/`; cuando el diseño cambie aquí, se copia allá.
