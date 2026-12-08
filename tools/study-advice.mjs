#!/usr/bin/env node
// Studio statistico dei consigli sui cunei, su terreni casuali SIMULATI (non su camper veri).
//
//   node tools/study-advice.mjs
//
// Per ogni configurazione di cunei genera terreni casuali (altezza del terreno sotto ogni ruota fra ±3, ±6 e ±10 cm, con un generatore
// di numeri casuali a seme fisso, lo stesso per ogni configurazione: ogni volta escono gli stessi risultati), chiede il consiglio a computeLifts() di release/index.html e lo
// giudica con un modello fisico indipendente (il camper segue il piano ai minimi quadrati delle quattro ruote).
// Colonne: fuori tol.% = camper che resta oltre la tolleranza dopo i cunei · corto% = rialzo che manca più del 10% della tolleranza
// (in direzione del terreno di partenza) · err medio = inclinazione che resta, in tolleranze · cambi = quante volte il consiglio cambia
// per un rumore di ±0,03° sulle letture (con la «memoria» del consiglio precedente, come nell'app).
// Non serve per costruire o eseguire l'app: documenta la scelta dell'arrotondamento (vedi PROJECT_STATE.md, «Problemi noti»).
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const html = readFileSync(join(ROOT, 'release', 'index.html'), 'utf8');
const m = html.match(/\/\/ ==== CORE START ====([\s\S]*?)\/\/ ==== CORE END ====/);
if (!m) throw new Error('blocco CORE non trovato');
const { DEG, computeLifts, WEDGE_PRESETS } = new Function(m[1] + '; return { DEG, computeLifts, WEDGE_PRESETS };')();

// ===== Modello fisico indipendente dal calcolo dei cunei =====
const WB = 330, TR = 170;
const K = ['FL', 'FR', 'RL', 'RR'];
const POS = { FL: [-TR / 2, WB / 2], FR: [TR / 2, WB / 2], RL: [-TR / 2, -WB / 2], RR: [TR / 2, -WB / 2] };   // [x verso destra, y verso avanti], cm
const det3 = M => M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0]) + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]);
function fitPlane(z) {   // z = a·x + b·y + c, minimi quadrati, sistema 3×3 con Cramer
  const A = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], B = [0, 0, 0];
  for (const k of K) {
    const v = [POS[k][0], POS[k][1], 1];
    for (let i = 0; i < 3; i++) { for (let j = 0; j < 3; j++) A[i][j] += v[i] * v[j]; B[i] += v[i] * z[k]; }
  }
  const D = det3(A);
  const col = j => det3(A.map((row, i) => row.map((v, c) => (c === j ? B[i] : v)))) / D;
  return { a: col(0), b: col(1), c: col(2) };
}
const bodyTilt = z => { const f = fitPlane(z); return { P: f.b * WB, R: -f.a * TR }; };   // P > 0: muso su · R > 0: sinistra su (cm)
const upFrom = ({ P, R }) => [P / WB, R / TR, Math.sqrt(1 - (P / WB) ** 2 - (R / TR) ** 2)];
const addLifts = (z, lifts) => Object.fromEntries(K.map(k => [k, z[k] + lifts[k].cm]));
function outcome(z0, lifts, tol) {
  const t0 = bodyTilt(z0), t1 = bodyTilt(addLifts(z0, lifts));
  const tr = TR * Math.sin(tol * DEG), tp = WB * Math.sin(tol * DEG), sinTol = Math.sin(tol * DEG);
  const Rn = Math.abs(t0.R) / TR > sinTol, Pn = Math.abs(t0.P) / WB > sinTol;   // assi oltre la tolleranza (gli altri non si correggono)
  const err = Math.max(Math.abs(t1.R) / tr, Math.abs(t1.P) / tp);
  const short = Math.max(0, Rn ? Math.sign(t0.R) * t1.R / tr : 0, Pn ? Math.sign(t0.P) * t1.P / tp : 0);
  return { err, short };
}

const common = { wheelbase: WB, track: TR };
const cfgs = [
  ['manuale 2,5/10 tol 0,6', { ...common, step: 2.5, maxLift: 10, tol: 0.6 }],
  ['manuale 3/9 tol 0,4', { ...common, step: 3, maxLift: 9, tol: 0.4 }],
  ['manuale 5/15 tol 0,5', { ...common, step: 5, maxLift: 15, tol: 0.5 }],
  ['rampa continua 12 tol 0,5', { ...common, step: 0, maxLift: 12, tol: 0.5 }],
  ...WEDGE_PRESETS.map(p => [p.name, { ...common, step: 2.5, maxLift: 10, tol: 0.6, preset: p.id }]),
  // V1.3: la tolleranza predefinita è 0,7° (era 0,6°): le stesse prove con il nuovo valore (ogni riga riparte dallo stesso seme, le altre righe non cambiano)
  ['manuale 2,5/10 tol 0,7', { ...common, step: 2.5, maxLift: 10, tol: 0.7 }],
  ...WEDGE_PRESETS.map(p => [p.name + ' (tol 0,7)', { ...common, step: 2.5, maxLift: 10, tol: 0.7, preset: p.id }]),
];
let x = 2024; const rng = () => (x = (x * 1664525 + 1013904223) % 4294967296) / 4294967296;
const pad = (s, n) => String(s).padEnd(n);
console.log(pad('configurazione', 28), pad('casi', 6), pad('fuori tol.%', 12), pad('corto%', 8), pad('err medio', 10), pad('cunei medi', 11), 'cambi per rumore');
for (const [name, cfg0] of cfgs) {
  x = 2024;   // ogni configurazione riparte dallo stesso seme: aggiungere un modello alla lista non cambia le righe degli altri
  let n = 0, out = 0, sh = 0, errSum = 0, nw = 0;
  for (const wedges of [2, 3]) {
    const cfg = { ...cfg0, wedges };
    for (let i = 0; i < 1200; i++) {
      const a = [3, 6, 10][i % 3];
      const z0 = Object.fromEntries(K.map(k => [k, (rng() * 2 - 1) * a])), t0 = bodyTilt(z0);
      const r = computeLifts(upFrom(t0), cfg);
      if (r.level || K.some(k => r.lifts[k].over) || r.fit === null) continue;   // in piano, oltre i cunei: non si giudicano
      const o = outcome(z0, r.lifts, cfg.tol);
      n++; if (o.err > 1 + 1e-9) out++; if (o.short > 0.1) sh++; errSum += o.err; nw += r.needed;
    }
  }
  // rumore: 60 terreni, 40 letture ciascuno con ±0,03° sulle due inclinazioni, con la memoria del consiglio precedente
  let flips = 0, reads = 0;
  for (let q = 0; q < 60; q++) {
    const z0 = Object.fromEntries(K.map(k => [k, (rng() * 2 - 1) * 6])), t0 = bodyTilt(z0);
    let prev = null, last = null;
    for (let s = 0; s < 40; s++) {
      const P = t0.P + (rng() * 2 - 1) * WB * Math.sin(0.03 * DEG), R = t0.R + (rng() * 2 - 1) * TR * Math.sin(0.03 * DEG);
      const r = computeLifts(upFrom({ P, R }), { ...cfg0, wedges: 3 }, prev);
      const sig = K.map(k => r.lifts[k].cm).join('/'); prev = r.lifts;
      if (last !== null && sig !== last) flips++; last = sig; reads++;
    }
  }
  console.log(pad(name, 28), pad(n, 6), pad((100 * out / n).toFixed(1), 12), pad((100 * sh / n).toFixed(1), 8), pad((errSum / n).toFixed(2), 10), pad((nw / n).toFixed(2), 11), flips + ' su ' + reads + ' letture');
}
