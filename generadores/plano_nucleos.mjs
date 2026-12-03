// Plano de los núcleos de restauración con medidas: una hectárea, un núcleo tipo y una parcela de monitoreo.
// Datos de campo: 630 plántulas por hectárea, 28 por núcleo, núcleos de 12 a 14 m de diámetro, 2,5 m entre plántulas.
// Con 2,5 m, las 28 plántulas caben en tresbolillo en un núcleo de unos 14 m (en uno de 12 m caben unas 20).
// Genera figuras/plano-nucleos.svg. Correr con: node generadores/plano_nucleos.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const POR_HA = 630, POR_NUCLEO = 28, HA = 100;
const nucleosHa = POR_HA / POR_NUCLEO;                       // 22,5
const areaPorNucleo = 10000 / nucleosHa;                     // 444 m²
const d = Math.sqrt(areaPorNucleo / (Math.sqrt(3) / 2));     // 22,65 m entre centros (tresbolillo)
const fila = (d * Math.sqrt(3)) / 2;                         // 19,6 m entre filas
const R = 7;                                                 // radio de dibujo: núcleo de 14 m, el que da cabida a 28 plántulas a 2,5 m
const S = 2.5;                                               // distancia entre plántulas
const f1 = (x) => x.toFixed(1).replace('.', ',');
const miles = (x) => Math.round(x).toLocaleString('es-CO');

const C = { navy: '#263571', verde: '#2d6a1b', centro: '#c2ff6b', borde: '#4fa82a', suave: '#e7f0d4', linea: '#8a93a8', naranja: '#e68a14', texto: '#232b3d', gris: '#5b6470' };
const T = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="${o.t || 15}" font-weight="${o.w || 500}" fill="${o.c || C.texto}" text-anchor="${o.a || 'start'}"${o.halo ? ' stroke="#fff" stroke-width="5" paint-order="stroke" stroke-linejoin="round"' : ''}${o.rot ? ` transform="rotate(${o.rot} ${x} ${y})"` : ''}>${s}</text>`;
// línea de cota con flechas y texto
function cota(x1, y1, x2, y2, texto, o = {}) {
  const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, a = 7;
  const fl = (x, y, s) => `M${x} ${y}l${(-ux * a + uy * a * 0.45) * s} ${(-uy * a - ux * a * 0.45) * s}M${x} ${y}l${(-ux * a - uy * a * 0.45) * s} ${(-uy * a + ux * a * 0.45) * s}`;
  const mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
  const rot = Math.abs(dy) > Math.abs(dx) ? -90 : 0;
  const off = o.off ?? -7;
  const tx = rot ? mx + off : mx, ty = rot ? my : my + off;
  return `<path d="M${x1} ${y1}L${x2} ${y2}${fl(x2, y2, 1)}${fl(x1, y1, -1)}" stroke="${o.c || C.navy}" stroke-width="1.4" fill="none"/>`
    + T(tx, ty, texto, { a: 'middle', t: o.t || 14, w: 700, c: o.c || C.navy, rot: rot || undefined, halo: true });
}

// Centros de núcleos en tresbolillo, filas a lo largo de la curva de nivel.
function centros(ancho, alto, x0 = d / 2, y0 = fila / 2) {
  const out = [];
  for (let j = -1; y0 + j * fila < alto + R; j++) {
    const desf = j % 2 ? 0 : d / 2;
    for (let i = -1; x0 - d / 2 + desf + i * d < ancho + R; i++) out.push([x0 - d / 2 + desf + i * d, y0 + j * fila]);
  }
  return out;
}

// Plántulas de un núcleo: tresbolillo de 2,5 m dentro de un círculo de 14 m (28 plántulas).
const plantas = [];
for (let i = -6; i <= 6; i++) for (let j = -6; j <= 6; j++) {
  const x = i * S + (Math.abs(j) % 2) * S / 2 + 0.5, y = j * S * Math.sqrt(3) / 2 + 0.25;
  if (x * x + y * y <= R * R + 1e-9) plantas.push([x, y, Math.hypot(x, y) <= 3.8]);
}
if (plantas.length !== POR_NUCLEO) throw new Error(`el núcleo tipo tiene ${plantas.length} plántulas`);
const nCentro = plantas.filter((p) => p[2]).length;

const W = 1100;
let s = '';
// ---------- encabezado ----------
s += `<rect width="${W}" height="2460" fill="#fff"/>`;
s += T(50, 62, 'Diseño de los núcleos de restauración', { t: 32, w: 800, c: C.navy });
s += T(50, 96, `Plano con medidas en planta · ${POR_HA} plántulas por hectárea · ${POR_NUCLEO} por núcleo · ${f1(nucleosHa)} núcleos por hectárea`, { t: 16, c: C.gris });
s += T(50, 120, 'Núcleos de 12 a 14 m de diámetro, 2,5 m entre plántulas. Núcleos en tresbolillo, en filas a lo largo de la curva de nivel.', { t: 16, c: C.gris });

// ---------- A. una hectárea ----------
{
  const x0 = 70, y0 = 200, k = 6, lado = 100 * k;
  s += T(50, 152, 'A · Una hectárea (100 × 100 m)', { t: 20, w: 800, c: C.verde });
  s += `<defs><clipPath id="ha"><rect x="${x0}" y="${y0}" width="${lado}" height="${lado}"/></clipPath></defs>`;
  s += `<rect x="${x0}" y="${y0}" width="${lado}" height="${lado}" fill="#f7f3e6" stroke="${C.navy}" stroke-width="2"/>`;
  s += `<g clip-path="url(#ha)">`;
  for (let j = 0; j < 6; j++) { const y = y0 + (fila / 2 + j * fila) * k; s += `<path d="M${x0} ${y}H${x0 + lado}" stroke="#d6c9a3" stroke-dasharray="6 6"/>`; }
  for (const [cx, cy] of centros(100, 100)) {
    const X = x0 + cx * k, Y = y0 + cy * k;
    s += `<circle cx="${X}" cy="${Y}" r="${R * k}" fill="${C.suave}" stroke="${C.verde}" stroke-width="1.4"/>`;
    for (const [px, py, c] of plantas) s += `<circle cx="${(X + px * k).toFixed(1)}" cy="${(Y + py * k).toFixed(1)}" r="1.7" fill="${c ? '#7fae1f' : C.borde}"/>`;
  }
  s += '</g>';
  s += cota(x0, y0 - 18, x0 + lado, y0 - 18, '100 m');
  s += cota(x0 - 22, y0, x0 - 22, y0 + lado, '100 m', { off: -8 });
  // distancias entre núcleos (fila 2, que tiene núcleos completos)
  const yA = y0 + (fila / 2 + 2 * fila) * k;
  const xa = x0 + (d / 2 + d) * k, xb = xa + d * k;
  s += `<circle cx="${xa}" cy="${yA}" r="3" fill="${C.navy}"/><circle cx="${xb}" cy="${yA}" r="3" fill="${C.navy}"/>`;
  s += cota(xa, yA + 52, xb, yA + 52, `${f1(d)} m entre centros`, { off: 18 });
  s += `<path d="M${xa} ${yA}V${yA + 58}M${xb} ${yA}V${yA + 58}" stroke="${C.navy}" stroke-dasharray="3 3"/>`;
  s += cota(xa + R * k, yA, xb - R * k, yA, `${f1(d - 2 * R)} m`, { t: 12 });
  const yv1 = y0 + (fila / 2 + 2 * fila) * k, yv2 = yv1 + fila * k, xf = x0 + lado + 22;
  s += cota(xf, yv1, xf, yv2, `${f1(fila)} m entre filas`, { off: 18, t: 13 });
  s += `<path d="M${x0 + lado} ${yv1}H${xf + 6}M${x0 + lado} ${yv2}H${xf + 6}" stroke="${C.navy}" stroke-dasharray="3 3"/>`;
  s += T(x0 + lado - 6, y0 + lado - 10, 'filas a lo largo de la curva de nivel ↔', { t: 12, a: 'end', c: '#8a7a4a', w: 600 });
  // cuadro de cifras
  const bx = 738, by = 200;
  const filas = [
    ['Por hectárea', ''],
    ['Plántulas', `${POR_HA}`], ['Núcleos', `${f1(nucleosHa)}`], ['Espacio por núcleo', `${miles(areaPorNucleo)} m²`], ['Área cubierta por núcleos', '25 a 35 %'],
    [`En ${HA} ha`, ''],
    ['Núcleos', `≈ ${miles(nucleosHa * HA)}`], ['Plántulas', `≈ ${miles(POR_HA * HA)}`],
  ];
  let yy = by;
  s += `<rect x="${bx - 16}" y="${by - 30}" width="352" height="330" rx="18" fill="#f4f8ea" stroke="#cfdcae"/>`;
  for (const [a, b] of filas) {
    if (!b) { s += T(bx, yy + 6, a, { t: 15, w: 800, c: C.verde }); yy += 34; continue; }
    s += T(bx, yy, a, { t: 16, c: C.gris }) + T(bx + 320, yy, b, { t: 18, w: 800, a: 'end', c: C.navy });
    s += `<path d="M${bx} ${yy + 12}H${bx + 320}" stroke="#dde7c6"/>`;
    yy += 38;
  }
  s += T(bx, by + 300 + 30, 'El dibujo usa núcleos de 14 m: 28 plántulas a 2,5 m.', { t: 13, c: C.gris });
}

// ---------- B. núcleo tipo ----------
{
  const top = 880, k = 26, cx = 290, cy = top + 250;
  s += T(50, top - 12, 'B · Un núcleo tipo (28 plántulas a 2,5 m)', { t: 20, w: 800, c: C.verde });
  s += `<circle cx="${cx}" cy="${cy}" r="${R * k}" fill="${C.suave}" fill-opacity=".55" stroke="${C.verde}" stroke-width="2.4"/>`;
  s += `<circle cx="${cx}" cy="${cy}" r="${6 * k}" fill="none" stroke="${C.linea}" stroke-width="1.4" stroke-dasharray="8 6"/>`;
  s += `<circle cx="${cx}" cy="${cy}" r="${3.8 * k}" fill="none" stroke="#7fae1f" stroke-width="1.4" stroke-dasharray="4 5"/>`;
  for (const [px, py, c] of plantas) s += `<circle cx="${cx + px * k}" cy="${cy + py * k}" r="8.5" fill="${c ? C.centro : C.borde}" stroke="#1f4a10" stroke-width="1.4"/>`;
  s += cota(cx - R * k, cy + R * k + 30, cx + R * k, cy + R * k + 30, 'Ø 14 m', { off: 20, t: 15 });
  s += `<path d="M${cx - R * k} ${cy}V${cy + R * k + 36}M${cx + R * k} ${cy}V${cy + R * k + 36}" stroke="${C.navy}" stroke-dasharray="3 3"/>`;
  s += T(cx + 4.6 * k, cy - 5.9 * k, 'Ø 12 m', { t: 13, c: C.gris, w: 600, halo: true });
  // cotas entre dos plántulas vecinas de una misma fila y de filas vecinas
  const fila0 = plantas.filter(([, y]) => Math.abs(y - plantas[0][1]) < 0.01);
  const ord = plantas.slice().sort((a, b) => a[1] - b[1] || a[0] - b[0]);
  const a = ord.find(([x, y]) => y > 1.5 && x > -0.5), b2 = ord.find(([x, y]) => Math.abs(y - a[1]) < 0.01 && x > a[0] + 0.1);
  void fila0;
  s += cota(cx + a[0] * k, cy + a[1] * k + 18, cx + b2[0] * k, cy + b2[1] * k + 18, '2,5 m', { off: 16, t: 13 });
  const tx = 560;
  const lineas = [
    ['28 plántulas', 20, 800, C.navy], ['2,5 m entre plántulas, en tresbolillo', 16, 500, C.texto], ['Área: 154 m² (Ø 14 m)', 16, 500, C.texto],
    ['', 10], [`● Centro: ${nCentro} plántulas`, 16, 700, '#5c8a12'], ['especies sensibles', 14, 500, C.gris], ['', 6],
    [`● Borde: ${POR_NUCLEO - nCentro} plántulas`, 16, 700, C.borde], ['especies de rápido crecimiento', 14, 500, C.gris], ['', 10],
    ['Con 2,5 m entre plántulas, las 28 caben en', 14, 500, C.gris], ['un núcleo de unos 14 m; en uno de 12 m', 14, 500, C.gris], ['(línea punteada) caben unas 20.', 14, 500, C.gris], ['', 8],
    ['La división centro y borde es un ejemplo:', 14, 500, C.gris], ['dependerá de cómo se sembró cada núcleo.', 14, 500, C.gris],
  ];
  let yy = top + 60;
  for (const [tt, z, w, c] of lineas) { if (tt) s += T(tx, yy, tt, { t: z, w, c }); yy += z + 12; }
}

// ---------- C. parcela de monitoreo: 25 × 50 m anclada a dos núcleos contiguos de una fila ----------
{
  const top = 1480, k = 7, anchoV = 80, altoV = 72, x0 = 50, y0 = top + 20;
  const PL = 50, PA = 25; // lado largo a lo largo de la fila (curva de nivel), lado corto en el sentido de la pendiente
  s += T(50, top - 12, 'C · Una parcela de monitoreo de 25 × 50 m (1.250 m²)', { t: 20, w: 800, c: C.verde });
  const lista = centros(anchoV, altoV);
  // dos núcleos vecinos de una misma fila, cerca del centro de la ventana
  const fila2 = lista.filter(([, b]) => Math.abs(b - (fila / 2 + fila)) < 0.01).sort((a, b) => a[0] - b[0]);
  const pares = fila2.slice(1).map((b, i) => [fila2.at(i), b]);
  const [a1, a2] = pares.sort((p, q) => Math.abs((p[0][0] + p[1][0]) / 2 - anchoV / 2) - Math.abs((q[0][0] + q[1][0]) / 2 - anchoV / 2))[0];
  const mx = (a1[0] + a2[0]) / 2, my = a1[1];
  const px = mx - PL / 2, py = my - PA / 2;
  s += `<defs><clipPath id="pa"><rect x="${x0}" y="${y0}" width="${anchoV * k}" height="${altoV * k}"/></clipPath>`
    + `<pattern id="raya" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V8" stroke="#b9bdc2" stroke-width="3"/></pattern></defs>`;
  s += `<rect x="${x0}" y="${y0}" width="${anchoV * k}" height="${altoV * k}" fill="#f7f3e6" stroke="#d6c9a3"/>`;
  s += `<g clip-path="url(#pa)">`;
  for (let r = 0; r < 4; r++) { const y = y0 + (fila / 2 + r * fila) * k; s += `<path d="M${x0} ${y}H${x0 + anchoV * k}" stroke="#d6c9a3" stroke-dasharray="6 6"/>`; }
  let n = 0;
  for (const [a, b] of lista) {
    const entero = a - R >= px && a + R <= px + PL && b - R >= py && b + R <= py + PA;
    const toca = a + R > px && a - R < px + PL && b + R > py && b - R < py + PA;
    const X = x0 + a * k, Y = y0 + b * k;
    s += `<circle cx="${X}" cy="${Y}" r="${R * k}" fill="${entero ? C.borde : toca ? 'url(#raya)' : C.suave}" stroke="${entero ? '#1f4a10' : C.verde}" stroke-width="${entero ? 2.2 : 1.2}"/>`;
    if (entero) { n++; s += T(X, Y + 7, `Núcleo ${n}`, { t: 14, w: 800, a: 'middle', c: '#fff' }); }
  }
  s += '</g>';
  const PX = x0 + px * k, PY = y0 + py * k;
  s += `<rect x="${PX}" y="${PY}" width="${PL * k}" height="${PA * k}" fill="none" stroke="${C.naranja}" stroke-width="3.2" stroke-dasharray="12 7"/>`;
  s += cota(PX, PY - 14, PX + PL * k, PY - 14, '50 m', { c: C.naranja });
  s += cota(PX + PL * k + 18, PY, PX + PL * k + 18, PY + PA * k, '25 m', { c: C.naranja, off: 14 });
  s += T(x0 + 6, y0 + altoV * k - 10, 'filas de núcleos a lo largo de la curva de nivel ↔', { t: 12, c: '#8a7a4a', w: 600 });
  const tx = 680;
  const lineas = [
    ['La parcela se ancla a dos', 17, 800, C.navy], ['núcleos vecinos de una fila', 17, 800, C.navy], ['y se revisa cada plántula.', 16, 500, C.texto], ['', 8],
    ['El lado de 50 m va a lo largo', 16, 500, C.texto], ['de la curva de nivel; quedan', 16, 500, C.texto], ['5,5 m de margen a cada lado', 16, 500, C.texto], ['de un núcleo de 14 m.', 16, 500, C.texto], ['', 8],
    ['Ubicada al azar, una parcela', 15, 500, C.gris], ['de este tamaño deja en', 15, 500, C.gris], ['promedio menos de un núcleo', 15, 500, C.gris], ['entero: por eso se ancla.', 15, 500, C.gris], ['', 8],
    ['2 núcleos × 28 = 56 plántulas', 17, 800, C.verde], ['por parcela.', 16, 500, C.verde],
  ];
  let yy = top + 50;
  for (const [tt, z, w, c] of lineas) { if (tt) s += T(tx, yy, tt, { t: z, w, c }); yy += z + 11; }
}

// ---------- D. número de parcelas para el 2 % ----------
{
  const top = 2060, x = 50;
  s += T(x, top, 'D · Parcelas por campaña para el 2 % del área plantada', { t: 20, w: 800, c: C.verde });
  const col = [x, x + 330, x + 500, x + 660, x + 840];
  const cab = ['Área plantada', 'Parcelas', 'Núcleos', 'Plántulas', 'Intensidad'];
  const filas = [['100 ha', '16', '32', '≈ 896', '2,0 %'], ['273,1 ha (predios completos)', '44', '88', '≈ 2.464', '2,0 %']];
  s += `<rect x="${x - 14}" y="${top + 18}" width="${W - 2 * x + 28}" height="160" rx="16" fill="#f4f8ea" stroke="#cfdcae"/>`;
  cab.forEach((c, i) => { s += T(col[i], top + 54, c, { t: 15, w: 800, c: C.gris }); });
  filas.forEach((f, j2) => f.forEach((c, i) => { s += T(col[i], top + 98 + j2 * 44, c, { t: 17, w: i ? 800 : 600, c: C.navy }); }));
  s += T(x, top + 220, 'Parcelas = techo(0,02 × área plantada ÷ 1.250 m²). El área plantada no incluye bosque, quebradas ni zonas sin siembra.', { t: 15, c: C.texto });
  s += T(x, top + 248, 'Medidas en planta. El lado de 25 m va en el sentido de la pendiente:', { t: 15, c: C.texto });
  s += T(x, top + 274, 'con 30° de inclinación mide 28,9 m sobre el terreno.', { t: 15, c: C.texto });
  s += T(x, top + 330, 'BitácoraCampo Plus · Aguas de Manizales · Área de Recurso Hídrico', { t: 13, c: C.gris });
}

const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} 2460" width="${W}" height="2460">${s}</svg>\n`;
fs.writeFileSync(path.join(raiz, 'figuras', 'plano-nucleos.svg'), svg);
console.log(`plano: d=${d.toFixed(2)} m, fila=${fila.toFixed(2)} m, centro=${nCentro}, borde=${POR_NUCLEO - nCentro}`);

// PNG a 1,5× (para Word), si Playwright está disponible (opcional)
let pw = null;
for (const ruta of [process.env.PLAYWRIGHT, '/opt/node22/lib/node_modules/playwright/index.mjs', 'playwright']) {
  if (!ruta) continue;
  try { pw = await import(ruta.startsWith('/') ? pathToFileURL(ruta).href : ruta); break; } catch { /* siguiente */ }
}
if (pw) {
  const b = await pw.chromium.launch({ executablePath: process.env.CHROMIUM || (fs.existsSync('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome') ? '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' : undefined), args: ['--no-sandbox'] });
  const [, w, h] = svg.match(/viewBox="0 0 (\d+) (\d+)"/).map(Number);
  const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1.5 });
  await p.setContent(`<body style="margin:0">${svg}</body>`);
  await p.locator('svg').screenshot({ path: path.join(raiz, 'figuras', 'plano-nucleos.png') });
  await b.close();
  console.log('plano: PNG exportado; para los paneles del instructivo, correr python3 generadores/recortar_plano.py');
}
