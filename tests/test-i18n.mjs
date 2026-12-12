import { readFileSync } from 'node:fs';

// Traduzioni: controlla l'app com'è scritta (senza browser).
//  - ogni testo italiano che l'app può mostrare ha la sua versione inglese (testi del codice, tabelle, messaggi del manifest, note dei lettori, testi fissi della pagina);
//  - nel dizionario non c'è nulla di inutile, di doppio o di vuoto; i segnaposto {nome} sono gli stessi nelle due lingue;
//  - l'inglese non contiene parole italiane; nessun testo italiano «dimenticato» fuori da t() (a parte quelli noti, tradotti al momento di mostrarli).
// Il controllo dell'app aperta nel browser, in inglese, è in tests/ui/ui_test_lang.py.
const html = readFileSync(new URL('../release/index.html', import.meta.url), 'utf8');

let fails = 0, n = 0;
const ok = (name, cond, extra = '') => { n++; if (!cond) fails++; console.log((cond ? 'OK   ' : 'FAIL ') + name + (extra ? '  ' + extra : '')); };
const list = a => a.slice(0, 8).map(x => JSON.stringify(x)).join(' · ') + (a.length > 8 ? ' … (+' + (a.length - 8) + ')' : '');

// ---------- il dizionario ----------
const mI = html.match(/\/\/ ==== I18N START ====([\s\S]*?)\/\/ ==== I18N END ====/);
if (!mI) throw new Error('blocco I18N non trovato');
const EN = new Function(mI[1] + '; return EN;')();
const enKeys = Object.keys(EN);

// ---------- il codice (senza il dizionario) ----------
// Lo script principale è quello che contiene il dizionario (dalla V1.5 c’è anche un piccolo script nell’intestazione, che legge il tema salvato).
const mainScript = [...html.matchAll(/<script>\n([\s\S]*?)<\/script>/g)].find(x => x[1].includes('// ==== I18N START ===='));
if (!mainScript) throw new Error('script principale non trovato');
const s0 = mainScript.index, s1 = mainScript.index + mainScript[0].length - '</script>'.length;
let js = html.slice(s0 + 9, s1);
js = js.replace(mI[0], m => m.replace(/[^\n]/g, ' '));   // toglie il dizionario ma tiene i numeri di riga

const unq = body => new Function('return \'' + body + '\'')();   // testo di una stringa tra apici singoli → valore
const strIn = expr => { const out = []; const re = /'((?:[^'\\\n]|\\.)*)'/g; let m; while ((m = re.exec(expr))) out.push(unq(m[1])); return out; };
// primo argomento di una chiamata: da start fino alla virgola di primo livello o alla parentesi di chiusura
function firstArg(src, start) {
  let depth = 0, q = null;
  for (let i = start; i < src.length; i++) {
    const c = src[i];
    if (q) { if (c === '\\') i++; else if (c === q) q = null; continue; }
    if (c === "'" || c === '"' || c === '`') q = c;
    else if (c === '(' || c === '[' || c === '{') depth++;
    else if (c === ')' || c === ']' || c === '}') { if (depth === 0) return src.slice(start, i); depth--; }
    else if (c === ',' && depth === 0) return src.slice(start, i);
  }
  return src.slice(start);
}
function block(name) {
  const m = new RegExp('const ' + name + ' = ').exec(js);
  if (!m) throw new Error('manca ' + name);
  let depth = 0, q = null;
  for (let j = m.index + m[0].length; j < js.length; j++) {
    const c = js[j];
    if (q) { if (c === '\\') j++; else if (c === q) q = null; continue; }
    if (c === "'" || c === '"' || c === '`') q = c;
    else if (c === '(' || c === '[' || c === '{') depth++;
    else if (c === ')' || c === ']' || c === '}') { depth--; if (depth === 0 && (c === '}' || c === ']')) return js.slice(m.index + m[0].length, j + 1); }
  }
  throw new Error('blocco ' + name + ' non chiuso');
}

const used = new Map();   // testo italiano → dove si usa
const add = (k, where) => { if (!used.has(k)) used.set(k, where); };
for (const m of js.matchAll(/(?<![A-Za-z0-9_$.])t\(/g)) strIn(firstArg(js, m.index + m[0].length)).forEach(s => add(s, 't()'));
for (const m of js.matchAll(/(?<![A-Za-z0-9_$.])M\(/g)) strIn(firstArg(js, m.index + m[0].length)).forEach(s => add(s, 'M()'));
for (const name of ['ORIENT_NAME', 'WHEELS', 'WHEEL_SHORT', 'SRC_NAME', 'AXIS_NAME', 'EXT_LABEL', 'VIEW_NAME', 'THEME_NAME', 'ORIENT_META', 'FIX_STEPS', 'TERRAIN_NAME', 'TERRAIN_DESC', 'PLANE_NAME']) strIn(block(name)).forEach(s => add(s, name));
for (const m of block('PROFILES').matchAll(/(?:name|hint): '((?:[^'\\\n]|\\.)*)'/g)) add(unq(m[1]), 'PROFILES');
for (const m of js.matchAll(/\b(?:bad|warn)\('[a-z0-9-]+', '((?:[^'\\\n]|\\.)*)'\)/g)) add(unq(m[1]), 'manifest');
// Note dei lettori dei sensori (blocco PARSERS, in italiano): noteText() le traduce quando le mostra
for (const s of ['Righe con meno di tre numeri: controlla il formato.', 'Riconosco le unità di misura…']) {
  ok('il lettore dei sensori scrive ancora «' + s.slice(0, 32) + '…»', js.includes("'" + s + "'"));
  add(s, 'parser');
}
for (const s of ['Unità non riconosciute (modulo {m}): scegli g, m/s² o mg in Avanzate.', 'Notifica troppo corta ({n} byte): controlla il primo byte di X.']) add(s, 'noteText');

// Testi fissi della pagina (HTML): testo e attributi aria-label / placeholder / title, come li vede translateStatic()
const body = html.slice(html.indexOf('<body>'), s0);
const bodyNoStyle = body.replace(/<style[\s\S]*?<\/style>/g, '').replace(/<!--[\s\S]*?-->/g, '');
const decode = s => s.replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
const staticTexts = [];
for (const piece of bodyNoStyle.split(/<[^>]*>/)) { const s = decode(piece).trim(); if (s) staticTexts.push(s); }
for (const m of bodyNoStyle.matchAll(/\s(?:aria-label|placeholder|title)="([^"]*)"/g)) { const s = decode(m[1]).trim(); if (s) staticTexts.push(s); }
const STATIC_NEUTRAL = new Set(['0', 'cm', '–', 'g', 'm/s²', 'mg', '±0,7°', '0,0°', '°', '2D', '3D', 'Lingua · Language', 'Questa app ha bisogno di JavaScript. · This app needs JavaScript.']);
const staticSet = new Set(staticTexts);
for (const s of staticSet) if (!STATIC_NEUTRAL.has(s)) add(s, 'html');

ok('trovati i testi da tradurre (codice, tabelle, manifest, pagina)', used.size > 300 && staticSet.size > 100, used.size + ' testi, ' + staticSet.size + ' fissi');

// ---------- 1. ogni testo ha la sua versione inglese ----------
// Falsi positivi del cercatore: nelle chiamate t(cond ? 'a' : 'b') compaiono anche i valori confrontati (src === 'phone', status === 'lost'…)
const NOT_TEXT = new Set(['phone', 'ble', 'serial', 'connecting', 'lost', 'accepted']);
const missing = [...used.keys()].filter(k => !hasEn(k) && !NOT_TEXT.has(k));
function hasEn(k) { return Object.prototype.hasOwnProperty.call(EN, k); }
ok('ogni testo italiano ha la sua traduzione inglese', missing.length === 0, list(missing));

// ---------- 2. nel dizionario non c'è nulla di inutile, di doppio o di vuoto ----------
const dead = enKeys.filter(k => !used.has(k));
ok('nessuna voce del dizionario è inutilizzata', dead.length === 0, list(dead));
const srcKeys = [...mI[1].matchAll(/^ {2}'((?:[^'\\\n]|\\.)*)': /gm)].map(m => unq(m[1]));
ok('nessuna voce è scritta due volte', srcKeys.length === enKeys.length && new Set(srcKeys).size === srcKeys.length, srcKeys.length + ' scritte, ' + enKeys.length + ' distinte');
ok('nessuna traduzione è vuota', enKeys.every(k => typeof EN[k] === 'string' && EN[k].trim() !== ''), list(enKeys.filter(k => !EN[k] || !EN[k].trim())));

const ph = s => (s.match(/\{\w+\}/g) || []).sort().join(',');
const badPh = enKeys.filter(k => ph(k) !== ph(EN[k]));
ok('i segnaposto {nome} sono gli stessi in italiano e in inglese', badPh.length === 0, list(badPh));
const usedPh = [...used.keys()].filter(k => /\{\w+\}/.test(k));
ok('ci sono testi con segnaposto da controllare', usedPh.length > 30, usedPh.length + ' testi');

// uguali alle due lingue solo per i nomi propri e per i testi che non cambiano
const SAME_OK = new Set(['Bluetooth', 'USB', 'WitMotion WT901BLE / BWT901 / WT9011DCL', 'Bluetooth: {m}', 'USB: {m}', 'no', 'Backup'.toLowerCase()]);
const same = enKeys.filter(k => EN[k] === k && !SAME_OK.has(k));
ok('nessuna traduzione è uguale all’italiano (se non nomi propri)', same.length === 0, list(same));

// ---------- 3. l'inglese non contiene italiano ----------
const IT_WORDS = /\b(il|lo|gli|della|dello|delle|dei|degli|che|non|sono|sei|una|nel|nella|sul|sulla|più|anche|ancora|quando|perché|sensore|sensori|cunei|cuneo|ruota|ruote|piano|piani|telefono|schermo|tocca|toccare|collega|collegato|controlla|riprova|memorizza|impostazioni|inclinato|inclinazione|altezza|livella|solleva|cerca|scegli|aprila|puoi|serve|nessun|nessuno|errore|misure|dati|verso|destra|sinistra|cabina|fermo|attendi)\b/i;
const noBrand = v => v.replace(/Donkey Level/g, '');   // il nome dell'app resta così com'è
const itInEn = enKeys.filter(k => IT_WORDS.test(noBrand(EN[k])) || /[àèéìòù]/i.test(noBrand(EN[k])));
ok('le traduzioni non contengono parole italiane né lettere accentate', itInEn.length === 0, list(itInEn.map(k => EN[k])));
// i testi inglesi non usano apici dritti dove l'italiano usa quelli curvi (stile uniforme)
ok('apostrofi e virgolette dell’inglese sono quelli curvi (’ “ ”), come nel resto dell’app', enKeys.every(k => !/'|"/.test(EN[k])), list(enKeys.filter(k => /'|"/.test(EN[k])).map(k => EN[k])));

// ---------- 4. nessun testo italiano dimenticato fuori da t() ----------
// Cerca stringhe 'tra apici' che sembrano italiane e non passano da t()/M()/noteText(). Quelle ammesse sono tabelle o dati che si traducono più tardi.
{
  const ITA = /\b(il|la|le|lo|gli|di|che|non|per|con|del|della|dei|nel|sul|sensore|sensori|camper|piano|piani|cuneo|cunei|telefono|tocca|controlla|ruota|ruote|puoi|serve|sei|stai|questo|questa|nessun|nessuno|errore|collega|collegato|misure|dati)\b/i;
  const ALLOWED_PREFIX = /(?<![A-Za-z0-9_$.])(t|M|noteText)\($/;
  const stray = [];
  const known = new Set([...used.keys()]);
  js.split('\n').forEach((line, i) => {
    const l = line.trim();
    if (l.startsWith('//') || l.startsWith('/*') || l.startsWith('*')) return;
    for (const m of line.matchAll(/'((?:[^'\\\n]|\\.)*)'/g)) {
      const s = unq(m[1]);
      if (s.length < 4 || !/[A-Za-zÀ-ÿ]{3}/.test(s)) continue;
      if (/^[A-Za-z0-9+\/=]{40,}$/.test(s)) continue;               // dati incorporati (il suono del raglio, in base64)
      if (!(ITA.test(s) || /[àèéìòù’«»…·›]/.test(s))) continue;
      if (ALLOWED_PREFIX.test(line.slice(Math.max(0, m.index - 14), m.index))) continue;
      if (known.has(s)) continue;                                   // tabelle e rami di un t(… ? 'a' : 'b'): già controllati sopra
      if (/^(Unità non riconosciute \(modulo |.* byte\): controlla il primo byte di X\.)$/.test(s)) continue;   // pezzi delle note dei lettori
      stray.push((i + 1) + ': ' + s.slice(0, 60));
    }
  });
  // ammessi: chiavi di dati, errori interni mai mostrati, nome predefinito di un piano senza nome nei dati importati
  const ALLOW = [/camper-in-piano/, /audio non ancora acceso/, /suono non leggibile/, /^Piano$/, /^Unità non riconosciute \(modulo $/, /^ byte\): controlla/];
  const bad = stray.filter(x => !ALLOW.some(r => r.test(x.slice(x.indexOf(':') + 2))));
  ok('nessun testo italiano dimenticato fuori da t()', bad.length === 0, list(bad));
}

// ---------- 5. altri punti fermi ----------
ok('la lingua predefinita è l’italiano (nessun rilevamento automatico)', /lang: 'it', theme: 'dark', drive: true(, [^}]*)? \}\)/.test(js) && !/navigator\.language/.test(js));
ok('le lingue sono italiano e inglese, ognuna col proprio nome', /const LANGS = \['it', 'en'\]/.test(js) && /it: 'Italiano', en: 'English'/.test(js));
ok('il testo per chi ha JavaScript spento è in entrambe le lingue', /<noscript>[^<]*<p[^>]*>Questa app ha bisogno di JavaScript\. · This app needs JavaScript\.<\/p><\/noscript>/.test(body));
ok('il numero di ruote si scrive col singolare e col plurale in inglese', EN['Solleva 1 ruota'] === 'Lift 1 wheel' && EN['Solleva {n} ruote'] === 'Lift {n} wheels');
ok('il messaggio del rosso c’è nelle due lingue', EN['Non è possibile mettere in piano'] === 'Not possible to level' && used.has('Non è possibile mettere in piano'));

process.exit(fails ? 1 : 0);
