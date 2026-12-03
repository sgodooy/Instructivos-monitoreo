// Ilustraciones del instructivo de monitoreo de parcelas (para los guardabosques).
// Genera figuras/*.svg y, si hay Playwright, su PNG al doble de resolución (para Word).
// Correr con: node generadores/ilustraciones.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const salida = path.join(raiz, 'figuras');
fs.mkdirSync(salida, { recursive: true });

const C = {
  navy: '#263571', verde: '#2d6a1b', hoja: '#4fa82a', hojaClara: '#9ad35a', nueva: '#c2ff6b', centro: '#c2ff6b', borde: '#4fa82a',
  seca: '#b07a3c', amarilla: '#d9b43a', tallo: '#6b4a2b', suelo: '#c9b48f', sueloOsc: '#a8916a', linea: '#8a93a8', naranja: '#e68a14',
  texto: '#232b3d', gris: '#5b6470', fondo: '#f6f7f2', suave: '#e7f0d4',
};
const FUENTE = 'Arial, Helvetica, sans-serif';
const T = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-family="${FUENTE}" font-size="${o.t || 15}" font-weight="${o.w || 400}" fill="${o.c || C.texto}" text-anchor="${o.a || 'start'}"${o.halo ? ' stroke="#fff" stroke-width="4" paint-order="stroke" stroke-linejoin="round"' : ''}>${s}</text>`;
const svg = (w, h, cuerpo) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}"><rect width="${w}" height="${h}" fill="#fff"/>${cuerpo}</svg>\n`;
const flecha = (x1, y1, x2, y2, c = C.navy, a = 8, ancho = 1.6) => {
  const L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L, uy = (y2 - y1) / L;
  const p = (x, y, s) => `M${x} ${y}l${(-ux * a + uy * a * 0.45) * s} ${(-uy * a - ux * a * 0.45) * s}M${x} ${y}l${(-ux * a - uy * a * 0.45) * s} ${(-uy * a + ux * a * 0.45) * s}`;
  return `<path d="M${x1} ${y1}L${x2} ${y2}${p(x2, y2, 1)}" stroke="${c}" stroke-width="${ancho}" fill="none" stroke-linecap="round"/>`;
};
const cota = (x1, y1, x2, y2, c = C.navy) => flecha(x1, y1, x2, y2, c) + flecha(x2, y2, x1, y1, c);

// ---------- una planta pequeña (brinzal) ----------
// colores: lista de colores de las hojas, de abajo hacia arriba; punta: color del brote terminal (null = sin brote)
function planta(cx, base, alto, colores, punta, o = {}) {
  let s = `<path d="M${cx} ${base}C${cx - 3} ${base - alto * 0.4} ${cx + 4} ${base - alto * 0.7} ${cx} ${base - alto}" stroke="${o.tallo || C.tallo}" stroke-width="${o.grosor || 4}" fill="none" stroke-linecap="round"/>`;
  const n = colores.length;
  colores.forEach((col, i) => {
    if (!col) return;
    const y = base - alto * (0.18 + (0.72 * i) / Math.max(1, n - 1));
    const lado = i % 2 ? 1 : -1, largo = (o.hoja || 26) * (1 - (0.45 * i) / n);
    const x2 = cx + lado * largo, y2 = y - largo * 0.35;
    s += `<path d="M${cx} ${y}Q${cx + lado * largo * 0.55} ${y - largo * 0.75} ${x2} ${y2}Q${cx + lado * largo * 0.45} ${y + largo * 0.12} ${cx} ${y}Z" fill="${col}" stroke="${C.verde}" stroke-width="1"/>`;
  });
  if (punta) s += `<path d="M${cx} ${base - alto}q-7 -9 0 -20q7 11 0 20Z" fill="${punta}" stroke="${C.verde}" stroke-width="1"/>`;
  else s += `<path d="M${cx} ${base - alto}l-3 -9M${cx} ${base - alto}l4 -7" stroke="${C.seca}" stroke-width="2.2" stroke-linecap="round"/>`;
  return s;
}
const suelo = (x, y, w) => `<path d="M${x} ${y}H${x + w}" stroke="${C.sueloOsc}" stroke-width="3"/><rect x="${x}" y="${y}" width="${w}" height="14" fill="${C.suelo}" opacity="0.55"/>`;

// ---------- 1. numeración de las plantas de un núcleo ----------
function numeracion() {
  const R = 7, S = 2.5, k = 25, cx = 250, cy = 250;
  const pl = [];
  for (let j = -4; j <= 4; j++) for (let i = -4; i <= 4; i++) {
    const x = i * S + (Math.abs(j) % 2) * S / 2 + 0.5, y = j * S * Math.sqrt(3) / 2 + 0.25;
    if (x * x + y * y <= R * R + 1e-9) pl.push({ x, y, centro: Math.hypot(x, y) <= 3.8 });
  }
  // ángulo desde el norte, en el sentido del reloj (en el dibujo, el norte está arriba: y negativa)
  const ang = (p) => (Math.atan2(p.x, -p.y) + 2 * Math.PI) % (2 * Math.PI);
  // tres anillos por distancia al centro (afuera, medio, centro); en cada uno, desde la más cercana al norte y en el sentido del reloj
  const anillo = (p) => { const r = Math.hypot(p.x, p.y); return r > 5.2 ? 0 : r > 3.5 ? 1 : 2; };
  const orden = [0, 1, 2].flatMap((a) => pl.filter((p) => anillo(p) === a).sort((p, q) => ang(p) - ang(q)));
  orden.forEach((p, i) => { p.n = i + 1; });
  let s = `<circle cx="${cx}" cy="${cy}" r="${R * k}" fill="${C.suave}" stroke="${C.verde}" stroke-width="2.2"/>`;
  s += `<circle cx="${cx}" cy="${cy}" r="${3.8 * k}" fill="none" stroke="#7fae1f" stroke-width="1.4" stroke-dasharray="5 5"/>`;
  // recorrido de cada anillo
  const camino = (L) => L.map((p, i) => `${i ? 'L' : 'M'}${cx + p.x * k} ${cy + p.y * k}`).join('') + 'Z';
  for (const a of [0, 1, 2]) s += `<path d="${camino(orden.filter((p) => anillo(p) === a))}" fill="none" stroke="${C.naranja}" stroke-width="1.6" stroke-dasharray="3 4" opacity="0.75"/>`;
  for (const p of orden) {
    const x = cx + p.x * k, y = cy + p.y * k;
    s += `<circle cx="${x}" cy="${y}" r="15" fill="${p.centro ? C.centro : C.borde}" stroke="#1f4a10" stroke-width="1.3"/>`;
    s += T(x, y + 5.5, String(p.n), { t: 15, w: 700, a: 'middle', c: p.centro ? '#1f4a10' : '#fff' });
  }
  // foto desde la planta 1 hacia el centro
  const p1 = orden[0], x1 = cx + p1.x * k, y1 = cy + p1.y * k;
  s += flecha(x1 + (cx - x1) * 0.1, y1 + (cy - y1) * 0.1, cx + (x1 - cx) * 0.16, cy + (y1 - cy) * 0.16, C.navy, 10, 2.4);
  s += `<g transform="translate(${x1 + (x1 - cx) * 0.18 - 13} ${y1 + (y1 - cy) * 0.18 - 9})"><rect width="26" height="18" rx="4" fill="${C.navy}"/><rect x="8" y="-4" width="10" height="5" rx="1.5" fill="${C.navy}"/><circle cx="13" cy="9" r="5.5" fill="#fff"/><circle cx="13" cy="9" r="3" fill="${C.navy}"/></g>`;
  // norte
  s += `<g transform="translate(${cx + R * k + 60} 60)">${flecha(0, 46, 0, 0, C.navy, 10, 2.4)}${T(0, -8, 'N', { t: 20, w: 700, a: 'middle', c: C.navy })}</g>`;
  // texto
  const tx = 545;
  const lineas = [
    ['Numeración por anillos', 25, 700, C.navy], ['', 2],
    ['En cada anillo, desde la planta', 20], ['más cercana al norte y en el', 20], ['sentido del reloj:', 20],
    ['1 a 11, anillo de afuera;', 20, 700], ['12 a 21, anillo del medio;', 20, 700], ['22 a 28, centro.', 20, 700], ['', 6],
    ['Foto del núcleo: desde la planta 1,', 20, 700, C.navy], ['mirando hacia el centro.', 20],
  ];
  let y = 80;
  for (const [t, tam, w, c] of lineas) { if (t) s += T(tx, y, t, { t: tam, w: w || 400, c }); y += tam + 10; }
  s += `<circle cx="${tx + 10}" cy="${y + 12}" r="10" fill="${C.borde}" stroke="#1f4a10"/>` + T(tx + 28, y + 19, 'B, borde (20)', { t: 19 });
  s += `<circle cx="${tx + 200}" cy="${y + 12}" r="10" fill="${C.centro}" stroke="#1f4a10"/>` + T(tx + 218, y + 19, 'C, centro (8)', { t: 19 });
  return svg(980, 500, s);
}

// ---------- 2. medición de la altura ----------
function altura() {
  const base = 330, cx = 230, alto = 210;
  let s = suelo(60, base, 340);
  s += planta(cx, base, alto, [C.hoja, C.hoja, C.hoja, C.hoja, C.hojaClara, C.hojaClara], C.nueva, { hoja: 44, grosor: 5 });
  // regla
  const rx = cx + 90;
  s += `<rect x="${rx - 9}" y="${base - alto - 40}" width="18" height="${alto + 40}" fill="#f4d35e" stroke="#8a6d00" stroke-width="1.2"/>`;
  for (let i = 0; i <= alto + 30; i += 10) s += `<path d="M${rx - 9} ${base - i}h${i % 50 ? 6 : 11}" stroke="#5a4700" stroke-width="1"/>`;
  // línea de la punta
  const yp = base - alto - 20;
  s += `<path d="M${cx} ${yp}H${rx + 9}" stroke="${C.naranja}" stroke-width="1.8" stroke-dasharray="5 4"/>`;
  s += cota(rx + 32, base, rx + 32, yp, C.navy);
  s += T(rx + 44, (base + yp) / 2, 'Altura', { t: 22, w: 700, c: C.navy }) + T(rx + 44, (base + yp) / 2 + 24, 'en cm', { t: 19, c: C.gris });
  s += T(cx - 16, yp - 2, 'Ápice vivo más alto', { t: 20, w: 700, c: C.naranja, a: 'end' });
  s += T(60, base + 40, 'Desde el suelo, al pie de la planta', { t: 19, c: C.gris });
  // notas
  const tx = 560;
  const notas = [
    ['Cómo se mide', 25, 700, C.navy], ['', 2],
    ['1. Cero de la regla en el nivel', 20], ['    del suelo, en la base del tallo.', 20],
    ['2. Distancia vertical hasta el', 20], ['    ápice vivo más alto.', 20],
    ['3. Registro en cm, sin decimales.', 20], ['', 6],
    ['Se excluyen tejidos secos sobre', 20, 700], ['el ápice vivo, la estaca y el tutor.', 20, 700], ['', 6],
    ['Solo en individuos vivos.', 20, 700, C.verde],
  ];
  let y = 60;
  for (const [t, tam, w, c] of notas) { if (t) s += T(tx, y, t, { t: tam, w: w || 400, c }); y += tam + 10; }
  return svg(980, 410, s);
}

// ---------- 3. vigor ----------
function vigor() {
  const base = 300;
  const tipos = [
    { n: '1 · Bueno', d: ['Follaje abundante y verde;', 'ápice con brotación nueva'], hojas: [C.hoja, C.hoja, C.hoja, C.hoja, C.hoja, C.hojaClara, C.hojaClara, C.hojaClara], punta: C.nueva, c: '#3d8b2a' },
    { n: '2 · Regular', d: ['Clorosis parcial o follaje', 'escaso; ápice sin brotación'], hojas: [C.amarilla, null, C.hoja, C.amarilla, C.hoja, null, C.hoja, C.hoja], punta: C.hoja, c: '#c2911a' },
    { n: '3 · Malo', d: ['Clorosis o necrosis general;', 'ápice muerto'], hojas: [C.seca, null, C.seca, C.amarilla, null, C.seca, C.amarilla, null], punta: null, c: '#b5502f' },
  ];
  let s = '';
  tipos.forEach((t, i) => {
    const x0 = 30 + i * 320, cx = x0 + 150;
    s += `<rect x="${x0}" y="20" width="290" height="380" rx="14" fill="${C.fondo}" stroke="#dfe3d4"/>`;
    s += suelo(x0 + 40, base, 210);
    s += planta(cx, base, 190, t.hojas, t.punta, { hoja: 42, grosor: 5 });
    s += T(cx, 60, t.n, { t: 27, w: 700, a: 'middle', c: t.c });
    s += T(cx, 338, t.d[0], { t: 18.5, a: 'middle' }) + T(cx, 364, t.d[1], { t: 18.5, a: 'middle' });
  });
  return svg(990, 420, s);
}

// ---------- 4. clases de daño ----------
function danos() {
  const base = 250, n = 10;
  const clases = [
    { c: '0', p: 'Hasta 10 %', f: 0.0 }, { c: '1', p: '11 a 25 %', f: 0.2 }, { c: '2', p: '26 a 60 %', f: 0.5 },
    { c: '3', p: 'Más de 60 %', f: 0.8 }, { c: '4', p: 'Muerta', f: 1 },
  ];
  let s = '';
  clases.forEach((k, i) => {
    const x0 = 20 + i * 196, cx = x0 + 90;
    const afectadas = Math.round(k.f * n);
    // reparte las hojas afectadas de forma pareja
    const hojas = Array.from({ length: n }, (_, j) => (Math.floor(((j + 1) * afectadas) / n) > Math.floor((j * afectadas) / n) ? C.seca : C.hoja));
    s += `<rect x="${x0}" y="14" width="180" height="320" rx="12" fill="${C.fondo}" stroke="#dfe3d4"/>`;
    s += suelo(x0 + 20, base, 140);
    s += planta(cx, base, 160, hojas, k.c === '4' ? null : k.f >= 0.8 ? C.seca : C.nueva, { hoja: 34, grosor: 4, tallo: k.c === '4' ? '#7a5a3a' : C.tallo });
    s += T(cx, 48, `Clase ${k.c}`, { t: 26, w: 700, a: 'middle', c: C.navy });
    s += T(cx, 288, k.p, { t: 19, w: 700, a: 'middle' });
    s += T(cx, 313, k.c === '4' ? 'por esa causa' : k.c === '3' ? 'del follaje, viva' : 'del follaje', { t: 17, a: 'middle', c: C.gris });
  });
  s += `<rect x="24" y="352" width="14" height="14" fill="${C.seca}" stroke="${C.verde}"/>` + T(46, 365, 'Follaje afectado por el agente evaluado: necrosis por helada, pérdida por daño mecánico o daño por insectos y patógenos.', { t: 18 });
  return svg(1000, 380, s);
}

// ---------- 5. diámetros del núcleo ----------
function diametros() {
  const cx = 240, cy = 235, k = 22;
  let s = '';
  // copas de las 28 plantas en su posición (tresbolillo de 2,5 m), con tamaños algo distintos
  const copas = [];
  for (let j = -4; j <= 4; j++) for (let i = -4; i <= 4; i++) {
    const x = i * 2.5 + (Math.abs(j) % 2) * 1.25 + 0.5, y = j * 2.5 * Math.sqrt(3) / 2 + 0.25;
    if (x * x + y * y <= 49 + 1e-9) copas.push([cx + x * k * 1.25, cy + y * k * 0.84, (1.25 + 0.35 * Math.sin(i * 2.1 + j * 1.3)) * k]);
  }
  const x0 = Math.min(...copas.map(([x, , r]) => x - r)), x1 = Math.max(...copas.map(([x, , r]) => x + r));
  const y0 = Math.min(...copas.map(([, y, r]) => y - r)), y1 = Math.max(...copas.map(([, y, r]) => y + r));
  for (const [x, y, r] of copas) s += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="${C.hoja}" fill-opacity="0.55" stroke="${C.verde}" stroke-width="1"/>`;
  const etiqueta = (x, y, t, c) => `<rect x="${x - t.length * 5.9}" y="${y - 19}" width="${t.length * 11.8}" height="28" rx="7" fill="#fff" stroke="${c}" stroke-width="1.4"/>` + T(x, y + 2, t, { t: 19, w: 700, a: 'middle', c });
  // diámetro mayor (horizontal) y menor (vertical), de borde a borde de las copas
  // la medida más larga va de lado a lado; la menor, en cruz con ella
  const ym = cy + 0.25 * k;
  s += `<path d="M${x0} ${ym - 40}V${ym + 40}M${x1} ${ym - 40}V${ym + 40}M${cx - 50} ${y0}H${cx + 50}M${cx - 50} ${y1}H${cx + 50}" stroke="${C.gris}" stroke-width="1" stroke-dasharray="3 3"/>`;
  s += cota(x0, ym, x1, ym, C.naranja);
  s += cota(cx, y0, cx, y1, C.navy);
  s += etiqueta((x0 + cx) / 2, ym + 32, 'Diámetro mayor', C.naranja);
  s += etiqueta(cx + 4, y0 - 16, 'Diámetro menor (en cruz)', C.navy);
  const tx = 540;
  const notas = [
    ['Cómo se miden', 25, 700, C.navy], ['', 2],
    ['1. Mida con la cinta la distancia', 20], ['    más larga de borde a borde', 20], ['    de las copas: diámetro mayor.', 20],
    ['2. Mida en cruz con la primera:', 20], ['    diámetro menor.', 20],
    ['3. Anote las dos en metros,', 20], ['    con un decimal.', 20], ['', 6],
    ['El borde es el de las copas,', 20, 700], ['no el de los platos.', 20, 700],
  ];
  let y = 60;
  for (const [t, tam, w, c] of notas) { if (t) s += T(tx, y, t, { t: tam, w: w || 400, c }); y += tam + 10; }
  return svg(980, 470, s);
}

// ---------- 6. esquema de la malla sistemática sobre el marco de muestreo ----------
function malla() {
  const W = 980, H = 560;
  let s = '';
  // límite del predio
  const predio = 'M60 90 C 180 40 380 60 520 70 C 640 78 760 50 860 110 C 920 150 900 260 880 340 C 860 430 760 500 620 510 C 460 522 300 520 180 490 C 90 465 40 380 50 270 C 56 190 30 130 60 90 Z';
  s += `<path d="${predio}" fill="#f6f7f2" stroke="${C.navy}" stroke-width="3"/>`;
  // sectores sembrados (cohortes)
  const sectores = [
    { d: 'M110 120 C 220 95 330 100 420 115 L 430 300 C 330 310 210 305 105 290 Z', c: '#cfe7b0', t: 'Sector A', a: 'Siembra 1' },
    { d: 'M470 120 C 580 110 700 105 810 150 C 840 200 830 260 815 300 L 480 300 Z', c: '#e8dfa8', t: 'Sector B', a: 'Siembra 2' },
    { d: 'M200 340 C 320 330 520 335 720 345 C 700 420 600 470 460 478 C 340 482 240 470 205 440 Z', c: '#f3c9a0', t: 'Sector C', a: 'Siembra 3' },
  ];
  for (const x of sectores) s += `<path d="${x.d}" fill="${x.c}" stroke="#8a93a8" stroke-width="1.2"/>`;
  // bosque remanente y drenaje dentro de los sectores
  s += `<path d="M300 150 C 340 135 380 150 385 185 C 390 220 345 235 315 220 C 285 205 270 165 300 150 Z" fill="#2d6a1b" opacity="0.85"/>`;
  s += `<path d="M640 190 C 650 230 600 260 610 300 C 615 330 590 360 600 400" stroke="#2aa3cc" stroke-width="5" fill="none"/>`;
  s += `<path d="M90 320 C 300 318 600 322 880 318" stroke="#9a8a6a" stroke-width="7" fill="none" stroke-dasharray="1 0"/>`;
  // malla
  const paso = 90, x0 = 85, y0 = 135;
  for (let x = x0; x < W - 40; x += paso) s += `<path d="M${x} 60V${H - 30}" stroke="#8a93a8" stroke-width="1" stroke-dasharray="4 5"/>`;
  for (let y = y0; y < H - 30; y += paso) s += `<path d="M40 ${y}H${W - 40}" stroke="#8a93a8" stroke-width="1" stroke-dasharray="4 5"/>`;
  // nodos: parcela en los nodos que caen en un sector sembrado; X en bosque, vía o fuera de la siembra
  const enBosque = (x, y) => (x - 330) ** 2 / 60 ** 2 + (y - 185) ** 2 / 45 ** 2 < 1;
  const sector = (x, y) => (y > 110 && y < 295 && x > 110 && x < 425 ? 0 : y > 125 && y < 295 && x > 475 && x < 800 ? 1 : y > 345 && y < 470 && x > 215 && x < 700 ? 2 : -1);
  // el drenaje pasa por estos puntos; un nodo a menos de 30 px queda fuera del marco
  const cauce = [[640, 190], [605, 260], [610, 300], [595, 360], [600, 400]];
  const enDrenaje = (x, y) => {
    if (y < 180 || y > 410) return false;
    for (let i = 0; i < cauce.length - 1; i++) {
      const [x1, y1] = cauce[i], [x2, y2] = cauce[i + 1];
      if (y >= y1 && y <= y2) return Math.abs(x - (x1 + ((y - y1) / (y2 - y1)) * (x2 - x1))) < 30;
    }
    return Math.abs(x - 600) < 30;
  };
  for (let x = x0; x < W - 40; x += paso) for (let y = y0; y < H - 30; y += paso) {
    const k = sector(x, y);
    if (k < 0) continue;
    if (enBosque(x, y) || enDrenaje(x, y)) { s += `<path d="M${x - 9} ${y - 9}l18 18M${x + 9} ${y - 9}l-18 18" stroke="#b5502f" stroke-width="3.5" stroke-linecap="round"/>`; continue; }
    s += `<rect x="${x - 13}" y="${y - 7}" width="26" height="14" fill="${C.naranja}" stroke="#fff" stroke-width="1.5"/>`;
  }
  for (const [x, t, a] of [[200, 'Sector A', 'Siembra 1'], [690, 'Sector B', 'Siembra 2'], [470, 'Sector C', 'Siembra 3']]) {
    const y = t === 'Sector C' ? 455 : 268;
    s += T(x, y, t, { t: 18, w: 700, a: 'middle', c: C.navy, halo: true }) + T(x, y + 20, a, { t: 15, a: 'middle', c: C.gris, halo: true });
  }
  // leyenda
  const ly = H - 8;
  s += `<rect x="40" y="${ly - 14}" width="26" height="14" fill="${C.naranja}"/>` + T(74, ly - 2, 'Parcela en un nodo', { t: 15 });
  s += `<path d="M240 ${ly - 16}l14 14M254 ${ly - 16}l-14 14" stroke="#b5502f" stroke-width="3.5" stroke-linecap="round"/>` + T(262, ly - 2, 'Nodo fuera del marco', { t: 15 });
  s += `<rect x="440" y="${ly - 14}" width="22" height="14" fill="#2d6a1b"/>` + T(470, ly - 2, 'Bosque remanente', { t: 15 });
  s += `<path d="M620 ${ly - 7}h30" stroke="#9a8a6a" stroke-width="7"/>` + T(658, ly - 2, 'Vía', { t: 15 });
  s += `<path d="M710 ${ly - 7}h30" stroke="#2aa3cc" stroke-width="5"/>` + T(748, ly - 2, 'Drenaje', { t: 15 });
  s += `<path d="M830 ${ly - 7}h30" stroke="#8a93a8" stroke-dasharray="4 5"/>` + T(868, ly - 2, 'Malla', { t: 15 });
  return svg(W, H + 10, s);
}

// ---------- 7. selección de los dos núcleos a partir del nodo de la malla ----------
function seleccion() {
  const W = 980, H = 470, k = 7;               // 1 m = 7 px
  const d = 22.65 * k, fila = 19.6 * k, r = 7 * k;
  let s = '';
  const cx0 = 70, cy0 = 80;
  const nucleos = [];
  for (let j = 0; j < 3; j++) for (let i = -1; i < 6; i++) {
    const x = cx0 + i * d + (j % 2) * d / 2, y = cy0 + j * fila;
    if (x > -r && x < 640 + r) nucleos.push([x, y, j]);
  }
  // el nodo cae entre núcleos; el más cercano es el elegido; su vecino de fila se sortea
  const nodo = [cx0 + 1.05 * d + d / 2 + 30, cy0 + fila + 55];
  const dist = (p) => Math.hypot(p[0] - nodo[0], p[1] - nodo[1]);
  const elegido = nucleos.reduce((a, b) => (dist(b) < dist(a) ? b : a));
  const izq = nucleos.find((p) => p[2] === elegido[2] && Math.abs(p[0] - (elegido[0] - d)) < 1);
  const der = nucleos.find((p) => p[2] === elegido[2] && Math.abs(p[0] - (elegido[0] + d)) < 1);
  s += `<defs><clipPath id="vent"><rect x="20" y="20" width="640" height="${H - 60}"/></clipPath></defs><g clip-path="url(#vent)">`;
  s += `<rect x="20" y="20" width="640" height="${H - 60}" fill="#f6f7f2"/>`;
  for (let j = 0; j < 3; j++) s += `<path d="M20 ${cy0 + j * fila}H660" stroke="#c9b48f" stroke-dasharray="6 6"/>`;
  for (const p of nucleos) {
    const es = p === elegido, vecino = p === der, cand = p === izq;
    s += `<circle cx="${p[0]}" cy="${p[1]}" r="${r}" fill="${es || vecino ? C.hoja : cand ? '#cfe7b0' : C.suave}" stroke="${es || vecino ? C.verde : '#9bbf7a'}" stroke-width="${es || vecino ? 2.5 : 1.2}" ${cand ? 'stroke-dasharray="5 4"' : ''}/>`;
  }
  // parcela de 25 x 50 m centrada en el par elegido + vecino derecho
  const mx = (elegido[0] + der[0]) / 2, my = elegido[1];
  s += `<rect x="${mx - 25 * k}" y="${my - 12.5 * k}" width="${50 * k}" height="${25 * k}" fill="none" stroke="${C.naranja}" stroke-width="3" stroke-dasharray="9 6"/>`;
  s += `<path d="M${nodo[0] - 10} ${nodo[1] - 10}l20 20M${nodo[0] + 10} ${nodo[1] - 10}l-20 20" stroke="${C.navy}" stroke-width="4" stroke-linecap="round"/>`;
  s += `<path d="M${nodo[0]} ${nodo[1]}L${elegido[0]} ${elegido[1]}" stroke="${C.navy}" stroke-width="2" stroke-dasharray="4 4"/>`;
  s += T(nodo[0] + 14, nodo[1] + 22, 'Nodo', { t: 18, w: 700, c: C.navy, halo: true });
  s += T(elegido[0], elegido[1] + 6, '1', { t: 22, w: 700, a: 'middle', c: '#fff' });
  s += T(der[0], der[1] + 6, '2', { t: 22, w: 700, a: 'middle', c: '#fff' });
  s += T(izq[0], izq[1] + 6, '?', { t: 22, w: 700, a: 'middle', c: C.verde });
  s += '</g>';
  const tx = 690;
  const notas = [
    ['Selección de los núcleos', 22, 700, C.navy], ['', 2],
    ['1. Núcleo cuyo centro está', 19], ['    más cerca del nodo.', 19],
    ['2. Vecino de la misma fila,', 19], ['    a la izquierda o a la', 19], ['    derecha, por sorteo.', 19], ['', 6],
    ['La parcela de 25 × 50 m', 19, 700], ['se centra entre los dos', 19, 700], ['núcleos, con el lado mayor', 19, 700], ['a lo largo de la fila.', 19, 700],
  ];
  let y = 60;
  for (const [t, tam, w, c] of notas) { if (t) s += T(tx, y, t, { t: tam, w: w || 400, c }); y += tam + 10; }
  s += `<rect x="${tx}" y="${y + 6}" width="34" height="18" fill="none" stroke="${C.naranja}" stroke-width="3" stroke-dasharray="7 5"/>` + T(tx + 44, y + 21, 'Parcela', { t: 17 });
  s += `<circle cx="${tx + 17}" cy="${y + 50}" r="11" fill="#cfe7b0" stroke="#9bbf7a" stroke-dasharray="4 3"/>` + T(tx + 44, y + 56, 'Vecino no sorteado', { t: 17 });
  return svg(W, H, s);
}

const figuras = { 'seleccion-nucleos': seleccion(), 'numeracion-nucleo': numeracion(), 'medir-altura': altura(), vigor: vigor(), 'clases-dano': danos(), 'diametros-nucleo': diametros(), 'malla-muestreo': malla() };
for (const [n, s] of Object.entries(figuras)) fs.writeFileSync(path.join(salida, `${n}.svg`), s);

// PNG al doble de resolución, si Playwright está disponible (opcional)
let pw = null;
for (const ruta of [process.env.PLAYWRIGHT, '/opt/node22/lib/node_modules/playwright/index.mjs', 'playwright']) {
  if (!ruta) continue;
  try { pw = await import(ruta.startsWith('/') ? pathToFileURL(ruta).href : ruta); break; } catch { /* siguiente */ }
}
if (pw) {
  const b = await pw.chromium.launch({ executablePath: process.env.CHROMIUM || (fs.existsSync('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome') ? '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' : undefined), args: ['--no-sandbox'] });
  for (const [n, s] of Object.entries(figuras)) {
    const [, w, h] = s.match(/viewBox="0 0 (\d+) (\d+)"/).map(Number);
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    await p.setContent(`<body style="margin:0">${s}</body>`);
    await p.locator('svg').screenshot({ path: path.join(salida, `${n}.png`) });
    await p.close();
  }
  await b.close();
}
console.log(`ilustraciones: ${Object.keys(figuras).join(', ')}${pw ? ' (SVG y PNG)' : ' (solo SVG)'}`);
