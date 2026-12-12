// V1.9: motore acceso (vibrazione, «filtro motori vintage») e camper in viaggio (velocità dal GPS, oltre 10 km/h).
// Prove di calcolo sulle funzioni pure del blocco DRIVE, con misure e posizioni simulate: nessun telefono e nessun camper veri.
import { readFileSync } from 'node:fs';

const html = readFileSync(new URL('../release/index.html', import.meta.url), 'utf8');
const core = html.match(/\/\/ ==== CORE START ====([\s\S]*?)\/\/ ==== CORE END ====/);
const drv = html.match(/\/\/ ==== DRIVE START ====([\s\S]*?)\/\/ ==== DRIVE END ====/);
if (!core || !drv) throw new Error('blocco CORE o DRIVE non trovato');
const D = new Function(core[1] + drv[1] + `; return { DEG, windowStats, vibLevel, blockStats, engineNext, ENGINE_OFF, VIB_ON, VIB_OFF, VIB_ON_MS, VIB_OFF_MS, ENGINE_WIN,
  fixSpeed, driveNext, driveLocked, DRIVE_RESET, DRIVE_ON_KMH, DRIVE_OFF_KMH, DRIVE_STALE_MS, driveDist,
  inclAxis, inclState, INCL_DANGER, INCL_WARN, INCL_MAX,
  geoidN, seaLevelAlt, sunPos, sunWindow, sunRel, sunSide, compass8, camperHeading, doorSun, posePick };`)();

let fails = 0;
const ok = (name, cond, extra = '') => { if (!cond) fails++; console.log((cond ? 'OK   ' : 'FAIL ') + name + (extra ? '  ' + extra : '')); };
const G = 9.80665;
// Generatore ripetibile (stessi numeri a ogni prova)
let seed = 12345;
const rnd = () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff; };
const gauss = () => { let u = 0; for (let i = 0; i < 6; i++) u += rnd(); return (u - 3) / Math.sqrt(0.5); };
// Un secondo di misure a «hz» al secondo: telefono inclinato di pitch°, rumore del sensore «noise» (m/s², per asse),
// vibrazione del motore di ampiezza «amp» (m/s²) a «fz» Hz.
function samples(ms, { hz = 60, pitch = 1, noise = 0.01, amp = 0, fz = 27, t0 = 0, tiltFn = null } = {}) {
  const out = [];
  for (let t = t0; t < t0 + ms; t += 1000 / hz) {
    const p = (tiltFn ? tiltFn(t) : pitch) * D.DEG;
    const a = [Math.sin(p) * G, 0, Math.cos(p) * G];
    const v = amp * Math.sin(2 * Math.PI * fz * t / 1000);
    a[0] += noise * gauss() + v * 0.6; a[1] += noise * gauss() + v * 0.5; a[2] += noise * gauss() + v;
    const mag = Math.hypot(...a);
    out.push({ t, g: a.map(x => x / mag), mag, lin: Math.abs(v) });
  }
  return out;
}

// 1. Misura della vibrazione
const still = samples(3000), idle = samples(3000, { amp: 0.25 }), idle2 = samples(3000, { amp: 0.28, fz: 13 });
const vS = D.vibLevel(still, 3000), vI = D.vibLevel(idle, 3000), vI2 = D.vibLevel(idle2, 3000);
ok('telefono fermo (rumore 0,01 m/s²): vibrazione sotto la soglia di spegnimento', vS < D.VIB_OFF, vS.toFixed(3));
ok('motore al minimo (0,25 m/s² a 27 Hz): vibrazione sopra la soglia di accensione', vI > D.VIB_ON, vI.toFixed(3));
ok('APK 1.1: soglie fisse 0,3 (accensione) e 0,1 (spegnimento), misurate sul camper', D.VIB_ON === 0.3 && D.VIB_OFF === 0.1);
ok('motore più dolce (0,28 m/s² a 13 Hz): sopra la soglia', vI2 > D.VIB_ON, vI2.toFixed(3));
ok('troppe poche misure: non misurabile (null)', D.vibLevel(samples(100, { hz: 20 }), 100) === null);
ok('misure distanti più di 0,2 s non contano (24 misure a 4 al secondo: nessuna coppia valida)', D.vibLevel(samples(6000, { hz: 4, amp: 0.25 }), 6000, 6000) === null);

// 2. «Filtro motori vintage»: la media a blocchi tiene ferma la bolla
const ws = D.windowStats(idle, 3000, 800), bs = D.blockStats(idle, 3000, D.ENGINE_WIN);
ok('media normale con il motore: la dispersione supera 0,5° (sembrerebbe «in movimento»)', ws.spread > 0.5, ws.spread.toFixed(2) + '°');
ok('media a blocchi con il motore: dispersione sotto 0,35° (si può anche memorizzare un piano)', bs.spread < 0.35, bs.spread.toFixed(3) + '°');
const pB = Math.atan2(bs.g[0], bs.g[2]) / D.DEG;
ok('media a blocchi: l’inclinazione resta giusta (1,0° ± 0,05°)', Math.abs(pB - 1) < 0.05, pB.toFixed(3) + '°');
ok('media a blocchi: lin non si usa (null)', bs.lin === null);
const moved = samples(3000, { amp: 0.25, tiltFn: t => 1 + 3 * t / 1000 });   // il camper si inclina di 3° al secondo
ok('media a blocchi: un movimento vero si vede ancora (dispersione > 0,5°)', D.blockStats(moved, 3000, D.ENGINE_WIN).spread > 0.5);
ok('media a blocchi: con meno di 3 blocchi pieni → null', D.blockStats(samples(400), 400, 400) === null);

// 3. Stato del motore: accensione dopo 2 s, spegnimento dopo 1,5 s, niente lampeggi (APK 1.1: soglie 0,3 e 0,1 misurate da Tiziano)
let e = D.ENGINE_OFF, t = 0;
const run = (vib, ms, steady = true) => { for (const end = t + ms; t < end; t += 100) e = D.engineNext(e, vib, steady, t); return e.on; };
ok('vibrazione forte per 1,5 s: ancora spento', run(0.4, 1500) === false);
ok('…per 2,1 s di fila: acceso', run(0.4, 600) === true);
ok('una pausa di 1 s sotto la soglia: resta acceso', run(0.01, 1000) === true);
ok('fra le due soglie: resta acceso', run(0.2, 10000) === true);
ok('V1.10: sotto la soglia per 1,4 s: ancora acceso', (run(0.4, 500), run(0.01, 1400)) === true);
ok('V1.10: sotto la soglia per 1,5 s di fila: spento (con la misura di 0,5 s, circa 2 s dopo la fine della vibrazione)', run(0.01, 200) === false);
ok('V1.10: misura della vibrazione su mezzo secondo, media del filtro di 1 secondo', D.VIB_OFF_MS === 1500 && D.ENGINE_WIN === 1000);
ok('fra le due soglie da spento: resta spento', run(0.2, 10000) === false);
ok('vibrazione forte ma telefono mosso con la mano (non fermo in media): resta spento', run(0.5, 5000, false) === false);
e = D.ENGINE_OFF; run(0.4, 2500);
ok('senza misure (null): spento subito', D.engineNext(e, null, true, t).on === false);
let flips = 0, last = false; e = D.ENGINE_OFF;
for (let i = 0; i < 600; i++) { e = D.engineNext(e, i % 20 < 10 ? 0.4 : 0.01, true, i * 100); if (e.on !== last) { flips++; last = e.on; } }
ok('vibrazione a singhiozzo (1 s sì, 1 s no) per un minuto: mai acceso', flips === 0, flips + ' cambi');

// 4. Velocità dal GPS
const fix = (ts, lat, lon, speed = null, acc = 5) => ({ ts, lat, lon, speed, acc });
ok('coords.speed 3 m/s = 10,8 km/h', Math.abs(D.fixSpeed(fix(0, 45, 9, 3)) - 10.8) < 1e-9);
ok('posizione imprecisa (80 m): velocità sconosciuta', D.fixSpeed(fix(0, 45, 9, 5, 80)) === null);
const m100 = 100 / 111195;   // 100 m verso nord in gradi
ok('senza coords.speed: 100 m in 10 s = 36 km/h', Math.abs(D.fixSpeed(fix(10000, 45 + m100, 9), fix(0, 45, 9)) - 36) < 0.2);
ok('senza coords.speed, da fermo: 6 m in 1 s con errore 5+5 m → sconosciuta (non 21 km/h)', D.fixSpeed(fix(1000, 45 + 6 / 111195, 9), fix(0, 45, 9)) === null);
ok('senza coords.speed e senza posizione precedente: sconosciuta', D.fixSpeed(fix(0, 45, 9)) === null);
ok('senza coords.speed, posizioni a 20 s: sconosciuta', D.fixSpeed(fix(20000, 45 + m100, 9), fix(0, 45, 9)) === null);

// 5. Blocco: oltre 40 km/h per 2 posizioni, libero sotto 35 (APK 2.4, Tiziano), libero senza dati da 20 s
let st = D.DRIVE_RESET;
const go = (kmh, now) => (st = D.driveNext(st, kmh, now), D.driveLocked(st, now));
ok('fermo: libero', go(0, 0) === false);
ok('41 km/h una volta: ancora libero (serve conferma)', go(41, 1000) === false);
ok('41 km/h due volte di fila: bloccato', go(41, 2000) === true);
ok('esattamente 40 km/h: non è «oltre», ma da bloccato resta bloccato', go(40, 3000) === true);
ok('37 km/h: resta bloccato (fra 35 e 40)', go(37, 4000) === true);
ok('30 km/h: libero, torna la schermata di prima', go(30, 5000) === false);
ok('37 km/h da libero: resta libero', go(37, 6000) === false);
ok('41 poi 37 poi 41: la conferma ricomincia (ancora libero)', (go(41, 7000), go(37, 8000), go(41, 9000)) === false);
ok('…e alla seconda di fila si blocca', go(41, 10000) === true);
ok('velocità sconosciuta (null): resta com’era', go(null, 11000) === true);
ok('nessuna posizione per 19 s: ancora bloccato', D.driveLocked(st, 10000 + 19000) === true);
ok('nessuna posizione per più di 20 s: libero (senza dati niente sfondo scuro)', D.driveLocked(st, 10000 + D.DRIVE_STALE_MS + 1) === false);
ok('soglie: oltre 40 km/h, sotto 35 km/h', D.DRIVE_ON_KMH === 40 && D.DRIVE_OFF_KMH === 35);
ok('mai una posizione: libero', D.driveLocked(D.DRIVE_RESET, 0) === false);
// Un viaggio simulato: parte, 90 km/h, rallenta, riparte, parcheggio
st = D.DRIVE_RESET;
const trip = [0, 4, 20, 45, 60, 90, 90, 38, 30, 0, 0, 50, 60, 70, 36, 20, 0];
const seen = trip.map((v, i) => go(v, i * 1000) ? 'X' : '.').join('');
ok('viaggio simulato: bloccato alla seconda posizione oltre 40 (45, 60 km/h), resta bloccato a 38, libero a 30, di nuovo bloccato, resta a 36, libero a 20 e al parcheggio', seen === '....XXXX....XXX..', seen);


// engineNext con soglie diverse da quelle fisse (le accetta ancora come parametri)
{
  let e = D.ENGINE_OFF;
  for (let t = 0; t <= 3000; t += 100) e = D.engineNext(e, 0.1, true, t, 0.2, 0.15);
  ok('APK: con la soglia di accensione a 0,2 una vibrazione di 0,1 non accende il motore', e.on === false);
  e = D.ENGINE_OFF;
  for (let t = 0; t <= 3000; t += 100) e = D.engineNext(e, 0.25, true, t, 0.2, 0.15);
  ok('APK: sopra 0,2 per più di 2 s il motore si accende', e.on === true);
  for (let t = 3100; t <= 6000; t += 100) e = D.engineNext(e, 0.17, true, t, 0.2, 0.15);
  ok('APK: fra spegnimento (0,15) e accensione (0,2) resta acceso', e.on === true);
  for (let t = 6100; t <= 8000; t += 100) e = D.engineNext(e, 0.1, true, t, 0.2, 0.15);
  ok('APK: sotto 0,15 per più di 1,5 s si spegne', e.on === false);
}

// ---------- APK 2.2: inclinometro (pericolo oltre 20° di lato e 25° di pendenza, scelte di Tiziano) ----------
{
  ok('soglie: pericolo 20° laterale e 25° pendenza, giallo da 10° e 15°, quadrante ±60°', D.INCL_DANGER.roll === 20 && D.INCL_DANGER.pitch === 25 && D.INCL_WARN.roll === 10 && D.INCL_WARN.pitch === 15 && D.INCL_MAX === 60);
  let s = D.inclState(0.4, -0.3, null);
  ok('quasi in piano: «Stabile», direzioni dritto/in piano, 0°', s.zone === 'ok' && !s.danger && s.roll.dir === 'flat' && s.pitch.dir === 'flat' && s.roll.shown === 0, JSON.stringify(s));
  s = D.inclState(15, 1.2, null);
  ok('15° di salita e 1° verso destra: pendenza ancora verde (il giallo parte sopra 15°)', s.pitch.zone === 'ok' && s.pitch.dir === 'up' && s.pitch.shown === 15 && s.roll.dir === 'right', JSON.stringify(s.pitch));
  ok('la salita (muso su) gira lancetta e disegno in senso antiorario; verso destra in senso orario', s.pitch.needle === -15 && s.roll.needle > 0);
  s = D.inclState(-16, -12, null);
  ok('discesa 16° e 12° verso sinistra: tutti e due gialli, «Attenzione»', s.zone === 'warn' && s.pitch.dir === 'down' && s.roll.dir === 'left' && s.pitch.zone === 'warn' && s.roll.zone === 'warn');
  s = D.inclState(0, 20, null);
  ok('esattamente 20° di lato: non ancora pericolo', !s.danger);
  s = D.inclState(0, 20.3, null);
  ok('20,3° di lato: pericolo', s.danger && s.roll.danger && s.zone === 'danger' && !s.pitch.danger);
  s = D.inclState(0, 19.5, s);
  ok('isteresi: da pericolo, a 19,5° resta pericolo', s.roll.danger);
  s = D.inclState(0, 18.9, s);
  ok('...a 18,9° (più di 1° sotto) il pericolo finisce', !s.roll.danger && s.roll.zone === 'warn');
  s = D.inclState(25.4, 0, null);
  ok('25,4° di pendenza: pericolo; 24,9° da zero no', s.pitch.danger && !D.inclState(24.9, 0, null).pitch.danger);
  s = D.inclState(-70, 75, null);
  ok('oltre il quadrante: lancetta ferma a ±60°, numero vero', s.pitch.needle === 60 && s.roll.needle === 60 && s.roll.shown === 75 && s.danger);
}

{ // APK 2.2: quota sul livello del mare (geoide EGM96 a 1°) e sole della pagina Confort
  const n = D.geoidN(41.9, 12.5);
  ok('geoide a Roma: circa 48 m (EGM96 a 15′: 48,5)', Math.abs(n - 48.5) < 1.5, n.toFixed(2));
  ok('geoide a Milano circa 42,5 m, a Palermo circa 43,3 m', Math.abs(D.geoidN(45.46, 9.19) - 42.5) < 2.5 && Math.abs(D.geoidN(38.12, 13.36) - 43.3) < 1.5);
  ok('geoide: India (minimo, circa −100 m) e longitudine negativa uguale a +360', D.geoidN(5, 78) < -90 && Math.abs(D.geoidN(40, -3) - D.geoidN(40, 357)) < 1e-9);
  ok('quota GPS 360 m a Roma → circa 312 m sul mare', Math.abs(D.seaLevelAlt(360, 41.9, 12.5) - 311.7) < 1.5);
  ok('geoide ai poli e a 180° senza errori', Number.isFinite(D.geoidN(90, 0)) && Number.isFinite(D.geoidN(-90, 179.9)) && Number.isFinite(D.geoidN(10, 180)));
  // ora di Roma d’inverno: UTC+1
  const cet = (y, mo, d, h, mi) => Date.UTC(y, mo, d, h - 1, mi);
  const w = D.sunWindow(2026, 11, 12, 41.9, 12.5, cet);
  const ss = new Date(w.sunset), ssMin = (ss.getUTCHours() + 1) * 60 + ss.getUTCMinutes();
  ok('Roma, 12 dicembre: tramonto fra 16:35 e 16:43', ssMin >= 16 * 60 + 35 && ssMin <= 16 * 60 + 43, (ssMin / 60 | 0) + ':' + ssMin % 60);
  ok('...nella finestra 16:00–19:30 il sole c’è solo fino al tramonto (16:00–16:30, 4 punti su 19)', w.pts.length === 19 && w.up.length === 4 && w.up.every(p => p.ms < w.sunset));
  ok('...verso sud-ovest (azimut fra 225° e 245°)', w.mean > 225 && w.mean < 245, w.mean.toFixed(1));
  const noon = D.sunPos(Date.UTC(2026, 11, 12, 11, 12), 41.9, 12.5);
  ok('Roma, mezzogiorno solare: sole a sud (180° ± 3°), alto circa 25°', Math.abs(noon.az - 180) < 3 && Math.abs(noon.el - 25) < 1.5, noon.az.toFixed(1) + ' ' + noon.el.toFixed(1));
  const eq = D.sunPos(Date.UTC(2026, 2, 20, 12, 7), 0, 0);
  ok('equinozio all’equatore a mezzogiorno: sole quasi allo zenit', eq.el > 88);
  const sw = D.sunWindow(2026, 5, 21, 41.9, 12.5, (y, mo, d, h, mi) => Date.UTC(y, mo, d, h - 2, mi));
  ok('Roma, 21 giugno: sole per tutta la finestra 16:00–19:00 (19 punti), tramonto dopo le 20:40', sw.up.length === 19 && new Date(sw.sunset).getUTCHours() + 2 >= 20);
  ok('...verso ovest alle 19:00 (azimut 280°–295°)', sw.pts[18].az > 280 && sw.pts[18].az < 295, sw.pts[18].az.toFixed(1));
  const ds = D.doorSun(w, 140);   // 12 dicembre a Roma, sole a sud-ovest (circa 235°): muso a 140° → sole a destra, sulla porta
  ok('porta sul lato destro: muso a 140°, il sole ci batte dalle 16:00 al tramonto', ds && ds.from === w.up[0].ms && ds.to === w.sunset);
  ok('...muso a 50° (sole dietro) o a 320° (sole a sinistra): niente sole sulla porta', D.doorSun(w, 50) === null && D.doorSun(w, 320) === null);
  ok('...senza bussola o senza sole: niente avviso', D.doorSun(w, null) === null && D.doorSun({ up: [] }, 140) === null);
  const dsj = D.doorSun(sw, 180);
  ok('21 giugno, muso a sud: sole sulla porta (a ovest) fino alle 19:00', dsj && new Date(dsj.to).getUTCHours() + 2 === 19 && new Date(dsj.to).getUTCMinutes() === 0);
  ok('pose 3D (8 a 45°): sole a destra → si vede il lato destro di tre quarti davanti (45); sole dietro → retro destra (135); davanti → davanti sinistra (315); a sinistra → retro sinistra (225)',
    D.posePick(90) === 45 && D.posePick(180) === 135 && D.posePick(0) === 315 && D.posePick(270) === 225);
  ok('8 pose: sole dietro a destra (135) → fianco destro (90); 325 → fianco sinistro (270); 225 → retro (180); 45 → fronte (0)', D.posePick(135) === 90 && D.posePick(325) === 270 && D.posePick(225) === 180 && D.posePick(45) === 0);
  ok('lato del sole: 230° col muso a 50° → dietro; muso a 140° → a destra; muso a 320° → a sinistra',
    D.sunSide(D.sunRel(230, 50)) === 'dietro' && D.sunSide(D.sunRel(230, 140)) === 'a destra' && D.sunSide(D.sunRel(230, 320)) === 'a sinistra');
  ok('punti cardinali: 0 N, 44 NE, 230 SO, 359 N, −90 O', D.compass8(0) === 'N' && D.compass8(44) === 'NE' && D.compass8(230) === 'SO' && D.compass8(359) === 'N' && D.compass8(-90) === 'O');
  // bussola: telefono piatto, alpha in senso antiorario
  const h = (a, b, g, m) => Math.round(D.camperHeading(a, b, g, m));
  ok('telefono piatto verso la cabina: alpha 0 → muso a nord, alpha 90 → ovest (270)', h(0, 0, 0, 'front') === 0 && h(90, 0, 0, 'front') === 270);
  ok('telefono piatto con la parte alta verso destra: alpha 0 → muso a ovest (270); verso sinistra → est (90)', h(0, 0, 0, 'right') === 270 && h(0, 0, 0, 'left') === 90);
  ok('telefono in piedi (beta 90) con lo schermo verso chi guida, alpha 0 → muso a nord; alpha 270 → est', h(0, 90, 0, 'up') === 0 && h(270, 90, 0, 'up') === 90);
  ok('telefono piatto inclinato di 10° (camper in pendenza): direzione quasi uguale', Math.abs(h(30, 10, -8, 'front') - 330) <= 2);
  ok('telefono in piedi ma letto come piatto: direzione incerta (null)', D.camperHeading(0, 90, 0, 'front') === null);
}

console.log(fails ? '\n' + fails + ' controlli falliti.' : '\nTutti i controlli superati.');
process.exit(fails ? 1 : 0);
