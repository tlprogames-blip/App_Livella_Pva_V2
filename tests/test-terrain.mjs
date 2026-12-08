import { readFileSync } from 'node:fs';

// Tolleranza automatica dal terreno (V1.7), blocco TERRAIN: calcoli e regole senza browser, rete né GPS.
// Le risposte di Mapbox qui sono FINTE, scritte secondo lo schema documentato (FeatureCollection con properties.tilequery.{layer, distance}):
// il servizio vero non è stato chiamato (serve un token dell’utente). Il collegamento alla pagina (GPS, rete, icona) è provato in tests/ui/ui_test_terrain.py.
const html = readFileSync(new URL('../release/index.html', import.meta.url), 'utf8');
const m = html.match(/\/\/ ==== TERRAIN START ====([\s\S]*?)\/\/ ==== TERRAIN END ====/);
if (!m) throw new Error('blocco TERRAIN non trovato');
const NAMES = ['TERRAIN_HOST', 'TERRAIN_TILESET', 'TERRAIN_LAYERS', 'TERRAIN_RADIUS', 'TERRAIN_LIMIT', 'TERRAIN_GAP_MS', 'TERRAIN_RATE_MS', 'TERRAIN_TIMEOUT_MS', 'TERRAIN_MOVE_M', 'TERRAIN_KEEP_M',
  'TERRAIN_MAX_ACC', 'TERRAIN_SPEED_MAX', 'TERRAIN_FIX_AGE_MS', 'TERRAIN_STILL_MS', 'TERRAIN_STILL_MIN_MS', 'TERRAIN_RANGE', 'TERRAIN_TEST_PT', 'TERRAIN_IDS', 'TERRAIN_TOL', 'TERRAIN_NAME', 'TERRAIN_DESC',
  'TERRAIN_ROAD_PAVED', 'TERRAIN_TRACK', 'TERRAIN_LANDUSE', 'TERRAIN_LANDUSE_ORDER', 'terrainReach', 'terrainTokenKind', 'TERRAIN_DEFAULT', 'sanitizeTerrain', 'terrainUrl', 'terrainClassify',
  'terrainDist', 'terrainFix', 'terrainStill', 'terrainGap', 'terrainDue', 'terrainView', 'terrainTol', 'TERRAIN_ICON'];
const T = new Function(m[1] + '; return { ' + NAMES.join(', ') + ' };')();

let fails = 0;
const ok = (name, cond, extra = '') => { if (!cond) fails++; console.log((cond ? 'OK   ' : 'FAIL ') + name + (extra !== '' ? '  ' + extra : '')); };
const eq = (name, a, b) => ok(name, JSON.stringify(a) === JSON.stringify(b), JSON.stringify(a) === JSON.stringify(b) ? '' : 'ottenuto ' + JSON.stringify(a) + ', atteso ' + JSON.stringify(b));

// ---------- risposte finte, nella forma documentata ----------
const feat = (layer, d, p = {}) => ({ type: 'Feature', properties: { tilequery: { layer, distance: d, geometry: layer === 'road' ? 'linestring' : 'polygon' }, ...p } });
const road = (d, cls, extra = {}) => feat('road', d, { class: cls, ...extra });
const land = (d, cls) => feat('landuse', d, { class: cls });
const FC = (...f) => ({ type: 'FeatureCollection', features: f });
const idOf = (json, reach = 10) => { const r = T.terrainClassify(json, reach); return r.ok ? r.id : r.why; };

// ---------- 1. la tabella promessa all’utente ----------
eq('sei tipi di terreno, dal più liscio al più duro', T.TERRAIN_IDS, ['asfalto', 'ghiaia', 'terra', 'sabbia', 'dissestato', 'roccia']);
eq('tolleranze: asfalto 0,5° · ghiaia 0,8° · terra 1,0° · sabbia 1,2° · dissestato 1,5° · roccia 2,0°', T.TERRAIN_IDS.map(i => T.TERRAIN_TOL[i]), [0.5, 0.8, 1, 1.2, 1.5, 2]);
ok('la tolleranza cresce sempre da un tipo al successivo', T.TERRAIN_IDS.every((id, i) => i === 0 || T.TERRAIN_TOL[id] > T.TERRAIN_TOL[T.TERRAIN_IDS[i - 1]]));
ok('tutte le tolleranze stanno nel campo del cursore (0,2°–2°) e la roccia è il massimo', Object.values(T.TERRAIN_TOL).every(v => v >= 0.2 && v <= 2) && T.TERRAIN_TOL.roccia === 2);
ok('la tabella è bloccata (non si cambia per sbaglio)', Object.isFrozen(T.TERRAIN_TOL));
ok('ogni tipo ha nome corto, descrizione e icona', T.TERRAIN_IDS.every(i => T.TERRAIN_NAME[i] && T.TERRAIN_DESC[i] && typeof T.TERRAIN_ICON[i] === 'string' && T.TERRAIN_ICON[i].length > 20));
ok('ci sono le icone di tutti gli altri stati: ?, senza rete, niente GPS, in attesa, spento', ['unknown', 'offline', 'nopos', 'wait', 'off'].every(k => typeof T.TERRAIN_ICON[k] === 'string' && T.TERRAIN_ICON[k].length > 20));
ok('le icone sono disegni di tratto (niente script, niente colori fissi)', Object.values(T.TERRAIN_ICON).every(s => !/<script|on\w+=|fill="#|stroke="#|style=/i.test(s)));
ok('15 secondi tra una richiesta e la successiva', T.TERRAIN_GAP_MS === 15000);
ok('dopo «troppe richieste» (429) si aspetta un minuto; oltre 10 secondi senza risposta si rinuncia', T.TERRAIN_RATE_MS === 60000 && T.TERRAIN_TIMEOUT_MS === 10000);
ok('portata e numero di elementi della richiesta (25 m, 30 elementi; il servizio ammette fino a 50)', T.TERRAIN_RADIUS === 25 && T.TERRAIN_LIMIT === 30 && T.TERRAIN_LIMIT <= 50);
ok('l’anello della bolla ha una scala fissa che contiene tutta la tabella (da 0,5° a 2°)', T.TERRAIN_RANGE >= 2 && T.TERRAIN_RANGE <= 6);

// ---------- 2. l’indirizzo della richiesta ----------
{
  const u = new URL(T.terrainUrl(45.1234567, 11.7654321, 'pk.abc'));
  ok('indirizzo: https://api.mapbox.com, Tilequery sul tileset Streets v8', u.origin === 'https://api.mapbox.com' && u.pathname.startsWith('/v4/mapbox.mapbox-streets-v8/tilequery/') && u.pathname.endsWith('.json'));
  ok('indirizzo: prima la longitudine, poi la latitudine, a 5 decimali', u.pathname === '/v4/mapbox.mapbox-streets-v8/tilequery/11.76543,45.12346.json');
  ok('indirizzo: solo i layer «road» e «landuse», raggio 25 m, 30 elementi, senza doppioni', u.searchParams.get('layers') === 'road,landuse' && u.searchParams.get('radius') === '25' && u.searchParams.get('limit') === '30' && u.searchParams.get('dedupe') === 'true');
  ok('indirizzo: il token è nel parametro access_token', u.searchParams.get('access_token') === 'pk.abc');
  const u2 = new URL(T.terrainUrl(-33.8688, -151.2093, 'pk.a&b=c d'));
  ok('indirizzo: coordinate negative e token con caratteri strani restano al loro posto', u2.pathname.endsWith('/-151.20930,-33.86880.json') && u2.searchParams.get('access_token') === 'pk.a&b=c d' && [...u2.searchParams.keys()].length === 5);
  ok('il punto di prova del token è fisso (Roma): non si manda la posizione dell’utente', T.TERRAIN_TEST_PT.lat === 41.9028 && T.TERRAIN_TEST_PT.lon === 12.4964 && Object.isFrozen(T.TERRAIN_TEST_PT));
}

// ---------- 3. lettura della risposta: strade ----------
const PAVED = ['motorway', 'motorway_link', 'trunk', 'trunk_link', 'primary', 'primary_link', 'secondary', 'secondary_link', 'tertiary', 'tertiary_link', 'street', 'street_limited', 'service', 'pedestrian', 'roundabout', 'mini_roundabout', 'turning_circle', 'turning_loop', 'intersection', 'traffic_signals'];
ok('ogni classe di strada carrabile è asfalto', PAVED.every(c => idOf(FC(road(3, c))) === 'asfalto'), PAVED.filter(c => idOf(FC(road(3, c))) !== 'asfalto').join(' '));
ok('un campo «surface» (il layer «road» di Streets v8 non ce l’ha) non cambia niente: la strada resta asfalto', idOf(FC(road(3, 'service', { surface: 'unpaved' }))) === 'asfalto' && idOf(FC(road(3, 'street', { surface: 'unpaved' }))) === 'asfalto');
eq('piste: grado 1 e 2 = ghiaia, 3 = terra, 4 e 5 = dissestato, senza grado = terra',
  ['track:grade1', 'track:grade2', 'track:grade3', 'track:grade4', 'track:grade5', 'track', 'qualcosa'].map(ty => idOf(FC(road(3, 'track', { type: ty })))),
  ['ghiaia', 'ghiaia', 'terra', 'dissestato', 'dissestato', 'terra', 'terra']);
ok('pista senza tipo = terra; un «surface: paved» inventato non conta, decide il grado', idOf(FC(road(3, 'track', { surface: 'paved', type: 'track:grade5' }))) === 'dissestato' && idOf(FC(road(3, 'track'))) === 'terra');
ok('tipi di pista con nomi pericolosi (constructor, __proto__, toString…): terra, mai un valore strano', ['constructor', '__proto__', 'toString', 'hasOwnProperty', 'valueOf'].every(ty => idOf(FC(road(3, 'track', { type: ty }))) === 'terra'));
ok('sentieri, binari, traghetti e cantieri non sono strade su cui stare', ['path', 'ferry', 'major_rail', 'minor_rail', 'service_rail', 'aerialway', 'golf', 'construction', 'junction', 'level_crossing'].every(c => idOf(FC(road(1, c))) === 'unknown'));
ok('una strada troppo lontana non conta (oltre la portata); a distanza uguale alla portata sì', idOf(FC(road(10.01, 'street')), 10) === 'unknown' && idOf(FC(road(10, 'street')), 10) === 'asfalto');
ok('fra due strade vince la più vicina', idOf(FC(road(8, 'street'), road(2, 'track', { type: 'track:grade5' }))) === 'dissestato' && idOf(FC(road(2, 'street'), road(8, 'track', { type: 'track:grade5' }))) === 'asfalto');
ok('una strada vicina vale più di un’area (anche se l’area dice roccia)', idOf(FC(land(0, 'rock'), road(4, 'street'))) === 'asfalto');
ok('una strada non carrabile vicina non nasconde l’area che contiene il punto', idOf(FC(road(1, 'path'), land(0, 'sand'))) === 'sabbia');
ok('la portata dipende dal GPS: 8–15 m (default 9 m)', T.terrainReach(2) === 8 && T.terrainReach(5) === 9 && T.terrainReach(10) === 14 && T.terrainReach(20) === 15 && T.terrainReach(500) === 15 && T.terrainReach(null) === 9 && T.terrainReach(NaN) === 9 && T.terrainReach(undefined) === 9);

// ---------- 4. lettura della risposta: aree ----------
const LU = { parking: 'asfalto', rock: 'roccia', sand: 'sabbia', wood: 'dissestato', scrub: 'dissestato', grass: 'terra', park: 'terra', pitch: 'terra', agriculture: 'terra',
  residential: 'asfalto', commercial_area: 'asfalto', industrial: 'asfalto', airport: 'asfalto', facility: 'asfalto', school: 'asfalto', hospital: 'asfalto' };
ok('ogni area dà il suo terreno (16 classi)', Object.entries(LU).every(([c, id]) => idOf(FC(land(0, c))) === id), Object.entries(LU).filter(([c, id]) => idOf(FC(land(0, c))) !== id).map(x => x[0]).join(' '));
ok('aree che non dicono niente sul suolo (cimitero, ghiacciaio, pista da sci, terre aborigene): «?»', ['cemetery', 'glacier', 'piste', 'aboriginal_lands'].every(c => idOf(FC(land(0, c))) === 'unknown'));
ok('un’area vale solo se contiene il punto (distanza 0)', idOf(FC(land(0.5, 'rock'))) === 'unknown' && idOf(FC(land(0, 'rock'))) === 'roccia');
ok('più aree: vince la più precisa (parcheggio su erba, roccia su bosco, bosco su erba, erba su città)', idOf(FC(land(0, 'grass'), land(0, 'parking'))) === 'asfalto' && idOf(FC(land(0, 'wood'), land(0, 'rock'))) === 'roccia'
  && idOf(FC(land(0, 'grass'), land(0, 'wood'))) === 'dissestato' && idOf(FC(land(0, 'residential'), land(0, 'grass'))) === 'terra');
eq('aree senza terreno nella tabella (valore null): cimitero, ghiacciaio, pista da sci, terre aborigene', Object.entries(T.TERRAIN_LANDUSE).filter(([, v]) => v === null).map(([k]) => k).sort(), ['aboriginal_lands', 'cemetery', 'glacier', 'piste']);
ok('più aree, altre coppie: il parcheggio batte la roccia, la roccia la sabbia, la sabbia il bosco', idOf(FC(land(0, 'rock'), land(0, 'parking'))) === 'asfalto' && idOf(FC(land(0, 'sand'), land(0, 'rock'))) === 'roccia' && idOf(FC(land(0, 'wood'), land(0, 'sand'))) === 'sabbia');
ok('l’ordine di precedenza elenca tutte e sole le aree che dicono qualcosa', JSON.stringify([...T.TERRAIN_LANDUSE_ORDER].sort()) === JSON.stringify(Object.keys(LU).sort()));
ok('ogni classe dell’elenco ha una voce nella tabella delle aree, e nessuna voce porta a un terreno che non esiste', T.TERRAIN_LANDUSE_ORDER.every(c => c in T.TERRAIN_LANDUSE)
  && Object.values(T.TERRAIN_LANDUSE).every(v => v === null || T.TERRAIN_IDS.includes(v)) && Object.values(T.TERRAIN_TRACK).every(v => T.TERRAIN_IDS.includes(v)));

// ---------- 5. risposte inattese: «?» e tolleranza delle impostazioni ----------
const why = j => { const r = T.terrainClassify(j, 10); return r.ok ? 'ok:' + r.id : r.why; };
eq('risposta vuota (nessun elemento): «empty»', why(FC()), 'empty');
eq('risposta con elementi che non servono: «unknown»', why(FC(road(1, 'path'), land(0, 'cemetery'))), 'unknown');
ok('risposte che non hanno la forma documentata: «schema»', [null, undefined, 0, 'testo', [], {}, { type: 'Feature' }, { type: 'FeatureCollection' }, { type: 'FeatureCollection', features: 'x' }, { type: 'FeatureCollection', features: {} },
  { message: 'Not Authorized - Invalid Token' }, { type: 'Feature', features: [] }, { features: [] }, { type: 'featurecollection', features: [] }, { type: 'FeatureCollection', features: [null] }, { type: 'FeatureCollection', features: [{}] }, { type: 'FeatureCollection', features: [{ properties: {} }] },
  { type: 'FeatureCollection', features: [{ properties: { tilequery: null } }] }, { type: 'FeatureCollection', features: [{ properties: { tilequery: { layer: 'road' } } }] },
  { type: 'FeatureCollection', features: [{ properties: { tilequery: { distance: 1 } } }] }, { type: 'FeatureCollection', features: [{ properties: { tilequery: { layer: 'road', distance: '1' } } }] },
  { type: 'FeatureCollection', features: [{ properties: { tilequery: { layer: 'road', distance: -1 } } }] }, { type: 'FeatureCollection', features: [{ properties: { tilequery: { layer: 7, distance: 1 } } }] },
  { type: 'FeatureCollection', features: [{ properties: { tilequery: { layer: 'road', distance: NaN } } }] }].every(j => why(j) === 'schema'));
ok('basta un elemento fuori schema perché tutta la risposta sia «schema» (niente decisioni su dati dubbi)', why(FC(road(1, 'street'), { properties: {} })) === 'schema');
ok('nomi di classe pericolosi (__proto__, constructor, toString…) non rompono niente e non contano', ['__proto__', 'constructor', 'toString', 'hasOwnProperty', 'valueOf', ''].every(c => why(FC(land(0, c))) === 'unknown' && why(FC(road(1, c))) === 'unknown'));
ok('classe o tipo che non sono testo non rompono niente', [null, 7, {}, [], true].every(c => why(FC(land(0, c), road(1, c, { type: c }))) === 'unknown'));
ok('1000 elementi si leggono senza problemi', why(FC(...Array.from({ length: 1000 }, (_, i) => (i % 2 ? road(30 + i, 'street') : land(0, 'rock'))))) === 'ok:roccia');
ok('la lettura non cambia la risposta che riceve', (() => { const j = FC(road(3, 'street'), land(0, 'rock')); const s = JSON.stringify(j); T.terrainClassify(j, 10); return JSON.stringify(j) === s; })());

// ---------- 6. il camper è fermo? ----------
const fx = (t0, n, step, extra = {}) => Array.from({ length: n }, (_, i) => ({ t: t0 + i * step, lat: 45, lon: 11, acc: 5, speed: null, ...extra }));
ok('fermo: posizioni uguali per 4 secondi (senza velocità)', T.terrainStill(fx(0, 5, 1000), 4500) === true);
ok('non ancora: solo 2 secondi di posizioni uguali (servono 3)', T.terrainStill(fx(0, 3, 1000), 2500) === false && T.terrainStill(fx(0, 4, 1000), 3500) === true);
ok('una sola posizione senza velocità: non si sa', T.terrainStill(fx(0, 1, 1000), 500) === false);
ok('con la velocità del GPS sotto 0,5 m/s basta una posizione', T.terrainStill(fx(0, 1, 1000, { speed: 0.2 }), 500) === true && T.terrainStill(fx(0, 1, 1000, { speed: 0.5 }), 500) === false);
ok('velocità da 1 m/s (3,6 km/h) in su: in movimento, anche con posizioni uguali', T.terrainStill(fx(0, 6, 1000, { speed: 1 }), 5500) === false && T.terrainStill(fx(0, 6, 1000, { speed: 0.9 }), 5500) === true);
{
  const mv = fx(0, 6, 1000).map((f, i) => ({ ...f, lat: 45 + i * 0.00002 }));   // 2,2 m al secondo
  ok('in movimento per posizioni (oltre 5 m in 8 secondi, senza velocità)', T.terrainStill(mv, 5500) === false);
  const jit = fx(0, 8, 1000).map((f, i) => ({ ...f, lat: 45 + (i % 2 ? 1 : -1) * 0.00002 }));   // ±2,2 m
  ok('lo sfarfallio del GPS di qualche metro non è movimento', T.terrainStill(jit, 7500) === true);
  const far = fx(0, 8, 1000).map((f, i) => ({ ...f, lat: 45 + (i % 2 ? 1 : -1) * 0.00005 }));   // ±5,6 m: 11 m fra gli estremi; con acc 5 il limite è 7,5 m
  ok('sfarfallio di 11 m fra gli estremi con un GPS che dice 5 m di incertezza: non è fermo', T.terrainStill(far, 7500) === false);
  const vague = far.map(f => ({ ...f, acc: 20 }));   // limite 12 m (il massimo): 11 m rientra
  ok('con un GPS meno preciso il limite sale (fino a 12 m): lo stesso sfarfallio è «fermo»', T.terrainStill(vague, 7500) === true);
  const vaguer = fx(0, 8, 1000).map((f, i) => ({ ...f, acc: 60, lat: 45 + (i % 2 ? 1 : -1) * 0.00007 }));   // 15,6 m fra gli estremi: oltre il massimo di 12 m
  ok('il limite non sale oltre 12 m, nemmeno con un GPS pessimo', T.terrainStill(vaguer, 7500) === false);
  const tight = fx(0, 8, 1000, { acc: 1 }).map((f, i) => ({ ...f, lat: 45 + (i % 2 ? 1 : -1) * 0.00002 }));   // 4,4 m fra gli estremi con un GPS ottimo: il limite non scende sotto 5 m
  ok('con un GPS ottimo il limite resta di 5 m: 4,4 m di sfarfallio sono «fermo»', T.terrainStill(tight, 7500) === true);
  const tight2 = fx(0, 8, 1000, { acc: 1 }).map((f, i) => ({ ...f, lat: 45 + (i % 2 ? 1 : -1) * 0.00003 }));   // 6,7 m
  ok('…e non sale: 6,7 m di sfarfallio con un GPS ottimo non sono «fermo»', T.terrainStill(tight2, 7500) === false);
  const old = [{ t: 0, lat: 45.001, lon: 11, acc: 5, speed: null }, ...fx(9000, 5, 1000)];   // una posizione lontana di 9 secondi fa
  ok('contano solo gli ultimi 8 secondi', T.terrainStill(old, 13500) === true && T.terrainStill([{ ...old[0], t: 6000 }, ...fx(9000, 5, 1000)], 13500) === false);
}
ok('una posizione vecchia di oltre 10 secondi non conta (GPS perso)', T.terrainStill(fx(0, 5, 1000), 14000) === true && T.terrainStill(fx(0, 5, 1000), 14001) === false && T.terrainFix(fx(0, 5, 1000), 14001) === null && T.terrainFix([], 0) === null);
ok('la distanza fra due punti: 0,00001° di latitudine ≈ 1,1 m; a 45° la longitudine vale meno', Math.abs(T.terrainDist({ lat: 45, lon: 11 }, { lat: 45.00001, lon: 11 }) - 1.112) < 0.01
  && Math.abs(T.terrainDist({ lat: 45, lon: 11 }, { lat: 45, lon: 11.00001 }) - 0.786) < 0.01 && T.terrainDist({ lat: 1, lon: 2 }, { lat: 1, lon: 2 }) === 0);

// ---------- 7. quando si chiede: i 15 secondi e il resto ----------
eq('distanza fra richieste: 15 s, 15 s, poi 30 s e 60 s (mai meno di 15 s, mai più di 60 s)', [0, 1, 2, 3, 4, 10, 99].map(T.terrainGap), [15000, 15000, 30000, 60000, 60000, 60000, 60000]);
ok('l’attesa non scende mai sotto 15 s, per nessun numero di errori', Array.from({ length: 50 }, (_, i) => T.terrainGap(i)).every(g => g >= 15000 && g <= 60000));
const base = { on: true, token: 'pk.x', online: true, visible: true, fix: { t: 0, lat: 45, lon: 11, acc: 5 }, still: true, busy: false, fatal: false, out: null, lastReq: null, fails: 0, backoffUntil: 0, geoErr: null, hadFix: true };
const due = (o, now = 5000) => T.terrainDue({ ...base, ...o }, now);
ok('prima richiesta: si fa appena il camper è fermo', due({}) === true);
ok('niente richiesta se: servizio spento · senza token · pagina nascosta · senza rete · richiesta in corso · token rifiutato', [{ on: false }, { token: '' }, { visible: false }, { online: false }, { busy: true }, { fatal: true }].every(o => due(o) === false));
ok('niente richiesta se: senza posizione · in movimento · GPS impreciso (oltre 30 m); a 30 m sì', due({ fix: null }) === false && due({ still: false }) === false && due({ fix: { ...base.fix, acc: 31 } }) === false && due({ fix: { ...base.fix, acc: 30 } }) === true && due({ fix: { ...base.fix, acc: null } }) === true);
ok('dopo una richiesta se ne fa un’altra solo dopo 15 secondi esatti (senza risposta riusabile)', due({ lastReq: 1000, out: { kind: 'ok', id: null, why: 'empty', pt: { lat: 46, lon: 11 } } }, 15999) === false && due({ lastReq: 1000, out: { kind: 'ok', id: null, why: 'empty', pt: { lat: 46, lon: 11 } } }, 16000) === true);
ok('dopo errori di fila si aspetta di più (2 errori: 30 s; 3 o più: 60 s)', due({ lastReq: 0, fails: 2 }, 29999) === false && due({ lastReq: 0, fails: 2 }, 30000) === true && due({ lastReq: 0, fails: 3 }, 59999) === false && due({ lastReq: 0, fails: 3 }, 60000) === true);
ok('dopo «troppe richieste» (429) si aspetta fino alla fine della pausa', due({ backoffUntil: 70000 }, 69999) === false && due({ backoffUntil: 70000 }, 70000) === true);
ok('stesso punto con la risposta già arrivata: si riusa (nessuna richiesta), anche dopo ore', due({ lastReq: 1000, out: { kind: 'ok', id: 'sabbia', pt: { lat: 45, lon: 11 } } }, 3.6e6) === false);
ok('spostato di 10 m o più dal punto della risposta: nuova richiesta; a meno di 10 m no (7,8 m: no · 11,1 m: sì)', due({ lastReq: 1000, out: { kind: 'ok', id: 'sabbia', pt: { lat: 45.00007, lon: 11 } } }, 60000) === false && due({ lastReq: 1000, out: { kind: 'ok', id: 'sabbia', pt: { lat: 45.00010, lon: 11 } } }, 60000) === true);
ok('dopo un errore nello stesso punto si riprova (la risposta non è «ok»)', ['net', 'http', 'rate', 'auth', 'schema'].every(k => due({ lastReq: 1000, fails: 1, out: { kind: k, pt: { lat: 45, lon: 11 } } }, 16000) === true));

// ---------- 8. che cosa si vede ----------
const vw = o => T.terrainView({ ...base, ...o });
const OK_HERE = { kind: 'ok', id: 'sabbia', pt: { lat: 45, lon: 11 } };
eq('spento', vw({ on: false }), { kind: 'off' });
eq('acceso senza token: «?» (manca il token)', vw({ token: '' }), { kind: 'unknown', why: 'token' });
eq('permesso di posizione negato / posizione non offerta: niente GPS', [vw({ geoErr: 'denied' }), vw({ geoErr: 'unavailable' })], [{ kind: 'nopos', why: 'denied' }, { kind: 'nopos', why: 'unavailable' }]);
eq('senza rete: il simbolo di «nessuna rete»', vw({ online: false }), { kind: 'offline' });
eq('senza rete anche con una risposta già arrivata: si vede «nessuna rete»', vw({ online: false, out: OK_HERE }), { kind: 'offline' });
eq('nessuna posizione ancora: in attesa del GPS; già avuta e poi persa: niente GPS', [vw({ fix: null, hadFix: false }), vw({ fix: null })], [{ kind: 'wait', why: 'gps' }, { kind: 'nopos', why: 'nofix' }]);
eq('GPS impreciso (oltre 30 m): niente GPS', vw({ fix: { ...base.fix, acc: 80 } }), { kind: 'nopos', why: 'poor' });
eq('risposta valida per questo punto: il terreno', vw({ out: OK_HERE }), { kind: 'terrain', id: 'sabbia' });
eq('risposta valida ma senza terreno: «?» col motivo (empty, unknown)', [vw({ out: { kind: 'ok', id: null, why: 'empty', pt: OK_HERE.pt } }), vw({ out: { kind: 'ok', id: null, why: 'unknown', pt: OK_HERE.pt } })], [{ kind: 'unknown', why: 'empty' }, { kind: 'unknown', why: 'unknown' }]);
eq('terreno che non esiste nella tabella: «?», non una tolleranza inventata', vw({ out: { kind: 'ok', id: '__proto__', pt: OK_HERE.pt } }), { kind: 'unknown', why: 'unknown' });
eq('rete caduta durante la richiesta: «nessuna rete»', vw({ out: { kind: 'net', pt: OK_HERE.pt } }), { kind: 'offline' });
eq('errori di Mapbox: «?» con il motivo e il codice', ['auth', 'rate', 'http', 'schema'].map((k, i) => vw({ out: { kind: k, code: [401, 429, 500, undefined][i], pt: OK_HERE.pt } })),
  [{ kind: 'unknown', why: 'auth', code: 401 }, { kind: 'unknown', why: 'rate', code: 429 }, { kind: 'unknown', why: 'http', code: 500 }, { kind: 'unknown', why: 'schema', code: undefined }].map(x => JSON.parse(JSON.stringify(x))).map(x => ({ ...x })));
eq('risposta di un altro posto (oltre 25 m): in attesa; fermo = sta per chiedere, in movimento = aspetto', [vw({ out: { ...OK_HERE, pt: { lat: 45.0005, lon: 11 } } }), vw({ still: false, out: { ...OK_HERE, pt: { lat: 45.0005, lon: 11 } } })], [{ kind: 'wait', why: 'ask' }, { kind: 'wait', why: 'move' }]);
ok('la risposta vale ancora entro 25 m, non oltre', vw({ out: { ...OK_HERE, pt: { lat: 45.00022, lon: 11 } } }).kind === 'terrain' && vw({ out: { ...OK_HERE, pt: { lat: 45.00023, lon: 11 } } }).kind === 'wait');
ok('ordine delle precedenze: spento > token > permesso > rete > posizione > precisione > risposta',
  vw({ on: false, token: '', geoErr: 'denied', online: false, fix: null }).kind === 'off' && vw({ token: '', geoErr: 'denied', online: false }).why === 'token' && vw({ geoErr: 'denied', online: false }).kind === 'nopos'
  && vw({ online: false, fix: null }).kind === 'offline' && vw({ fix: null, out: OK_HERE }).why === 'nofix' && vw({ fix: { ...base.fix, acc: 80 }, out: OK_HERE }).why === 'poor');

// ---------- 9. la tolleranza che vale ----------
ok('con un terreno riconosciuto vale la tolleranza del terreno, qualunque sia quella delle impostazioni', T.TERRAIN_IDS.every(id => T.terrainTol({ kind: 'terrain', id }, 0.7) === T.TERRAIN_TOL[id] && T.terrainTol({ kind: 'terrain', id }, 1.9) === T.TERRAIN_TOL[id]));
ok('in ogni altro stato vale quella delle impostazioni («default o ultima scelta»)', ['off', 'wait', 'nopos', 'offline', 'unknown'].every(k => T.terrainTol({ kind: k }, 0.7) === 0.7 && T.terrainTol({ kind: k }, 1.3) === 1.3) && T.terrainTol(null, 0.7) === 0.7 && T.terrainTol(undefined, 0.7) === 0.7);
ok('un terreno fuori tabella non dà una tolleranza inventata', T.terrainTol({ kind: 'terrain', id: 'lava' }, 0.7) === 0.7 && T.terrainTol({ kind: 'terrain', id: '__proto__' }, 0.7) === 0.7 && T.terrainTol({ kind: 'terrain', id: 'constructor' }, 0.7) === 0.7);

// ---------- 10. token e impostazioni salvate ----------
const PK = 'pk.' + 'a'.repeat(40);
eq('token: vuoto, segreto (sk. e tk., anche in maiuscolo), non valido, pubblico (anche con spazi attorno)', ['', '   ', null, undefined, 'sk.' + 'a'.repeat(40), 'tk.' + 'a'.repeat(40), 'SK.abc', 'pk.corto', 'pk.' + 'a'.repeat(19), 'xx.' + 'a'.repeat(40), 'PK.' + 'a'.repeat(40), 'pk.' + 'a b'.repeat(20), 'pk.' + 'a'.repeat(401), 'xpk.' + 'a'.repeat(40), PK + '!', PK, '  ' + PK + '\n', 'pk.' + 'a'.repeat(20), 'pk.' + 'a'.repeat(400), 'pk.eyJ1IjoiZXhhbXBsZSIsImEiOiJjbGFiY2RlZmcwMDAwM3BwZyJ9.AbCdEf-gH_iJkLmNoPqRs'].map(s => T.terrainTokenKind(s)),
  ['empty', 'empty', 'empty', 'empty', 'secret', 'secret', 'secret', 'bad', 'bad', 'bad', 'bad', 'bad', 'bad', 'bad', 'bad', 'ok', 'ok', 'ok', 'ok', 'ok']);
eq('impostazioni di serie: spento, senza icona, avviso non letto, senza token', { ...T.TERRAIN_DEFAULT }, { on: false, btn: false, ok: false, token: '' });
ok('il valore di serie è bloccato e chi legge ne riceve sempre una copia nuova', Object.isFrozen(T.TERRAIN_DEFAULT) && T.sanitizeTerrain(null) !== T.TERRAIN_DEFAULT && T.sanitizeTerrain(null) !== T.sanitizeTerrain(null));
ok('dati inventati o rovinati danno le impostazioni di serie', [null, undefined, 0, 1, 'x', true, [], [1], {}, { on: 'sì' }, { on: 1, btn: 1, ok: 1, token: 1 }, { token: {} }].every(o => JSON.stringify(T.sanitizeTerrain(o)) === JSON.stringify(T.TERRAIN_DEFAULT)));
eq('acceso solo se l’avviso è stato accettato (ok); un valore acceso senza «ok» torna spento', [T.sanitizeTerrain({ on: true }), T.sanitizeTerrain({ on: true, ok: false }), T.sanitizeTerrain({ on: true, ok: true })],
  [{ on: false, btn: false, ok: false, token: '' }, { on: false, btn: false, ok: false, token: '' }, { on: true, btn: true, ok: true, token: '' }]);
eq('acceso = l’icona c’è; spento con l’icona (dopo il tocco sull’icona) resta con l’icona', [T.sanitizeTerrain({ on: true, btn: false, ok: true }), T.sanitizeTerrain({ on: false, btn: true, ok: true })],
  [{ on: true, btn: true, ok: true, token: '' }, { on: false, btn: true, ok: true, token: '' }]);
ok('il token si salva solo se è pubblico (pk.); mai uno segreto', T.sanitizeTerrain({ token: PK }).token === PK && T.sanitizeTerrain({ token: '  ' + PK + ' ' }).token === PK
  && T.sanitizeTerrain({ token: 'sk.' + 'a'.repeat(40) }).token === '' && T.sanitizeTerrain({ token: 'tk.' + 'a'.repeat(40) }).token === '' && T.sanitizeTerrain({ token: 'pk.x' }).token === '');
ok('i dati in più non entrano (nessuna risposta di Mapbox, nessuna posizione)', JSON.stringify(Object.keys(T.sanitizeTerrain({ on: true, ok: true, token: PK, out: { id: 'sabbia' }, lat: 45, lon: 11, id: 'roccia', pt: {} })).sort()) === JSON.stringify(['btn', 'ok', 'on', 'token']));
ok('le impostazioni del terreno non passano per «settings»: il token non entra nella copia di sicurezza', !/const DEFAULTS = Object\.freeze\(\{[^}]*(terrain|token|mapbox)/i.test(html)
  && /function exportData\(\) \{ return JSON\.stringify\(\{ app: 'camper-in-piano', v: 2, dv: DATA_VER, settings: S\.settings, planes: S\.planes, ext: S\.ext \}\); \}/.test(html));

// ---------- 11. simulazione: 20 minuti di GPS, un secondo alla volta ----------
// Stessa logica del servizio nella pagina (tick ogni secondo, richiesta se terrainDue, esito dopo 300 ms), ma con un orologio finto.
function simulate({ seconds, fixAt, answer, online = () => true, token = 'pk.x', latency = 300 }) {
  const fixes = [], reqs = [], views = [];
  let busy = false, fatal = false, out = null, lastReq = null, fails = 0, backoffUntil = 0, pending = null;
  for (let t = 0; t <= seconds * 1000; t += 1000) {
    if (pending && t >= pending.at) {   // la risposta è arrivata
      const r = pending.res; pending = null; busy = false;
      out = { ...r, pt: reqs[reqs.length - 1].pt };
      if (r.kind === 'ok') { fails = 0; backoffUntil = 0; } else if (r.kind === 'auth') fatal = true; else { fails++; if (r.kind === 'rate') backoffUntil = t + T.TERRAIN_RATE_MS; }
    }
    const f = fixAt(t / 1000);
    if (f) { fixes.push({ t, ...f }); while (fixes.length > 1 && t - fixes[0].t > 9000) fixes.shift(); }
    const env = { on: true, token, online: online(t / 1000), visible: true, fix: T.terrainFix(fixes, t), still: T.terrainStill(fixes, t), busy, fatal, out, lastReq, fails, backoffUntil, geoErr: null, hadFix: fixes.length > 0 };
    if (T.terrainDue(env, t)) {
      busy = true; lastReq = t;
      const res = answer(t / 1000, reqs.length);
      reqs.push({ t, pt: { lat: env.fix.lat, lon: env.fix.lon }, still: env.still });
      pending = { at: t + latency, res };
    }
    views.push(T.terrainView({ ...env, busy }));
  }
  return { reqs, views, spacing: reqs.slice(1).map((r, i) => r.t - reqs[i].t) };
}
const OKR = (id = 'asfalto') => ({ kind: 'ok', id });
const parked = (lat = 45, lon = 11) => () => ({ lat, lon, acc: 5, speed: null });
{
  const s = simulate({ seconds: 1200, fixAt: parked(), answer: () => OKR() });
  ok('sim. parcheggiato 20 minuti: UNA sola richiesta, dopo 3–4 secondi dalla prima posizione', s.reqs.length === 1 && s.reqs[0].t >= 3000 && s.reqs[0].t <= 4000, 'richieste: ' + s.reqs.map(r => r.t / 1000 + ' s').join(', '));
  ok('sim. parcheggiato: dopo la risposta si vede il terreno e non cambia più', s.views.slice(6).every(v => v.kind === 'terrain' && v.id === 'asfalto'));
}
{
  const s = simulate({ seconds: 1200, fixAt: t => ({ lat: 45 + Math.sin(t * 1.7) * 0.00003, lon: 11 + Math.cos(t * 2.3) * 0.00003, acc: 8, speed: null }), answer: () => OKR('terra') });
  ok('sim. GPS che ballonzola di ±3 m: una sola richiesta in 20 minuti', s.reqs.length === 1, 'richieste: ' + s.reqs.length);
}
{
  // guida e sosta: ferma 0–60 s, guida 60–120 s (14 m/s verso nord), ferma 120–200, guida 200–230, ferma da lì
  const pos = t => { let km = 0; const drive = (a, b) => Math.max(0, Math.min(t, b) - a) * 14; km += drive(60, 120) + drive(200, 230); return { lat: 45 + km / 111320, lon: 11, acc: 6, speed: (t > 60 && t < 120) || (t > 200 && t < 230) ? 14 : null }; };
  const s = simulate({ seconds: 600, fixAt: pos, answer: (t, n) => OKR(['asfalto', 'ghiaia', 'sabbia'][n % 3]) });
  ok('sim. tre soste: una richiesta per sosta, nessuna mentre si guida', s.reqs.length === 3 && s.reqs.every(r => r.still) && !s.reqs.some(r => (r.t / 1000 > 61 && r.t / 1000 < 120) || (r.t / 1000 > 201 && r.t / 1000 < 230)), s.reqs.map(r => r.t / 1000).join(', '));
  ok('sim. tre soste: mai due richieste a meno di 15 secondi', s.spacing.every(x => x >= 15000), s.spacing.join(', '));
  const drivingView = s.views[90];   // a 90 s si guida da 30 s: la risposta della prima sosta è di 840 m fa
  ok('sim. mentre si guida non si vede il terreno della sosta di prima: «in attesa»', drivingView.kind === 'wait' && drivingView.why === 'move', JSON.stringify(drivingView));
  ok('sim. fermi di nuovo: il terreno della nuova sosta', s.views[150].kind === 'terrain' && s.views[150].id === 'ghiaia' && s.views[400].id === 'sabbia', JSON.stringify([s.views[150], s.views[400]]));
}
{
  const s = simulate({ seconds: 600, fixAt: parked(), answer: () => ({ kind: 'net' }) });
  eq('sim. rete assente (ogni richiesta fallisce): distanze 15 s, 30 s, 60 s, 60 s…', s.spacing.slice(0, 5).map(x => x / 1000), [15, 30, 60, 60, 60]);
  ok('sim. rete assente: si vede «nessuna rete», mai un terreno', s.views.slice(8).every(v => v.kind === 'offline'));
  ok('sim. rete assente: 10 minuti = al massimo 12 richieste', s.reqs.length <= 12, s.reqs.length + ' richieste');
}
{
  const s = simulate({ seconds: 600, fixAt: parked(), online: t => t < 100 || t > 200, answer: () => OKR('roccia') });
  ok('sim. senza rete dal secondo 100 al 200 con la risposta già arrivata: «nessuna rete» in quel periodo, poi di nuovo il terreno senza richieste nuove', s.reqs.length === 1 && s.views[150].kind === 'offline' && s.views[250].kind === 'terrain' && s.views[250].id === 'roccia');
}
{
  const s = simulate({ seconds: 600, fixAt: parked(), online: t => t > 120, answer: () => OKR('sabbia') });
  ok('sim. si parte senza rete: nessuna richiesta finché non torna; poi una subito (entro 15 s dall’ultima, che non c’è)', s.reqs.length === 1 && s.reqs[0].t >= 121000 && s.reqs[0].t <= 123000 && s.views[60].kind === 'offline', s.reqs.map(r => r.t / 1000).join(','));
}
{
  const s = simulate({ seconds: 600, fixAt: parked(), answer: () => ({ kind: 'rate', code: 429 }) });
  ok('sim. «troppe richieste» (429): dopo ogni risposta si aspetta almeno un minuto', s.spacing.length >= 5 && s.spacing.every(x => x >= 60000), s.spacing.join(', '));
}
{
  const s = simulate({ seconds: 600, fixAt: parked(), answer: () => ({ kind: 'auth', code: 401 }) });
  ok('sim. token rifiutato (401): una richiesta sola, poi si smette; «?» col motivo', s.reqs.length === 1 && s.views[300].kind === 'unknown' && s.views[300].why === 'auth' && s.views[300].code === 401);
}
{
  const s = simulate({ seconds: 600, fixAt: parked(), answer: (t, n) => (n < 2 ? { kind: 'http', code: 503 } : OKR('terra')) });
  eq('sim. due errori e poi la risposta: attese 15 s e 30 s, poi basta', s.spacing.map(x => x / 1000).concat(s.reqs.length), [15, 30, 3]);
  ok('sim. dopo la risposta buona torna il terreno e si azzera la serie di errori', s.views[300].kind === 'terrain' && s.views[300].id === 'terra');
}
{
  const s = simulate({ seconds: 300, fixAt: t => (t < 100 ? { lat: 45, lon: 11, acc: 5, speed: null } : null), answer: () => OKR() });
  ok('sim. il GPS smette di dare posizioni: nessuna richiesta nuova; dopo 10 secondi «niente GPS»', s.reqs.length === 1 && s.views[105].kind === 'terrain' && s.views[115].kind === 'nopos' && s.views[115].why === 'nofix', JSON.stringify([s.views[105], s.views[115]]));
}
{
  const s = simulate({ seconds: 600, fixAt: t => ({ lat: 45 + 0.5 * t / 111320, lon: 11, acc: 5, speed: null }), answer: () => OKR('terra') });   // 0,5 m/s: lentissimo, sotto la soglia di 1 m/s
  ok('sim. un camper che avanza piano (0,5 m/s) conta come fermo: una richiesta ogni ~20 s (10 m), mai a meno di 15 s', s.reqs.length >= 20 && s.reqs.length <= 32 && s.spacing.every(x => x >= 15000), s.reqs.length + ' richieste');
}
{
  const s = simulate({ seconds: 600, fixAt: parked(), token: '', answer: () => OKR() });
  ok('sim. senza token: nessuna richiesta, si vede «?» (manca il token)', s.reqs.length === 0 && s.views.every(v => v.kind === 'unknown' && v.why === 'token'));
}
{
  const s = simulate({ seconds: 600, fixAt: () => ({ lat: 45, lon: 11, acc: 60, speed: null }), answer: () => OKR() });
  ok('sim. GPS impreciso (60 m): nessuna richiesta, «niente GPS»', s.reqs.length === 0 && s.views.slice(5).every(v => v.kind === 'nopos' && v.why === 'poor'));
}

// ---------- 12. punti fermi del codice nella pagina ----------
const scriptJs = html.slice(html.indexOf('/* ===== Terreno: il servizio (V1.7) ===== */'), html.indexOf('// ==== BRAY START ===='));
ok('il servizio chiede a Mapbox senza cache e senza cookie, con un limite di tempo', /fetch\(terrainUrl\(lat, lon, token\), \{ signal: ctrl\.signal, cache: 'no-store', credentials: 'omit' \}\)/.test(scriptJs) && /setTimeout\(\(\) => ctrl\.abort\(\), TERRAIN_TIMEOUT_MS\)/.test(scriptJs));
ok('il GPS è quello preciso, senza posizioni vecchie', /enableHighAccuracy: true, maximumAge: 0/.test(scriptJs));
ok('le risposte di Mapbox non vengono scritte da nessuna parte (né salvataggio, né storage)', !/localStorage|sessionStorage|indexedDB|caches\./.test(scriptJs));
ok('il token non finisce mai in un testo mostrato o in un log', !/console\./.test(scriptJs) && !/(textContent|setText|innerHTML)[^;\n]*\.token/.test(scriptJs.replace(/fld\.value = T\.token/, '')));
ok('«Prova il token» rispetta i 15 secondi e conta come richiesta', /if \(terr\.lastReq != null && now - terr\.lastReq < TERRAIN_GAP_MS\) \{ terrSay/.test(scriptJs) && /terrTesting = true; terr\.lastReq = now;/.test(scriptJs));
ok('ogni richiesta del servizio segna l’istante prima di partire (terr.lastReq)', /terr\.busy = true; terr\.lastReq = now;/.test(scriptJs));
ok('«Prova il token» usa il punto fisso, non la posizione', /terrRequest\(TERRAIN_TEST_PT\.lat, TERRAIN_TEST_PT\.lon, v/.test(scriptJs));
ok('spegnere e riaccendere non azzera l’ultimo istante di richiesta (niente scorciatoia per chiedere più spesso)', !/terr\.lastReq = null/.test(scriptJs));

process.exit(fails ? 1 : 0);
