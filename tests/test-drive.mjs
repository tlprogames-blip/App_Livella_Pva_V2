// V1.9: motore acceso (vibrazione, «filtro motori vintage») e camper in viaggio (velocità dal GPS, oltre 10 km/h).
// Prove di calcolo sulle funzioni pure del blocco DRIVE, con misure e posizioni simulate: nessun telefono e nessun camper veri.
import { readFileSync } from 'node:fs';

const html = readFileSync(new URL('../release/index.html', import.meta.url), 'utf8');
const core = html.match(/\/\/ ==== CORE START ====([\s\S]*?)\/\/ ==== CORE END ====/);
const drv = html.match(/\/\/ ==== DRIVE START ====([\s\S]*?)\/\/ ==== DRIVE END ====/);
if (!core || !drv) throw new Error('blocco CORE o DRIVE non trovato');
const D = new Function(core[1] + drv[1] + `; return { DEG, windowStats, vibLevel, blockStats, engineNext, ENGINE_OFF, VIB_ON, VIB_OFF, VIB_ON_MS, VIB_OFF_MS, ENGINE_WIN,
  fixSpeed, driveNext, driveLocked, DRIVE_RESET, DRIVE_ON_KMH, DRIVE_OFF_KMH, DRIVE_STALE_MS, driveDist };`)();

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

// 5. Blocco: oltre 10 km/h per 2 posizioni, libero sotto 8, libero senza dati da 20 s
let st = D.DRIVE_RESET;
const go = (kmh, now) => (st = D.driveNext(st, kmh, now), D.driveLocked(st, now));
ok('fermo: libero', go(0, 0) === false);
ok('11 km/h una volta: ancora libero (serve conferma)', go(11, 1000) === false);
ok('11 km/h due volte di fila: bloccato', go(11, 2000) === true);
ok('esattamente 10 km/h: non è «oltre», ma da bloccato resta bloccato', go(10, 3000) === true);
ok('9 km/h: resta bloccato (fra 8 e 10)', go(9, 4000) === true);
ok('7 km/h: libero, torna la bolla', go(7, 5000) === false);
ok('9 km/h da libero: resta libero', go(9, 6000) === false);
ok('11 poi 9 poi 11: la conferma ricomincia (ancora libero)', (go(11, 7000), go(9, 8000), go(11, 9000)) === false);
ok('…e alla seconda di fila si blocca', go(11, 10000) === true);
ok('velocità sconosciuta (null): resta com’era', go(null, 11000) === true);
ok('nessuna posizione per 19 s: ancora bloccato', D.driveLocked(st, 10000 + 19000) === true);
ok('nessuna posizione per più di 20 s: libero (senza dati niente sfondo scuro)', D.driveLocked(st, 10000 + D.DRIVE_STALE_MS + 1) === false);
ok('soglie: oltre 10 km/h, sotto 8 km/h', D.DRIVE_ON_KMH === 10 && D.DRIVE_OFF_KMH === 8);
ok('mai una posizione: libero', D.driveLocked(D.DRIVE_RESET, 0) === false);
// Un viaggio simulato: parte, 50 km/h, semaforo, riparte, parcheggio
st = D.DRIVE_RESET;
const trip = [0, 0, 4, 9, 14, 30, 50, 50, 50, 20, 9, 5, 0, 0, 0, 8, 12, 25, 25, 6, 0];
const seen = trip.map((v, i) => go(v, i * 1000) ? 'X' : '.').join('');
ok('viaggio simulato: bloccato alla seconda posizione oltre 10 (14, 30 km/h), resta bloccato a 9, libero a 5, di nuovo bloccato, libero al parcheggio', seen === '.....XXXXXX......XX..', seen);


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

console.log(fails ? '\n' + fails + ' controlli falliti.' : '\nTutti i controlli superati.');
process.exit(fails ? 1 : 0);
