import { readFileSync } from 'node:fs';

const html = readFileSync(new URL('../release/index.html', import.meta.url), 'utf8');
const m = html.match(/\/\/ ==== CORE START ====([\s\S]*?)\/\/ ==== CORE END ====/);
if (!m) throw new Error('blocco CORE non trovato');
const core = new Function(m[1] + '; return {DEG,G0,ORIENTS,clamp,norm3,matVec,transpose,deviceToVehicle,vehicleToDevice,alignToZ,chassisUp,tiltAngles,computeLifts,WEDGE_PRESETS,presetById,wedgeLevels,wedgeTop,liftFor,roundUp1,windowStats,SIM_SURFACE,simDeviceVector,EDGE_IN,IDEAL_TOL,idealPlan};')();
const { DEG, G0, ORIENTS, norm3, matVec, deviceToVehicle, vehicleToDevice, alignToZ, chassisUp, tiltAngles, computeLifts, WEDGE_PRESETS, presetById, wedgeLevels, wedgeTop, liftFor, roundUp1, windowStats, SIM_SURFACE, simDeviceVector, EDGE_IN, IDEAL_TOL, idealPlan } = core;

let fails = 0;
const ok = (name, cond, extra = '') => { if (!cond) fails++; console.log((cond ? 'OK   ' : 'FAIL ') + name + (extra ? '  ' + extra : '')); };
const near = (a, b, tol) => Math.abs(a - b) <= tol;

// 1. Rotazione di allineamento: R * ref = z, ortogonale
{
  const refs = [[0.0122, -0.007, 1], [0.1, 0.05, 1], [-0.08, 0.12, 1], [0, 0, 1]];
  let good = true;
  for (const r of refs) {
    const R = alignToZ(r), n = norm3(r), v = matVec(R, n);
    if (!(near(v[0], 0, 1e-12) && near(v[1], 0, 1e-12) && near(v[2], 1, 1e-12))) good = false;
    // R ortogonale: righe di norma 1
    for (const row of R) if (!near(Math.hypot(...row), 1, 1e-12)) good = false;
  }
  ok('alignToZ porta ref su z ed è ortogonale', good);
}

// 2. Mappatura telefono -> camper (casi fisici) a 5°
{
  const s = Math.sin(5 * DEG), c = Math.cos(5 * DEG);
  // muso su 5°
  const noseUp = {
    front: [0, s, c],   // parte alta verso la cabina: si alza
    rear: [0, -s, c],   // parte alta verso il retro: si abbassa
    right: [-s, 0, c],  // lato destro del telefono verso il retro: si abbassa
    left: [s, 0, c],    // lato destro del telefono verso la cabina: si alza
  };
  for (const o of ORIENTS) {
    const v = deviceToVehicle(noseUp[o], o);
    ok('muso su 5° con telefono "' + o + '"', near(v[0], s, 1e-12) && near(v[1], 0, 1e-12), 'X=' + v[0].toFixed(4));
  }
  // sinistra su 5°
  const leftUp = {
    front: [-s, 0, c],  // lato destro del telefono si abbassa
    rear: [s, 0, c],    // lato destro del telefono (verso sinistra camper) si alza
    right: [0, -s, c],  // parte alta (verso destra camper) si abbassa
    left: [0, s, c],    // parte alta (verso sinistra camper) si alza
  };
  for (const o of ORIENTS) {
    const v = deviceToVehicle(leftUp[o], o);
    ok('sinistra su 5° con telefono "' + o + '"', near(v[1], s, 1e-12) && near(v[0], 0, 1e-12), 'Y=' + v[1].toFixed(4));
  }
  // inversa
  let inv = true;
  for (const o of ORIENTS) {
    const g = norm3([0.03, -0.05, 1]);
    const back = deviceToVehicle(vehicleToDevice(g, o), o);
    if (back.some((x, i) => !near(x, g[i], 1e-12))) inv = false;
  }
  ok('vehicleToDevice è l’inverso di deviceToVehicle', inv);
}

// 3. Pipeline completa con piano memorizzato: recupera gli angoli impostati, in ogni orientamento
{
  let worst = 0;
  for (const calO of ORIENTS) for (const useO of ORIENTS) {
    const gCal = simDeviceVector(0, 0, calO);
    const plane = { ref: norm3(deviceToVehicle(gCal, calO)) };
    for (const [p, r] of [[2, -1], [-3.5, 4], [0.7, 0.3], [6, 6], [-6, -6]]) {
      const gd = simDeviceVector(p, r, useO);
      const t = tiltAngles(chassisUp(gd, useO, plane));
      worst = Math.max(worst, Math.abs(t.pitch - p), Math.abs(t.roll - r));
    }
  }
  ok('angoli recuperati entro 0,001° (tutte le combinazioni di orientamento)', worst < 1e-3, 'peggiore ' + worst.toExponential(2) + '°');
}

// 4. Senza piano il sensore vede lo sfasamento del piano d'appoggio
{
  const t = tiltAngles(chassisUp(simDeviceVector(0, 0, 'front'), 'front', null));
  ok('senza piano: sfasamento visibile (~0,7° / ~0,4°)', near(t.pitch, 0.70, 0.05) && near(t.roll, -0.40, 0.05), t.pitch.toFixed(2) + '° / ' + t.roll.toFixed(2) + '°');
}


// ===== Modello fisico indipendente dal calcolo dei cunei =====
// Quattro ruote su un terreno: il camper appoggia sulle sospensioni e segue il piano che meglio approssima le altezze sotto le quattro ruote
// (minimi quadrati, sistema 3×3 risolto con Cramer). Qui non c’è nessuna delle formule di computeLifts: serve a controllare i suoi consigli da fuori.
const WB = 330, TR = 170;
const K = ['FL', 'FR', 'RL', 'RR'];
const POS = { FL: [-TR / 2, WB / 2], FR: [TR / 2, WB / 2], RL: [-TR / 2, -WB / 2], RR: [TR / 2, -WB / 2] };   // [x verso destra, y verso avanti], cm
const det3 = m => m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
function fitPlane(z) {   // z = a·x + b·y + c
  const A = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], B = [0, 0, 0];
  for (const k of K) {
    const v = [POS[k][0], POS[k][1], 1];
    for (let i = 0; i < 3; i++) { for (let j = 0; j < 3; j++) A[i][j] += v[i] * v[j]; B[i] += v[i] * z[k]; }
  }
  const D = det3(A);
  const col = j => det3(A.map((row, i) => row.map((v, c) => (c === j ? B[i] : v)))) / D;
  return { a: col(0), b: col(1), c: col(2) };
}
const bodyTilt = z => { const f = fitPlane(z); return { P: f.b * WB, R: -f.a * TR }; };   // P > 0: muso su · R > 0: sinistra su (cm sul passo / sulla carreggiata)
const terrainFor = (P, R) => ({ FL: (P + R) / 2, FR: (P - R) / 2, RL: (-P + R) / 2, RR: (-P - R) / 2 });
const upFrom = ({ P, R }) => [P / WB, R / TR, Math.sqrt(1 - (P / WB) ** 2 - (R / TR) ** 2)];
const addLifts = (z, lifts) => Object.fromEntries(K.map(k => [k, z[k] + (typeof lifts[k] === 'number' ? lifts[k] : lifts[k].cm)]));
const tolCm = tol => ({ tr: TR * Math.sin(tol * DEG), tp: WB * Math.sin(tol * DEG) });
// Il Fiamma Level Up Premium ha il primo gradino a 7 cm: metà (3,5 cm) supera di poco la tolleranza del beccheggio a 0,6° con passo 330 (3,456 cm),
// e in rari casi i cunei passano da davanti a dietro senza che il camper risulti mai in piano (limite noto, PROJECT_STATE §10, n. 16).
// Le prove sul modello fisico lo provano a 0,7° (il primo valore del cursore delle impostazioni sopra 0,6°, che va a passi di 0,1°);
// i casi a 0,6° e vicini hanno una prova a sé, in fondo alla sezione 17.
const testTol = id => (id === 'fiamma-level-up-premium' ? 0.7 : 0.6);
// quanto resta (in tolleranze) e quanto manca ancora nella direzione di partenza, dopo aver messo i cunei
function outcome(z0, lifts, tol) {
  const t0 = bodyTilt(z0), t1 = bodyTilt(addLifts(z0, lifts)), { tr, tp } = tolCm(tol);
  const sinTol = Math.sin(tol * DEG);
  const Rn = Math.abs(t0.R) / TR > sinTol, Pn = Math.abs(t0.P) / WB > sinTol;   // assi oltre la tolleranza (gli altri non si correggono)
  const err = Math.max(Math.abs(t1.R) / tr, Math.abs(t1.P) / tp);
  const short = Math.max(0, Rn ? Math.sign(t0.R) * t1.R / tr : 0, Pn ? Math.sign(t0.P) * t1.P / tp : 0);
  return { err, short, t0, t1 };
}
const W_SHORT = 2, W_WEDGE = 0.3, W_OUT = 2, OUT_TIER = 100, MARGIN = 0.6, W_MARG = 1;   // la regola di scelta, scritta qui da capo
// Riferimento: prova a mano TUTTE le combinazioni di gradini (al massimo «wedges» cunei, il più alto sulla ruota più bassa) e le misura col modello fisico.
function refBest(z0, cfg, wedges, t0) {
  const lv = wedgeLevels(cfg), { tr, tp } = tolCm(cfg.tol);
  const end = t0.P >= 0 ? 'R' : 'F', side = t0.R >= 0 ? 'R' : 'L';
  const Ck = end + side, Sk = (end === 'R' ? 'F' : 'R') + side, Ek = end + (side === 'R' ? 'L' : 'R');
  const onlyRoll = Math.abs(t0.P) <= 0.5 * tp, onlyPitch = Math.abs(t0.R) <= 0.5 * tr;
  const L0 = [0, ...lv];
  let best = null;
  for (const c of lv) for (const s of L0) for (const e of L0) {
    if (s > c + 1e-9 || e > c + 1e-9) continue;
    if (s > 0 && e > 0 && wedges < 3) continue;
    if (onlyRoll) { if (!(e === 0 && (s === 0 || s === c))) continue; }
    else if (onlyPitch) { if (!(s === 0 && (e === 0 || e === c))) continue; }
    const m = { [Ck]: c, [Sk]: s, [Ek]: e };
    const o = outcome(z0, Object.fromEntries(K.map(k => [k, m[k] || 0])), cfg.tol);
    const cn = (c > 0) + (s > 0) + (e > 0);
    const cost = o.err + W_SHORT * o.short + W_WEDGE * cn + W_MARG * Math.max(0, o.err - MARGIN) + W_OUT * Math.max(0, o.err - 1) + (o.err > 1 + 1e-9 ? OUT_TIER : 0);
    if (!best || cost < best.cost - 1e-9) best = { c, s, e, cost, err: o.err, short: o.short };
  }
  return best;
}

// 4b. Il modello fisico di prova fa quello che dice
{
  let good = true;
  for (const [P, R] of [[3, -2], [-4.5, 1.2], [0, 5], [7, 7]]) { const t = bodyTilt(terrainFor(P, R)); if (!near(t.P, P, 1e-9) || !near(t.R, R, 1e-9)) good = false; }
  ok('modello fisico: un terreno con P e R dà un camper inclinato di P e R', good);
  const hole = (k, h) => Object.fromEntries(K.map(w => [w, w === k ? -h : 0]));
  let good2 = true;
  for (const [k, sp, sr] of [['RR', 1, 1], ['RL', 1, -1], ['FR', -1, 1], ['FL', -1, -1]]) {
    const t = bodyTilt(hole(k, 6));
    if (!near(t.P, sp * 3, 1e-9) || !near(t.R, sr * 3, 1e-9)) good2 = false;
  }
  ok('modello fisico: una ruota sola più bassa di h inclina il camper di h/2 sia davanti/dietro sia di lato', good2);
  const row = bodyTilt({ FL: 0, FR: -6, RL: 0, RR: -6 });
  ok('modello fisico: due ruote di un lato più basse di h = solo rollio di h', near(row.R, 6, 1e-9) && near(row.P, 0, 1e-9));
}

// 5. Esempio calcolato a mano (rampa continua, tolleranza 0,2°): muso su 1°, sinistra su 0,5°
{
  const cfg = { wheelbase: WB, track: TR, step: 0, maxLift: 10, tol: 0.2, wedges: 3 };
  const P = WB * Math.sin(1 * DEG), R = TR * Math.sin(0.5 * DEG);
  const u = [Math.sin(1 * DEG), Math.sin(0.5 * DEG), Math.cos(1 * DEG) * Math.cos(0.5 * DEG)];
  const r = computeLifts(u, cfg);
  ok('da recuperare: P = 5,760 cm (passo × sin 1°), R = 1,484 cm (carreggiata × sin 0,5°)', near(P, 5.7596, 1e-3) && near(R, 1.4835, 1e-3), P.toFixed(4) + ' / ' + R.toFixed(4));
  ok('esatto: post. destra (la più bassa) = R + P, post. sinistra (stesso capo) = P − R, le altre due a zero', near(r.lifts.RR.raw, R + P, 1e-9) && near(r.lifts.RL.raw, P - R, 1e-9) && r.lifts.FR.raw === 0 && r.lifts.FL.raw === 0, r.lifts.RR.raw.toFixed(3) + ' / ' + r.lifts.RL.raw.toFixed(3));
  ok('proposto, per eccesso al mm: post. destra 7,3 · post. sinistra 4,3 · davanti a terra', r.lifts.RR.cm === 7.3 && r.lifts.RL.cm === 4.3 && r.lifts.FR.cm === 0 && r.lifts.FL.cm === 0, ['FL', 'FR', 'RL', 'RR'].map(k => k + ' ' + r.lifts[k].cm).join(' '));
  ok('due ruote da alzare, non in piano', r.level === false && r.needed === 2);
  const o = outcome(terrainFor(P, R), r.lifts, cfg.tol);
  ok('controllo fisico: dopo i cunei il camper resta sotto 0,1 cm su ogni asse e dentro la tolleranza', Math.abs(o.t1.P) < 0.1 && Math.abs(o.t1.R) < 0.1 && o.err <= 1, 'resta P ' + o.t1.P.toFixed(3) + ' R ' + o.t1.R.toFixed(3));
}

// 6. Gradini (manuale 2,5 cm, altezza max 10): arrotondamento per eccesso e tolleranza
{
  const cfg = { wheelbase: WB, track: TR, step: 2.5, maxLift: 10, tol: 0.6, wedges: 3 };
  const U = (p, r) => [Math.sin(p * DEG), Math.sin(r * DEG), Math.cos(p * DEG) * Math.cos(r * DEG)];
  const r1 = computeLifts(U(1.2, 0), cfg);
  ok('beccheggio 1,2° (6,91 cm), nessun rollio: le due ruote dietro, uguali, al gradino sopra: 7,5 cm (3 gradini), non 5,0', r1.lifts.RL.cm === 7.5 && r1.lifts.RR.cm === 7.5 && r1.lifts.RL.steps === 3 && r1.lifts.FL.cm === 0 && r1.lifts.FR.cm === 0 && r1.needed === 2, ['FL', 'FR', 'RL', 'RR'].map(k => r1.lifts[k].cm).join('/'));
  const r2 = computeLifts(U(1, 0.5), cfg);   // rollio 0,5° sotto tolleranza ma non trascurabile: la ruota post. destra, più bassa, ne ha di più
  ok('beccheggio 1° con rollio 0,5° (sotto tolleranza): davanti a terra, dietro 7,5 e 5 (la destra, più bassa, di più)', r2.lifts.RR.cm === 7.5 && r2.lifts.RL.cm === 5 && r2.lifts.FL.cm === 0 && r2.lifts.FR.cm === 0, ['FL', 'FR', 'RL', 'RR'].map(k => r2.lifts[k].cm).join('/'));
  const lv = computeLifts(norm3([Math.sin(0.4 * DEG), Math.sin(-0.3 * DEG), 1]), cfg);
  ok('entro tolleranza = in piano, nessun cuneo', lv.level === true && lv.needed === 0 && lv.fit === null);
  const edge = computeLifts(U(0.61, 0.2), cfg);
  ok('0,61° sopra tolleranza: non è in piano', edge.level === false && edge.needed >= 1);
  const over = computeLifts(norm3([Math.sin(4 * DEG), 0, 1]), cfg);
  ok('oltre l’altezza del cuneo segnalato (esatto, per eccesso al mm)', over.lifts.RL.over === true && over.lifts.RR.over === true && over.fit === null, over.lifts.RL.cm + ' cm');
  const r3 = computeLifts(U(1.2, 0), { ...cfg, tol: 0.2, wedges: 2 });
  ok('con 2 cunei: stessa cosa (due ruote al massimo)', r3.needed <= 2);
}

// 7. Simmetria: segno degli angoli e ruote da sollevare
{
  const cfg = { wheelbase: WB, track: TR, step: 0, maxLift: 20, tol: 0.2, wedges: 3 };
  const cases = [
    { p: 2, r: 0, up: ['RL', 'RR'], zero: ['FL', 'FR'] },
    { p: -2, r: 0, up: ['FL', 'FR'], zero: ['RL', 'RR'] },
    { p: 0, r: 2, up: ['FR', 'RR'], zero: ['FL', 'RL'] },
    { p: 0, r: -2, up: ['FL', 'RL'], zero: ['FR', 'RR'] },
  ];
  for (const c of cases) {
    const r = computeLifts([Math.sin(c.p * DEG), Math.sin(c.r * DEG), Math.cos(c.p * DEG) * Math.cos(c.r * DEG)], cfg);
    const good = c.up.every(k => r.lifts[k].cm > 5 && r.lifts[k].cm === r.lifts[c.up[0]].cm) && c.zero.every(k => r.lifts[k].cm === 0);
    ok('un asse solo: beccheggio ' + c.p + '° rollio ' + c.r + '° -> alza ' + c.up.join('+') + ' della stessa altezza', good);
  }
  // inclinazione in diagonale (R = P): una ruota sola, la più bassa, alta R + P
  const P0 = WB * Math.sin(1.2 * DEG);
  const dcfg = { ...cfg, tol: 0.3 };
  for (const [sp, sr, k] of [[1, 1, 'RR'], [1, -1, 'RL'], [-1, 1, 'FR'], [-1, -1, 'FL']]) {
    const r = computeLifts(upFrom({ P: sp * P0, R: sr * P0 }), dcfg);
    const good = r.needed === 1 && r.lifts[k].cm === roundUp1(2 * P0) && K.filter(w => w !== k).every(w => r.lifts[w].cm === 0);
    ok('diagonale (' + (sp > 0 ? 'muso su' : 'muso giù') + ', ' + (sr > 0 ? 'sinistra su' : 'destra su') + '): un cuneo solo sotto ' + k + ' di ' + roundUp1(2 * P0).toString().replace('.', ',') + ' cm', good, K.map(w => w + ' ' + r.lifts[w].cm).join(' '));
    const o = outcome(terrainFor(sp * P0, sr * P0), r.lifts, dcfg.tol);
    ok('   ...e il controllo fisico dice che il camper è in piano (resta sotto 0,1 cm)', Math.abs(o.t1.P) < 0.1 && Math.abs(o.t1.R) < 0.1, 'resta P ' + o.t1.P.toFixed(3) + ' R ' + o.t1.R.toFixed(3));
  }
}

// 8. Statistiche sulla finestra
{
  const buf = [];
  for (let i = 0; i < 60; i++) {
    const g = simDeviceVector(1, 0, 'front');
    buf.push({ t: 1000 + i * 16, g: norm3(g), mag: G0, lin: 0.02 });
  }
  const st = windowStats(buf, 1000 + 59 * 16, 800);
  ok('windowStats: campioni e dispersione nulla', st && st.n === 51 && st.spread < 1e-6, 'n=' + (st && st.n));
  const buf2 = [];
  for (let i = 0; i < 60; i++) buf2.push({ t: 1000 + i * 16, g: norm3(simDeviceVector(i % 2 ? 3 : -3, 0, 'front')), mag: G0, lin: 0 });
  const st2 = windowStats(buf2, 1000 + 59 * 16, 800);
  ok('windowStats: dispersione ~3° se il telefono oscilla di ±3°', st2 && near(st2.spread, 3, 0.2), st2 && st2.spread.toFixed(2));
}

// 9. Arrotondamento sempre per eccesso: mai un rialzo insufficiente
{
  const L = [2.5, 5, 7.5, 10];
  const f = (raw, lv, mx = 99) => liftFor(raw, lv, mx);
  ok('raw 0 e rumore 1e-9: nessun gradino', f(0, L).cm === 0 && f(0, L).steps === 0 && f(1e-9, L).cm === 0);
  ok('raw 0,01: serve comunque il primo gradino (2,5)', f(0.01, L).cm === 2.5 && f(0.01, L).steps === 1);
  ok('raw 2,5 esatto resta 2,5 (non salta al gradino dopo); anche con rumore 1e-9', f(2.5, L).cm === 2.5 && f(2.5 + 1e-9, L).cm === 2.5);
  ok('raw 2,51 -> 5', f(2.51, L).cm === 5 && f(2.51, L).steps === 2);
  ok('raw 7,49 -> 7,5 e 7,51 -> 10 (non al più vicino: sempre su)', f(7.49, L).cm === 7.5 && f(7.51, L).cm === 10);
  ok('raw 10 -> 10 e non oltre; 10,01 -> oltre', f(10, L).cm === 10 && f(10, L).over === false && f(10.01, L).over === true);
  ok('oltre: altezza esatta per eccesso al mm (10,04 -> 10,1) e nessun gradino', f(10.04, L).cm === 10.1 && f(10.04, L).steps === null);
  ok('rampa continua: 3,04 -> 3,1; 3,0 -> 3,0; nessun gradino', f(3.04, null).cm === 3.1 && f(3.0, null).cm === 3 && f(3.04, null).steps === null);
  ok('rampa continua: 12,34 con altezza max 10 -> 12,4 oltre; 9,99 -> 10 non oltre', f(12.34, null, 10).over === true && f(12.34, null, 10).cm === 12.4 && f(9.99, null, 10).cm === 10 && f(9.99, null, 10).over === false);
  ok('roundUp1: 0,01 -> 0,1; 0,1 -> 0,1; 0,11 -> 0,2', roundUp1(0.01) === 0.1 && roundUp1(0.1) === 0.1 && roundUp1(0.11) === 0.2);
}

// 10. Proprietà su tante inclinazioni (terreni a caso sotto le quattro ruote): tutti i cunei, 2 e 3 cunei a disposizione
{
  let x = 12345; const rng = () => (x = (x * 1664525 + 1013904223) % 4294967296) / 4294967296;
  const common = { wheelbase: WB, track: TR };
  const cfgs = [
    { name: 'manuale 2,5/10', cfg: { ...common, step: 2.5, maxLift: 10, tol: 0.6 } },
    { name: 'manuale 3/9', cfg: { ...common, step: 3, maxLift: 9, tol: 0.4 } },
    { name: 'manuale 5/15', cfg: { ...common, step: 5, maxLift: 15, tol: 0.5 } },
    { name: 'rampa continua', cfg: { ...common, step: 0, maxLift: 12, tol: 0.5 } },
    ...WEDGE_PRESETS.map(p => ({ name: p.name, cfg: { ...common, step: 2.5, maxLift: 10, tol: 0.6, preset: p.id } })),
  ];
  const bad = { level: [], opp: [], count: [], valid: [], fit: [], fall: [], over: [], ramp: [], ref: [] };
  let n = 0, nLevel = 0, nOver = 0, nRef = 0, nOne = 0;
  for (const { name, cfg } of cfgs) {
    const lv = wedgeLevels(cfg), top = wedgeTop(cfg);
    for (const wedges of [2, 3]) for (let i = 0; i < 400; i++) {
      const a = [3, 6, 12, 25][i % 4];
      const z0 = Object.fromEntries(K.map(k => [k, (rng() * 2 - 1) * a]));
      const t0 = bodyTilt(z0), u = upFrom(t0), c = { ...cfg, wedges };
      const res = computeLifts(u, c);
      const tag = name + ' N' + wedges + ' P' + t0.P.toFixed(2) + ' R' + t0.R.toFixed(2);
      n++;
      const ang = tiltAngles(u);
      if (res.level !== (Math.abs(ang.pitch) <= cfg.tol && Math.abs(ang.roll) <= cfg.tol)) bad.level.push(tag);
      if (res.level) { nLevel++; if (res.needed !== 0 || K.some(k => res.lifts[k].cm !== 0) || res.fit !== null) bad.level.push(tag + ' (cunei in piano)'); continue; }
      const end = t0.P >= 0 ? 'R' : 'F', side = t0.R >= 0 ? 'R' : 'L';
      const opp = (end === 'R' ? 'F' : 'R') + (side === 'R' ? 'L' : 'R');
      if (res.lifts[opp].cm !== 0 || res.lifts[opp].raw !== 0) bad.opp.push(tag);   // la ruota alta su entrambi gli assi non si solleva mai
      const nw = K.filter(k => res.lifts[k].cm > 0).length, anyOver = K.some(k => res.lifts[k].over);
      if (nw !== res.needed || nw < 1 || nw > (res.fit ? wedges : 2)) bad.count.push(tag + ' ruote ' + nw);
      if (res.fit) {   // i cunei bastano: ogni altezza è un gradino vero e c’è la valutazione
        nRef++;
        for (const k of K) { const cm = res.lifts[k].cm; if (cm > 0 && !(lv ? lv.includes(cm) : (Math.abs(cm * 10 - Math.round(cm * 10)) < 1e-6 && cm <= cfg.maxLift + 1e-9))) bad.valid.push(tag + ' ' + k + ' ' + cm); }
        if (anyOver) bad.fit.push(tag + ' over con valutazione');
        const o = outcome(z0, res.lifts, cfg.tol);
        if (Math.abs(o.err - res.fit.e) > 1e-9 || (o.short > 0.1) !== res.fit.short) bad.fit.push(tag + ' e ' + o.err.toFixed(6) + ' vs ' + res.fit.e.toFixed(6) + ' corto ' + o.short.toFixed(3) + '/' + res.fit.short);
        if (!lv && o.err > 0.35) bad.ramp.push(tag + ' err ' + o.err.toFixed(3));   // rampa continua: i cunei esatti arrivano a ~il centro
        if (lv) {   // nessuna combinazione di gradini fa meglio (punteggio) di quella scelta
          const ref = refBest(z0, cfg, wedges, t0);
          const mine = o.err + W_SHORT * o.short + W_WEDGE * res.needed + W_MARG * Math.max(0, o.err - MARGIN) + W_OUT * Math.max(0, o.err - 1) + (o.err > 1 + 1e-9 ? OUT_TIER : 0);
          if (!ref || Math.abs(ref.cost - mine) > 1e-6) bad.ref.push(tag + ' mio ' + mine.toFixed(4) + ' vs riferimento ' + (ref ? ref.cost.toFixed(4) : '–'));
        }
      } else {   // i cunei non bastano: altezze esatte (per eccesso) per ENTRARE nella tolleranza, con «oltre» per quelle sopra il gradino più alto
        nOver++;
        const mainK = end + side, sideK = (end === 'R' ? 'F' : 'R') + side, endK = end + (side === 'R' ? 'L' : 'R');
        const { tr, tp } = tolCm(cfg.tol);
        // quanto serve su ogni asse per arrivare al bordo della tolleranza (più 1 mm verso l’interno), ricalcolato dal modello fisico:
        // gli assi già dentro la tolleranza non si correggono
        const Rt = Math.abs(t0.R) > tr ? Math.abs(t0.R) - tr + EDGE_IN : 0, Pt = Math.abs(t0.P) > tp ? Math.abs(t0.P) - tp + EDGE_IN : 0;
        // il secondo cuneo c’è solo se serve davvero: il cuneo c da solo, alto abbastanza per l’asse che chiede di più (2 × il maggiore), basta
        // se lascia il camper a meno di W_WEDGE tolleranze oltre il bordo (misurato col modello fisico)
        const hOne = 2 * Math.max(Rt, Pt);
        const oneErr = outcome(z0, Object.fromEntries(K.map(q => [q, q === mainK ? hOne : 0])), cfg.tol).err;
        const single = K.filter(q => res.lifts[q].cm > 0).length === 1;
        if (oneErr - 1 < W_WEDGE - 1e-9 && !single) bad.fall.push(tag + ' un cuneo solo bastava: resta ' + oneErr.toFixed(3) + ' tolleranze');
        if (oneErr - 1 > W_WEDGE + 1e-9 && single) bad.fall.push(tag + ' serviva anche il secondo cuneo: con uno solo resta ' + oneErr.toFixed(3) + ' tolleranze');
        if (single) nOne++;
        const need = { FL: 0, FR: 0, RL: 0, RR: 0 };
        if (single) need[mainK] = hOne; else { need[mainK] = Rt + Pt; need[sideK] = Math.max(0, Rt - Pt); need[endK] = Math.max(0, Pt - Rt); }
        const edgeNeed = { FL: 0, FR: 0, RL: 0, RR: 0, [mainK]: Rt + Pt, [sideK]: Math.max(0, Rt - Pt), [endK]: Math.max(0, Pt - Rt) };   // lifts[k].edge: bisogno esatto di ogni ruota, a due cunei
        for (const k of K) {
          const w = res.lifts[k];
          if (!near(w.edge, edgeNeed[k], 1e-9) || (k === mainK && w.edge > w.raw + 1e-9)) bad.fall.push(tag + ' ' + k + ' edge ' + w.edge.toFixed(3) + ' atteso ' + edgeNeed[k].toFixed(3) + ' (raw ' + w.raw.toFixed(3) + ')');
          if (need[k] <= 1e-6) { if (w.cm !== 0 || w.over) bad.fall.push(tag + ' ' + k + ' alzata senza bisogno: ' + w.cm); continue; }
          if (w.cm < need[k] - 1e-6) bad.fall.push(tag + ' ' + k + ' ' + w.cm + '<' + need[k].toFixed(3));
          if ((need[k] > top + 1e-6) !== w.over) bad.over.push(tag + ' ' + k + ' serve ' + need[k].toFixed(3) + ' top ' + top + ' over ' + w.over);
        }
        if (lv === null) {   // rampa continua: le altezze mostrate, messe sul terreno, portano il camper dentro la tolleranza (con un cuneo solo al più W_WEDGE oltre il bordo)
          const o = outcome(z0, res.lifts, cfg.tol);
          if (o.err > 1 + (single ? W_WEDGE + 0.05 : 0) + 1e-9) bad.ramp.push(tag + ' resta ' + o.err.toFixed(3) + (single ? ' (un cuneo)' : ''));
        }
        if (lv) {   // e allora davvero nessuna combinazione ce la fa, restando in tolleranza o per eccesso
          const ref = refBest(z0, cfg, wedges, t0);
          if (ref && !(ref.err > 1 + 1e-9 && ref.short > 0.1)) bad.ref.push(tag + ' esatte ma una combinazione c’era: err ' + ref.err.toFixed(3) + ' corto ' + ref.short.toFixed(3));
        }
      }
    }
  }
  const show = a => a.slice(0, 2).join(' | ');
  ok('«in piano» solo con tutti e due gli assi entro la tolleranza, e allora nessun cuneo (' + n + ' casi, ' + nLevel + ' in piano)', bad.level.length === 0, show(bad.level));
  ok('la ruota alta su entrambi gli assi non si solleva mai', bad.opp.length === 0, show(bad.opp));
  ok('al massimo i cunei che hai (2 o 3); con altezze esatte (oltre) al massimo 2 ruote', bad.count.length === 0, show(bad.count));
  ok('ogni altezza proposta è un gradino vero (o un multiplo di 1 mm entro l’altezza max, per la rampa) — ' + nRef + ' casi', bad.valid.length === 0, show(bad.valid));
  ok('valutazione (inclinazione che resta, rialzo che manca) uguale a quella del modello fisico indipendente', bad.fit.length === 0, show(bad.fit));
  ok('rampa continua: con i cunei che bastano il camper resta a meno di 0,35 tolleranze; con le altezze esatte «per entrare» (quando il centro è oltre la rampa) resta dentro la tolleranza', bad.ramp.length === 0, show(bad.ramp));
  ok('punteggio scelto = miglior punteggio fra TUTTE le combinazioni di gradini (riferimento a forza bruta, modello fisico)', bad.ref.length === 0, show(bad.ref));
  ok('quando i cunei non bastano (' + nOver + ' casi, ' + nOne + ' con un cuneo solo): altezze esatte per ENTRARE nella tolleranza, mai inferiori al bisogno; il secondo cuneo solo se serve davvero (modello fisico)', bad.fall.length === 0, show(bad.fall));
  ok('«oltre il cuneo» solo se serve più del gradino più alto', bad.over.length === 0, show(bad.over));
}

// 11. I modelli
{
  ok('6 modelli: Fiamma Level Up, Level Up Jumbo, Level Up Premium S, Level Up Premium, Thule Levelers, Milenco Quattro 3', WEDGE_PRESETS.map(p => p.name).join('|') === 'Fiamma Level Up|Fiamma Level Up Jumbo|Fiamma Level Up Premium S|Fiamma Level Up Premium|Thule Levelers|Milenco Quattro 3');
  ok('id unici e semplici', new Set(WEDGE_PRESETS.map(p => p.id)).size === 6 && WEDGE_PRESETS.every(p => /^[a-z0-9-]+$/.test(p.id)));
  ok('gradini positivi e crescenti (almeno due)', WEDGE_PRESETS.every(p => p.levels.length >= 2 && p.levels.every((v, i) => v > 0 && (i === 0 || v > p.levels[i - 1]))));
  const L = id => presetById(id).levels.join('/');
  ok('Fiamma Level Up: 4/7/10', L('fiamma-level-up') === '4/7/10');
  ok('Fiamma Level Up Jumbo: due gradini 6/11 (i 14 cm del disegno sono l’altezza totale con il fermo, non un gradino)', L('fiamma-level-up-jumbo') === '6/11');
  ok('Fiamma Level Up Premium S: 4/8/12', L('fiamma-level-up-premium-s') === '4/8/12');
  ok('Fiamma Level Up Premium: tre gradini 7/13/17 (i 20 cm del disegno sono l’altezza totale)', L('fiamma-level-up-premium') === '7/13/17');
  ok('Thule Levelers: 4,4/7,8/11,2', L('thule-levelers') === '4.4/7.8/11.2');
  ok('Milenco Quattro 3: quattro gradini 4/9/13/17,8', L('milenco-quattro-3') === '4/9/13/17.8');
  ok('id sconosciuto o strano = nessun modello (anche «constructor» e «__proto__»)', [undefined, null, 'custom', '', 'constructor', '__proto__', 'toString', 5, {}].every(v => presetById(v) === null));
  ok('wedgeLevels dà una copia: cambiarla non rovina il modello', (() => { const l = wedgeLevels({ preset: 'thule-levelers' }); l[0] = 99; return presetById('thule-levelers').levels[0] === 4.4; })());
}

// 12. Gradini manuali
{
  const eq = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  ok('gradino 2,5 altezza max 10 -> 2,5/5/7,5/10', eq(wedgeLevels({ step: 2.5, maxLift: 10 }), [2.5, 5, 7.5, 10]));
  ok('gradino 2,5 altezza max 11 -> si ferma a 10', eq(wedgeLevels({ step: 2.5, maxLift: 11 }), [2.5, 5, 7.5, 10]) && wedgeTop({ step: 2.5, maxLift: 11 }) === 10);
  ok('gradino 0,1 altezza max 1: dieci gradini senza errori di virgola', (() => { const l = wedgeLevels({ step: 0.1, maxLift: 1 }); return l.length === 10 && l[9] === 1 && l[2] === 0.3; })());
  ok('gradino 0 = rampa continua (null); la cima è l’altezza max', wedgeLevels({ step: 0, maxLift: 12 }) === null && wedgeTop({ step: 0, maxLift: 12 }) === 12);
  ok('gradino più alto dell’altezza max: nessun gradino, tutto è oltre', (() => {
    const c = { wheelbase: 330, track: 170, step: 5, maxLift: 3, tol: 0.2 };
    const r = computeLifts(norm3([Math.sin(2 * DEG), 0, 1]), c);
    return eq(wedgeLevels(c), []) && wedgeTop(c) === 3 && r.lifts.RL.over === true && r.lifts.FL.cm === 0;
  })());
  ok('il modello ha la precedenza su gradino e altezza max', eq(wedgeLevels({ preset: 'fiamma-level-up', step: 2.5, maxLift: 10 }), [4, 7, 10]) && wedgeTop({ preset: 'milenco-quattro-3', step: 2.5, maxLift: 10 }) === 17.8);
}

// 13. Calcolo con i modelli (arrotondamento «per eccesso» con tolleranza)
{
  const base = { wheelbase: WB, track: TR, step: 2.5, maxLift: 10, tol: 0.6, wedges: 3 };
  const pitch = d => norm3([Math.sin(d * DEG), 0, 1]);
  const pushed = (cm, tol, id) => computeLifts([cm / WB, 0, Math.sqrt(1 - (cm / WB) ** 2)], { ...base, preset: id, tol });
  const at = (d, id) => computeLifts(pitch(d), { ...base, preset: id });
  const raw1 = WB * Math.sin(1 * DEG);   // 5,76 cm
  const cases = [['fiamma-level-up', 7, 2], ['fiamma-level-up-jumbo', 6, 1], ['fiamma-level-up-premium-s', 8, 2], ['fiamma-level-up-premium', 7, 1], ['thule-levelers', 7.8, 2], ['milenco-quattro-3', 9, 2]];
  for (const [id, cm, steps] of cases) {
    const r = at(1, id);
    ok(presetById(id).name + ': beccheggio 1° (' + raw1.toFixed(2) + ' cm) -> ' + String(cm).replace('.', ',') + ' cm, ' + steps + ' gradini, le due ruote dietro, davanti a terra', r.lifts.RL.cm === cm && r.lifts.RL.steps === steps && r.lifts.RR.cm === cm && r.lifts.FL.cm === 0 && r.lifts.FR.cm === 0 && r.lifts.RL.over === false && r.needed === 2);
  }
  const exact = pushed(4, 0.1, 'fiamma-level-up');
  ok('servono esattamente 4 cm: bastano i 4 cm del primo gradino, resta zero', exact.lifts.RL.cm === 4 && exact.lifts.RL.steps === 1 && exact.fit && exact.fit.e < 1e-6 && exact.fit.short === false);
  const just = pushed(4.02, 0.1, 'fiamma-level-up');
  ok('servono 4,02 cm (tolleranza 0,1° = 0,58 cm): 4 cm bastano, restano 0,02 cm — non si salta a 7 cm', just.lifts.RL.cm === 4 && just.lifts.RR.cm === 4 && just.fit && just.fit.e < 0.1);
  const mid = pushed(4.3, 0.1, 'fiamma-level-up');
  ok('servono 4,3 cm: 4 cm lasciano 0,3 cm, dentro la tolleranza ma «corto» (lo dice)', mid.lifts.RL.cm === 4 && mid.fit && mid.fit.e <= 1 && mid.fit.short === true);
  const jump = pushed(4.6, 0.1, 'fiamma-level-up');
  ok('servono 4,6 cm: 4 cm lascerebbero 0,6 cm, fuori tolleranza e corti -> gradino sopra (7 cm), mai un rialzo insufficiente (nessuna valutazione)', jump.lifts.RL.cm === 7 && jump.lifts.RR.cm === 7 && jump.fit === null && jump.lifts.RL.over === false);
  const three = at(3, 'milenco-quattro-3'), threeF = at(3, 'fiamma-level-up');
  // beccheggio 3° = 17,247 cm da recuperare; la tolleranza di 0,6° ne vale 3,456 sul passo. Il Fiamma Level Up (10 cm al massimo) non ci arriva:
  // dalla V1.6 si mostra l’altezza per ENTRARE nella tolleranza (17,247 − 3,456 + 0,1 = 13,89 → 13,9), non quella per il centro perfetto (17,3)
  const tp6 = WB * Math.sin(0.6 * DEG), P3x = three.lifts.RL.raw;
  ok('beccheggio 3° (17,2 cm): Milenco arriva a 17,8 (4 gradini); Fiamma Level Up è oltre: servono 13,9 cm per entrare nella tolleranza (non 17,3 per il centro), uguali sulle due ruote dietro', three.lifts.RL.cm === 17.8 && three.lifts.RL.steps === 4 && three.lifts.RL.over === false && threeF.lifts.RL.over === true && threeF.lifts.RL.cm === 13.9 && threeF.lifts.RR.cm === 13.9 && near(threeF.lifts.RL.edge, P3x - tp6 + EDGE_IN, 1e-9) && near(threeF.lifts.RL.raw, P3x, 1e-9), P3x.toFixed(3) + ' / ' + threeF.lifts.RL.cm);
  const fine = computeLifts(norm3([Math.sin(0.3 * DEG), Math.sin(-0.2 * DEG), 1]), { ...base, preset: 'thule-levelers' });
  ok('entro tolleranza: in piano anche con un modello (nessun gradino da 4 cm)', fine.level === true && fine.needed === 0);
  // il controllo fisico: dopo i cunei di ogni modello, su beccheggio e rollio misti, il camper resta in tolleranza
  let bad = 0, tot = 0, ex = '';
  for (const p of WEDGE_PRESETS) for (const [P, R] of [[5.76, 0], [0, 4], [3, 3], [6, 2], [-5, 3.5], [4, -6], [-3, -3], [8, 5]]) {
    const cfg = { ...base, tol: testTol(p.id), preset: p.id }, z0 = terrainFor(P, R), r = computeLifts(upFrom({ P, R }), cfg);
    if (r.level || K.some(k => r.lifts[k].over)) continue;
    tot++;
    const o = outcome(z0, r.lifts, cfg.tol);
    if (o.err > 1 + 1e-9) { bad++; ex = p.name + ' P' + P + ' R' + R + ' resta ' + o.err.toFixed(2); }
  }
  ok('modelli: su ' + tot + ' inclinazioni miste il camper, con i cunei proposti, resta dentro la tolleranza', bad === 0, ex);
}

// 14. Quanti cunei hai: 2 o 3
{
  const wh = res => K.filter(k => res.lifts[k].cm > 0).join('+');
  const sig = r => K.map(k => r.lifts[k].cm).join('/');
  const common = { wheelbase: WB, track: TR };
  const manual = { ...common, step: 2.5, maxLift: 10, tol: 0.6 };
  const mil = { ...manual, preset: 'milenco-quattro-3' };
  // un caso in cui il terzo cuneo serve davvero: Milenco, camper basso davanti a destra e dietro a destra (P 3,78 cm, R 9,07 cm)
  const z0 = terrainFor(3.78, 9.07), u = upFrom(bodyTilt(z0));
  const r3 = computeLifts(u, { ...mil, wedges: 3 }), r2 = computeLifts(u, { ...mil, wedges: 2 });
  ok('Milenco, rollio forte + un po’ di beccheggio: con 3 cunei si usano 3 ruote, la più bassa (post. destra) ha il cuneo più alto', r3.needed === 3 && wh(r3) === 'FR+RL+RR' && r3.lifts.RR.cm > r3.lifts.FR.cm && r3.lifts.RR.cm > r3.lifts.RL.cm, sig(r3));
  ok('...con 2 cunei se ne usano 2 al massimo', r2.needed === 2, sig(r2));
  const o3 = outcome(z0, r3.lifts, mil.tol), o2 = outcome(z0, r2.lifts, mil.tol);
  ok('...e il terzo cuneo avvicina davvero il camper al piano (fisico: resta ' + o3.err.toFixed(2) + ' invece di ' + o2.err.toFixed(2) + ' tolleranze), dentro la tolleranza', o3.err < o2.err && o3.err <= 1 + 1e-9);
  // senza «wedges» (impostazioni vecchie) e con 4 (impostazioni di prima): vale 3
  let x = 31337; const rng = () => (x = (x * 1664525 + 1013904223) % 4294967296) / 4294967296;
  const terr = () => { const a = [3, 6, 12][Math.floor(rng() * 3)]; return upFrom(bodyTilt(Object.fromEntries(K.map(k => [k, (rng() * 2 - 1) * a])))); };
  let dflt = 0, four = 0, man = 0, atMost2 = 0, mono = 0, tot = 0;
  const costOf = (z, lifts, cfg, n) => { const o = outcome(z, lifts, cfg.tol); return o.err + 2 * o.short + 0.3 * n + Math.max(0, o.err - 0.6) + 2 * Math.max(0, o.err - 1) + (o.err > 1 + 1e-9 ? 100 : 0); };
  for (let i = 0; i < 1500; i++) {
    const a = [3, 6, 12][i % 3], zz = Object.fromEntries(K.map(k => [k, (rng() * 2 - 1) * a])), uu = upFrom(bodyTilt(zz));
    for (const id of WEDGE_PRESETS.map(p => p.id)) {
      const c = { ...manual, preset: id }, a3 = computeLifts(uu, { ...c, wedges: 3 }), a2 = computeLifts(uu, { ...c, wedges: 2 });
      tot++;
      if (sig(computeLifts(uu, c)) !== sig(a3)) dflt++;
      if (sig(computeLifts(uu, { ...c, wedges: 4 })) !== sig(a3)) four++;
      if (a2.needed > 2) atMost2++;
      if (a2.fit && a3.fit && costOf(zz, a3.lifts, c, a3.needed) > costOf(zz, a2.lifts, c, a2.needed) + 1e-9) mono++;
    }
    for (const c of [manual, { ...manual, step: 5, maxLift: 15, tol: 0.5 }, { ...manual, step: 0, maxLift: 12, tol: 0.5 }]) {
      if (sig(computeLifts(uu, { ...c, wedges: 3 })) !== sig(computeLifts(uu, { ...c, wedges: 2 }))) man++;
    }
  }
  ok('senza «wedges» (impostazioni vecchie) e con wedges = 4 vale 3 cunei (' + tot + ' casi con i modelli)', dflt === 0 && four === 0, dflt + ' / ' + four);
  ok('con 2 cunei non si usano mai più di 2 ruote (modelli)', atMost2 === 0);
  ok('con 3 cunei il risultato non è mai peggiore che con 2 (modelli, stesso punteggio fisico)', mono === 0, mono + ' peggiori');
  ok('cunei manuali e rampa: 3 cunei danno gli stessi consigli di 2 (il calcolo esatto usa al massimo 2 ruote)', man === 0, man + ' diversi');
  // 2 cunei, un asse solo: stessa cosa di prima
  const c2 = { ...manual, step: 0, maxLift: 20, tol: 0.2, wedges: 2 };
  const ro = computeLifts([0, Math.sin(2 * DEG), Math.cos(2 * DEG)], c2), po = computeLifts([Math.sin(2 * DEG), 0, Math.cos(2 * DEG)], c2);
  ok('2 cunei, solo rollio: le due ruote del lato basso, uguali', wh(ro) === 'FR+RR' && ro.lifts.FR.cm === ro.lifts.RR.cm && near(ro.lifts.RR.raw, TR * Math.sin(2 * DEG), 1e-9));
  ok('2 cunei, solo beccheggio: le due ruote dietro, uguali', wh(po) === 'RL+RR' && po.lifts.RL.cm === po.lifts.RR.cm && near(po.lifts.RR.raw, WB * Math.sin(2 * DEG), 1e-9));
  // 2 cunei: beccheggio e rollio insieme non obbligano più a scegliere un asse: i due cunei correggono entrambi
  const both = computeLifts(upFrom({ P: 5, R: 2 }), { ...manual, step: 0, maxLift: 20, tol: 0.2, wedges: 2 });
  const ob = outcome(terrainFor(5, 2), both.lifts, 0.2);
  ok('2 cunei, beccheggio e rollio insieme: si correggono tutti e due (non c’è più «scegli l’asse»)', both.needed === 2 && both.level === false && Math.abs(ob.t1.P) < 0.1 && Math.abs(ob.t1.R) < 0.1, wh(both) + ' resta P ' + ob.t1.P.toFixed(3) + ' R ' + ob.t1.R.toFixed(3));
  const levelAll = computeLifts(upFrom({ P: 1, R: 0.5 }), { ...manual, wedges: 2 });
  ok('2 cunei, tutto entro tolleranza: in piano, nessun cuneo', levelAll.level === true && levelAll.needed === 0 && levelAll.fit === null);
}

// 15. Una ruota sola troppo bassa (le altre alla stessa altezza): UN cuneo solo, sotto quella ruota
{
  const hole = (k, h) => Object.fromEntries(K.map(w => [w, w === k ? -h : 0]));
  const bump = (k, h) => Object.fromEntries(K.map(w => [w, w === k ? h : 0]));
  const opposite = { FL: 'RR', FR: 'RL', RL: 'FR', RR: 'FL' };
  const manual = { wheelbase: WB, track: TR, step: 2.5, maxLift: 10, tol: 0.6 };
  const cfgs = [
    ['manuale 2,5/10 · 2 cunei', { ...manual, wedges: 2 }], ['manuale 2,5/10 · 3 cunei', { ...manual, wedges: 3 }],
    ['manuale 5/15 · 2 cunei', { ...manual, step: 5, maxLift: 15, tol: 0.5, wedges: 2 }], ['rampa 0/12 · 3 cunei', { ...manual, step: 0, maxLift: 12, tol: 0.5, wedges: 3 }],
    ...WEDGE_PRESETS.map(p => [p.name + ' · 3 cunei', { ...manual, preset: p.id, wedges: 3 }]),
  ];
  let n = 0, one = 0, right = 0, inTol = 0, evalOk = 0, bad = '';
  for (const [name, cfg] of cfgs) for (const k of K) for (const h of [4, 5, 6, 7.5, 9]) {
    const z0 = hole(k, h), r = computeLifts(upFrom(bodyTilt(z0)), cfg), o = outcome(z0, r.lifts, cfg.tol);
    n++;
    const others = K.filter(w => w !== k);
    if (r.needed === 1 && others.every(w => r.lifts[w].cm === 0)) one++; else bad = bad || (name + ' buca ' + h + ' sotto ' + k + ': ' + K.map(w => w + ' ' + r.lifts[w].cm).join(' '));
    if (r.lifts[k].cm >= h - 1e-9 || (cfg.step === 0 ? false : r.lifts[k].cm >= h - 2.5)) right++;
    if (o.err <= 1 + 1e-9) inTol++; else bad = bad || (name + ' buca ' + h + ' sotto ' + k + ' resta ' + o.err.toFixed(2));
    if (r.fit && Math.abs(r.fit.e - o.err) < 1e-9) evalOk++;
  }
  ok('una ruota sola in una buca (4–9 cm), ogni ruota e ogni impostazione: un cuneo solo, sotto quella ruota (' + n + ' casi)', one === n, bad);
  ok('...e col cuneo proposto il camper resta dentro la tolleranza (controllo fisico)', inTol === n, bad);
  ok('...e la valutazione dell’app coincide con quella fisica', evalOk === n);
  ok('...con altezza pari alla buca o al gradino subito sopra (mai molto meno)', right === n);
  // casi precisi: cunei manuali 2,5/10 e tolleranza 0,6°
  const c = { ...manual, wedges: 3 };
  const at = (k, h, cfg = c) => computeLifts(upFrom(bodyTilt(hole(k, h))), cfg);
  const a5 = at('RL', 5), a75 = at('FR', 7.5), a6 = at('FL', 6);
  ok('buca da 5 cm sotto post. sinistra: un cuneo da 5 cm sotto post. sinistra, camper a posto', a5.lifts.RL.cm === 5 && a5.needed === 1 && a5.fit.e < 1e-6);
  ok('buca da 7,5 cm sotto ant. destra: un cuneo da 7,5 cm sotto ant. destra', a75.lifts.FR.cm === 7.5 && a75.needed === 1 && a75.fit.e < 1e-6);
  ok('buca da 6 cm sotto ant. sinistra: un cuneo da 7,5 cm (per eccesso, 5 non basterebbe)', a6.lifts.FL.cm === 7.5 && a6.needed === 1);
  const ramp = { ...manual, step: 0, maxLift: 12, wedges: 3 };
  const r6 = at('FL', 6, ramp), r87 = at('RR', 8.7, ramp);
  ok('rampa continua: buca da 6 cm -> 6,0 cm; buca da 8,7 -> 8,7 cm, un cuneo solo', r6.lifts.FL.cm === 6 && r6.needed === 1 && r87.lifts.RR.cm === 8.7 && r87.needed === 1);
  const small = at('RR', 3);
  ok('buca da 3 cm (1,5 cm di inclinazione per asse): entro tolleranza, in piano', small.level === true && small.needed === 0);
  const deep = at('RL', 12);
  ok('buca da 12 cm con cunei fino a 10: un cuneo da 10 sotto la ruota bassa, il camper resta in tolleranza ma «corto»', deep.lifts.RL.cm === 10 && deep.needed === 1 && deep.fit && deep.fit.e <= 1 && deep.fit.short === true);
  // V1.6: il centro perfetto chiederebbe 12 cm (oltre la rampa da 10), ma per ENTRARE nella tolleranza (0,6°: 1,78 cm di lato, 3,46 sul passo) ne bastano 8,7:
  // un cuneo solo, sotto la ruota bassa, non «oltre»; messo sul terreno, il camper è dentro la tolleranza
  const rampTen = { ...ramp, maxLift: 10, tol: 0.6 }, deepR = at('RL', 12, rampTen), oR = outcome(hole('RL', 12), deepR.lifts, rampTen.tol);
  ok('buca da 12 cm con rampa fino a 10: il centro (12 cm) è oltre la rampa, ma per entrare nella tolleranza bastano 8,7 cm sotto la ruota bassa: un cuneo solo, non «oltre»', deepR.lifts.RL.cm === 8.7 && deepR.lifts.RL.over === false && deepR.needed === 1 && deepR.fit === null && near(deepR.lifts.RL.raw, 12, 1e-9) && oR.err <= 1, 'resta ' + oR.err.toFixed(3) + ' tolleranze');
  const deepR2 = at('RL', 25, rampTen);
  ok('buca da 25 cm con rampa fino a 10: servono 21,7 cm per entrare nella tolleranza, «oltre» la rampa, un cuneo solo', deepR2.lifts.RL.cm === 21.7 && deepR2.lifts.RL.over === true && deepR2.needed === 1 && deepR2.fit === null);
  // oltre il cuneo: una ruota sola molto bassa (buca da 25 cm) con qualche mm di differenza fra rollio e beccheggio resta UN cuneo solo
  const deepCfgs = [['manuale 2,5/10', { ...manual, wedges: 3 }], ['rampa fino a 12', { ...manual, step: 0, maxLift: 12, wedges: 3 }], ['Thule', { ...manual, preset: 'thule-levelers', wedges: 3 }]];
  let on = 0, o1 = 0, ov = 0;
  for (const [, cc] of deepCfgs) for (const [dP, dR] of [[0, 0], [0.2, 0], [0, 0.2], [-0.3, 0], [0, -0.4], [0.5, 0]]) for (const [sp, sr, main] of [[1, 1, 'RR'], [-1, 1, 'FR'], [1, -1, 'RL'], [-1, -1, 'FL']]) {
    const r = computeLifts(upFrom({ P: sp * (12.5 + dP), R: sr * (12.5 + dR) }), cc);
    on++;
    if (r.needed === 1 && r.lifts[main].cm > 0) o1++;
    if (r.lifts[main].over === true && r.fit === null) ov++;
  }
  ok('buca da 25 cm (oltre i cunei) con piccole differenze di rollio e beccheggio: un cuneo solo sotto la ruota bassa, segnalato «oltre» (' + on + ' casi)', o1 === on && ov === on, o1 + '/' + ov + ' su ' + on);
  // 12 cm sul passo e 8 di lato: per entrare nella tolleranza (3,46 e 1,78 cm, più 1 mm di scarto) bastano 8,64 e 6,32 → un cuneo solo da 17,3 cm (2 × 8,64: alto abbastanza per l’asse che chiede di più)
  const oneOver = computeLifts(upFrom({ P: 12, R: 8 }), { ...manual, wedges: 3 });
  ok('oltre il cuneo, bisogni vicini (12 cm sul passo, 8 di lato): resta UN cuneo solo, 17,3 cm, che porta il camper dentro la tolleranza (modello fisico)', oneOver.needed === 1 && oneOver.lifts.RR.over === true && oneOver.lifts.RR.cm === 17.3 && outcome(terrainFor(12, 8), oneOver.lifts, manual.tol).err <= 1, K.map(k => k + ' ' + oneOver.lifts[k].cm).join(' '));
  // 14 cm sul passo e 6 di lato: 10,64 e 4,32 → c = 14,96 (oltre) e, sullo stesso capo, 6,32 → gradino da 7,5: due cunei
  const twoOver = computeLifts(upFrom({ P: 14, R: 6 }), { ...manual, wedges: 3 });
  ok('oltre il cuneo ma con bisogni diversi (14 cm sul passo, 6 di lato): restano due cunei, quello vicino al capo basso ha 7,5 cm (6,3 per entrare)', twoOver.needed === 2 && twoOver.lifts.RR.over === true && twoOver.lifts.RR.cm === 15 && twoOver.lifts.RL.cm === 7.5 && twoOver.lifts.RL.over === false, K.map(k => k + ' ' + twoOver.lifts[k].cm).join(' '));
  // un dosso sotto una sola ruota = camper «storto»: si corregge con un cuneo sulla ruota opposta in diagonale
  let bn = 0, bok = 0;
  for (const k of K) for (const h of [5, 7.5]) {
    const z0 = bump(k, h), r = computeLifts(upFrom(bodyTilt(z0)), c), o = outcome(z0, r.lifts, c.tol);
    bn++;
    if (r.needed === 1 && r.lifts[opposite[k]].cm > 0 && o.err <= 1 + 1e-9) bok++;
  }
  ok('una ruota sola più ALTA (dosso): un cuneo solo, sulla ruota opposta in diagonale (' + bn + ' casi)', bok === bn);
}

// 16. Memoria del consiglio precedente: sul confine fra due consigli non balla avanti e indietro
{
  const cfg = { wheelbase: WB, track: TR, step: 2.5, maxLift: 10, tol: 0.6, wedges: 3 };
  const at = (P, prev) => computeLifts(upFrom({ P, R: 0 }), cfg, prev);
  const sig = r => K.map(k => r.lifts[k].cm).join('/');
  let b = null;   // il confine (senza memoria) fra 5+5 e 7,5+7,5, cercato scorrendo il beccheggio
  for (let P = 4.5; P <= 7.5; P += 0.001) if (at(P).lifts.RL.cm === 7.5) { b = P; break; }
  ok('senza memoria: beccheggio puro, il consiglio passa da 5+5 a 7,5+7,5 a ' + (b && b.toFixed(3)) + ' cm', b !== null && b > 5 && b < 6.5 && sig(at(b - 0.003)) === '0/0/5/5' && sig(at(b + 0.003)) === '0/0/7.5/7.5');
  let prev = at(b - 0.5).lifts, up = null;
  for (let P = b - 0.5; P <= b + 1; P += 0.005) { const r = at(P, prev); prev = r.lifts; if (r.lifts.RL.cm === 7.5) { up = P; break; } }
  prev = at(b + 1).lifts; let down = null;
  for (let P = b + 1; P >= b - 1; P -= 0.005) { const r = at(P, prev); prev = r.lifts; if (r.lifts.RL.cm === 5) { down = P; break; } }
  ok('con memoria: in salita passa a 7,5 più tardi (+' + (up && (up - b).toFixed(3)) + ' cm) e in discesa torna a 5 più tardi (−' + (down && (b - down).toFixed(3)) + ' cm)', up !== null && down !== null && up > b + 0.05 && down < b - 0.05, 'confine ' + b.toFixed(3) + ' · su a ' + (up && up.toFixed(3)) + ' · giù a ' + (down && down.toFixed(3)));
  let x = 4242; const rng = () => (x = (x * 1664525 + 1013904223) % 4294967296) / 4294967296;
  let changesNo = 0, changesYes = 0, lastNo = null, lastYes = null, prev2 = null;
  for (let i = 0; i < 400; i++) {
    const P = b + (rng() * 2 - 1) * 0.05, rn = at(P), ry = at(P, prev2); prev2 = ry.lifts;
    if (lastNo !== null && sig(rn) !== lastNo) changesNo++; lastNo = sig(rn);
    if (lastYes !== null && sig(ry) !== lastYes) changesYes++; lastYes = sig(ry);
  }
  ok('inclinazione che balla di ±0,5 mm sul confine, 400 letture: senza memoria il consiglio cambia ' + changesNo + ' volte, con memoria ' + changesYes, changesNo > 50 && changesYes <= 1);
  ok('la memoria non tiene un consiglio ormai troppo corto: 5+5 in memoria, a ' + (b + 1).toFixed(2) + ' cm si passa a 7,5+7,5', sig(at(b + 1, at(b - 0.5).lifts)) === '0/0/7.5/7.5');
  ok('...né uno che sfora la tolleranza: a 9,5 cm con 5+5 in memoria -> 10+10', sig(at(9.5, at(5.0).lifts)) === '0/0/10/10');
  const noPrev = sig(at(b + 0.04));
  const weird = [undefined, null, {}, 5, 'x', [], { FL: {}, FR: {}, RL: {}, RR: {} }, { FL: { cm: 0 }, FR: { cm: 0 }, RL: { cm: NaN }, RR: { cm: 5 } },
    { FL: { cm: 0 }, FR: { cm: 0 }, RL: { cm: 6 }, RR: { cm: 6 } },      // altezze che non sono gradini
    { FL: { cm: 5 }, FR: { cm: 0 }, RL: { cm: 0 }, RR: { cm: 0 } },      // cuneo sull’angolo sbagliato
    { FL: { cm: 0 }, FR: { cm: 0 }, RL: { cm: 5 }, RR: { cm: 5 }, extra: 1 }];
  const allSame = weird.every((p, i) => i === weird.length - 1 || sig(at(b + 0.04, p)) === noPrev);
  ok('memoria non valida (vuota, strana, altezze non ammesse, angolo sbagliato): ignorata, stesso consiglio che senza', allSame && noPrev === '0/0/7.5/7.5', weird.map(p => sig(at(b + 0.04, p))).join(' | '));
  const keep = at(b + 0.04, { FL: { cm: 0 }, FR: { cm: 0 }, RL: { cm: 5 }, RR: { cm: 5 } });
  ok('memoria valida (5+5) appena oltre il confine: si tiene 5+5 (e la valutazione è sul modello fisico)', sig(keep) === '0/0/5/5' && keep.fit && Math.abs(keep.fit.e - outcome(terrainFor(b + 0.04, 0), keep.lifts, cfg.tol).err) < 1e-9);
}

// 17. A ciclo chiuso sul modello fisico: si mettono i cunei consigliati, il camper si sposta, l’app rilegge. Si arriva sempre in piano
{
  let x = 987; const rng = () => (x = (x * 1664525 + 1013904223) % 4294967296) / 4294967296;
  const common = { wheelbase: WB, track: TR };
  const cfgs = [
    ['manuale 2,5/10', { ...common, step: 2.5, maxLift: 10, tol: 0.6 }], ['manuale 3/9 tolleranza 0,4', { ...common, step: 3, maxLift: 9, tol: 0.4 }],
    ['manuale 5/15', { ...common, step: 5, maxLift: 15, tol: 0.5 }], ['rampa 12', { ...common, step: 0, maxLift: 12, tol: 0.5 }],
    ...WEDGE_PRESETS.map(p => [p.name, { ...common, step: 2.5, maxLift: 10, tol: testTol(p.id), preset: p.id }]),
  ];
  const run = (z0, cfg, mode) => {
    const z = { ...z0 }; let prev = null, firstErr = null;
    for (let it = 0; it < 8; it++) {
      const res = computeLifts(upFrom(bodyTilt(z)), cfg, prev);
      if (it === 0 && res.level) return { skip: true };
      if (res.level) return { it, level: true, firstErr };
      if (K.some(k => res.lifts[k].over)) return { over: true };
      prev = res.lifts;
      if (mode === 'all') for (const k of K) z[k] += res.lifts[k].cm;
      else { const k = K.filter(w => res.lifts[w].cm > 0).sort((a, b) => (res.lifts[b].cm - res.lifts[a].cm) || (res.lifts[b].raw - res.lifts[a].raw))[0]; z[k] += res.lifts[k].cm; }
      if (it === 0) { const t1 = bodyTilt(z), { tr, tp } = tolCm(cfg.tol); firstErr = Math.max(Math.abs(t1.R) / tr, Math.abs(t1.P) / tp); }
    }
    return { level: false };
  };
  const fails = { all: [], seq: [] }; let maxIt = { all: 0, seq: 0 }, total = 0, over = 0; const firstOk = {};
  for (const wedges of [2, 3]) for (const [name, cfg0] of cfgs) for (const mode of ['all', 'seq']) {
    const cfg = { ...cfg0, wedges }; let n = 0, inTol = 0;
    for (let i = 0; i < 600; i++) {
      const a = [3, 6, 10][i % 3], z0 = Object.fromEntries(K.map(k => [k, (rng() * 2 - 1) * a])), r = run(z0, cfg, mode);
      if (r.skip) continue;
      if (r.over) { over++; continue; }
      total++; n++;
      if (!r.level) fails[mode].push(name + ' ' + wedges + ' cunei'); else { maxIt[mode] = Math.max(maxIt[mode], r.it); if (mode === 'all' && r.firstErr !== null && r.firstErr <= 1 + 1e-9) inTol++; }
    }
    if (mode === 'all') firstOk[name + '|' + wedges] = inTol / Math.max(1, n);
  }
  ok('tutti i cunei insieme: ogni terreno raggiungibile arriva in piano, al massimo alla terza lettura (' + total + ' prove, ' + over + ' oltre i cunei)', fails.all.length === 0 && maxIt.all <= 3, fails.all.slice(0, 2).join(' | ') + ' cicli max ' + maxIt.all);
  ok('un cuneo alla volta, rileggendo ogni volta: arriva sempre in piano, al massimo in 5 letture', fails.seq.length === 0 && maxIt.seq <= 5, fails.seq.slice(0, 2).join(' | ') + ' cicli max ' + maxIt.seq);
  const low = Object.entries(firstOk).filter(([n]) => /manuale 2,5|rampa/.test(n)).filter(([, v]) => v < 0.98);
  ok('cunei da 2,5 cm e rampa: già dopo i primi cunei il camper è in tolleranza in almeno il 98% dei casi', low.length === 0, low.map(([n, v]) => n + ' ' + (v * 100).toFixed(1) + '%').join(', '));
  const lowAll = Object.entries(firstOk).filter(([, v]) => v < 0.95);
  ok('qualunque impostazione: già dopo i primi cunei in tolleranza in almeno il 95% dei casi', lowAll.length === 0, lowAll.map(([n, v]) => n + ' ' + (v * 100).toFixed(1) + '%').join(', '));
  // Limite noto del Premium (primo gradino 7 cm), vedi testTol: a 0,6° e passo 330 qualche terreno non arriva mai in piano (i cunei passano da davanti a dietro); da 0,61° in su nessuno.
  // Anche il Jumbo (primo gradino 6 cm) ha lo stesso limite, ma più in basso: a 0,5° (4,5% dei terreni simulati); alla tolleranza predefinita 0,6° nessuno.
  const nonConv = (tol, id = 'fiamma-level-up-premium') => {
    let y = 4711; const rg = () => (y = (y * 1664525 + 1013904223) % 4294967296) / 4294967296;
    let n = 0, bad = 0;
    for (const wedges of [2, 3]) for (const mode of ['all', 'seq']) for (let i = 0; i < 600; i++) {
      const a = [3, 6, 10][i % 3], z0 = Object.fromEntries(K.map(k => [k, (rg() * 2 - 1) * a]));
      const r = run(z0, { ...common, step: 2.5, maxLift: 10, tol, preset: id, wedges }, mode);
      if (r.skip || r.over) continue;
      n++; if (!r.level) bad++;
    }
    return { n, bad };
  };
  const q60 = nonConv(0.6), q62 = nonConv(0.62), q65 = nonConv(0.65);
  ok('Premium, limite noto: a 0,6° (passo 330) non arriva in piano al massimo il 3% dei terreni (' + q60.bad + ' su ' + q60.n + '); a 0,62° (' + q62.bad + ') e a 0,65° (' + q65.bad + ') nessuno', q60.bad <= 0.03 * q60.n && q62.bad === 0 && q65.bad === 0);
  const q70 = nonConv(0.7), j60 = nonConv(0.6, 'fiamma-level-up-jumbo'), j50 = nonConv(0.5, 'fiamma-level-up-jumbo');
  ok('Premium a 0,7° (primo valore del cursore sopra 0,6°): nessun terreno resta fuori (' + q70.bad + ' su ' + q70.n + '); Jumbo: a 0,6° nessuno (' + j60.bad + ' su ' + j60.n + '), a 0,5° al massimo il 10% (' + j50.bad + ' su ' + j50.n + ')', q70.bad === 0 && j60.bad === 0 && j50.bad <= 0.1 * j50.n);
}

// 18. I modelli aggiunti nella 1.1: Fiamma Level Up Jumbo (due gradini, 6 e 11 cm) e Fiamma Level Up Premium (7, 13 e 17 cm)
{
  const cfgOf = (id, tol = 0.6) => ({ wheelbase: WB, track: TR, step: 2.5, maxLift: 10, tol, wedges: 3, preset: id });
  const go = (P, R, id, tol) => { const cfg = cfgOf(id, tol), z0 = terrainFor(P, R), r = computeLifts(upFrom({ P, R }), cfg); return { r, o: outcome(z0, r.lifts, cfg.tol) }; };
  const P1 = WB * Math.sin(1 * DEG), R1 = TR * Math.sin(1 * DEG), P3 = WB * Math.sin(3 * DEG), P4 = WB * Math.sin(4 * DEG);
  const j1 = go(P1, 0, 'fiamma-level-up-jumbo');
  ok('Jumbo, beccheggio 1°: 6 + 6 dietro, dentro la tolleranza e non corto', j1.r.lifts.RL.cm === 6 && j1.r.lifts.RR.cm === 6 && j1.r.needed === 2 && j1.o.err <= 1 && j1.r.fit.short === false, 'resta ' + j1.o.err.toFixed(2));
  const j2 = go(0, R1, 'fiamma-level-up-jumbo');
  ok('Jumbo, rollio 1° (' + R1.toFixed(2) + ' cm): basta un cuneo solo, da 6 cm sulla ruota più bassa (post. destra), e il camper resta in tolleranza', j2.r.needed === 1 && j2.r.lifts.RR.cm === 6 && j2.o.err <= 1, 'resta ' + j2.o.err.toFixed(2));
  const j3 = go(P3, 0, 'fiamma-level-up-jumbo');
  ok('Jumbo, beccheggio 3° (' + P3.toFixed(1) + ' cm): serve più del gradino più alto (11 cm) -> «oltre», altezza esatta per entrare nella tolleranza 14,0 (17,27 − 3,46 + 0,1; il centro sarebbe 17,3) sulle due ruote dietro', j3.r.lifts.RL.over === true && j3.r.lifts.RR.over === true && j3.r.lifts.RL.cm === 14 && j3.r.lifts.RR.cm === 14 && j3.r.fit === null);
  const p3 = go(P3, 0, 'fiamma-level-up-premium');
  ok('Premium, beccheggio 3° (' + P3.toFixed(1) + ' cm): 17 + 17 dietro (3° gradino), non oltre, dentro la tolleranza', p3.r.lifts.RL.cm === 17 && p3.r.lifts.RL.steps === 3 && p3.r.lifts.RR.cm === 17 && p3.r.lifts.RL.over === false && p3.o.err <= 1, 'resta ' + p3.o.err.toFixed(2));
  const p4 = go(P4, 0, 'fiamma-level-up-premium');
  ok('Premium, beccheggio 4° (' + P4.toFixed(1) + ' cm): serve più dei 17 cm -> «oltre», altezza esatta per entrare nella tolleranza 19,7 (il centro sarebbe 23,1)', p4.r.lifts.RL.over === true && p4.r.lifts.RL.cm === 19.7 && p4.r.fit === null);
  const tpAt = t => WB * Math.sin(t * DEG), half = presetById('fiamma-level-up-premium').levels[0] / 2;
  ok('Premium, causa del limite noto: metà del primo gradino (' + half + ' cm) supera la tolleranza del beccheggio a 0,6° (' + tpAt(0.6).toFixed(3) + ' cm) ma non a 0,62° (' + tpAt(0.62).toFixed(3) + ' cm), con passo 330', half > tpAt(0.6) && half < tpAt(0.62));
}

// 19. V1.6: le altezze per ENTRARE nella tolleranza (non per il centro) e «per stare ancora meglio» (idealPlan)
{
  const base = { wheelbase: WB, track: TR, step: 2.5, maxLift: 10, wedges: 3 };
  let x = 2024; const rng = () => (x = (x * 1664525 + 1013904223) % 4294967296) / 4294967296;
  const sig = r => K.map(k => r.lifts[k].cm).join('/');
  const uAt = (pitch, roll) => upFrom({ P: WB * Math.sin(pitch * DEG), R: TR * Math.sin(roll * DEG) });
  ok('IDEAL_TOL = 0,5° e EDGE_IN = 1 mm', IDEAL_TOL === 0.5 && EDGE_IN === 0.1);

  // a) res.edge e lifts[k].edge ricalcolati da zero dagli angoli e dalla tolleranza
  {
    let bad = 0, n = 0, ex = '';
    for (const tol of [0.3, 0.6, 1, 2]) for (let i = 0; i < 300; i++) {
      const a = (rng() * 2 - 1) * 8, b = (rng() * 2 - 1) * 8, P = WB * Math.sin(a * DEG), R = TR * Math.sin(b * DEG);
      const cfg = { ...base, preset: i % 2 ? 'fiamma-level-up' : undefined, tol }, res = computeLifts(upFrom({ P, R }), cfg, null), { tr, tp } = tolCm(tol);
      const Rt = Math.abs(R) > tr ? Math.abs(R) - tr + EDGE_IN : 0, Pt = Math.abs(P) > tp ? Math.abs(P) - tp + EDGE_IN : 0;
      n++;
      if (res.level) { if (res.edge !== 0 || K.some(k => res.lifts[k].edge !== 0)) { bad++; ex = ex || 'in piano ma edge ' + res.edge; } continue; }
      const top = Math.max(...K.map(k => res.lifts[k].edge)), centre = Math.max(...K.map(k => res.lifts[k].raw));
      if (!near(res.edge, Rt + Pt, 1e-9) || !near(top, Rt + Pt, 1e-9) || res.edge > centre + 1e-9) { bad++; ex = ex || 'P' + P.toFixed(2) + ' R' + R.toFixed(2) + ' ±' + tol + ' edge ' + res.edge.toFixed(3) + ' atteso ' + (Rt + Pt).toFixed(3); }
    }
    ok('res.edge = quanto eccede il bordo della tolleranza (con 1 mm verso l’interno) su ogni asse fuori tolleranza, mai più del centro; zero in piano (' + n + ' casi, 4 tolleranze)', bad === 0, ex);
  }

  // b) stessa inclinazione, tolleranza più larga: le altezze «oltre» calano (prima restavano quelle del centro perfetto, uguali a ogni tolleranza)
  {
    const at = tol => computeLifts(uAt(4, 1.3), { ...base, preset: 'fiamma-level-up', tol }, null);
    const tols = [0.7, 1, 1.5, 2], rs = tols.map(at);
    const main = rs.map(r => r.lifts.RR.cm), second = rs.map(r => r.lifts.RL.cm);
    ok('Fiamma Level Up, beccheggio 4° e rollio 1,3°: più larga la tolleranza (±0,7 / 1 / 1,5 / 2°), più basse le altezze «oltre»: ' + main.join(' / ') + ' cm (ruota più bassa)', main.every((v, i) => i === 0 || v < main[i - 1]) && second.every((v, i) => i === 0 || v <= second[i - 1]) && rs.every(r => r.lifts.RR.over === true));
    ok('...a ±2° (il rollio è già dentro): le due ruote dietro uguali, 11,7 cm (23,02 − 11,52 + 0,1), contro i 27 cm del centro perfetto', rs[3].lifts.RL.cm === 11.7 && rs[3].lifts.RR.cm === 11.7 && near(rs[3].lifts.RR.raw, WB * Math.sin(4 * DEG) + TR * Math.sin(1.3 * DEG), 1e-9) && rs[3].lifts.RR.raw > 26.5);
  }

  // c) idealPlan: nessun suggerimento quando la tolleranza scelta è già bassa (≤ 0,5°), o il camper è già entro ±0,5°
  {
    let none = 0, n = 0, inside = 0, m = 0;
    for (const tol of [0.1, 0.3, 0.5, 0.5 + 1e-12]) for (let i = 0; i < 100; i++) {
      const u = uAt((rng() * 2 - 1) * 4, (rng() * 2 - 1) * 4);
      n++; if (idealPlan(u, { ...base, tol }, null) === null) none++;
    }
    for (const tol of [0.6, 0.7, 1, 2]) for (let i = 0; i < 100; i++) {
      const u = uAt((rng() * 2 - 1) * IDEAL_TOL, (rng() * 2 - 1) * IDEAL_TOL);
      m++; if (idealPlan(u, { ...base, tol }, null) === null) inside++;
    }
    ok('nessun suggerimento se la tolleranza scelta è ≤ 0,5° (' + n + ' prove), né se il camper è già entro ±0,5° (' + m + ' prove)', none === n && inside === m, none + '/' + n + ' · ' + inside + '/' + m);
  }

  // d) idealPlan nella zona verde sopra ±0,5°: se c’è un consiglio, porta davvero il camper entro ±0,5° (modello fisico); se non c’è, nessuna combinazione ci riesce
  {
    const cfgs = [['manuale 2,5/10', { ...base }], ['Fiamma Level Up', { ...base, preset: 'fiamma-level-up' }], ['Milenco', { ...base, preset: 'milenco-quattro-3' }], ['Jumbo', { ...base, preset: 'fiamma-level-up-jumbo' }], ['rampa 12', { ...base, step: 0, maxLift: 12 }]];
    let tot = 0, withPlan = 0, bad = 0, ex = '', noPlanBad = 0, unstable = 0; const cover = {};
    for (const [name, c0] of cfgs) for (const tol of [0.7, 1, 1.5, 2]) {
      let nz = 0, np = 0;
      for (let i = 0; i < 250; i++) {
        const a = (rng() * 2 - 1) * tol, b = (rng() * 2 - 1) * tol;
        if (Math.max(Math.abs(a), Math.abs(b)) <= IDEAL_TOL + 1e-9) continue;   // già entro ±0,5°: niente da suggerire (provato sopra)
        const cfg = { ...c0, tol }, u = uAt(a, b), z0 = terrainFor(WB * Math.sin(a * DEG), TR * Math.sin(b * DEG)), t0 = bodyTilt(z0);
        if (!computeLifts(u, cfg, null).level) { bad++; ex = ex || 'non in piano a ±' + tol; continue; }
        const plan = idealPlan(u, cfg, null);
        nz++; tot++;
        if (plan) {
          np++; withPlan++;
          const o = outcome(z0, plan.lifts, IDEAL_TOL), lv = wedgeLevels(cfg);
          if (plan.level || !plan.fit || o.err > 1 + 1e-9 || Math.abs(o.err - plan.fit.e) > 1e-9 || K.some(k => plan.lifts[k].over)) { bad++; ex = ex || name + ' ±' + tol + ' ' + a.toFixed(2) + '/' + b.toFixed(2) + ' resta ' + o.err.toFixed(3); }
          if (K.some(k => plan.lifts[k].cm > 0 && !(lv ? lv.includes(plan.lifts[k].cm) : plan.lifts[k].cm <= cfg.maxLift + 1e-9))) { bad++; ex = ex || name + ' altezza non valida'; }
          if (sig(idealPlan(u, cfg, plan.lifts)) !== sig(plan)) unstable++;   // con il consiglio precedente in memoria non cambia idea
        } else if (wedgeLevels(cfg)) {
          const ref = refBest(z0, { ...cfg, tol: IDEAL_TOL }, 3, t0);
          if (ref && ref.err <= 1 + 1e-9) { noPlanBad++; ex = ex || name + ' ±' + tol + ' ' + a.toFixed(2) + '/' + b.toFixed(2) + ': una combinazione c’era (' + ref.err.toFixed(3) + ')'; }
        }
      }
      cover[name + '|' + tol] = np / Math.max(1, nz);
    }
    ok('suggerimento «per stare ancora meglio»: ogni consiglio porta il camper entro ±0,5° (modello fisico, valutazione uguale), altezze valide, mai «oltre» (' + withPlan + ' consigli su ' + tot + ' inclinazioni verdi)', bad === 0, ex);
    ok('...e senza consiglio è perché nessuna combinazione di gradini ci arriva (riferimento a forza bruta, ' + (tot - withPlan) + ' casi)', noPlanBad === 0, ex);
    ok('...con il consiglio precedente in memoria si tiene lo stesso consiglio', unstable === 0, unstable + ' diversi');
    const low = Object.entries(cover).filter(([n, v]) => /manuale|Fiamma Level Up\||Milenco/.test(n) && v < 0.8);
    ok('copertura: cunei manuali, Fiamma Level Up e Milenco danno un consiglio almeno nell’80% delle inclinazioni verdi sopra ±0,5°, a ogni tolleranza (±0,7 / 1 / 1,5 / 2°): ' + Object.entries(cover).filter(([n]) => /manuale|Fiamma Level Up\||Milenco/.test(n)).map(([n, v]) => n.replace('|', ' ±') + ' ' + (v * 100).toFixed(0) + '%').join(', '), low.length === 0, low.map(([n, v]) => n + ' ' + (v * 100).toFixed(0) + '%').join(', '));
    // la rampa continua propone solo piani «al centro»: se il centro di ±0,5° supera l’altezza massima della rampa (tolleranza larga, inclinazione grande) non c’è consiglio
    const lowR = Object.entries(cover).filter(([n, v]) => /rampa/.test(n) && v < 0.7);
    ok('rampa continua 12 cm: consiglio nel 70% o più delle inclinazioni verdi sopra ±0,5° (limite noto: con ±2° il centro di ±0,5° può superare i 12 cm)', lowR.length === 0, lowR.map(([n, v]) => n + ' ' + (v * 100).toFixed(0) + '%').join(', '));
  }

  // e) la storia: Fiamma Level Up, tolleranza ±1,5°, beccheggio 1,2° e rollio 0,4°: è verde, ma i cunei per ±0,5° ci sono (RL 7, RR 10)
  {
    const cfg = { ...base, preset: 'fiamma-level-up', tol: 1.5 }, u = uAt(1.2, 0.4), z0 = terrainFor(WB * Math.sin(1.2 * DEG), TR * Math.sin(0.4 * DEG));
    const g = computeLifts(u, cfg, null), plan = idealPlan(u, cfg, null);
    const o = plan && outcome(z0, plan.lifts, IDEAL_TOL);
    ok('±1,5°, 1,2° / 0,4°: il camper è in piano (verde, nessun cuneo) e il suggerimento propone RL 7 + RR 10 cm, che lo portano entro ±0,5°', g.level === true && g.needed === 0 && plan !== null && sig(plan) === '0/0/7/10' && o.err <= 1, plan && sig(plan));
  }
}

console.log(fails ? '\n' + fails + ' test falliti' : '\nTutti i test superati');
process.exit(fails ? 1 : 0);
