// Ficha física de campo (Word) del monitoreo semestral de parcelas de restauración.
// Sigue el protocolo de monitoreo forestal de páramo (parcela 25 × 50 m, códigos PM, estados, vigor, fenología) y las clases de
// daño de ICP Forests. Genera documentos/Ficha_campo_monitoreo_parcelas_v4.docx. Correr con: node generadores/ficha_campo.cjs [logo.png] (por defecto, marca/logo.png)
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType, AlignmentType, BorderStyle,
  ImageRun, PageBreak, Footer, PageNumber, VerticalAlign, HeightRule, TableLayoutType,
} = require('docx');

const raiz = path.resolve(__dirname, '..');
const rutaLogo = process.argv[2] || path.join(raiz, 'marca', 'logo.png');
const logo = fs.existsSync(rutaLogo) ? fs.readFileSync(rutaLogo) : null;
const ANCHO = 10800; // carta con márgenes de 0,5 in
const NAVY = '263571', VERDE = '3F4F17', TINTE = 'E3EECB', GRIS = 'F2F2F2', LINEA = '8A93A8';
const borde = { style: BorderStyle.SINGLE, size: 4, color: LINEA };
const bordes = { top: borde, bottom: borde, left: borde, right: borde };
const sinBordes = { top: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, bottom: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, left: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, right: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' } };

const t = (texto, o = {}) => new TextRun({ text: texto, bold: o.bold, size: o.size || 17, color: o.color, font: 'Arial', italics: o.italics });
// Las casillas ☐ van en Segoe UI Symbol (viene con Windows y Office): en Arial no existe ese signo y Word lo muestra mal.
const SIMBOLO = { ascii: 'Segoe UI Symbol', hAnsi: 'Segoe UI Symbol', cs: 'Segoe UI Symbol', eastAsia: 'Segoe UI Symbol' };
const trozos = (texto, o) => String(texto).split(/(☐)/).filter((x) => x !== '')
  .map((x) => (x === '☐' ? new TextRun({ text: x, font: SIMBOLO, size: (o.size || 17) + 3, color: o.color }) : t(x, o)));
const p = (runs, o = {}) => new Paragraph({ children: Array.isArray(runs) ? runs : trozos(runs, o), alignment: o.align, spacing: { before: o.before ?? 0, after: o.after ?? 40 }, keepNext: o.keepNext });
function celda(contenido, w, o = {}) {
  const hijos = Array.isArray(contenido) ? contenido : [p(contenido === '' ? '' : contenido, { bold: o.bold, size: o.size, color: o.color, align: o.align, after: 0 })];
  return new TableCell({
    children: hijos, width: { size: w, type: WidthType.DXA }, columnSpan: o.span, rowSpan: o.rowSpan, borders: o.sinBorde ? sinBordes : bordes,
    shading: o.shade ? { fill: o.shade, type: ShadingType.CLEAR, color: 'auto' } : undefined,
    margins: { top: 50, bottom: 50, left: o.margen ?? 90, right: o.margen ?? 90 }, verticalAlign: o.valign || VerticalAlign.CENTER,
  });
}
const fila = (celdas, alto) => new TableRow({ children: celdas, height: alto ? { value: alto, rule: HeightRule.ATLEAST } : undefined, cantSplit: true });
const tabla = (anchos, filas) => new Table({ width: { size: ANCHO, type: WidthType.DXA }, columnWidths: anchos, rows: filas, layout: TableLayoutType.FIXED });
const seccion = (texto) => new Paragraph({
  children: [t(texto, { bold: true, size: 19, color: VERDE })], shading: { fill: TINTE, type: ShadingType.CLEAR, color: 'auto' },
  spacing: { before: 140, after: 60 }, keepNext: true, indent: { left: 0 },
});
const caja = (opciones) => opciones.map((o) => `☐ ${o}`).join('     ');
const etiqueta = (texto, w) => celda(texto, w, { bold: true, shade: GRIS });

// ---------- encabezado ----------
const encabezado = tabla([2400, 8400], [fila([
  celda(logo ? [new Paragraph({ children: [new ImageRun({ type: 'png', data: logo, transformation: { width: 150, height: 69 } })] })] : 'Aguas de Manizales', 2400, { sinBorde: true }),
  celda([
    p('FICHA DE CAMPO · MONITOREO DE PARCELAS PERMANENTES DE RESTAURACIÓN', { bold: true, size: 24, color: NAVY, after: 40 }),
    p('Aguas de Manizales S.A.S. E.S.P. BIC · Área de Recurso Hídrico', { size: 17, after: 20 }),
    p('Una ficha por parcela permanente (25 × 50 m) y por visita. Se revisan los dos núcleos enteros de la parcela y cada una de sus plantas. Versión 4.', { size: 16, color: '5B6470', after: 0 }),
  ], 8400, { sinBorde: true }),
])]);

// ---------- identificación ----------
const A = [2300, 3100, 2000, 3400];
const identificacion = tabla(A, [
  fila([etiqueta('ID (lo asigna la oficina)', A[0]), celda('', A[1]), etiqueta('Semestre', A[2]), celda(`${caja(['1', '2'])}     Año: ______`, A[3])], 380),
  fila([etiqueta('Predio', A[0]), celda(`☐ Barcelona (BR)   ☐ Playa Larga (PL)`, A[1], { size: 15 }), etiqueta('Parcela N.°', A[2]), celda('P ______', A[3])], 380),
  fila([etiqueta('Tipo de visita', A[0]), celda(caja(['Primera visita (línea base)', 'Semestral', 'Extraordinaria']), A[1] + A[2] + A[3], { span: 3 })], 380),
  fila([etiqueta('Fecha', A[0]), celda('____ / ____ / 20____', A[1]), etiqueta('Hora inicio – fin', A[2]), celda('______ – ______', A[3])], 380),
  fila([etiqueta('Observador(es)', A[0]), celda('', A[1] + A[2] + A[3], { span: 3 })], 380),
  fila([etiqueta('Punto GPS del centro', A[0]), celda('N ______________     W ______________     ± ______ m     (si hay celular con GPS)', A[1] + A[2] + A[3], { span: 3 })], 380),
  fila([etiqueta('Área de la parcela', A[0]), celda('__________ m²     (método: 25 × 50 m = 1.250 m², en horizontal, anclada a dos núcleos contiguos de una fila)', A[1] + A[2] + A[3], { span: 3 })], 380),
  fila([etiqueta('Clima', A[0]), celda(`${caja(['Soleado', 'Nublado', 'Llovizna', 'Lluvia', 'Granizo', 'Neblina'])}     ☐ Otro: ____________`, A[1] + A[2] + A[3], { span: 3 })], 380),
  fila([etiqueta('Helada desde el monitoreo anterior', A[0]), celda(`${caja(['Sí', 'No'])}     ¿Cuándo? ______________________`, A[1] + A[2] + A[3], { span: 3 })], 380),
  fila([etiqueta('Estacas de las plantas', A[0]), celda(`${caja(['Todas en su sitio'])}     ☐ Se repusieron: ______     ☐ Faltan: ______`, A[1] + A[2] + A[3], { span: 3 })], 380),
]);

// ---------- cómo se llena ----------
const instrucciones = [
  ['Orden: ', 'siga el número de la estaca de cada planta (1 a 28). La numeración la asigna el profesional encargado al instalar la parcela. Cada planta tiene su código: predio-P[parcela]-N[núcleo]-I[número de la planta], con BR para Barcelona y PL para Playa Larga; por ejemplo BR-P03-N01-I07.'],
  ['Especie: ', 'nombre común, y el científico si lo sabe. Si no está seguro, escriba «Por confirmar».'],
  ['Posición: ', 'C = centro del núcleo (especies sensibles) · B = borde (rápido crecimiento) · F = fuera del núcleo (planta de control, solo si la hay).'],
  ['Estado: ', 'V = viva · M = muerta (está, pero seca y sin hojas verdes) · D = desaparecida (se sembró y ya no está). Con D se deja el resto de la fila en blanco, salvo la observación.'],
  ['Solo plantas vivas: ', 'altura en centímetros, desde el suelo hasta la punta verde más alta; vigor 1, 2 o 3 con la tabla de abajo; fase Ve = solo hojas, Fl = con flores, Fr = con frutos, NO = no se puede ver.'],
  ['Rebrote y daños: ', 'para plantas vivas y muertas. Daños en clases de 0 a 4 con la tabla de abajo; el de helada solo si hubo helada desde la visita anterior.'],
  ['Hojas comidas: ', 'si se ven huecos, bordes mordidos, larvas o insectos, es daño fitosanitario. Si falta la punta o el brote completo, arrancado por un animal grande como un conejo o un venado, es daño mecánico.'],
  ['En ladera: ', 'las medidas son horizontales. Con 30° de pendiente, 50 m en horizontal son 57,7 m sobre el terreno.'],
].map(([a, b]) => p([t(a, { bold: true }), t(b)], { after: 30 }));

// ---------- escalas ----------
// Clases de porcentaje de follaje afectado adaptadas de ICP Forests (defoliación y daño): 0–10, 11–25, 26–60, >60 %.
const E = [700, 2100, 2667, 2667, 2666];
const niveles = [
  ['0', 'Hasta 10 %', 'Sin daño visible o muy leve', 'Sin daño o roce sin importancia', 'Sin síntomas o muy pocos'],
  ['1', '11 a 25 %', 'Puntas u hojas quemadas', 'Ramas pequeñas rotas o puntas arrancadas por animales grandes', 'Hojas con huecos o bordes comidos por insectos, o manchadas'],
  ['2', '26 a 60 %', 'Buena parte del follaje quemado', 'Ramas grandes rotas, pisoteo, herida que no rodea el tallo', 'Ataque extendido'],
  ['3', 'Más de 60 % (viva)', 'Casi todo quemado, rebrota de abajo', 'Tallo partido o herida que lo rodea', 'Casi todo afectado, ataque que avanza'],
  ['4', 'Muerta por esta causa', 'Muerta por helada', 'Destruida o arrancada', 'Muerta por plaga o enfermedad'],
];
const escalas = tabla(E, [
  fila([celda('Clase', E[0], { bold: true, shade: GRIS, align: AlignmentType.CENTER }), celda('Follaje afectado', E[1], { bold: true, shade: GRIS }), celda('Helada', E[2], { bold: true, shade: 'D9EEF9' }), celda('Mecánico', E[3], { bold: true, shade: 'FDECCF' }), celda('Fitosanitario', E[4], { bold: true, shade: 'E9E1F4' })]),
  ...niveles.map((n) => fila(n.map((x, i) => celda(x, E[i], { bold: i < 2, size: 15, align: i ? undefined : AlignmentType.CENTER })))),
]);
const VG = [700, 2100, 8000];
const vigor = tabla(VG, [
  fila([celda('Vigor', VG[0], { bold: true, shade: GRIS, align: AlignmentType.CENTER }), celda('Clase', VG[1], { bold: true, shade: GRIS }), celda('Cómo se ve la planta (qué tan sana y con fuerza está)', VG[2], { bold: true, shade: GRIS })]),
  ...[['1', 'Bueno', 'Hojas verdes y abundantes; la punta está viva y tiene hojas nuevas'], ['2', 'Regular', 'Algunas hojas amarillas o pocas hojas, o la punta está viva pero sin hojas nuevas'], ['3', 'Malo', 'Casi todo seco o amarillo, o la punta está seca: la planta se ve débil']]
    .map((n) => fila(n.map((x, i) => celda(x, VG[i], { bold: i < 2, size: 15, align: i ? undefined : AlignmentType.CENTER })))),
]);

// ---------- núcleo ----------
// Columnas: N.°, Pos., Especie, Estado, Rebrote, Altura, Vigor, Fase, Daño (mecánico, fitosanitario, helada), Observación
const P = [420, 560, 1900, 700, 680, 620, 560, 820, 820, 1040, 700, 1980];
const celdaCab = (txt, w, o = {}) => celda(txt.split('\n').map((l) => p(l, { bold: true, size: 13, align: AlignmentType.CENTER, after: 0 })), w, { shade: TINTE, margen: 30, ...o });
function nucleo(k) {
  const datos = tabla([1500, 4300, 5000], [fila([
    etiqueta(`Núcleo ${k}`, 1500),
    celda(`Código de las plantas:  ☐ BR  ☐ PL  -P____-N0${k}-I___`, 4300, { size: 15 }),
    celda(k === 2 ? '☐ No cupo un segundo núcleo entero en la parcela' : '☐ Es el único núcleo entero de la parcela', 5000, { size: 15 }),
  ], 380)]);
  const dos = { rowSpan: 2 };
  const filas = [
    fila([
      celdaCab('N.°', P[0], dos), celdaCab('Pos.\nC/B/F', P[1], dos), celdaCab('Especie', P[2], dos), celdaCab('Estado\nV/M/D', P[3], dos),
      celdaCab('Rebrote\nS/N', P[4], dos), celdaCab('Altura\n(cm)', P[5], dos), celdaCab('Vigor\n1-3', P[6], dos), celdaCab('Fase\nVe/Fl/Fr/NO', P[7], dos),
      celdaCab('Daño (0 a 4)', P[8] + P[9] + P[10], { span: 3 }), celdaCab('Observación', P[11], dos),
    ], 240),
    fila([celdaCab('Mecánico', P[8]), celdaCab('Fitosanitario', P[9]), celdaCab('Helada', P[10])], 240),
  ];
  for (let n = 1; n <= 30; n++) filas.push(fila(P.map((w, i) => celda(i === 0 ? String(n) : '', w, { align: AlignmentType.CENTER, size: 16, color: i === 0 && n > 28 ? LINEA : undefined })), 300));
  const C = [3000, 2700, 5100];
  const crecimiento = tabla(C, [
    fila([celda('Diámetro mayor: ________ m', C[0]), celda('Diámetro menor: ________ m', C[1]), celda(`¿Las copas del borde se tocan?   ${caja(['Sí', 'En parte', 'No'])}`, C[2])], 380),
    fila([celda(`Foto desde la planta N.° 1, mirando al centro:  ${caja(['Sí', 'No'])}`, C[0] + C[1], { span: 2 }), celda(`Archivo: Parcela_____Nucleo_${k}_AAAA-MM-DD.jpg`, C[2])], 380),
  ]);
  return [
    new Paragraph({ children: [new PageBreak()] }),
    seccion(`NÚCLEO ${k} · CADA PLANTA, EN ORDEN DEL NÚMERO DE SU ESTACA`),
    datos, p('', { after: 60 }),
    tabla(P, filas),
    seccion(`CRECIMIENTO DEL NÚCLEO ${k}`),
    crecimiento,
  ];
}

// ---------- parcela ----------
const L = [3000, 7800];
const llego = tabla(L, [
  fila([etiqueta('Plántulas que nadie sembró', L[0]), celda(`${caja(['Ninguna', 'De 1 a 5', 'De 6 a 20', 'Más de 20'])}     ¿Reconoce alguna? ______________`, L[1])], 400),
  fila([etiqueta('Aves vistas u oídas', L[0]), celda('Cantidad aproximada: ____     Nombres: __________________________', L[1])], 400),
  fila([etiqueta('Rastros de fauna', L[0]), celda(caja(['Huellas', 'Heces', 'Madrigueras', 'Comederos', 'Ninguno']), L[1])], 400),
  fila([etiqueta('Percha cerca de algún núcleo', L[0]), celda(caja(['No hay', 'Sí, sin señales de uso', 'Sí, con semillas o heces debajo']), L[1])], 400),
  fila([etiqueta('Planta con fruto o cargada cerca', L[0]), celda('☐ No vi     ☐ Sí     ¿Cuál? __________________________', L[1])], 400),
]);
const estado = tabla(L, [
  fila([etiqueta('Pasto sobre los platos de siembra', L[0]), celda(caja(['Limpio', 'Medio', 'Cubierto']), L[1])], 400),
  fila([etiqueta('Mantenimiento hecho hoy', L[0]), celda(caja(['Plateo', 'Replante', 'Tutorado', 'Reposición de marca', 'Ninguno']), L[1])], 400),
]);
// Renglones para escribir: una tabla sin bordes salvo la línea de abajo de cada fila.
const soloAbajo = { ...sinBordes, bottom: borde };
const renglones = (n) => new Table({ width: { size: ANCHO, type: WidthType.DXA }, columnWidths: [ANCHO], layout: TableLayoutType.FIXED,
  rows: Array.from({ length: n }, () => new TableRow({ height: { value: 420, rule: HeightRule.EXACT }, children: [new TableCell({ children: [p('')], width: { size: ANCHO, type: WidthType.DXA }, borders: soloAbajo })] })) });
const R = [2300, 1700, 1700, 1700, 1700, 1700];
const resumen = tabla(R, [
  fila(['', 'Sembradas', 'Vivas', 'Muertas', 'Desaparecidas', 'Supervivencia (%)'].map((x, i) => celda(x, R[i], { bold: true, shade: GRIS, align: AlignmentType.CENTER, size: 16 })), 340),
  ...['Núcleo 1', 'Núcleo 2', 'Parcela'].map((x) => fila(R.map((w, i) => celda(i ? '' : x, w, { bold: !i, size: 16 })), 340)),
]);
const F = [3300, 2500, 2500, 2500];
const firmas = tabla(F, [fila([celda('Observador: ____________________', F[0], { sinBorde: true }), celda('Firma: _______________', F[1], { sinBorde: true }), celda('Revisó: _______________', F[2], { sinBorde: true }), celda('Fecha: ____ / ____ / 20____', F[3], { sinBorde: true })], 500)]);

const doc = new Document({
  creator: 'Área de Recurso Hídrico · Aguas de Manizales', title: 'Ficha de campo · Monitoreo de parcelas permanentes de restauración',
  styles: { default: { document: { run: { font: 'Arial', size: 17 } } } },
  sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 720, right: 720, bottom: 720, left: 720, footer: 360 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [t('Ficha de campo · Monitoreo de parcelas permanentes · v4 · Página ', { size: 14, color: '5B6470' }), new TextRun({ children: [PageNumber.CURRENT], size: 14, color: '5B6470', font: 'Arial' }), t(' de ', { size: 14, color: '5B6470' }), new TextRun({ children: [PageNumber.TOTAL_PAGES], size: 14, color: '5B6470', font: 'Arial' })] })] }) },
    children: [
      encabezado,
      seccion('IDENTIFICACIÓN DE LA PARCELA'), identificacion,
      seccion('CÓMO SE LLENA'), ...instrucciones,
      seccion('CLASES DE DAÑO (0 A 4), IGUALES PARA LOS TRES TIPOS'), escalas,
      seccion('VIGOR'), vigor,
      ...nucleo(1), ...nucleo(2),
      new Paragraph({ children: [new PageBreak()] }),
      seccion('LO QUE LLEGÓ SOLO A LA PARCELA'), llego,
      seccion('ESTADO DE LA PARCELA'), estado,
      seccion('LO QUE USTED NOTÓ'),
      p('¿Qué está distinto respecto al monitoreo anterior? ¿Vio algo que le llame la atención, bueno o malo?', { italics: true, size: 16 }),
      renglones(5),
      seccion('RESUMEN (lo calcula la oficina)'), resumen,
      p('Supervivencia = vivas ÷ sembradas × 100. Las desaparecidas cuentan como perdidas. Las plantas muertas no se reemplazan dentro de la parcela.', { size: 15, color: '5B6470', before: 40 }),
      p('', { after: 120 }), firmas,
      p('Entregue esta ficha y las fotos al profesional encargado del monitoreo a más tardar al día siguiente. Las fotos se guardan como Parcela_N_Nucleo_M_AAAA-MM-DD.jpg.', { size: 15, color: '5B6470', before: 120 }),
    ],
  }],
});
Packer.toBuffer(doc).then((b) => {
  const out = path.join(raiz, 'documentos', 'Ficha_campo_monitoreo_parcelas_v4.docx');
  fs.writeFileSync(out, b);
  console.log('ficha:', out);
});
