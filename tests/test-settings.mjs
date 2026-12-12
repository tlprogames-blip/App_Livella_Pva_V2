// Impostazioni della V1.3 che non toccano la pagina: valori predefiniti (tolleranza 0,7°), passaggio dal vecchio predefinito 0,6°,
// da che parte è ruotato il telefono per l'orizzontale e dove torna in verticale; dalla V1.5 anche la regola del tema (scuro di serie). Letto dal blocco SETTINGS dell'app.
import { readFileSync } from 'node:fs';

const html = readFileSync(new URL('../release/index.html', import.meta.url), 'utf8');
const m = html.match(/\/\/ ==== SETTINGS START ====([\s\S]*?)\/\/ ==== SETTINGS END ====/);
let fails = 0, n = 0;
const ok = (name, cond, extra = '') => { n++; if (!cond) fails++; console.log((cond ? 'OK   ' : 'FAIL ') + name + (extra ? '  ' + extra : '')); };
ok('il blocco SETTINGS c’è, una volta sola', !!m && html.split('// ==== SETTINGS START ====').length === 2);
const S = new Function(m[1] + '; return {DEFAULTS, OLD_TOL, DATA_VER, PORTRAIT_ORIENT, landOrient, migrateTol, THEMES, themeOf};')();
const { DEFAULTS, OLD_TOL, DATA_VER, PORTRAIT_ORIENT, landOrient, migrateTol, THEMES, themeOf } = S;

// 1. Valori predefiniti: rispetto alla V1.2 sono cambiati la tolleranza e, dalla V1.5, c’è la voce nuova «theme» (scritti qui da capo)
const V12 = { wheelbase: 330, track: 170, step: 2.5, maxLift: 10, preset: 'custom', wedges: 3, tol: 0.6, alerts: false, bray: false, wake: true, invert: false, view: 'portrait', lang: 'it' };
ok('tolleranza predefinita = 0,7°', DEFAULTS.tol === 0.7);
ok('il vecchio predefinito era 0,6°', OLD_TOL === 0.6 && V12.tol === OLD_TOL);
ok('tutto il resto è come nella V1.2 (stesse voci, stessi valori), tranne «theme» (nuova nella V1.5), «drive» (nuova nella V1.9) e «skin» (APK 2.3); APK 1.1: le soglie del motore non sono più impostazioni', JSON.stringify(Object.entries((({ theme, drive, skin, ...rest }) => ({ ...rest, tol: 0.6 }))(DEFAULTS)).sort()) === JSON.stringify(Object.entries(V12).sort()));
ok('V1.9: la sicurezza in viaggio è accesa di serie (drive: true)', DEFAULTS.drive === true);
ok('V1.5: il tema predefinito è lo scuro', DEFAULTS.theme === 'dark');
ok('APK 2.3: la grafica della livella predefinita è la classica', DEFAULTS.skin === 'classic');
ok('le impostazioni predefinite non si possono modificare (Object.freeze)', Object.isFrozen(DEFAULTS));
ok('0,7° si raggiunge con il cursore delle impostazioni (da 0,2 a 2, passo 0,1)', /id="fTol" type="range" min="0\.2" max="2" step="0\.1"/.test(html) && Math.abs((0.7 - 0.2) / 0.1 - Math.round((0.7 - 0.2) / 0.1)) < 1e-9);
ok('il testo fisso della pagina parte già da ±0,7°', html.includes('<output id="fTolOut">±0,7°</output>'));

// 2. Passaggio dal vecchio predefinito: solo i dati senza «dv» (scritti dalla V1.2 o prima) e solo il valore 0,6 esatto
ok('DATA_VER = 1', DATA_VER === 1);
ok('dati vecchi (senza dv) con 0,6° → 0,7°', migrateTol(0.6, undefined) === 0.7 && migrateTol(0.6, null) === 0.7 && migrateTol(0.6, 0) === 0.7 && migrateTol(0.6, 'x') === 0.7);
ok('dati nuovi (dv = 1) con 0,6° scelto a mano → resta 0,6°', migrateTol(0.6, 1) === 0.6 && migrateTol(0.6, 2) === 0.6 && migrateTol(0.6, '1') === 0.6);
ok('qualunque altro valore resta com’è, con o senza dv', [0.2, 0.5, 0.59, 0.61, 0.7, 0.8, 1, 2].every(v => migrateTol(v, undefined) === v && migrateTol(v, 1) === v));
ok('dati vecchi che hanno già 0,7° restano 0,7°', migrateTol(0.7, undefined) === 0.7);

// 3. Da che parte è ruotato il telefono
ok('«left» → left, «right» → right', landOrient('left') === 'left' && landOrient('right') === 'right');
ok('annulla o risposte strane → nessun cambio (null)', ['cancel', null, undefined, '', 'front', 'rear', 'LEFT', 0].every(v => landOrient(v) === null));
ok('tornando in verticale la parte alta è verso la cabina («front»)', PORTRAIT_ORIENT === 'front');
const ORIENTS = (html.match(/const ORIENTS = \[([^\]]*)\]/) || [])[1] || '';
ok('i valori di landOrient sono tra gli orientamenti dell’app (front, right, rear, left)', ['left', 'right', PORTRAIT_ORIENT].every(o => ORIENTS.includes("'" + o + "'")), ORIENTS);

// 4. Tema chiaro o scuro (V1.5)
ok('tema: sono due, lo scuro per primo (è quello di serie)', Array.isArray(THEMES) && THEMES.length === 2 && THEMES[0] === 'dark' && THEMES[1] === 'light');
ok('tema: «dark» e «light» restano come sono', themeOf('dark') === 'dark' && themeOf('light') === 'light');
ok('tema: senza valore (dati della V1.4 o più vecchi) → scuro', themeOf(undefined) === 'dark' && themeOf(null) === 'dark');
ok('tema: ogni altra cosa → scuro (dati rovinati o inventati)', ['', ' ', 'Light', 'LIGHT', ' light', 'light ', 'chiaro', 'auto', 'system', 'dark ', 0, 1, true, false, {}, [], ['light'], NaN].every(v => themeOf(v) === 'dark'));
ok('tema: il predefinito è uno dei due', THEMES.includes(DEFAULTS.theme));

console.log('\n' + (fails ? 'FALLITI: ' + fails + ' su ' + n : 'Tutti i ' + n + ' controlli superati.'));
process.exit(fails ? 1 : 0);
