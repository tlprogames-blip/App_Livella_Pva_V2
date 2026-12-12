#!/usr/bin/env node
// Donkey Level: costruisce la PWA dai sorgenti di src/.
//
//   node tools/build.mjs            scrive i 7 file in build/ (index.html, sw.js, manifest.webmanifest, 4 icone)
//   node tools/build.mjs --check    costruisce in memoria e confronta, byte per byte, con release/ (esce con 1 se qualcosa differisce)
//
// Cosa fa: prende src/template.html e vi incorpora quattro cose, così index.html funziona anche da solo e senza rete:
//   /*__FONTS__*/        i tre caratteri (Barlow 400 e 600, Barlow Condensed 700) in base64
//   <!--__ICON__-->      la piccola icona della linguetta del browser (favicon 64 px) in base64 e il collegamento all'icona di Apple
//   __BRAY_B64__         il file mp3 del raglio in base64
//   __DONKEY_B64__       l’immagine dell’asino del popup per iPhone e iPad (WebP) in base64
//   __HELP_xx_B64__      (V1.10) il fumetto delle istruzioni (WebP), italiano e inglese
//   __INCL_xx_B64__      (APK 2.2) Ciuchino da dietro e di fianco per l’inclinometro (WebP trasparenti)
//   __CONF_xx_B64__      (APK 2.2) Ciuchino dall’alto, in 2D e in 3D (8 pose a 45°), per la pagina Confort (WebP trasparenti)
//   __GEOID_B64__        (APK 2.2) griglia del geoide EGM96 a 1° per la quota sul livello del mare (assets/geoide)
//   __DRIVE_xx_y_B64__   (V1.9) le quattro schermate di sicurezza in viaggio (WebP): italiano e inglese, verticale (P) e orizzontale (L)
// Poi copia accanto a index.html: sw.js, manifest.webmanifest e le quattro icone (servono all'installazione).
// Non ci sono dipendenze: basta Node 18 o più recente.
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const src = p => join(ROOT, 'src', p);
const b64 = p => readFileSync(src(p)).toString('base64');
const face = (family, weight, file) =>
  `@font-face{font-family:"${family}";font-style:normal;font-weight:${weight};font-display:swap;src:url(data:font/woff2;base64,${b64('fonts/' + file)}) format("woff2")}`;
const css = [
  face('Barlow', 400, 'barlow-latin-400-normal.woff2'),
  face('Barlow', 600, 'barlow-latin-600-normal.woff2'),
  face('Barlow Condensed', 700, 'barlow-condensed-latin-700-normal.woff2'),
].join('\n');

const tpl = readFileSync(src('template.html'), 'utf8');
const HELP = { __HELP_IT_B64__: 'fumetto-it', __HELP_EN_B64__: 'fumetto-en',
  __HELP_IT_W1_B64__: 'fumetto-it-wide-1', __HELP_IT_W2_B64__: 'fumetto-it-wide-2', __HELP_EN_W1_B64__: 'fumetto-en-wide-1', __HELP_EN_W2_B64__: 'fumetto-en-wide-2' };   // V2.0: le strisce per l’orizzontale   // V1.10: il fumetto delle istruzioni
const INCL = { __INCL_BACK_B64__: 'ciuchino-retro', __INCL_SIDE_B64__: 'ciuchino-fianco' };   // APK 2.2: i disegni di Ciuchino dell’inclinometro
const CONF = { __CONF_TOP_B64__: 'ciuchino-alto' };
for (const a of ['000', '045', '090', '135', '180', '225', '270', '315']) CONF['__CONF_P' + a + '_B64__'] = 'ciuchino-3d-' + a;   // le 8 pose a 45° della tavola di Tiziano   // APK 2.2: Ciuchino dall’alto (2D e 3D) per la pagina Confort
const DRIVE = { __DRIVE_IT_P_B64__: 'it-verticale', __DRIVE_IT_L_B64__: 'it-orizzontale', __DRIVE_EN_P_B64__: 'en-verticale', __DRIVE_EN_L_B64__: 'en-orizzontale' };
for (const marker of ['/*__FONTS__*/', '<!--__ICON__-->', '__BRAY_B64__', '__DONKEY_B64__', ...Object.keys(DRIVE), ...Object.keys(HELP), ...Object.keys(INCL), ...Object.keys(CONF), '__GEOID_B64__', '__TYRE_B64__']) {
  if (!tpl.includes(marker)) throw new Error('segnaposto mancante in src/template.html: ' + marker);
}
const iconTags = `<link rel="icon" type="image/png" sizes="64x64" href="data:image/png;base64,${b64('assets/favicon-64.png')}">\n<link rel="apple-touch-icon" href="icon-maskable-512.png">`;
let html = tpl
  .replace('/*__FONTS__*/', () => css)
  .replace('<!--__ICON__-->', () => iconTags)
  .replace('__BRAY_B64__', () => b64('assets/raglio_originale.mp3'))
  .replace('__DONKEY_B64__', () => b64('assets/ciuchino-android.webp'));
for (const [marker, file] of Object.entries(DRIVE)) html = html.replace(marker, () => b64('assets/sicurezza/' + file + '.webp'));
for (const [marker, file] of Object.entries(INCL)) html = html.replace(marker, () => b64('assets/inclinometro/' + file + '.webp'));
for (const [marker, file] of Object.entries(CONF)) html = html.replace(marker, () => b64('assets/confort/' + file + '.webp'));
html = html.replace('__TYRE_B64__', () => b64('assets/livella/gomma.webp'));   // APK 2.4: gomma vera per la grafica «Ciuchino»
html = html.replace('__GEOID_B64__', () => b64('assets/geoide/egm96-1grado.bin'));
for (const [marker, file] of Object.entries(HELP)) html = html.replace(marker, () => b64('assets/istruzioni/' + file + '.webp'));

const out = {
  'index.html': Buffer.from(html, 'utf8'),
  'sw.js': readFileSync(src('pwa/sw.js')),
  'manifest.webmanifest': readFileSync(src('pwa/manifest.webmanifest')),
};
for (const n of ['icon-192.png', 'icon-512.png', 'icon-maskable-192.png', 'icon-maskable-512.png']) out[n] = readFileSync(src('assets/icons/' + n));

if (process.argv.includes('--check')) {
  let diff = 0;
  for (const [name, data] of Object.entries(out)) {
    const p = join(ROOT, 'release', name);
    const same = existsSync(p) && readFileSync(p).equals(data);
    if (!same) diff++;
    console.log((same ? 'OK   ' : 'DIVERSO ') + 'release/' + name + (same ? '' : '  (la build dai sorgenti non coincide con la release)'));
  }
  console.log(diff ? '\n' + diff + ' file diversi dalla release.' : '\nLa build dai sorgenti è identica, byte per byte, alla release.');
  process.exit(diff ? 1 : 0);
}

const dir = join(ROOT, 'build');
mkdirSync(dir, { recursive: true });
for (const [name, data] of Object.entries(out)) writeFileSync(join(dir, name), data);
console.log('Scritti ' + Object.keys(out).length + ' file in build/ (index.html: ' + out['index.html'].length + ' byte).');
