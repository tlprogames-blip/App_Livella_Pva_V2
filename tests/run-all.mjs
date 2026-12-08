#!/usr/bin/env node
// Lancia tutti i test dei calcoli (senza browser) e stampa un riepilogo. Esce con 1 se qualcosa fallisce.
//   node tests/run-all.mjs            riepilogo
//   node tests/run-all.mjs -v         mostra anche ogni controllo
// Ogni test legge l'app da release/index.html (la versione 1.4): per provare una versione nuova,
// ricostruiscila (node tools/build.mjs) e copia il risultato dove vuoi provarla, oppure cambia il percorso nei test.
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const verbose = process.argv.includes('-v');
const SUITES = [
  ['test-core.mjs', 'Calcoli: assi, piano memorizzato, angoli, ruote e cunei, arrotondamento, modelli, 2 e 3 cunei, un cuneo solo, a ciclo chiuso, cunei per entrare nella tolleranza e suggerimento «per stare ancora meglio»'],
  ['test-ext.mjs', 'Sensori esterni: montaggio degli assi, lettura testo, WitMotion e personalizzato, codici Bluetooth'],
  ['test-bray.mjs', 'Raglio: i 4 secondi di bolla verde, il riarmo, le pause'],
  ['test-pwa.mjs', 'Installazione: lettura del manifest e diagnosi dei problemi'],
  ['test-neon.mjs', 'Neon: arancione o rosso in base al bisogno per entrare nella tolleranza e ai cunei scelti + 15 cm, isteresi, spento in piano'],
  ['test-i18n.mjs', 'Lingue: ogni testo ha la traduzione inglese, nessuna voce inutile, segnaposto uguali'],
  ['test-platform.mjs', 'iPhone e iPad: il riconoscimento per il popup dell’asino (Android mai, iPad anche quando si presenta come un Mac)'],
  ['test-settings.mjs', 'Impostazioni: tolleranza predefinita 0,7°, passaggio dal vecchio 0,6°, telefono a destra o a sinistra, ritorno alla cabina'],
  ['test-dash.mjs', 'Piano da cruscotto (V1.8): telefono in piedi o inclinato, in verticale o in orizzontale, supporto storto, copia di sicurezza'],
  ['test-drive.mjs', 'In viaggio e motore acceso (V1.9, tempi della V1.10): vibrazione, «filtro motori vintage» a blocchi, icona senza lampeggi, velocità dal GPS, blocco oltre 10 km/h e ritorno sotto 8'],
  ['test-terrain.mjs', 'Terreno (V1.7): tabella 0,5°–2°, lettura delle risposte Mapbox, «?» se inattese, token, fermo o in moto, una richiesta ogni 15 secondi (simulazioni di 10–20 minuti)'],
];
let total = 0, failed = 0, suitesFailed = 0;
for (const [file, what] of SUITES) {
  const r = spawnSync(process.execPath, [join(here, file)], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
  const lines = (r.stdout || '').split('\n');
  const ok = lines.filter(l => l.startsWith('OK')).length, ko = lines.filter(l => l.startsWith('FAIL')).length;
  total += ok + ko; failed += ko;
  const pass = r.status === 0 && ko === 0 && ok > 0;
  if (!pass) suitesFailed++;
  console.log((pass ? 'OK    ' : 'FALLITO ') + file.padEnd(15) + String(ok).padStart(4) + ' controlli superati' + (ko ? ', ' + ko + ' FALLITI' : '') + '  — ' + what);
  if (verbose || !pass) lines.filter(l => verbose || l.startsWith('FAIL')).forEach(l => l && console.log('      ' + l));
  if (r.status !== 0 && !ko) console.log('      uscita ' + r.status + ' ' + (r.stderr || '').split('\n').slice(0, 5).join('\n      '));
}
console.log('\n' + (suitesFailed ? 'FALLITI: ' + failed + ' controlli su ' + total + ' (' + suitesFailed + ' file di test).' : 'Tutti i ' + total + ' controlli superati.'));
process.exit(suitesFailed ? 1 : 0);
