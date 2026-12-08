import { readFileSync } from 'node:fs';

// Prova del conteggio dei 4 secondi del raglio, con un orologio finto: nessuna attesa vera, controlli ogni 90 ms come nell'app.
const html = readFileSync(new URL('../release/index.html', import.meta.url), 'utf8');
const m = html.match(/\/\/ ==== BRAY START ====([\s\S]*?)\/\/ ==== BRAY END ====/);
if (!m) throw new Error('blocco BRAY non trovato');
const { makeBrayTimer, BRAY_HOLD_MS, BRAY_REARM_MS, BRAY_GAP_MS } = new Function(m[1] + '; return { makeBrayTimer, BRAY_HOLD_MS, BRAY_REARM_MS, BRAY_GAP_MS };')();

let fails = 0;
const ok = (name, cond, extra = '') => { if (!cond) fails++; console.log((cond ? 'OK   ' : 'FAIL ') + name + (extra ? '  ' + extra : '')); };
const STEP = 90;

// Un segmento: { ms, level, still = true, enabled = true, play = true } oppure { gap } (nessun controllo per quel tempo).
// Ritorna gli istanti (ms dall'inizio) in cui il raglio parte davvero.
function run(segments, t = makeBrayTimer()) {
  const T0 = 1000; let now = T0; const fires = [], starts = [];
  for (const seg of segments) {
    if (seg.gap) { now += seg.gap; starts.push(now - T0); continue; }
    starts.push(now - T0);
    const end = now + seg.ms;
    while (now < end) {
      const due = t.tick(seg.enabled !== false, seg.level, seg.still !== false, now);
      if (due && seg.play !== false) { fires.push(now - T0); t.done(); }
      now += STEP;
    }
  }
  return { fires, starts, t, end: now - T0 };
}
const L = (ms, o = {}) => ({ ms, level: true, ...o });
const OUT = (ms, o = {}) => ({ ms, level: false, ...o });

ok('i tempi sono quelli chiesti: 4 secondi di attesa', BRAY_HOLD_MS === 4000, String(BRAY_HOLD_MS));
ok('per riarmarlo servono 2 secondi fuori dal verde', BRAY_REARM_MS === 2000, String(BRAY_REARM_MS));

// 1. Verde e fermo di continuo: un solo raglio, dopo 4 secondi (non prima)
{
  const r = run([L(30000)]);
  ok('verde costante: un solo raglio in 30 s', r.fires.length === 1, JSON.stringify(r.fires));
  ok('il raglio parte dopo 4,0 s (con controlli ogni 90 ms: tra 4000 e 4090)', r.fires[0] >= 4000 && r.fires[0] < 4000 + STEP, String(r.fires[0]));
}
// 2. Prima dei 4 secondi niente
{
  const r = run([L(3900), OUT(1000), L(3900), OUT(1000), L(3900)]);
  ok('3,9 s di verde, poi fuori, poi ancora 3,9 s: nessun raglio (il conteggio riparte)', r.fires.length === 0, JSON.stringify(r.fires));
  const r2 = run([L(3950)]);
  ok('3,95 s di verde: ancora niente', r2.fires.length === 0);
}
// 3. Camper che si muove: il conteggio si azzera
{
  const r = run([L(30000, { still: false })]);
  ok('verde ma in movimento per 30 s: nessun raglio', r.fires.length === 0);
  const seg = []; for (let i = 0; i < 12; i++) { seg.push(L(3000)); seg.push(L(STEP, { still: false })); }
  const r2 = run(seg);
  ok('fermo 3 s, un attimo di movimento, e così via: nessun raglio', r2.fires.length === 0);
  const r3 = run([L(2000, { still: false }), L(30000)]);
  const still0 = r3.starts[1];   // istante in cui il camper si ferma
  ok('dopo il movimento servono ancora 4 s fermi: parte tra 4000 e 4090 ms dopo che si è fermato', r3.fires.length === 1 && r3.fires[0] - still0 >= 4000 && r3.fires[0] - still0 < 4000 + STEP, JSON.stringify(r3.fires) + ' fermo da ' + still0);
}
// 4. Non si ripete mentre resti in piano
{
  const r = run([L(120000)]);
  ok('due minuti in piano: ancora un solo raglio', r.fires.length === 1, JSON.stringify(r.fires));
}
// 5. Riarmo: serve uscire dal verde per almeno 2 secondi
{
  const r = run([L(6000), OUT(1800), L(30000)]);
  ok('fuori dal verde per 1,8 s (meno di 2): nessun secondo raglio', r.fires.length === 1, JSON.stringify(r.fires));
  const r2 = run([L(6000), OUT(2300), L(30000)]);
  const back = r2.starts[2];
  ok('fuori dal verde per 2,3 s: secondo raglio', r2.fires.length === 2, JSON.stringify(r2.fires));
  ok('il secondo parte 4 s dopo il ritorno in piano', r2.fires[1] - back >= 4000 - STEP && r2.fires[1] - back <= 4000 + STEP, String(r2.fires[1] - back));
  const r3 = run([L(6000), OUT(60000), L(6000), OUT(5000), L(6000)]);
  ok('tre volte in piano con uscite lunghe: tre ragli', r3.fires.length === 3, JSON.stringify(r3.fires));
}
// 6. Sfarfallio al bordo del verde: mai 4 secondi di fila, mai raglio
{
  const seg = []; for (let i = 0; i < 60; i++) { seg.push(L(900)); seg.push(OUT(100)); }
  const r = run(seg);
  ok('verde che sfarfalla ogni secondo per un minuto: nessun raglio', r.fires.length === 0);
}
// 7. Dopo il raglio, uno sfarfallio al bordo non lo fa ripartire
{
  const seg = [L(6000)]; for (let i = 0; i < 30; i++) { seg.push(OUT(300)); seg.push(L(5000)); }
  const r = run(seg);
  ok('dopo il raglio, brevi uscite di 0,3 s non ne provocano altri', r.fires.length === 1, JSON.stringify(r.fires));
}
// 8. Opzione spenta
{
  const r = run([L(30000, { enabled: false })]);
  ok('opzione spenta: nessun raglio', r.fires.length === 0);
  const r2 = run([L(3000), L(STEP * 2, { enabled: false }), L(3000)]);
  ok('spenta e riaccesa a metà: il conteggio riparte da zero', r2.fires.length === 0, JSON.stringify(r2.fires));
  const r3 = run([L(3000), L(STEP * 2, { enabled: false }), L(10000)]);
  ok('…e dopo 4 s dalla riaccensione parte', r3.fires.length === 1 && r3.fires[0] >= 3000 + 4000 - 2 * STEP, JSON.stringify(r3.fires));
  const t = makeBrayTimer(); const x = t.tick(false, true, true, 5);
  ok('con l’opzione spenta il controllo risponde false', x === false && t.due === false);
}
// 9. Buco nelle misure (schermo spento, pagina ferma): non si somma il tempo che non si è visto
{
  const r = run([L(2000), { gap: 5000 }, L(30000)]);
  const back = r.starts[2];
  ok('dopo un buco di 5 s il raglio non parte subito', r.fires.length === 1 && r.fires[0] - back >= 4000 - STEP, JSON.stringify(r.fires) + ' ritorno=' + back);
  ok('un buco di 1 s (ritardo normale) non azzera', (() => { const r2 = run([L(2000), { gap: BRAY_GAP_MS - STEP }, L(30000)]); return r2.fires.length === 1 && r2.fires[0] < 4000 + BRAY_GAP_MS + 2 * STEP; })());
}
// 10. Audio bloccato: il raglio resta dovuto finché non lo si sente
{
  const t = makeBrayTimer();
  const r = run([L(10000, { play: false })], t);
  ok('audio bloccato: nessun raglio ma resta dovuto', r.fires.length === 0 && t.due === true);
  const r2 = run([L(10000, { play: false }), OUT(500), L(30000)]);
  ok('se non lo hai sentito e esci un attimo dal verde, ti spetta ancora (riarmato perché mai partito)', r2.fires.length === 1, JSON.stringify(r2.fires));
  const t2 = makeBrayTimer(); run([L(10000, { play: false })], t2);
  t2.tick(true, true, true, 20000); t2.done();
  ok('quando parte davvero (done) non è più dovuto e non si ripete', t2.due === false && t2.tick(true, true, true, 20090) === false);
}
// 11. reset
{
  const t = makeBrayTimer(); run([L(6000)], t);
  t.reset();
  const r = run([L(30000)], t);
  ok('dopo un reset (opzione riaccesa) il raglio può ripartire', r.fires.length === 1, JSON.stringify(r.fires));
}
// 12. Valori strani
{
  const t = makeBrayTimer();
  let good = true;
  for (let i = 0; i < 1000; i++) { const x = t.tick(true, Math.random() < 0.5, Math.random() < 0.5, 1000 + i * 37); if (typeof x !== 'boolean') good = false; if (x) t.done(); }
  ok('con ingressi casuali risponde sempre vero/falso e non si blocca', good);
}

console.log(fails ? '\nCI SONO ' + fails + ' ERRORI' : '\nTutte le prove sono passate');
process.exit(fails ? 1 : 0);
