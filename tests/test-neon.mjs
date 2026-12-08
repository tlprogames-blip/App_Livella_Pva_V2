// Logica del neon (neonKind / neonNeed): quando il camper non è in piano, se la luce è arancione (si può migliorare con i cunei)
// o rossa (non si può: servono più dei cunei scelti + 15 cm). Dalla V1.6 il «serve» è l'altezza sotto la ruota più bassa per ENTRARE nella
// tolleranza scelta (non per arrivare al centro perfetto): con una tolleranza larga il rosso arriva più tardi. Letta dal blocco CORE dell'app.
import { readFileSync } from 'node:fs';

const html = readFileSync(new URL('../release/index.html', import.meta.url), 'utf8');
const m = html.match(/\/\/ ==== CORE START ====([\s\S]*?)\/\/ ==== CORE END ====/);
const core = new Function(m[1] + '; return {DEG,computeLifts,wedgeTop,presetById,NEON_MARGIN,NEON_HYST,neonKind,neonNeed,tiltAngles,EDGE_IN};')();
const { DEG, computeLifts, wedgeTop, NEON_MARGIN, NEON_HYST, neonKind, neonNeed, EDGE_IN } = core;

let fails = 0, n = 0;
const ok = (name, cond, extra = '') => { n++; if (!cond) fails++; console.log((cond ? 'OK   ' : 'FAIL ') + name + (extra ? '  ' + extra : '')); };

const base = { wheelbase: 330, track: 170, step: 2.5, maxLift: 10, preset: 'custom', wedges: 3, tol: 0.6 };
const up = (p, r) => { const x = Math.sin(p * DEG), y = Math.sin(r * DEG); return [x, y, Math.sqrt(1 - x * x - y * y)]; };
// inclinazione che chiede «need» cm sotto la ruota più bassa per ENTRARE nella tolleranza (70% davanti-dietro, 30% di lato):
// su ogni asse è la parte di «need» più il bordo della tolleranza, meno 1 mm di scarto verso l'interno (EDGE_IN)
const tilt = (need, cfg) => {
  const s = Math.sin(cfg.tol * DEG), P = 0.7 * need + cfg.wheelbase * s - EDGE_IN, R = 0.3 * need + cfg.track * s - EDGE_IN;
  return [Math.asin(P / cfg.wheelbase) / DEG, Math.asin(R / cfg.track) / DEG];
};
const run = (need, cfg, prev) => { const [p, r] = tilt(need, cfg); const res = computeLifts(up(p, r), cfg, null); return { res, kind: neonKind(res, res.level, cfg, prev) }; };

ok('margine = 15 cm, isteresi = 2 cm, scarto verso l’interno del bordo = 1 mm', NEON_MARGIN === 15 && NEON_HYST === 2 && EDGE_IN === 0.1);

// 1. In piano: spento
{
  const res = computeLifts(up(0.2, -0.3), base, null);
  ok('in piano (0,2° / 0,3°): neonKind = null', res.level && neonKind(res, res.level, base, null) === null);
  ok('in piano: anche se prima era rosso → null', neonKind(res, res.level, base, 'red') === null);
}

// 2. Soglie con cunei personalizzati (gradino 2,5, max 10): soglia = 10 + 15 = 25 cm
{
  ok('wedgeTop base = 10', wedgeTop(base) === 10);
  const a = run(24, base, null), b = run(26, base, null), c = run(5, base, null);
  ok('servono ~24 cm (≤ 25): arancione', a.kind === 'orange', 'need=' + neonNeed(a.res).toFixed(1));
  ok('servono ~26 cm (> 25): rosso', b.kind === 'red', 'need=' + neonNeed(b.res).toFixed(1));
  ok('servono ~5 cm: arancione', c.kind === 'orange', 'need=' + neonNeed(c.res).toFixed(1));
  ok('neonNeed = cm sotto la ruota più bassa per entrare nella tolleranza (res.edge), non per arrivare al centro', Math.abs(neonNeed(a.res) - 24) < 1e-6 && neonNeed(a.res) === a.res.edge && Math.max(a.res.lifts.RL.raw, a.res.lifts.RR.raw, a.res.lifts.FL.raw, a.res.lifts.FR.raw) > 24 + 1);   // il centro perfetto ne chiederebbe di più
}

// 3. Isteresi: da rosso si torna ad arancione solo sotto soglia − 2 cm
{
  const x = run(24, base, 'red'), y = run(22.5, base, 'red'), z = run(24, base, 'orange');
  ok('prev rosso, servono ~24 cm (fra 23 e 25): resta rosso', x.kind === 'red');
  ok('prev rosso, servono ~22,5 cm (< 23): torna arancione', y.kind === 'orange');
  ok('prev arancione, servono ~24 cm: resta arancione', z.kind === 'orange');
}

// 4. Modelli di cunei: la soglia segue il gradino più alto
{
  const mk = id => ({ ...base, preset: id });
  const jumbo = mk('fiamma-level-up-jumbo'), prem = mk('fiamma-level-up-premium'), lu = mk('fiamma-level-up');
  ok('Jumbo: gradino più alto 11 → soglia 26', wedgeTop(jumbo) === 11);
  ok('Premium: gradino più alto 17 → soglia 32', wedgeTop(prem) === 17);
  ok('Level Up: gradino più alto 10 → soglia 25', wedgeTop(lu) === 10);
  ok('Jumbo, servono ~25 cm: arancione', run(25, jumbo, null).kind === 'orange');
  ok('Jumbo, servono ~27 cm: rosso', run(27, jumbo, null).kind === 'red');
  ok('Premium, servono ~31 cm: arancione', run(31, prem, null).kind === 'orange');
  ok('Premium, servono ~33 cm: rosso', run(33, prem, null).kind === 'red');
}

// 5. Tutta la scala di inclinazioni: nessuna eccezione e solo i tre valori possibili
{
  let good = true, red = 0, orange = 0, off = 0;
  for (let p = -9; p <= 9; p += 0.3) for (let r = -9; r <= 9; r += 0.3) {
    const res = computeLifts(up(p, r), base, null);
    const k = neonKind(res, res.level, base, null);
    if (k === null) off++; else if (k === 'red') red++; else if (k === 'orange') orange++; else good = false;
    if (k === null && !res.level) good = false;
    if (k !== null && res.level) good = false;
  }
  ok('±9° a passi di 0,3°: solo null / orange / red e null solo in piano', good, 'spento ' + off + ' · arancione ' + orange + ' · rosso ' + red);
}

// 6. Rosso = davvero fuori portata dei cunei; il confine è esatto e identico per ogni modello di cunei
{
  let redFits = 0, redN = 0, orangeBeyond = 0, edgeBad = 0, hystBad = 0;
  for (const id of ['custom', 'fiamma-level-up', 'fiamma-level-up-jumbo', 'fiamma-level-up-premium']) {
    const cfg = { ...base, preset: id };
    const reach = wedgeTop(cfg) + NEON_MARGIN;
    for (let p = -9; p <= 9; p += 0.25) for (let r = -9; r <= 9; r += 0.25) {
      const res = computeLifts(up(p, r), cfg, null);
      if (res.level) continue;
      const need = neonNeed(res);
      const k0 = neonKind(res, false, cfg, null), k1 = neonKind(res, false, cfg, 'red'), k2 = neonKind(res, false, cfg, 'orange');
      if (k0 === 'red') { redN++; if (res.fit) redFits++; }
      if (k0 === 'orange' && need > reach) orangeBeyond++;
      if ((need > reach) !== (k0 === 'red') || k2 !== k0) edgeBad++;
      if ((need > reach - NEON_HYST) !== (k1 === 'red')) hystBad++;
    }
  }
  ok('con il rosso nessuna combinazione di cunei «ci sta» (res.fit è vuoto)', redN > 0 && redFits === 0, redN + ' casi rossi');
  ok('mai arancione oltre la portata (cunei + 15 cm)', orangeBeyond === 0);
  ok('il confine rosso/arancione è esatto per 4 modelli di cunei (senza memoria o con arancione prima)', edgeBad === 0);
  ok('con il rosso prima, il confine scende di 2 cm (isteresi) per 4 modelli di cunei', hystBad === 0);
}

// 7. Il piano «in piano» non diventa mai rosso o arancione, qualunque cosa ci fosse prima
{
  let bad = 0, n = 0;
  for (const prev of [null, 'orange', 'red']) for (let p = -0.6; p <= 0.6; p += 0.1) for (let r = -0.6; r <= 0.6; r += 0.1) {
    const res = computeLifts(up(p, r), base, null);
    if (!res.level) continue;
    n++; if (neonKind(res, true, base, prev) !== null) bad++;
  }
  ok('entro la tolleranza il neon è sempre spento (nessuno stato precedente lo accende)', n > 20 && bad === 0, n + ' inclinazioni provate');
}

// 8. Più larga è la tolleranza, più tardi arriva il rosso (V1.6). Fino alla V1.5 il rosso partiva sempre allo stesso punto (3,71° per i Fiamma Level Up,
//    con qualsiasi tolleranza), la fascia arancione si restringeva e con ±2° si passava da rosso a verde quasi senza arancione.
{
  const fiamma = tol => ({ ...base, preset: 'fiamma-level-up', tol });
  const redStart = tol => {   // inclinazione (beccheggio; il rollio è un terzo) alla quale il neon diventa rosso
    const cfg = fiamma(tol);
    for (let th = 0; th <= 12; th += 0.01) { const res = computeLifts(up(th, th / 3), cfg, null); if (neonKind(res, res.level, cfg, null) === 'red') return th; }
    return null;
  };
  const tols = [0.5, 0.7, 1, 1.5, 2], starts = tols.map(redStart);
  const txt = starts.map((v, i) => '±' + tols[i] + '° → ' + (v === null ? '–' : v.toFixed(2) + '°')).join(' · ');
  ok('il rosso parte sempre più tardi quando la tolleranza cresce (Fiamma Level Up: ' + txt + ')', starts.every((v, i) => v !== null && (i === 0 || v > starts[i - 1] + 0.1)));
  ok('con ±2° il rosso parte oltre i 6° (fino alla V1.5 partiva a 3,71° con qualsiasi tolleranza)', starts[4] > 6 && starts[0] > 3.71);
  ok('la fascia arancione (da «fuori tolleranza» a «rosso») non si restringe con la tolleranza: sempre almeno 3,5° di inclinazione', tols.every((t, i) => starts[i] - t >= 3.5), tols.map((t, i) => (starts[i] - t).toFixed(2)).join(' / ') + '°');
  ok('...e cresce: con ±2° è più larga che con ±0,5°', starts[4] - tols[4] > starts[0] - tols[0]);
}

// 9. Inclinazione fissa, tolleranza che cresce: il bisogno (res.edge) cala senza salti fino a zero, quando il camper è in piano
{
  let up2 = 0, jump = 0, n = 0, zero = 0, ex = '';
  const maxStep = (330 + 170) * Math.sin(0.1 * DEG) + 2 * EDGE_IN + 1e-6;   // ogni 0,1° di tolleranza il bordo si sposta di (passo + carreggiata) × sin 0,1°
  for (const [p, r] of [[4, 1.3], [3, -1], [6, 2], [-5, 4], [2, 2], [8, -3], [0.9, 0.2]]) {
    let prev = null;
    for (let t10 = 1; t10 <= 100; t10++) {
      const cfg = { ...base, tol: t10 / 10 }, res = computeLifts(up(p, r), cfg, null), need = res.level ? 0 : neonNeed(res);
      n++;
      if (prev !== null) {
        if (need > prev + 1e-9) { up2++; ex = ex || p + '/' + r + ' tol ' + cfg.tol; }
        if (prev - need > maxStep) { jump++; ex = ex || p + '/' + r + ' tol ' + cfg.tol + ' salto ' + (prev - need).toFixed(2); }
      }
      if (res.level) zero++;
      prev = need;
    }
  }
  ok('allargando la tolleranza il bisogno non cresce mai (' + n + ' prove)', up2 === 0, ex);
  ok('...e cala senza salti (al massimo ' + maxStep.toFixed(2) + ' cm per ogni 0,1° di tolleranza), fino a zero quando si è in piano', jump === 0 && zero > 0, ex);
}

// 10. Il bisogno ricalcolato da zero dagli angoli e dalla tolleranza (senza computeLifts): stesso valore e stesso colore ovunque
{
  let badNeed = 0, badKind = 0, n = 0, ex = '';
  for (const tol of [0.3, 0.6, 1, 2]) for (const id of ['custom', 'fiamma-level-up', 'fiamma-level-up-premium']) {
    const cfg = { ...base, preset: id, tol }, reach = wedgeTop(cfg) + NEON_MARGIN, tr = 170 * Math.sin(tol * DEG), tp = 330 * Math.sin(tol * DEG);
    for (let p = -10; p <= 10; p += 0.37) for (let r = -10; r <= 10; r += 0.37) {
      const res = computeLifts(up(p, r), cfg, null);
      if (res.level) continue;
      const R = 170 * Math.sin(Math.abs(r) * DEG), P = 330 * Math.sin(Math.abs(p) * DEG);
      const need = (R > tr ? R - tr + EDGE_IN : 0) + (P > tp ? P - tp + EDGE_IN : 0);   // quanto eccede il bordo, su ogni asse fuori tolleranza
      n++;
      if (Math.abs(neonNeed(res) - need) > 1e-9) { badNeed++; ex = ex || id + ' ±' + tol + '° ' + p.toFixed(2) + '/' + r.toFixed(2); }
      if ((need > reach) !== (neonKind(res, false, cfg, null) === 'red')) { badKind++; ex = ex || id + ' ±' + tol + '° ' + p.toFixed(2) + '/' + r.toFixed(2) + ' colore'; }
    }
  }
  ok('neonNeed = quanto eccede il bordo della tolleranza (carreggiata × sin(rollio) − tolleranza, e lo stesso davanti-dietro), ricalcolato dagli angoli (' + n + ' casi)', badNeed === 0, ex);
  ok('rosso ⇔ bisogno > gradino più alto + 15 cm, per 3 modelli e 4 tolleranze (0,3 / 0,6 / 1 / 2°)', badKind === 0, ex);
}

process.exit(fails ? 1 : 0);
