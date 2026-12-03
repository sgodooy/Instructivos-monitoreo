// Ejemplo de diseño de muestreo sobre los predios sembrados (KML): malla sistemática con arranque aleatorio y
// parcelas permanentes de 25 × 50 m (1.250 m²) en los nodos de la malla: el protocolo de monitoreo forestal de páramo,
// con el ancho ajustado para que quepan enteros dos núcleos contiguos de una fila.
// Uso: node generadores/diseno_parcelas.mjs <Siembras.kml> [n_parcelas=2 % del área / 1.250 m²] [semilla=2026] [azimut_lado_largo=90] [dem.hgt]
// Con un DEM SRTM de 1" (archivo .hgt, p. ej. N05W076.hgt de https://s3.amazonaws.com/elevation-tiles-prod/skadi/N05/N05W076.hgt.gz)
// cada parcela orienta su lado de 50 m sobre la curva de nivel y trae altitud, pendiente y exposición. Sin DEM, todas usan el azimut dado.
// Es un supuesto de escritorio: las coordenadas definitivas son las que se toman al marcar la parcela en campo.
// Genera diseno/parcelas-diseno.geojson (también lo lee la app experimental) y diseno/Parcelas_monitoreo_ejemplo.kml (Google Earth).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [kml, nArg, semArg, azArg, demArg] = process.argv.slice(2);
const SEMILLA = Number(semArg) || 2026, AZ = Number(azArg ?? 90);
const LARGO = 50, ANCHO = 25, INTENSIDAD = 0.02;

// ---------- leer los polígonos del KML ----------
const texto = fs.readFileSync(kml, 'utf8');
const predios = [...texto.matchAll(/<Placemark[^>]*>([\s\S]*?)<\/Placemark>/g)].map(([, pm]) => {
  const nombre = (pm.match(/<name>([\s\S]*?)<\/name>/) || [])[1]?.trim() || 'Predio';
  const coords = (pm.match(/<outerBoundaryIs>[\s\S]*?<coordinates>([\s\S]*?)<\/coordinates>/) || pm.match(/<coordinates>([\s\S]*?)<\/coordinates>/))[1]
    .trim().split(/\s+/).map((c) => c.split(',').slice(0, 2).map(Number));
  return { nombre, coords };
});

// ---------- proyección local en metros ----------
const todos = predios.flatMap((p) => p.coords);
const lon0 = todos.reduce((a, c) => a + c[0], 0) / todos.length, lat0 = todos.reduce((a, c) => a + c[1], 0) / todos.length;
const KX = 111320 * Math.cos((lat0 * Math.PI) / 180), KY = 110574;
const aXY = ([lo, la]) => [(lo - lon0) * KX, (la - lat0) * KY];
const aLL = ([x, y]) => [lon0 + x / KX, lat0 + y / KY];
for (const p of predios) {
  p.xy = p.coords.map(aXY);
  let a = 0;
  for (let i = 0; i < p.xy.length; i++) { const [x1, y1] = p.xy[i], [x2, y2] = p.xy[(i + 1) % p.xy.length]; a += x1 * y2 - x2 * y1; }
  p.areaM2 = Math.abs(a) / 2;
}
const dentro = (pt, poly) => {
  let c = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const [xi, yi] = poly[i], [xj, yj] = poly[j];
    if ((yi > pt[1]) !== (yj > pt[1]) && pt[0] < ((xj - xi) * (pt[1] - yi)) / (yj - yi) + xi) c = !c;
  }
  return c;
};
// ---------- terreno (DEM SRTM .hgt, opcional) ----------
let elev = null;
if (demArg) {
  const buf = fs.readFileSync(demArg), lado = Math.round(Math.sqrt(buf.length / 2));
  const [, ns, la, ew, lo] = path.basename(demArg).match(/([NS])(\d+)([EW])(\d+)/i);
  const latS = (ns.toUpperCase() === 'N' ? 1 : -1) * Number(la), lonW = (ew.toUpperCase() === 'E' ? 1 : -1) * Number(lo), paso = lado - 1;
  const z = (r, c) => buf.readInt16BE((r * lado + c) * 2);
  elev = ([lon, lat]) => {
    const fr = (latS + 1 - lat) * paso, fc = (lon - lonW) * paso, r = Math.floor(fr), c = Math.floor(fc), dr = fr - r, dc = fc - c;
    return z(r, c) * (1 - dr) * (1 - dc) + z(r, c + 1) * (1 - dr) * dc + z(r + 1, c) * dr * (1 - dc) + z(r + 1, c + 1) * dr * dc;
  };
}
const RUMBOS = ['N', 'NE', 'E', 'SE', 'S', 'SO', 'O', 'NO'];
// Pendiente y exposición con diferencias centrales a ±30 m; el lado largo va perpendicular a la máxima pendiente.
function terreno(xy) {
  if (!elev) return { az: AZ };
  const h = 30, e = (dx, dy) => elev(aLL([xy[0] + dx, xy[1] + dy]));
  const gx = (e(h, 0) - e(-h, 0)) / (2 * h), gy = (e(0, h) - e(0, -h)) / (2 * h);
  const pend = (Math.atan(Math.hypot(gx, gy)) * 180) / Math.PI;
  const asp = ((Math.atan2(-gx, -gy) * 180) / Math.PI + 360) % 360; // hacia donde baja el terreno
  const plano = pend < 5;
  return { alt: Math.round(e(0, 0)), pend: Math.round(pend), expo: plano ? 'plano' : RUMBOS[Math.round(asp / 45) % 8], az: plano ? AZ : Math.round((asp + 90) % 180) };
}
// ---------- vegetación densa (diseno/bosque-mascara.json, de generadores/mascara_bosque.py; opcional) ----------
const rutaMascara = path.join(raiz, 'diseno', 'bosque-mascara.json');
let densa = null;
if (fs.existsSync(rutaMascara)) {
  const m = JSON.parse(fs.readFileSync(rutaMascara, 'utf8'));
  const bits = Buffer.from(m.bits, 'base64'), n = 2 ** m.zoom;
  densa = ([lon, lat]) => {
    const r = (lat * Math.PI) / 180;
    const px = Math.floor(((lon + 180) / 360 * n - m.mercator.x0) * 256), py = Math.floor(((1 - Math.log(Math.tan(r) + 1 / Math.cos(r)) / Math.PI) / 2 * n - m.mercator.y0) * 256);
    if (px < 0 || py < 0 || px >= m.ancho || py >= m.alto) return false;
    const i = py * m.ancho + px;
    return ((bits[i >> 3] >> (7 - (i & 7))) & 1) === 1;
  };
}
// Fracción de la parcela con vegetación densa, muestreada en una rejilla de 6 × 12 puntos.
const fraccionDensa = (c, azg) => {
  if (!densa) return null;
  const az = (azg * Math.PI) / 180, ux = Math.sin(az), uy = Math.cos(az), vx = -uy, vy = ux;
  let si = 0, total = 0;
  for (let a = 0; a < 12; a++) for (let b = 0; b < 6; b++) {
    const la = ((a + 0.5) / 12 - 0.5) * LARGO, an = ((b + 0.5) / 6 - 0.5) * ANCHO;
    total++; if (densa(aLL([c[0] + la * ux + an * vx, c[1] + la * uy + an * vy]))) si++;
  }
  return si / total;
};
// rectángulo de la parcela: lado largo según el azimut (grados desde el norte, en sentido horario)
const rect = ([cx, cy], azg = AZ) => {
  const az = (azg * Math.PI) / 180, ux = Math.sin(az), uy = Math.cos(az), vx = -uy, vy = ux;
  return [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([a, b]) => [cx + (a * LARGO / 2) * ux + (b * ANCHO / 2) * vx, cy + (a * LARGO / 2) * uy + (b * ANCHO / 2) * vy]);
};
const cabe = (c, poly, azg) => { const r = rect(c, azg); return [...r, ...r.map((p, i) => { const q = r[(i + 1) % 4]; return [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]; }), c].every((p) => dentro(p, poly)); };

// ---------- malla sistemática con arranque aleatorio (reproducible) ----------
// mulberry32: generador reproducible a partir de una semilla
const generador = (semilla) => { let s = semilla >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
const azar = generador(SEMILLA);
const fx = azar(), fy = azar();
const xs = todos.map(aXY), minX = Math.min(...xs.map((p) => p[0])), maxX = Math.max(...xs.map((p) => p[0])), minY = Math.min(...xs.map((p) => p[1])), maxY = Math.max(...xs.map((p) => p[1]));
const areaTotal = predios.reduce((a, p) => a + p.areaM2, 0);
const N = Number(nArg) || Math.ceil((INTENSIDAD * areaTotal) / (LARGO * ANCHO));
function malla(d) {
  const nodos = [];
  for (let x = minX + fx * d; x <= maxX; x += d) for (let y = minY + fy * d; y <= maxY; y += d) {
    const t = terreno([x, y]);
    const predio = predios.find((p) => cabe([x, y], p.xy, t.az));
    if (predio) nodos.push({ xy: [x, y], predio: predio.nombre, ...t });
  }
  return nodos;
}
const ideal = Math.sqrt(areaTotal / N);
let d = ideal, nodos = malla(d);
for (let k = 0; k < 4000 && nodos.length !== N; k++) { d = ideal * (0.7 + k * 0.0002); nodos = malla(d); }
if (nodos.length !== N) throw new Error(`no se logró una malla con ${N} parcelas`);
nodos.sort((a, b) => a.predio.localeCompare(b.predio) || b.xy[1] - a.xy[1] || a.xy[0] - b.xy[0]);

// líneas de la malla recortadas a los predios
const lineas = [];
const tramo = (p0, dir, largo) => {
  let actual = null;
  for (let t = 0; t <= largo; t += 4) {
    const pt = [p0[0] + dir[0] * t, p0[1] + dir[1] * t];
    if (predios.some((p) => dentro(pt, p.xy))) (actual ||= []).push(pt); else if (actual) { if (actual.length > 1) lineas.push(actual); actual = null; }
  }
  if (actual && actual.length > 1) lineas.push(actual);
};
for (let x = minX + fx * d; x <= maxX; x += d) tramo([x, minY], [0, 1], maxY - minY);
for (let y = minY + fy * d; y <= maxY; y += d) tramo([minX, y], [1, 0], maxX - minX);

// ---------- salidas ----------
const r6 = (v) => Math.round(v * 1e6) / 1e6;
const ll = (p) => aLL(p).map(r6);
let parcelas = nodos.map((n, i) => ({ codigo: `P${String(i + 1).padStart(2, '0')}`, ...n }));

// ---------- descartes ----------
// diseno/parcelas-descartes.json: { "P35": "motivo" }. Un nodo que cae fuera del área a medir (bosque que ya existía,
// carretera…) se quita del diseño sin reemplazo; las demás parcelas conservan su código.
const rutaDescartes = path.join(raiz, 'diseno', 'parcelas-descartes.json');
const descartes = fs.existsSync(rutaDescartes) ? JSON.parse(fs.readFileSync(rutaDescartes, 'utf8')) : {};
for (const codigo of Object.keys(descartes)) if (!parcelas.some((p) => p.codigo === codigo)) console.warn(`descarte ${codigo}: no existe`);
const quitadas = parcelas.filter((p) => descartes[p.codigo]);
parcelas = parcelas.filter((p) => !descartes[p.codigo]);
for (const p of parcelas) p.densa = fraccionDensa(p.xy, p.az);
const geo = {
  type: 'FeatureCollection',
  properties: { generado: new Date().toISOString().slice(0, 10), parcelas: parcelas.length, nodos_malla: N, quitadas: quitadas.map((p) => ({ codigo: p.codigo, motivo: descartes[p.codigo], centro: ll(p.xy) })), tamano: `${ANCHO} × ${LARGO} m`, semilla: SEMILLA, espaciamiento_m: Math.round(d), azimut_lado_largo: elev ? 'sobre la curva de nivel (DEM SRTM 30 m)' : AZ, supuesto: 'Diseño de escritorio. Las coordenadas definitivas se toman al marcar cada parcela en campo.' },
  features: [
    ...predios.map((p) => ({ type: 'Feature', properties: { tipo: 'predio', nombre: p.nombre, area_ha: Math.round(p.areaM2 / 100) / 100 }, geometry: { type: 'Polygon', coordinates: [p.coords.map(([a, b]) => [r6(a), r6(b)])] } })),
    ...lineas.map((l) => ({ type: 'Feature', properties: { tipo: 'malla' }, geometry: { type: 'LineString', coordinates: l.map(ll) } })),
    ...parcelas.map((p) => ({ type: 'Feature', properties: { tipo: 'parcela', codigo: p.codigo, predio: p.predio, centro: ll(p.xy), azimut: p.az, ...(p.densa !== null ? { vegetacion_densa_pct: Math.round(p.densa * 100) } : {}), ...(p.alt !== undefined ? { altitud: p.alt, pendiente: p.pend, exposicion: p.expo } : {}) }, geometry: { type: 'Polygon', coordinates: [[...rect(p.xy, p.az), rect(p.xy, p.az)[0]].map(ll)] } })),
  ],
};
fs.writeFileSync(path.join(raiz, 'diseno', 'parcelas-diseno.geojson'), JSON.stringify(geo));

const esc = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const kc = (pts) => pts.map((p) => `${p[0]},${p[1]},0`).join(' ');
const out = `<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>Parcelas de monitoreo · ejemplo de diseño</name>
<description>${esc(`${parcelas.length} parcelas permanentes de ${ANCHO} × ${LARGO} m (${(LARGO * ANCHO).toLocaleString('es-CO')} m²) en una malla sistemática de ${Math.round(d)} m con arranque aleatorio (semilla ${SEMILLA})${quitadas.length ? `; se quitaron ${quitadas.map((p) => p.codigo).join(', ')} por caer fuera del área a medir` : ''}. ${elev ? 'Cada parcela orienta su lado de 50 m sobre la curva de nivel según un DEM SRTM de 30 m.' : `Lado largo orientado a ${AZ}° solo como ejemplo.`} SUPUESTO DE ESCRITORIO: en campo cada parcela se ancla a dos núcleos contiguos y se georreferencia al marcarla; esas coordenadas reemplazan a estas.`)}</description>
<Style id="predio"><LineStyle><color>ff00e5ff</color><width>3</width></LineStyle><PolyStyle><color>1a00e5ff</color></PolyStyle></Style>
<Style id="malla"><LineStyle><color>b3ffffff</color><width>1</width></LineStyle></Style>
<Style id="parcela"><LineStyle><color>ff0a8ae6</color><width>3</width></LineStyle><PolyStyle><color>800a8ae6</color></PolyStyle></Style>
<Style id="centro"><IconStyle><color>ff0a8ae6</color><scale>0.8</scale><Icon><href>http://maps.google.com/mapfiles/kml/shapes/placemark_circle.png</href></Icon></IconStyle><LabelStyle><scale>0.9</scale></LabelStyle></Style>
<Folder><name>Predios</name>${predios.map((p) => `<Placemark><name>${esc(p.nombre)}</name><description>${(p.areaM2 / 10000).toFixed(1)} ha</description><styleUrl>#predio</styleUrl><Polygon><tessellate>1</tessellate><outerBoundaryIs><LinearRing><coordinates>${kc(p.coords)}</coordinates></LinearRing></outerBoundaryIs></Polygon></Placemark>`).join('')}</Folder>
<Folder><name>Malla (${Math.round(d)} m)</name><visibility>0</visibility>${lineas.map((l) => `<Placemark><visibility>0</visibility><styleUrl>#malla</styleUrl><LineString><tessellate>1</tessellate><coordinates>${kc(l.map(ll))}</coordinates></LineString></Placemark>`).join('')}</Folder>
<Folder><name>Parcelas ${ANCHO} × ${LARGO} m</name>${parcelas.map((p) => `<Placemark><name>${p.codigo}</name><description>${esc(`${p.predio} · centro ${ll(p.xy)[1].toFixed(6)}, ${ll(p.xy)[0].toFixed(6)} · lado largo a ${p.az}°${p.densa !== null ? ` · vegetación densa estimada ${Math.round(p.densa * 100)} %` : ''}${p.alt !== undefined ? ` · ${p.alt} m s. n. m. · pendiente ${p.pend}° · exposición ${p.expo}` : ''}`)}</description><styleUrl>#parcela</styleUrl><Polygon><tessellate>1</tessellate><outerBoundaryIs><LinearRing><coordinates>${kc([...rect(p.xy, p.az), rect(p.xy, p.az)[0]].map(ll))}</coordinates></LinearRing></outerBoundaryIs></Polygon></Placemark>`).join('')}</Folder>
${quitadas.length ? `<Folder><name>Quitadas del diseño</name><visibility>0</visibility>${quitadas.map((p) => `<Placemark><visibility>0</visibility><name>${p.codigo} (quitada)</name><description>${esc(descartes[p.codigo])}</description><Point><coordinates>${ll(p.xy)[0]},${ll(p.xy)[1]},0</coordinates></Point></Placemark>`).join('')}</Folder>` : ''}
<Folder><name>Centros de parcela</name>${parcelas.map((p) => `<Placemark><name>${p.codigo}</name><description>${esc(p.predio)}</description><styleUrl>#centro</styleUrl><Point><coordinates>${ll(p.xy)[0]},${ll(p.xy)[1]},0</coordinates></Point></Placemark>`).join('')}</Folder>
</Document></kml>
`;
fs.writeFileSync(path.join(raiz, 'diseno', 'Parcelas_monitoreo_ejemplo.kml'), out);

const porPredio = {};
for (const p of parcelas) porPredio[p.predio] = (porPredio[p.predio] || 0) + 1;
console.log(predios.map((p) => `${p.nombre}: ${(p.areaM2 / 10000).toFixed(1)} ha, ${porPredio[p.nombre] || 0} parcelas`).join(' · '));
console.log(`área total ${(areaTotal / 10000).toFixed(1)} ha · malla ${Math.round(d)} m (ideal ${Math.round(ideal)} m) · ${N} nodos, ${parcelas.length} parcelas = ${(parcelas.length * LARGO * ANCHO / areaTotal * 100).toFixed(2)} % del área · líneas ${lineas.length}`);
if (densa) {
  // área sin vegetación densa dentro de los predios, con puntos cada 10 m
  let abierta = 0, todo = 0;
  for (let x = minX; x <= maxX; x += 10) for (let y = minY; y <= maxY; y += 10) {
    if (!predios.some((p) => dentro([x, y], p.xy))) continue;
    todo++; if (!densa(aLL([x, y]))) abierta++;
  }
  const ha = (abierta * 100) / 10000;
  console.log(`área sin vegetación densa ≈ ${ha.toFixed(1)} ha (${Math.round((abierta / todo) * 100)} % de los predios) · ${parcelas.length} parcelas = ${((parcelas.length * LARGO * ANCHO) / (ha * 10000) * 100).toFixed(2)} % de esa área`);
}
console.log(`con más de 20 % de vegetación densa (revisar): ${parcelas.filter((p) => p.densa > 0.2).map((p) => `${p.codigo} ${Math.round(p.densa * 100)} %`).join(', ') || 'ninguna'}`);
for (const p of quitadas) console.log(`quitada ${p.codigo}: ${descartes[p.codigo]}`);
console.log(parcelas.map((p) => `${p.codigo} ${p.predio} ${ll(p.xy)[1].toFixed(5)},${ll(p.xy)[0].toFixed(5)} az ${p.az}° ${p.alt ?? ''} m ${p.pend ?? ''}° ${p.expo ?? ''}`).join('\n'));
