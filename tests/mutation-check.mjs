#!/usr/bin/env node
// Controllo «a mutazioni»: dimostra che i test si accorgono davvero di un errore nel codice.
//
//   node tests/mutation-check.mjs                    tutte le mutazioni
//   node tests/mutation-check.mjs «parte del nome»   solo quelle il cui nome contiene il testo (una o più parole, per riprovarne alcune)
//
// Per ogni mutazione: fa una copia temporanea di release/index.html con UNA sola modifica (per esempio il segno del rollio
// rovesciato), copia i test dei calcoli accanto, li lancia e si aspetta che almeno un controllo FALLISCA.
// Se una mutazione passa inosservata esce con 1: quella parte del codice non è protetta dai test.
// Non modifica niente in release/ né altrove: lavora in una cartella temporanea che poi cancella.
// Copre il codice provato dai test Node (blocchi CORE (dalla V1.6 anche i cunei per entrare nella tolleranza e il suggerimento «per stare ancora meglio»), PARSERS, BRAY, PWA, il neon, il dizionario delle lingue, le impostazioni (anche il tema, dalla V1.5), i colori del tema e il riconoscimento di iPhone e iPad, blocco PLATFORM; dalla V1.7 la tolleranza automatica dal terreno: blocco TERRAIN e punti fissi del servizio). Le parti di interfaccia sono provate dai test nel browser;
// il popup dell’asino per iPhone e iPad è provato nel browser anche con `python3 tests/ui/mutate-ios.py` (rotture di prova fatte in una copia, come qui).
// Il tema chiaro o scuro (V1.5) è provato nel browser anche con `python3 tests/ui/mutate-theme.py`.
import { readFileSync, writeFileSync, mkdirSync, mkdtempSync, copyFileSync, rmSync, readdirSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const html = readFileSync(join(here, '..', 'release', 'index.html'), 'utf8');
const SUITES = ['test-core.mjs', 'test-ext.mjs', 'test-bray.mjs', 'test-pwa.mjs', 'test-neon.mjs', 'test-i18n.mjs', 'test-platform.mjs', 'test-settings.mjs', 'test-terrain.mjs', 'test-drive.mjs'];

// [descrizione, testo originale (deve comparire UNA volta sola nel file), testo mutato]
const MUTATIONS = [
  ['segno del rollio rovesciato', 'roll: Math.asin(clamp(u[1], -1, 1)) / DEG', 'roll: -Math.asin(clamp(u[1], -1, 1)) / DEG'],
  ['beccheggio letto sull’asse sbagliato', 'pitch: Math.asin(clamp(u[0], -1, 1)) / DEG', 'pitch: Math.asin(clamp(u[1], -1, 1)) / DEG'],
  ['telefono con la parte alta verso la cabina: assi scambiati', 'case \'front\': return [y, -x, z];', 'case \'front\': return [-y, x, z];'],
  ['piano memorizzato ignorato', 'return norm3(matVec(alignToZ(plane.ref), gv));', 'return norm3(gv);'],
  ['arrotondamento per difetto invece che per eccesso', 'const roundUp1 = v => Math.ceil(v * 10 - 1e-6) / 10;', 'const roundUp1 = v => Math.round(v * 10) / 10;'],
  ['gradino insufficiente accettato', 'levels.findIndex(l => l >= raw - LIFT_EPS)', 'levels.findIndex(l => l >= raw - 1)'],
  ['rialzo in meno del necessario non penalizzato', 'const W_SHORT = 2;', 'const W_SHORT = 0;'],
  ['impostazione «2 cunei» ignorata', 'const maxN = cfg.wedges === 2 ? 2 : 3;', 'const maxN = 3;'],
  ['ripartizione fra rollio e beccheggio sbagliata', 'const dr = (c + s - e) / 2, dp = (c + e - s) / 2;', 'const dr = (c + s + e) / 2, dp = (c + e + s) / 2;'],
  ['tolleranza ignorata (si corregge anche entro ±tol)', 'const Pn = Math.abs(pitch) > cfg.tol ? P : 0, Rn = Math.abs(roll) > cfg.tol ? R : 0;', 'const Pn = P, Rn = R;'],
  ['WitMotion: fondoscala sbagliato (8 g invece di 16 g)', 'const A = 16 * G0 / 32768;', 'const A = 8 * G0 / 32768;'],
  ['WitMotion: somma di controllo ignorata', 'if ((sum & 0xff) !== p[10]) { i++; st.bad++; continue; }', 'if (false) { i++; st.bad++; continue; }'],
  ['raglio: attesa di 2 secondi invece di 4', 'const BRAY_HOLD_MS = 4000;', 'const BRAY_HOLD_MS = 2000;'],
  ['neon: margine di 10 cm invece di 15', 'const NEON_MARGIN = 15, NEON_HYST = 2;', 'const NEON_MARGIN = 10, NEON_HYST = 2;'],
  ['neon: nessuna isteresi tra rosso e arancione', 'const NEON_MARGIN = 15, NEON_HYST = 2;', 'const NEON_MARGIN = 15, NEON_HYST = 0;'],
  ['neon: acceso anche quando il camper è in piano', 'function neonKind(res, level, cfg, prev) {\n  if (level) return null;', 'function neonKind(res, level, cfg, prev) {\n  if (false) return null;'],
  ['neon: la soglia ignora l’altezza dei cunei', 'const reach = wedgeTop(cfg) + NEON_MARGIN;', 'const reach = 10 + NEON_MARGIN;'],
  ['neon: rosso e arancione scambiati', "> reach - (prev === 'red' ? NEON_HYST : 0) ? 'red' : 'orange';", "> reach - (prev === 'red' ? NEON_HYST : 0) ? 'orange' : 'red';"],
  ['lingue: manca la traduzione di un testo', "'Copiato.': 'Copied.',", "'Copiato': 'Copied.',"],
  ['lingue: segnaposto sbagliato nella traduzione', "'Solleva {n} ruote': 'Lift {n} wheels',", "'Solleva {n} ruote': 'Lift {m} wheels',"],
  ['lingue: una traduzione è rimasta in italiano', "'resta a terra': 'stays on the ground',", "'resta a terra': 'resta a terra',"],
  ['impostazioni: tolleranza predefinita di nuovo 0,6°', "wedges: 3, tol: 0.7, alerts: false", "wedges: 3, tol: 0.6, alerts: false"],
  ['impostazioni: anche i dati nuovi (dv = 1) con 0,6° scelto a mano passano a 0,7°', "(!(Number(dv) >= DATA_VER) && tol === OLD_TOL ? DEFAULTS.tol : tol)", "(tol === OLD_TOL ? DEFAULTS.tol : tol)"],
  ['impostazioni: dai dati vecchi ogni tolleranza diventa 0,7°, non solo 0,6°', "(!(Number(dv) >= DATA_VER) && tol === OLD_TOL ? DEFAULTS.tol : tol)", "(!(Number(dv) >= DATA_VER) ? DEFAULTS.tol : tol)"],
  ['orizzontale: «A sinistra» e «A destra» scambiati', "const landOrient = side => (side === 'left' ? 'left' : side === 'right' ? 'right' : null);", "const landOrient = side => (side === 'left' ? 'right' : side === 'right' ? 'left' : null);"],
  ['verticale: la parte alta del telefono non torna verso la cabina', "const PORTRAIT_ORIENT = 'front';", "const PORTRAIT_ORIENT = 'rear';"],
  // V1.3.3: riconoscimento di iPhone e iPad (blocco PLATFORM) e popup dell’asino
  ['iPhone/iPad: Android non escluso per primo (un Android con «iPhone» nel nome passerebbe per un iPhone)', 'if (/Android/i.test(u)) return false;', ''],
  ['iPhone/iPad: l’iPod non è più riconosciuto', 'if (/iP(hone|ad|od)/.test(u)) return true;', 'if (/iP(hone|ad)/.test(u)) return true;'],
  ['iPhone/iPad: l’iPad con «iPad» nel nome non è più riconosciuto', 'if (/iP(hone|ad|od)/.test(u)) return true;', 'if (/iP(hone|od)/.test(u)) return true;'],
  ['iPhone/iPad: l’iPhone non è più riconosciuto', 'if (/iP(hone|ad|od)/.test(u)) return true;', 'if (/iP(ad|od)/.test(u)) return true;'],
  ['iPhone/iPad: iPad moderno (Mac con schermo a tocco) non riconosciuto: soglia dei punti di contatto a 5', 'Number(touchPoints) > 1;', 'Number(touchPoints) > 5;'],
  ['iPhone/iPad: un Mac con un solo punto di contatto passa per un iPad (soglia a 0)', 'Number(touchPoints) > 1;', 'Number(touchPoints) > 0;'],
  ['iPhone/iPad: un Mac senza schermo a tocco passa per un iPad', '&& Number(touchPoints) > 1;', ';'],
  ['iPhone/iPad: il nome del sistema (platform) non viene più letto, solo l’user agent', "/Macintosh|MacIntel/.test(u + ' ' + String(platform || ''))", '/Macintosh|MacIntel/.test(u)'],
  ['iPhone/iPad: all’avvio il popup non dipende più dal riconoscimento', "if (isAppleMobile(navigator.userAgent, navigator.platform, navigator.maxTouchPoints) || location.hash === '#iphone') showIosGate();", "if (location.hash === '#iphone') showIosGate();"],
  ['iPhone/iPad: l’anteprima «#iphone» tolta', "|| location.hash === '#iphone') showIosGate();", ') showIosGate();'],
  ['iPhone/iPad: il popup parte già aperto (senza «hidden»)', 'aria-labelledby="iosDonkey" tabindex="-1" hidden>', 'aria-labelledby="iosDonkey" tabindex="-1">'],
  ['iPhone/iPad: immagine dell’asino rovinata', "const DONKEY_B64 = 'UklGR", "const DONKEY_B64 = 'UklGS"],
  // V1.5: tema chiaro o scuro (blocco SETTINGS, dizionario delle lingue, colori letti da test-pwa). Le parti che si vedono nella pagina: tests/ui/mutate-theme.py
  ['tema: il tema di serie è di nuovo il chiaro', "lang: 'it', theme: 'dark', drive: true });", "lang: 'it', theme: 'light', drive: true });"],
  ['tema: i temi ammessi sono tre (anche «auto»)', "const THEMES = ['dark', 'light'];", "const THEMES = ['dark', 'light', 'auto'];"],
  ['tema: nell’elenco il chiaro viene per primo', "const THEMES = ['dark', 'light'];", "const THEMES = ['light', 'dark'];"],
  ['tema: un valore salvato non valido dà il chiaro invece dello scuro', "const themeOf = v => (THEMES.includes(v) ? v : DEFAULTS.theme);", "const themeOf = v => (THEMES.includes(v) ? v : 'light');"],
  ['tema: un valore salvato qualunque passa com’è', "const themeOf = v => (THEMES.includes(v) ? v : DEFAULTS.theme);", "const themeOf = v => v;"],
  ['tema: nel dizionario «Chiaro» non ha più la traduzione', "'Chiaro': 'Light',", "'Chiaro ': 'Light',"],
  ['tema: nel dizionario «Scuro» è rimasto in italiano', "'Scuro': 'Dark',", "'Scuro': 'Scuro',"],
  ['tema: nel dizionario «Tema dell’app» ha un segnaposto di troppo', "'Tema dell’app': 'App theme',", "'Tema dell’app': 'App {theme}',"],
  ['tema: il colore della barra del chiaro non è lo sfondo del chiaro', "const THEME_COLOR = { dark: '#0D1310', light: '#EDF1EC' };", "const THEME_COLOR = { dark: '#0D1310', light: '#EDF1ED' };"],
  ['tema: il colore della barra dello scuro non è quello del manifest', "const THEME_COLOR = { dark: '#0D1310', light: '#EDF1EC' };", "const THEME_COLOR = { dark: '#0D1311', light: '#EDF1EC' };"],
  // V1.6: cunei per ENTRARE nella tolleranza (non per il centro), neon sul bisogno per entrare, suggerimento «per stare ancora meglio» (±0,5°). Le parti che si vedono nella pagina: tests/ui/ui_test_ideal.py
  ['bordo: le altezze esatte ignorano la tolleranza (di nuovo il centro perfetto)', 'const Rt = Rn > 0 ? Math.max(0, R - tr + EDGE_IN) : 0, Pt = Pn > 0 ? Math.max(0, P - tp + EDGE_IN) : 0;', 'const Rt = Rn > 0 ? R : 0, Pt = Pn > 0 ? P : 0;'],
  ['bordo: niente scarto di 1 mm verso l’interno', 'const EDGE_IN = 0.1;', 'const EDGE_IN = 0;'],
  ['bordo: scarto di 1 cm invece di 1 mm', 'const EDGE_IN = 0.1;', 'const EDGE_IN = 1;'],
  ['bordo: res.edge sempre zero', 'level: false, fit: null, edge: Rt + Pt };', 'level: false, fit: null, edge: 0 };'],
  ['bordo: lifts[k].edge non assegnato alle ruote', 'lifts[k].raw = rawW[i]; lifts[k].edge = rawE[i];', 'lifts[k].raw = rawW[i];'],
  ['neon: il bisogno torna quello del centro perfetto (la tolleranza non conta)', 'function neonNeed(res) { return res.edge || 0; }', 'function neonNeed(res) { return Math.max(...CORNERS.map(k => res.lifts[k].raw)); }'],
  ['oltre: altezze del centro perfetto invece che del bordo della tolleranza', 'const l = liftFor(i === 0 && single ? hOne : rawE[i], levels, cfg.maxLift);', 'const l = liftFor(rawW[i], levels, cfg.maxLift);'],
  ['oltre: un cuneo solo alto Rt + Pt invece del doppio del maggiore (la buca su una ruota resterebbe fuori tolleranza)', 'const hOne = 2 * Math.max(Rt, Pt);', 'const hOne = Rt + Pt;'],
  ['oltre: il secondo cuneo si propone sempre', 'const single = err1 - 1 < W_WEDGE;', 'const single = false;'],
  ['oltre: il cuneo solo basta sempre (mai il secondo)', 'const single = err1 - 1 < W_WEDGE;', 'const single = true;'],
  ['oltre: la regola del secondo cuneo dimentica che si punta al bordo (err1 senza il − 1)', 'const single = err1 - 1 < W_WEDGE;', 'const single = err1 < W_WEDGE;'],
  ['suggerimento: la tolleranza bassa è 0,7° invece di 0,5°', 'const IDEAL_TOL = 0.5;', 'const IDEAL_TOL = 0.7;'],
  ['suggerimento: c’è anche quando la tolleranza scelta è già bassa', 'if (!(cfg.tol > IDEAL_TOL + 1e-9)) return null;', ''],
  ['suggerimento: i consigli che non portano entro ±0,5° non vengono scartati', 'return !r.level && r.fit && r.fit.e <= FIT ? r : null;', 'return !r.level ? r : null;'],
  ['suggerimento: calcolato con la tolleranza scelta invece che con ±0,5°', 'const r = computeLifts(u, { ...cfg, tol: IDEAL_TOL }, prev);', 'const r = computeLifts(u, cfg, prev);'],
  // V1.7: tolleranza automatica dal terreno (blocco TERRAIN e servizio). Le parti che si vedono nella pagina (icona, cursore grigio, anello della bolla): tests/ui/ui_test_terrain.py
  ['terreno: pausa fra le richieste di 1,5 secondi invece di 15', 'const TERRAIN_GAP_MS = 15000;', 'const TERRAIN_GAP_MS = 1500;'],
  ['terreno: pausa fra le richieste di 10 secondi invece di 15', 'const TERRAIN_GAP_MS = 15000;', 'const TERRAIN_GAP_MS = 10000;'],
  ['terreno: la pausa fra le richieste è ignorata', 'if (st.lastReq != null && now - st.lastReq < terrainGap(st.fails)) return false;', ''],
  ['terreno: la pausa dopo gli errori non cresce (sempre 15 secondi)', 'now - st.lastReq < terrainGap(st.fails)', 'now - st.lastReq < TERRAIN_GAP_MS'],
  ['terreno: la pausa dopo gli errori arriva a 2 minuti', 'Math.min(4, 2 ** (fails - 1))', 'Math.min(8, 2 ** (fails - 1))'],
  ['terreno: la pausa dopo gli errori cresce troppo in fretta', 'Math.min(4, 2 ** (fails - 1))', 'Math.min(4, 2 ** fails)'],
  ['terreno: la pausa dopo «troppe richieste» (429) è ignorata', 'if (now < st.backoffUntil) return false;', ''],
  ['terreno: dopo «troppe richieste» si aspetta 5 secondi invece di un minuto', 'const TERRAIN_RATE_MS = 60000;', 'const TERRAIN_RATE_MS = 5000;'],
  ['terreno: richieste anche con il camper in movimento', 'if (!f || !st.still || (Number.isFinite(f.acc) && f.acc > TERRAIN_MAX_ACC)) return false;', 'if (!f || (Number.isFinite(f.acc) && f.acc > TERRAIN_MAX_ACC)) return false;'],
  ['terreno: richieste anche con un GPS impreciso', 'if (!f || !st.still || (Number.isFinite(f.acc) && f.acc > TERRAIN_MAX_ACC)) return false;', 'if (!f || !st.still) return false;'],
  ['terreno: richieste anche con la pagina nascosta', 'if (!st.on || !st.token || !st.visible || !st.online || st.busy || st.fatal) return false;', 'if (!st.on || !st.token || !st.online || st.busy || st.fatal) return false;'],
  ['terreno: richieste anche senza rete', 'if (!st.on || !st.token || !st.visible || !st.online || st.busy || st.fatal) return false;', 'if (!st.on || !st.token || !st.visible || st.busy || st.fatal) return false;'],
  ['terreno: richieste in parallelo (con una già in corso)', 'if (!st.on || !st.token || !st.visible || !st.online || st.busy || st.fatal) return false;', 'if (!st.on || !st.token || !st.visible || !st.online || st.fatal) return false;'],
  ['terreno: si insiste anche con il token rifiutato', 'if (!st.on || !st.token || !st.visible || !st.online || st.busy || st.fatal) return false;', 'if (!st.on || !st.token || !st.visible || !st.online || st.busy) return false;'],
  ['terreno: richieste anche con il servizio spento', 'if (!st.on || !st.token || !st.visible || !st.online || st.busy || st.fatal) return false;', 'if (!st.token || !st.visible || !st.online || st.busy || st.fatal) return false;'],
  ['terreno: richieste anche senza token', 'if (!st.on || !st.token || !st.visible || !st.online || st.busy || st.fatal) return false;', 'if (!st.on || !st.visible || !st.online || st.busy || st.fatal) return false;'],
  ['terreno: la risposta già arrivata non si riusa nello stesso punto', "if (o && o.kind === 'ok' && o.pt && terrainDist(f, o.pt) < TERRAIN_MOVE_M) return false;", ''],
  ['terreno: anche una risposta con errore si riusa nello stesso punto', "o.kind === 'ok' && o.pt && terrainDist(f, o.pt) < TERRAIN_MOVE_M", 'o.pt && terrainDist(f, o.pt) < TERRAIN_MOVE_M'],
  ['terreno: nuova richiesta solo dopo 100 m invece di 10', 'const TERRAIN_MOVE_M = 10;', 'const TERRAIN_MOVE_M = 100;'],
  ['terreno: nuova richiesta già dopo 1 m', 'const TERRAIN_MOVE_M = 10;', 'const TERRAIN_MOVE_M = 1;'],
  ['terreno: nessun limite al GPS impreciso (300 m)', 'const TERRAIN_MAX_ACC = 30;', 'const TERRAIN_MAX_ACC = 300;'],
  ['terreno: «fermo» con 1 secondo di posizioni invece di 3', 'const TERRAIN_STILL_MIN_MS = 3000;', 'const TERRAIN_STILL_MIN_MS = 1000;'],
  ['terreno: «fermo» fino a 3 m/s', 'const TERRAIN_SPEED_MAX = 1;', 'const TERRAIN_SPEED_MAX = 3;'],
  ['terreno: a 1 m/s il camper è ancora «fermo»', 'last.speed >= TERRAIN_SPEED_MAX', 'last.speed > TERRAIN_SPEED_MAX'],
  ['terreno: la velocità del GPS è ignorata', 'if (hasSpeed && last.speed >= TERRAIN_SPEED_MAX) return false;', ''],
  ['terreno: con velocità sotto 0,5 m/s serve comunque il tempo', '(hasSpeed && last.speed < 0.5)', 'false'],
  ['terreno: le posizioni vecchie di 20 secondi contano ancora', 'const TERRAIN_FIX_AGE_MS = 10000;', 'const TERRAIN_FIX_AGE_MS = 20000;'],
  ['terreno: lo spostamento si guarda su 30 secondi invece di 8', 'const TERRAIN_STILL_MS = 8000;', 'const TERRAIN_STILL_MS = 30000;'],
  ['terreno: lo sfarfallio ammesso arriva a 30 m', 'Math.min(12, Math.max(5, 1.5 *', 'Math.min(30, Math.max(5, 1.5 *'],
  ['terreno: lo sfarfallio ammesso può scendere sotto 1,5 m', 'Math.min(12, Math.max(5, 1.5 *', 'Math.min(12, Math.max(1, 1.5 *'],
  ['terreno: lo sfarfallio ammesso non scende sotto 9 m', 'Math.min(12, Math.max(5, 1.5 *', 'Math.min(12, Math.max(9, 1.5 *'],
  ['terreno: lo sfarfallio ammesso è 3 volte l’incertezza', 'Math.min(12, Math.max(5, 1.5 *', 'Math.min(12, Math.max(5, 3 *'],
  ['terreno: la tolleranza dell’asfalto non è più 0,5°', '{ asfalto: 0.5, ghiaia: 0.8, terra: 1, sabbia: 1.2, dissestato: 1.5, roccia: 2 }', '{ asfalto: 0.6, ghiaia: 0.8, terra: 1, sabbia: 1.2, dissestato: 1.5, roccia: 2 }'],
  ['terreno: la tolleranza della ghiaia non è più 0,8°', '{ asfalto: 0.5, ghiaia: 0.8, terra: 1, sabbia: 1.2, dissestato: 1.5, roccia: 2 }', '{ asfalto: 0.5, ghiaia: 0.7, terra: 1, sabbia: 1.2, dissestato: 1.5, roccia: 2 }'],
  ['terreno: la tolleranza della terra non è più 1°', '{ asfalto: 0.5, ghiaia: 0.8, terra: 1, sabbia: 1.2, dissestato: 1.5, roccia: 2 }', '{ asfalto: 0.5, ghiaia: 0.8, terra: 1.1, sabbia: 1.2, dissestato: 1.5, roccia: 2 }'],
  ['terreno: la tolleranza della sabbia non è più 1,2°', '{ asfalto: 0.5, ghiaia: 0.8, terra: 1, sabbia: 1.2, dissestato: 1.5, roccia: 2 }', '{ asfalto: 0.5, ghiaia: 0.8, terra: 1, sabbia: 1.3, dissestato: 1.5, roccia: 2 }'],
  ['terreno: la tolleranza del dissestato non è più 1,5°', '{ asfalto: 0.5, ghiaia: 0.8, terra: 1, sabbia: 1.2, dissestato: 1.5, roccia: 2 }', '{ asfalto: 0.5, ghiaia: 0.8, terra: 1, sabbia: 1.2, dissestato: 1.4, roccia: 2 }'],
  ['terreno: la roccia non è più il massimo (2°)', '{ asfalto: 0.5, ghiaia: 0.8, terra: 1, sabbia: 1.2, dissestato: 1.5, roccia: 2 }', '{ asfalto: 0.5, ghiaia: 0.8, terra: 1, sabbia: 1.2, dissestato: 1.5, roccia: 1.8 }'],
  ['terreno: la roccia supera il massimo del cursore (2,5°)', '{ asfalto: 0.5, ghiaia: 0.8, terra: 1, sabbia: 1.2, dissestato: 1.5, roccia: 2 }', '{ asfalto: 0.5, ghiaia: 0.8, terra: 1, sabbia: 1.2, dissestato: 1.5, roccia: 2.5 }'],
  ['terreno: la tabella delle tolleranze non è più bloccata', 'const TERRAIN_TOL = Object.freeze({', 'const TERRAIN_TOL = ({'],
  ['terreno: sabbia e terra scambiate nell’elenco dei terreni', "const TERRAIN_IDS = ['asfalto', 'ghiaia', 'terra', 'sabbia', 'dissestato', 'roccia'];", "const TERRAIN_IDS = ['asfalto', 'ghiaia', 'sabbia', 'terra', 'dissestato', 'roccia'];"],
  ['terreno: un terreno fuori tabella dà una tolleranza inventata', "view && view.kind === 'terrain' && terrainOwn(TERRAIN_TOL, view.id) ? TERRAIN_TOL[view.id] : manual", "view && view.kind === 'terrain' ? TERRAIN_TOL[view.id] : manual"],
  ['terreno: la vista accetta un terreno fuori tabella', "o.id && terrainOwn(TERRAIN_TOL, o.id) ? { kind: 'terrain', id: o.id }", "o.id ? { kind: 'terrain', id: o.id }"],
  ['terreno: il tipo di pista «constructor» passa per un grado', "terrainOwn(TERRAIN_TRACK, ty) ? TERRAIN_TRACK[ty] : 'terra'", "TERRAIN_TRACK[ty] || 'terra'"],
  ['terreno: una pista senza grado non è più «terra»', "terrainOwn(TERRAIN_TRACK, ty) ? TERRAIN_TRACK[ty] : 'terra'", "terrainOwn(TERRAIN_TRACK, ty) ? TERRAIN_TRACK[ty] : 'ghiaia'"],
  ['terreno: pista di grado 2 = terra invece di ghiaia', "'track:grade2': 'ghiaia'", "'track:grade2': 'terra'"],
  ['terreno: pista di grado 3 = dissestato invece di terra', "'track:grade3': 'terra'", "'track:grade3': 'dissestato'"],
  ['terreno: pista di grado 4 = terra invece di dissestato', "'track:grade4': 'dissestato'", "'track:grade4': 'terra'"],
  ['terreno: la sabbia diventa terra', "sand: 'sabbia'", "sand: 'terra'"],
  ['terreno: la roccia diventa dissestato', "rock: 'roccia'", "rock: 'dissestato'"],
  ['terreno: il parcheggio non è più asfalto', "parking: 'asfalto'", "parking: 'terra'"],
  ['terreno: il bosco diventa terra', "wood: 'dissestato'", "wood: 'terra'"],
  ['terreno: l’erba diventa asfalto', "grass: 'terra'", "grass: 'asfalto'"],
  ['terreno: il cimitero vale terra invece di «?»', 'cemetery: null', "cemetery: 'terra'"],
  ['terreno: tra parcheggio e roccia vince la roccia', "['parking', 'rock', 'sand',", "['rock', 'parking', 'sand',"],
  ['terreno: tra roccia e sabbia vince la sabbia', "'rock', 'sand', 'wood'", "'sand', 'rock', 'wood'"],
  ['terreno: una strada oltre la portata conta ancora', "it.layer !== 'road' || it.d > rch", "it.layer !== 'road'"],
  ['terreno: una strada alla distanza esatta della portata non conta', "it.layer !== 'road' || it.d > rch", "it.layer !== 'road' || it.d >= rch"],
  ['terreno: tra due strade vince la più lontana', '(!best || it.d < best.d)', '(!best || it.d > best.d)'],
  ['terreno: un’area conta anche se non contiene il punto', "it.layer === 'landuse' && it.d === 0 &&", "it.layer === 'landuse' &&"],
  ['terreno: la strada vicina non vince più sulle aree', "if (best) return { ok: true, id: best.id, why: best.why };", ''],
  ['terreno: un elemento senza layer testuale è accettato', "typeof q.layer !== 'string' ||", ''],
  ['terreno: una distanza non numerica è accettata', "typeof q.distance !== 'number' ||", ''],
  ['terreno: una distanza negativa è accettata', '|| !(q.distance >= 0)', ''],
  ['terreno: una risposta senza forma documentata non è più «schema»', "json.type !== 'FeatureCollection' || ", ''],
  ['terreno: la risposta vuota non è più distinta', "if (!items.length) return { ok: false, why: 'empty' };", ''],
  ['terreno: la portata sulle strade arriva a 30 m', 'Math.min(15, Math.max(8,', 'Math.min(30, Math.max(8,'],
  ['terreno: la portata sulle strade scende a 4 m', 'Math.min(15, Math.max(8,', 'Math.min(15, Math.max(4,'],
  ['terreno: nell’indirizzo latitudine e longitudine sono scambiate', "lon.toFixed(5) + ',' + lat.toFixed(5)", "lat.toFixed(5) + ',' + lon.toFixed(5)"],
  ['terreno: nell’indirizzo le coordinate hanno 4 decimali', "lon.toFixed(5) + ',' + lat.toFixed(5)", "lon.toFixed(4) + ',' + lat.toFixed(4)"],
  ['terreno: il token non è codificato nell’indirizzo', 'encodeURIComponent(token)', 'token'],
  ['terreno: il tileset è il vecchio v7', "const TERRAIN_TILESET = 'mapbox.mapbox-streets-v8';", "const TERRAIN_TILESET = 'mapbox.mapbox-streets-v7';"],
  ['terreno: raggio di 250 m', 'const TERRAIN_RADIUS = 25;', 'const TERRAIN_RADIUS = 250;'],
  ['terreno: anche i layer degli edifici', "const TERRAIN_LAYERS = 'road,landuse';", "const TERRAIN_LAYERS = 'road,landuse,building';"],
  ['terreno: più elementi di quanti il servizio ne ammetta (60)', 'const TERRAIN_LIMIT = 30;', 'const TERRAIN_LIMIT = 60;'],
  ['terreno: l’indirizzo è http invece di https', "const TERRAIN_HOST = 'https://api.mapbox.com';", "const TERRAIN_HOST = 'http://api.mapbox.com';"],
  ['terreno: un token segreto (sk. o tk.) è accettato', "if (/^[st]k\\./i.test(v)) return 'secret';", ''],
  ['terreno: il token pubblico può essere cortissimo', '{20,400}$/.test(v)', '{1,400}$/.test(v)'],
  ['terreno: il token pubblico può essere lunghissimo', '{20,400}$/.test(v)', '{20,4000}$/.test(v)'],
  ['terreno: il token non deve più cominciare con pk.', '/^pk\\.[A-Za-z0-9._-]{20,400}$/', '/pk\\.[A-Za-z0-9._-]{20,400}$/'],
  ['terreno: il token può avere caratteri qualsiasi dopo pk.', '/^pk\\.[A-Za-z0-9._-]{20,400}$/', '/^pk\\.[^]{20,400}$/'],
  ['terreno: il servizio si accende anche senza aver letto l’avviso', 's.on = o.on && s.ok;', 's.on = o.on;'],
  ['terreno: acceso ma senza l’icona sulla pagina', 'if (s.on) s.btn = true;', ''],
  ['terreno: un token segreto o non valido si salva', "if (typeof o.token === 'string' && terrainTokenKind(o.token) === 'ok') s.token = o.token.trim();", "if (typeof o.token === 'string') s.token = o.token.trim();"],
  ['terreno: il valore di serie non è più bloccato', 'const TERRAIN_DEFAULT = Object.freeze({', 'const TERRAIN_DEFAULT = ({'],
  ['terreno: lo stato «spento» non c’è più', "if (!st.on) return { kind: 'off' };", ''],
  ['terreno: manca il token e non si dice', "if (!st.token) return { kind: 'unknown', why: 'token' };", ''],
  ['terreno: il permesso negato del GPS non si vede', "if (st.geoErr) return { kind: 'nopos', why: st.geoErr };", ''],
  ['terreno: senza rete si vede ancora il terreno trovato', "if (!st.online) return { kind: 'offline' };", ''],
  ['terreno: la rete caduta durante la richiesta non si vede', "if (o.kind === 'net') return { kind: 'offline' };", ''],
  ['terreno: il GPS impreciso (oltre 30 m) non si vede', "if (Number.isFinite(f.acc) && f.acc > TERRAIN_MAX_ACC) return { kind: 'nopos', why: 'poor' };", ''],
  ['terreno: una risposta di un altro posto (250 m) vale ancora', 'const TERRAIN_KEEP_M = 25;', 'const TERRAIN_KEEP_M = 250;'],
  ['terreno: la richiesta va fatta con la cache del browser', "cache: 'no-store', credentials: 'omit'", "cache: 'default', credentials: 'omit'"],
  ['terreno: la richiesta manda i cookie', "cache: 'no-store', credentials: 'omit'", "cache: 'no-store', credentials: 'include'"],
  ['terreno: il GPS può dare posizioni vecchie di un minuto', 'terrOnFix, terrOnGeoErr, { enableHighAccuracy: true, maximumAge: 0', 'terrOnFix, terrOnGeoErr, { enableHighAccuracy: true, maximumAge: 60000'],   // V1.9: «terrOnFix…» perché ora c’è anche il GPS della sicurezza in viaggio
  ['terreno: il GPS senza alta precisione', 'terrOnFix, terrOnGeoErr, { enableHighAccuracy: true, maximumAge: 0', 'terrOnFix, terrOnGeoErr, { enableHighAccuracy: false, maximumAge: 0'],
  ['terreno: nessun limite di tempo alla richiesta', 'const to = setTimeout(() => ctrl.abort(), TERRAIN_TIMEOUT_MS);', 'const to = null;'],
  ['terreno: spegnere e riaccendere azzera l’attesa dei 15 secondi', 'terr.out = null; terr.fails = 0; terr.backoffUntil = 0; terr.fatal = false; terr.geoErr = null;', 'terr.out = null; terr.lastReq = null; terr.fails = 0; terr.backoffUntil = 0; terr.fatal = false; terr.geoErr = null;'],
  ['terreno: «Prova il token» ignora i 15 secondi', 'if (terr.lastReq != null && now - terr.lastReq < TERRAIN_GAP_MS) {', 'if (false) {'],
  ['terreno: «Prova il token» non conta come richiesta', 'terrTesting = true; terr.lastReq = now;', 'terrTesting = true;'],
  ['terreno: «Prova il token» manda la posizione vera', 'terrRequest(TERRAIN_TEST_PT.lat, TERRAIN_TEST_PT.lon, v,', 'terrRequest(terr.fixes.length ? terr.fixes[terr.fixes.length - 1].lat : TERRAIN_TEST_PT.lat, TERRAIN_TEST_PT.lon, v,'],
  ['terreno: la richiesta del servizio non segna l’istante', 'terr.busy = true; terr.lastReq = now;', 'terr.busy = true;'],
  ['terreno: il token entra nella copia di sicurezza', 'settings: S.settings, planes: S.planes, ext: S.ext }); }', 'settings: S.settings, planes: S.planes, ext: S.ext, terrain: S.terrain }); }'],
  ['terreno: la risposta di Mapbox si salva nello storage', 'res.pt = pt; terr.out = res;', "res.pt = pt; terr.out = res; try { localStorage.setItem('mbLast', JSON.stringify(res)); } catch (e) { /* niente */ }"],
  // V1.9: sicurezza in viaggio e motore acceso (blocco DRIVE, provato da test-drive.mjs; la sicurezza di serie accesa da test-settings.mjs)
  ['viaggio: di serie spenta', "theme: 'dark', drive: true });", "theme: 'dark', drive: false });"],
  ['viaggio: si blocca solo oltre 12 km/h', 'const DRIVE_ON_KMH = 10, DRIVE_OFF_KMH = 8,', 'const DRIVE_ON_KMH = 12, DRIVE_OFF_KMH = 8,'],
  ['viaggio: si sblocca già sotto 10 (nessuna isteresi)', 'const DRIVE_ON_KMH = 10, DRIVE_OFF_KMH = 8,', 'const DRIVE_ON_KMH = 10, DRIVE_OFF_KMH = 10,'],
  ['viaggio: si blocca alla prima posizione', 'DRIVE_HITS = 2, DRIVE_STALE_MS', 'DRIVE_HITS = 1, DRIVE_STALE_MS'],
  ['viaggio: senza posizioni resta bloccata per sempre', 'now - st.lastAt <= DRIVE_STALE_MS', 'now - st.lastAt <= Infinity'],
  ['viaggio: la velocità sconosciuta conta come ferma', 'if (kmh == null || !Number.isFinite(kmh)) return st;', 'if (kmh == null || !Number.isFinite(kmh)) kmh = 0;'],
  ['viaggio: da fermo il GPS che «cammina» sembra un viaggio', 'if (!(d > fix.acc + prev.acc)) return null;', ''],
  ['viaggio: posizioni imprecise danno la velocità', 'if (!fix || (fix.acc != null && fix.acc > DRIVE_MAX_ACC)) return null;', 'if (!fix) return null;'],
  ['viaggio: m/s presi per km/h', 'return fix.speed * 3.6;', 'return fix.speed;'],
  ['motore: si accende anche con il telefono mosso a mano', '(vib > on && steady)', '(vib > on)'],
  ['motore: si spegne subito (lampeggia)', 'VIB_ON_MS = 2000, VIB_OFF_MS = 1500;', 'VIB_ON_MS = 2000, VIB_OFF_MS = 0;'],
  ['motore: V1.10, si spegne ancora dopo 4 s', 'VIB_ON_MS = 2000, VIB_OFF_MS = 1500;', 'VIB_ON_MS = 2000, VIB_OFF_MS = 4000;'],
  ['filtro motori vintage: V1.10, media ancora di 3 s', 'const ENGINE_WIN = 1000;', 'const ENGINE_WIN = 3000;'],
  ['motore: una sola soglia (lampeggia fra le due)', 'const VIB_OFF = 0.1;', 'const VIB_OFF = 0.3;'],
  ['V2.1: verde anche oltre il cuneo (margine di 15 cm)', 'neonNeed(r) <= wedgeTop(cfg) + 1e-9 - h', 'neonNeed(r) <= wedgeTop(cfg) + NEON_MARGIN - h'],
  ['V2.1: arancione senza la tolleranza più stretta (ruote vuote)', 'for (let i = Math.floor(cfg.tol * 10 + 1e-6) + 1; i <= SLEEP_TOL * 10; i++) {', 'for (let i = SLEEP_TOL * 10; i <= SLEEP_TOL * 10; i++) {'],
  ['motore: misure distanti contano come vibrazione', 'if (a.t - b.t > 200) continue;', ''],
  ['filtro motori vintage: media a blocchi tolta (dispersione delle singole misure)', 'const means = blocks.filter(b => b.n >= 2).map(b => norm3(b.v));', 'const means = []; for (let i = buf.length - 1; i >= 0 && buf[i].t >= t0; i--) means.push(buf[i].g);'],
];

const ONLY = process.argv.slice(2);
const count = (s, sub) => { let n = 0, i = -1; while ((i = s.indexOf(sub, i + 1)) !== -1) n++; return n; };
let missed = 0, bad = 0;
const root = mkdtempSync(join(tmpdir(), 'ciuchino-mut-'));
try {
  mkdirSync(join(root, 'tests')); mkdirSync(join(root, 'release'));
  for (const f of readdirSync(here)) if (/^test-.*\.mjs$/.test(f)) copyFileSync(join(here, f), join(root, 'tests', f));
  for (const f of readdirSync(join(here, '..', 'release'))) copyFileSync(join(here, '..', 'release', f), join(root, 'release', f));   // anche manifest e sw.js: li legge test-pwa
  // Prova di partenza: senza nessuna modifica tutti i test devono passare, altrimenti un «errore» più sotto non direbbe niente.
  writeFileSync(join(root, 'release', 'index.html'), html);
  for (const s of SUITES) {
    const r = spawnSync(process.execPath, [join(root, 'tests', s)], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
    const ko = (r.stdout || '').split('\n').filter(l => l.startsWith('FAIL')).length;
    if (r.status !== 0 || ko > 0) { console.log('FAIL ' + s + ' non passa nemmeno senza modifiche: il controllo a mutazioni non è affidabile.\n' + (r.stderr || '').split('\n').slice(0, 4).join('\n')); process.exit(1); }
  }
  console.log('OK   prova di partenza: senza modifiche tutti i test passano (' + SUITES.length + ' file)');
  for (const [what, from, to] of MUTATIONS) {
    if (ONLY.length && !ONLY.some(o => what.includes(o))) continue;
    const n = count(html, from);
    if (n !== 1) { console.log('FAIL ' + what + ' — il testo da modificare compare ' + n + ' volte (deve essere una sola): la mutazione non è applicabile'); bad++; continue; }
    writeFileSync(join(root, 'release', 'index.html'), html.replace(from, () => to));
    let caught = null;
    for (const s of SUITES) {
      const r = spawnSync(process.execPath, [join(root, 'tests', s)], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
      const ko = (r.stdout || '').split('\n').filter(l => l.startsWith('FAIL')).length;
      if (r.status !== 0 || ko > 0) { caught = s + (ko ? ' (' + ko + ' controlli falliti)' : ' (errore)'); break; }
    }
    if (caught) console.log('OK   rilevata: ' + what + '  →  ' + caught);
    else { console.log('FAIL NON RILEVATA: ' + what); missed++; }
  }
} finally { rmSync(root, { recursive: true, force: true }); }
const total = ONLY.length ? MUTATIONS.filter(m => ONLY.some(o => m[0].includes(o))).length : MUTATIONS.length;
console.log('\n' + (missed || bad ? 'ATTENZIONE: ' + missed + ' mutazioni non rilevate, ' + bad + ' non applicabili su ' + total + '.' : 'Tutte le ' + total + ' mutazioni sono state rilevate dai test.'));
process.exit(missed || bad ? 1 : 0);
