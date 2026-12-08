// Controlla che i 7 file serviti da GitHub Pages (nella radice della repo, da cui il telefono
// installa e aggiorna l'app) siano identici, byte per byte, a quelli di release/.
//   node tools/check-pages.mjs
import { readFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const FILES = ['index.html', 'sw.js', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'icon-maskable-192.png', 'icon-maskable-512.png'];
const sha = p => createHash('sha256').update(readFileSync(p)).digest('hex');
let bad = 0;
for (const f of FILES) {
  const a = join(ROOT, f), b = join(ROOT, 'release', f);
  const ok = existsSync(a) && existsSync(b) && sha(a) === sha(b);
  if (!ok) bad++;
  console.log((ok ? 'OK        ' : 'DIVERSI   ') + f + ' (radice) e release/' + f);
}
console.log(bad ? '\nATTENZIONE: ' + bad + ' file pubblicati non coincidono con release/.' : '\nI 7 file pubblicati su GitHub Pages coincidono con release/.');
process.exit(bad ? 1 : 0);
