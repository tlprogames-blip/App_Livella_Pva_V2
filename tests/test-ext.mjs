import { readFileSync } from 'node:fs';

const html = readFileSync(new URL('../release/index.html', import.meta.url), 'utf8');
const core = html.match(/\/\/ ==== CORE START ====([\s\S]*?)\/\/ ==== CORE END ====/)[1];
const parsers = html.match(/\/\/ ==== PARSERS START ====([\s\S]*?)\/\/ ==== PARSERS END ====/)[1];
const A = new Function(core + parsers + '; return {DEG,G0,ORIENTS,AXIS_DIR,mountMatrix,deviceToVehicle,vehicleToDevice,matVec,transpose,norm3,chassisUp,tiltAngles,computeLifts,simDeviceVector,normUuid,makeTextParser,makeWitParser,makeCustomParser,makeParser,UNIT_MS2};')();
const { DEG, G0, ORIENTS, AXIS_DIR, mountMatrix, deviceToVehicle, vehicleToDevice, matVec, transpose, norm3, chassisUp, tiltAngles, computeLifts, simDeviceVector, normUuid, makeTextParser, makeWitParser, makeCustomParser, makeParser } = A;

let fails = 0;
const ok = (name, cond, extra = '') => { if (!cond) fails++; console.log((cond ? 'OK   ' : 'FAIL ') + name + (extra ? '  ' + extra : '')); };
const near = (a, b, tol) => Math.abs(a - b) <= tol;
const nearV = (a, b, tol) => a.every((v, i) => near(v, b[i], tol));
const bytes = (...a) => Uint8Array.from(a.flat());
const txt = s => new TextEncoder().encode(s);

// ---------- Montaggio ----------
{
  const phone = { front: ['right', 'up'], right: ['rear', 'up'], rear: ['left', 'up'], left: ['front', 'up'] };
  const vs = [[0.1, -0.2, 0.97], [-0.3, 0.05, 0.9], [0.01, 0.4, -0.7], [1, 2, 3]];
  let good = true;
  for (const o of ORIENTS) {
    const M = mountMatrix(...phone[o]);
    for (const v of vs) if (!nearV(deviceToVehicle(v, M), deviceToVehicle(v, o), 1e-12)) good = false;
  }
  ok('i 4 orientamenti del telefono coincidono con la matrice di montaggio', good);
}
{
  const dirs = Object.keys(AXIS_DIR);
  let valid = 0, invalid = 0, good = true;
  for (const x of dirs) for (const z of dirs) {
    const M = mountMatrix(x, z);
    if (!M) { invalid++; continue; }
    valid++;
    const R = M, Rt = transpose(M);
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) {
      const dot = R[i][0] * R[j][0] + R[i][1] * R[j][1] + R[i][2] * R[j][2];
      if (!near(dot, i === j ? 1 : 0, 1e-12)) good = false;
    }
    const det = R[0][0] * (R[1][1] * R[2][2] - R[1][2] * R[2][1]) - R[0][1] * (R[1][0] * R[2][2] - R[1][2] * R[2][0]) + R[0][2] * (R[1][0] * R[2][1] - R[1][1] * R[2][0]);
    if (!near(det, 1, 1e-12)) good = false;
    const v = [0.3, -0.5, 0.8];
    if (!nearV(vehicleToDevice(deviceToVehicle(v, M), M), v, 1e-12)) good = false;
    if (!nearV(matVec(Rt, matVec(R, v)), v, 1e-12)) good = false;
  }
  ok('24 montaggi validi, ortogonali, determinante +1, andata e ritorno', valid === 24 && good, 'validi ' + valid);
  ok('12 coppie di assi non valide rifiutate', invalid === 12 && mountMatrix('front', 'rear') === null && mountMatrix('up', 'up') === null && mountMatrix('x', 'up') === null && mountMatrix(undefined, undefined) === null, 'non valide ' + invalid);
}
{
  const s = Math.sin(5 * DEG), c = Math.cos(5 * DEG);
  const t1 = tiltAngles(chassisUp([s, 0, c], mountMatrix('front', 'up'), null));
  ok('sensore piatto, freccia avanti: muso su 5° → pitch +5', near(t1.pitch, 5, 1e-9) && near(t1.roll, 0, 1e-9));
  const t2 = tiltAngles(chassisUp([0, -s, c], mountMatrix('left', 'up'), null));
  ok('freccia verso sinistra: muso su 5° → y negativo → pitch +5', near(t2.pitch, 5, 1e-9) && near(t2.roll, 0, 1e-9));
  const t3 = tiltAngles(chassisUp([s, 0, -c], mountMatrix('front', 'down'), null));
  ok('sensore capovolto (Z giù): muso su 5° → pitch +5', near(t3.pitch, 5, 1e-9) && near(t3.roll, 0, 1e-9));
  const t4 = tiltAngles(chassisUp([0, Math.sin(3 * DEG), Math.cos(3 * DEG)], mountMatrix('front', 'up'), null));
  ok('lato sinistro su 3° → roll +3', near(t4.roll, 3, 1e-9) && near(t4.pitch, 0, 1e-9));
  const t5 = tiltAngles(chassisUp([1, 0, 0], mountMatrix('up', 'front'), null));
  ok('montato di taglio (X su, Z avanti): gravità sull’asse X = camper in piano', near(t5.pitch, 0, 1e-9) && near(t5.roll, 0, 1e-9));
  const t6 = tiltAngles(chassisUp([Math.cos(4 * DEG), 0, Math.sin(4 * DEG)], mountMatrix('up', 'front'), null));
  ok('montato di taglio: muso su 4° → Z del sensore (avanti) sale → pitch +4', near(t6.pitch, 4, 1e-9) && near(t6.roll, 0, 1e-9));
}
{
  // andata e ritorno per tutti i montaggi con inclinazioni casuali, con piano memorizzato
  let worst = 0;
  const dirs = Object.keys(AXIS_DIR);
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (const x of dirs) for (const z of dirs) {
    const M = mountMatrix(x, z); if (!M) continue;
    for (let k = 0; k < 20; k++) {
      const p = (rnd() - 0.5) * 16, r = (rnd() - 0.5) * 16;
      const gd = simDeviceVector(p, r, M);
      const planeAtRef = { ref: deviceToVehicle(simDeviceVector(0, 0, M), M) };
      const t = tiltAngles(chassisUp(gd, M, planeAtRef));
      worst = Math.max(worst, Math.abs(t.pitch - p), Math.abs(t.roll - r));
    }
  }
  ok('con un piano memorizzato, pitch e roll tornano per tutti i montaggi', worst < 0.02, 'errore massimo ' + worst.toExponential(2) + '°');
}

// ---------- UUID ----------
ok('normUuid: codice corto', normUuid('ffe5') === 0xffe5 && normUuid('0xFFE5') === 0xffe5 && normUuid(' FFE5 ') === 0xffe5);
ok('normUuid: 32 bit', normUuid('0000ffe5') === 0xffe5);
ok('normUuid: completo in minuscolo', normUuid('6E400001-B5A3-F393-E0A9-E50E24DCCA9E') === '6e400001-b5a3-f393-e0a9-e50e24dcca9e');
ok('normUuid: non validi', normUuid('xyz') === null && normUuid('') === null && normUuid(undefined) === null && normUuid('ffe') === null && normUuid('6e400001b5a3f393e0a9e50e24dcca9e') === null);

// ---------- Parser testo ----------
{
  const p = makeTextParser('g', 0);
  const o1 = p.push(txt('0.012,-0.034,0.998\n0.0'));
  const o2 = p.push(txt('13,-0.033,0.997\r\n'));
  ok('testo: riga spezzata fra due notifiche', o1.length === 1 && o2.length === 1 && near(o2[0].a[0], 0.013 * G0, 1e-9) && near(o2[0].a[2], 0.997 * G0, 1e-9));
  ok('testo: g → m/s²', near(o1[0].a[2], 0.998 * G0, 1e-9));
}
{
  const p = makeTextParser('auto', 0);
  const lines = []; for (let i = 0; i < 9; i++) lines.push('0.01,-0.02,0.' + (990 + i));
  const out = p.push(txt(lines.join('\n') + '\n'));
  ok('testo auto: riconosce g e consegna anche le prime righe', p.stats.unit === 'g' && out.length === 9 && near(out[0].a[2], 0.990 * G0, 1e-9), 'unità ' + p.stats.unit + ', campioni ' + out.length);
  const p2 = makeTextParser('auto', 0);
  const o2 = p2.push(txt(Array.from({ length: 8 }, () => '0.1,-0.2,9.79').join('\n') + '\n'));
  ok('testo auto: riconosce m/s²', p2.stats.unit === 'ms2' && o2.length === 8 && near(o2[0].a[2], 9.79, 1e-9));
  const p3 = makeTextParser('auto', 0);
  const o3 = p3.push(txt(Array.from({ length: 8 }, () => '12,-34,998').join('\n') + '\n'));
  ok('testo auto: riconosce mg', p3.stats.unit === 'mg' && o3.length === 8 && near(o3[0].a[2], 998 * G0 / 1000, 1e-9));
  const p4 = makeTextParser('auto', 0);
  const o4 = p4.push(txt(Array.from({ length: 8 }, () => '0,0,0.01').join('\n') + '\n'));
  ok('testo auto: unità non riconosciute → nessuna misura e una nota', o4.length === 0 && /Unità non riconosciute/.test(p4.stats.note));
}
{
  const p = makeTextParser('g', 1);
  const o = p.push(txt('123456,0.01,-0.02,0.99\n'));
  ok('testo: salta la colonna iniziale', o.length === 1 && near(o[0].a[0], 0.01 * G0, 1e-9) && near(o[0].a[1], -0.02 * G0, 1e-9));
  const q = makeTextParser('g', 0);
  const o2 = q.push(txt('ax=0.012 ay=-0.034 az=0.998\nax,ay,az\n1e-2,-3.4E-2,9.8e-1\n0.5,0.5\n'));
  ok('testo: etichette, intestazione ignorata, esponenti, righe corte contate', o2.length === 2 && near(o2[1].a[1], -0.034 * G0, 1e-9) && q.stats.bad === 1, 'campioni ' + o2.length + ' scartate ' + q.stats.bad);
  const r = makeTextParser('g', 0);
  const o3 = r.push(txt('0,0,1\n'.repeat(500)));
  ok('testo: molte righe in un colpo', o3.length === 500);
  const longJunk = makeTextParser('g', 0);
  longJunk.push(txt('x'.repeat(1000)));
  const o4 = longJunk.push(txt('\n0,0,1\n'));
  ok('testo: righe lunghissime senza a capo non bloccano', o4.length === 1);
}

// ---------- Parser WitMotion ----------
const s16le = v => { const x = Math.round(v) & 0xffff; return [x & 0xff, x >> 8]; };
const witPacket = (a, w = [0, 0, 0], ang = [0, 0, 0]) => [0x55, 0x61, ...a.flatMap(g => s16le(g / 16 * 32768)), ...w.flatMap(x => s16le(x / 2000 * 32768)), ...ang.flatMap(x => s16le(x / 180 * 32768))];
const witOld = (flag, raw) => { const b = [0x55, flag, ...raw.flatMap(s16le), 0x00, 0x00]; b.push(b.reduce((s, x) => s + x, 0) & 0xff); return b; };
{
  const lsb = 16 / 32768 * G0;
  const p = makeWitParser();
  const pk = witPacket([0.0123, -0.0345, 0.9987], [1, 2, 3], [4, 5, 6]);
  ok('WitMotion: pacchetto da 20 byte', pk.length === 20);
  const o = p.push(bytes(pk));
  ok('WitMotion: accelerazione letta con la precisione di 1 LSB', o.length === 1 && near(o[0].a[0], 0.0123 * G0, lsb) && near(o[0].a[1], -0.0345 * G0, lsb) && near(o[0].a[2], 0.9987 * G0, lsb));
  const q = makeWitParser();
  const a1 = q.push(bytes(pk.slice(0, 12))), a2 = q.push(bytes(pk.slice(12)));
  ok('WitMotion: pacchetto spezzato in due notifiche', a1.length === 0 && a2.length === 1 && near(a2[0].a[2], 0.9987 * G0, lsb));
  const r = makeWitParser();
  const two = r.push(bytes(pk, witPacket([0, 0, 1])));
  ok('WitMotion: due pacchetti in una notifica', two.length === 2 && near(two[1].a[2], G0, lsb));
  // V2.0: il WT9011DCL-BT50 (Bluetooth 5.0) da 50 Hz in su manda più pacchetti in una notifica (4 a 100 Hz), anche con l’ultimo spezzato
  const bt50 = makeWitParser(), pk4 = [0.1, 0.2, 0.3, 0.4].flatMap(x => witPacket([x, 0, 1])), pk5 = witPacket([0.5, 0, 1]);
  const n1 = bt50.push(bytes(pk4, pk5.slice(0, 9))), n2 = bt50.push(bytes(pk5.slice(9), pk4));
  ok('WT9011DCL-BT50: 4 pacchetti in una notifica e il quinto spezzato fra due notifiche, nessuno perso né inventato', n1.length === 4 && n2.length === 5 && near(n1[3].a[0], 0.4 * G0, lsb) && near(n2[0].a[0], 0.5 * G0, lsb) && bt50.stats.bad === 0, n1.length + '+' + n2.length);
  const g = makeWitParser();
  const o3 = g.push(bytes([0x00, 0xff, 0x12], pk));
  ok('WitMotion: ritrova l’intestazione dopo byte spuri', o3.length === 1 && g.stats.bad >= 3);
  const n = makeWitParser();
  const on = n.push(bytes(witPacket([-0.5, -1.25, -15.9])));
  ok('WitMotion: valori negativi', near(on[0].a[0], -0.5 * G0, lsb) && near(on[0].a[1], -1.25 * G0, lsb) && near(on[0].a[2], -15.9 * G0, lsb));
  const old = makeWitParser();
  const oo = old.push(bytes(witOld(0x51, [Math.round(0.1 / 16 * 32768), Math.round(-0.2 / 16 * 32768), Math.round(0.97 / 16 * 32768)])));
  ok('WitMotion: pacchetto vecchio 0x51 con somma di controllo', oo.length === 1 && near(oo[0].a[2], 0.97 * G0, lsb));
  const bad = makeWitParser();
  const pb = witOld(0x51, [100, 200, 300]); pb[10] ^= 0x5a;
  ok('WitMotion: somma di controllo errata scartata', bad.push(bytes(pb)).length === 0);
  const gyro = makeWitParser();
  const mix = gyro.push(bytes(witOld(0x52, [10, 20, 30]), witOld(0x53, [1, 2, 3]), witPacket([0, 0, 1])));
  ok('WitMotion: pacchetti giroscopio e angoli saltati senza perdere il passo', mix.length === 1 && near(mix[0].a[2], G0, lsb));
  const garbage = makeWitParser();
  let big = 0;
  for (let i = 0; i < 2000; i++) big += garbage.push(bytes([i & 0xff, (i * 7) & 0xff, 0x55])).length;
  // ogni misura consuma almeno 11 byte del flusso: oltre questo limite il parser starebbe inventando dati
  ok('WitMotion: rumore casuale → poche misure spurie, mai più di una ogni 11 byte', big === garbage.stats.packets && big <= Math.floor(6000 / 11), 'misure spurie ' + big);
  const after = garbage.push(bytes(witPacket([0, 0, 1]), witPacket([0, 0, 1]), witPacket([0, 0, 1])));
  ok('WitMotion: dopo il rumore ritrova i pacchetti buoni', after.length >= 2 && near(after[after.length - 1].a[2], G0, lsb), 'ritrovati ' + after.length);
}

// ---------- Parser personalizzato ----------
{
  const mk = (fmt, offset, div, unit) => makeCustomParser({ fmt, offset, div, unit });
  const i16le = (...v) => v.flatMap(s16le);
  let p = mk('i16le', 2, 16384, 'g');
  let o = p.push(bytes([0xaa, 0xbb], i16le(200, -500, 16300)));
  ok('personalizzato: interi 16 bit little-endian da offset 2', o.length === 1 && near(o[0].a[0], 200 / 16384 * G0, 1e-9) && near(o[0].a[1], -500 / 16384 * G0, 1e-9) && near(o[0].a[2], 16300 / 16384 * G0, 1e-9));
  p = mk('i16be', 0, 16384, 'g');
  o = p.push(bytes([0x00, 0xc8, 0xfe, 0x0c, 0x3f, 0xac]));
  ok('personalizzato: interi 16 bit big-endian', o.length === 1 && near(o[0].a[0], 200 / 16384 * G0, 1e-9) && near(o[0].a[1], -500 / 16384 * G0, 1e-9) && near(o[0].a[2], 16300 / 16384 * G0, 1e-9));
  const f = new DataView(new ArrayBuffer(12)); f.setFloat32(0, 0.1, true); f.setFloat32(4, -0.2, true); f.setFloat32(8, 9.75, true);
  p = mk('f32le', 0, 1, 'ms2');
  o = p.push(new Uint8Array(f.buffer));
  ok('personalizzato: decimali 32 bit in m/s²', o.length === 1 && near(o[0].a[2], 9.75, 1e-6) && near(o[0].a[1], -0.2, 1e-6));
  const fb = new DataView(new ArrayBuffer(12)); fb.setFloat32(0, 0.1, false); fb.setFloat32(4, -0.2, false); fb.setFloat32(8, 0.98, false);
  p = mk('f32be', 0, 1, 'g');
  o = p.push(new Uint8Array(fb.buffer));
  ok('personalizzato: decimali big-endian in g', o.length === 1 && near(o[0].a[2], 0.98 * G0, 1e-5));
  p = mk('i16le', 4, 16384, 'g');
  o = p.push(bytes(i16le(1, 2, 3)));
  ok('personalizzato: notifica troppo corta → nota', o.length === 0 && /troppo corta/.test(p.stats.note));
  p = mk('f32le', 0, 1, 'g');
  const nan = new DataView(new ArrayBuffer(12)); nan.setFloat32(0, NaN, true);
  ok('personalizzato: NaN scartato', p.push(new Uint8Array(nan.buffer)).length === 0);
  const sub = new Uint8Array([9, 9, ...i16le(0, 0, 16384), 7]).subarray(2, 8);
  ok('personalizzato: vista con byteOffset diverso da zero', mk('i16le', 0, 16384, 'g').push(sub)[0].a[2] > 9.8 - 1e-9);
}
{
  const e = { profile: 'text', unit: 'g', skip: 0, cFmt: 'i16le', cOff: 0, cDiv: 16384, cUnit: 'g' };
  ok('makeParser sceglie il parser giusto', makeParser('witmotion', e).stats.packets === 0 && makeParser('custom', e).stats.packets === 0 && makeParser('text', e).stats.lines === 0);
}

console.log(fails ? '\n' + fails + ' PROVE FALLITE' : '\nTutte le prove sono passate');
process.exit(fails ? 1 : 0);
