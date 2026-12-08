// V1.8: piano «da cruscotto». Il telefono sta in piedi o inclinato (per esempio sul supporto del cruscotto),
// con lo schermo verso il posto di guida: il piano memorizzato deve dare beccheggio e rollio giusti a qualunque angolo.
// Sono prove di calcolo con telefoni e camper simulati: nessun telefono vero.
import { readFileSync } from 'node:fs';

const html = readFileSync(new URL('../release/index.html', import.meta.url), 'utf8');
const m = html.match(/\/\/ ==== CORE START ====([\s\S]*?)\/\/ ==== CORE END ====/);
if (!m) throw new Error('blocco CORE non trovato');
const { DEG, norm3, matVec, transpose, chassisUp, tiltAngles, dashMatrix, sanitizeDash, DASH_MAX_Z } =
  new Function(m[1] + '; return {DEG,norm3,matVec,transpose,chassisUp,tiltAngles,dashMatrix,sanitizeDash,DASH_MAX_Z};')();

let fails = 0;
const ok = (name, cond, extra = '') => { if (!cond) fails++; console.log((cond ? 'OK   ' : 'FAIL ') + name + (extra ? '  ' + extra : '')); };
const mul = (A, B) => A.map(r => [0, 1, 2].map(j => r[0] * B[0][j] + r[1] * B[1][j] + r[2] * B[2][j]));
const Rx = a => [[1, 0, 0], [0, Math.cos(a), -Math.sin(a)], [0, Math.sin(a), Math.cos(a)]];
const Ry = a => [[Math.cos(a), 0, Math.sin(a)], [0, 1, 0], [-Math.sin(a), 0, Math.cos(a)]];
const Rz = a => [[Math.cos(a), -Math.sin(a), 0], [Math.sin(a), Math.cos(a), 0], [0, 0, 1]];
// Camper: X avanti, Y sinistra, Z su. Colonne = assi del telefono (x destra, y parte alta, z fuori dallo schermo) nel camper.
const FLAT = {
  front: [[0, 1, 0], [-1, 0, 0], [0, 0, 1]],   // parte alta verso la cabina
  left: [[1, 0, 0], [0, 1, 0], [0, 0, 1]],     // parte alta verso sinistra (orizzontale)
  right: [[-1, 0, 0], [0, -1, 0], [0, 0, 1]],  // parte alta verso destra (orizzontale)
};
// Telefono sul cruscotto: dal telefono piatto si alza la parte verso la cabina di «tilt» gradi (lo schermo guarda il posto di guida),
// poi il supporto può essere inclinato di lato (bank, attorno all'asse avanti) e girato (yaw, attorno al verticale).
const mount = (flat, tilt, bank = 0, yaw = 0) => mul(Rz(yaw * DEG), mul(Rx(bank * DEG), mul(Ry(-tilt * DEG), FLAT[flat])));
// "Su" nel camper inclinato di pitch (muso su) e roll (sinistra su).
const upIn = (p, r) => norm3([Math.tan(p * DEG), Math.tan(r * DEG), 1]);
const read = (P, u) => matVec(transpose(P), u);   // misura del telefono: "su" nel riferimento del telefono

// 1. Telefono piatto o capovolto: nessun piano da cruscotto (resta il piano di sempre).
ok('telefono piatto: niente piano da cruscotto', dashMatrix([0, 0, 1]) === null);
ok('telefono piatto inclinato di 20°: niente piano da cruscotto', dashMatrix([Math.sin(20 * DEG), 0, Math.cos(20 * DEG)]) === null);
ok('telefono a faccia in giù: niente piano da cruscotto', dashMatrix([0, 0.1, -1]) === null);
ok('telefono inclinato di 30°: piano da cruscotto', dashMatrix([0, Math.sin(30 * DEG), Math.cos(30 * DEG)]) !== null);
ok('soglia: |z| < ' + DASH_MAX_Z, DASH_MAX_Z === 0.9);

// 2. Montaggi diversi, camper inclinato in tanti modi: angoli giusti a meno di 0,01°.
const CASES = [];
for (const flat of ['front', 'left', 'right']) for (const tilt of [30, 45, 60, 75, 85, 90, 100]) CASES.push([flat, tilt, 0]);
for (const bank of [-8, 5, 12]) CASES.push(['front', 80, bank]);
const TILTS = [[0, 0], [3, 0], [-3, 0], [0, 3], [0, -3], [2, -1.5], [-4, 4], [8, 6], [-10, -7]];
for (const [flat, tilt, bank] of CASES) {
  const P = mount(flat, tilt, bank);
  const M = dashMatrix(read(P, [0, 0, 1]));
  let worst = 0;
  for (const [p, r] of TILTS) {
    const u = upIn(p, r), a = tiltAngles(chassisUp(read(P, u), flat, { ref: [0, 0, 1], dash: M })), b = tiltAngles(u);
    worst = Math.max(worst, Math.abs(a.pitch - b.pitch), Math.abs(a.roll - b.roll));
  }
  const yawFromBank = bank ? Math.atan(Math.cos(tilt * DEG) * Math.sin(bank * DEG) / Math.sin(tilt * DEG)) : 0;
  // con il supporto inclinato di lato lo schermo non guarda più dritto all'indietro: un piccolo errore che si somma, calcolato qui sotto
  const lim = bank ? 12 * Math.sin(Math.abs(yawFromBank)) + 0.01 : 0.01;
  ok('telefono ' + flat + ' alzato di ' + tilt + '°' + (bank ? ', supporto inclinato di lato di ' + bank + '°' : '') + ': angoli giusti', M && worst <= lim, 'scarto massimo ' + worst.toFixed(4) + '°');
}

// 3. Il piano memorizzato a camper non in piano dà zero proprio lì (come il piano di sempre).
{
  const P = mount('front', 82), u0 = upIn(1.5, -0.8);
  const M = dashMatrix(read(P, u0));
  const a = tiltAngles(chassisUp(read(P, u0), 'front', { ref: [0, 0, 1], dash: M }));
  ok('nel punto in cui si memorizza il piano la livella dice zero', Math.abs(a.pitch) < 1e-9 && Math.abs(a.roll) < 1e-9);
}

// 4. «Parte alta verso» non conta con un piano da cruscotto (si legge lo stesso in verticale e in orizzontale).
{
  const P = mount('front', 85), M = dashMatrix(read(P, [0, 0, 1])), g = read(P, upIn(3, -2));
  const a = tiltAngles(chassisUp(g, 'front', { dash: M })), b = tiltAngles(chassisUp(g, 'right', { dash: M }));
  ok('«Parte alta verso» non cambia la lettura', Math.abs(a.pitch - b.pitch) < 1e-12 && Math.abs(a.roll - b.roll) < 1e-12);
}

// 5. Supporto girato verso il centro: il limite che va detto all'utente (parte del beccheggio finisce nel rollio).
{
  const P = mount('front', 85, 0, 20), M = dashMatrix(read(P, [0, 0, 1]));
  const a = tiltAngles(chassisUp(read(P, upIn(3, 0)), 'front', { dash: M }));
  ok('supporto girato di 20°: 3° di beccheggio danno circa 1° di rollio (limite noto)', Math.abs(Math.abs(a.roll) - 3 * Math.sin(20 * DEG)) < 0.05, 'beccheggio ' + a.pitch.toFixed(2) + '°, rollio ' + a.roll.toFixed(2) + '°');
}

// 6. Sensore esterno: il piano da cruscotto non si applica mai (la matrice è del telefono).
{
  const ext = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
  const u = chassisUp([0, 0, 1], ext, { ref: [0, 0, 1], dash: [[0, 0, -1], [-1, 0, 0], [0, 1, 0]] });
  ok('con un sensore esterno la matrice del cruscotto è ignorata', Math.abs(u[2] - 1) < 1e-12);
}

// 7. Copia di sicurezza: solo rotazioni vere.
{
  const M = dashMatrix(read(mount('front', 80), [0, 0, 1]));
  ok('una matrice salvata torna uguale', JSON.stringify(sanitizeDash(JSON.parse(JSON.stringify(M)))) === JSON.stringify(M));
  ok('rifiutata: non è una tabella 3×3', sanitizeDash([[1, 0, 0], [0, 1, 0]]) === null && sanitizeDash('x') === null && sanitizeDash(null) === null);
  ok('rifiutata: numeri non validi', sanitizeDash([[1, 0, 0], [0, 1, 0], [0, 0, 'a']]) === null);
  ok('rifiutata: righe non perpendicolari', sanitizeDash([[1, 0, 0], [1, 0, 0], [0, 0, 1]]) === null);
  ok('rifiutata: specchiata', sanitizeDash([[1, 0, 0], [0, 1, 0], [0, 0, -1]]) === null);
}

process.exit(fails ? 1 : 0);
