#!/usr/bin/env node
// Controlla che i file congelati della versione 1.7.1 non siano stati modificati: ricalcola gli SHA-256 e li confronta con SHA256SUMS.txt.
//   node tools/verify-release.mjs
// Controlla anche che DonkeyLevel_V1.7.1.html (il file ufficiale) sia identico a release/index.html.
// Le versioni precedenti (archivio/DonkeyLevel_V1.0.html, _V1.1.html, _V1.2.html, _V1.3.html, _V1.3.1.html, _V1.3.2.html, _V1.3.3.html, _V1.4.html, _V1.5.html, _V1.6.html e _V1.7.html) sono nell'elenco: devono restare intatte.
import { readFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const sha = p => createHash('sha256').update(readFileSync(p)).digest('hex');
let bad = 0, n = 0;
for (const line of readFileSync(join(ROOT, 'SHA256SUMS.txt'), 'utf8').split(/\r?\n/)) {
  if (!line.trim() || line.startsWith('#')) continue;
  const m = /^([0-9a-f]{64}) [ *](.+)$/.exec(line);
  if (!m) { console.log('Riga non valida: ' + line); bad++; continue; }
  const p = join(ROOT, m[2]);
  n++;
  if (!existsSync(p)) { console.log('MANCA     ' + m[2]); bad++; }
  else if (sha(p) !== m[1]) { console.log('MODIFICATO ' + m[2]); bad++; }
  else console.log('OK        ' + m[2]);
}
const same = existsSync(join(ROOT, 'DonkeyLevel_V1.7.1.html')) && sha(join(ROOT, 'DonkeyLevel_V1.7.1.html')) === sha(join(ROOT, 'release/index.html'));
console.log((same ? 'OK        ' : 'DIVERSI   ') + 'DonkeyLevel_V1.7.1.html e release/index.html');
if (!same) bad++;
console.log(bad ? '\nATTENZIONE: ' + bad + ' problemi: la release non coincide più con la versione 1.7.1 congelata.' : '\nTutti i ' + n + ' file congelati coincidono con la versione 1.7.1.');
process.exit(bad ? 1 : 0);
