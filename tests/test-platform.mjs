import { readFileSync } from 'node:fs';

// V1.3.3: il riconoscimento di iPhone e iPad per il popup dell’asino (solo logica, senza browser) e l’immagine incorporata.
// Il punto che conta: su Android il popup non deve comparire MAI (chi usa l’app dal Pixel non deve restare fuori), su iPhone e iPad sempre,
// anche sull’iPad che dal 2019 si presenta come un Mac (lo si riconosce dallo schermo a tocco).
const REL = new URL('../release/', import.meta.url);
const html = readFileSync(new URL('index.html', REL), 'utf8');
const blk = html.match(/\/\/ ==== PLATFORM START ====([\s\S]*?)\/\/ ==== PLATFORM END ====/);
let fails = 0;
const ok = (name, cond, extra = '') => { if (!cond) fails++; console.log((cond ? 'OK   ' : 'FAIL ') + name + (extra ? '  ' + extra : '')); };
ok('il blocco PLATFORM c’è, una volta sola', !!blk && html.split('// ==== PLATFORM START ====').length === 2);
if (!blk) process.exit(1);
const { isAppleMobile } = new Function(blk[1] + '; return { isAppleMobile };')();

const MAC = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15';
const CASES = [
  // [descrizione, userAgent, platform, maxTouchPoints, atteso]
  ['Pixel 9 Pro XL, Chrome per Android', 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Mobile Safari/537.36', 'Linux armv81', 5, false],
  ['Samsung Internet', 'Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/24.0 Chrome/117.0.0.0 Mobile Safari/537.36', 'Linux armv81', 5, false],
  ['tablet Android con «sito per computer»', 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36', 'Linux armv8l', 5, false],
  ['Android che nel nome cita anche «iPhone» (Android vince sempre)', 'Mozilla/5.0 (Linux; Android 9; Pixel) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0 Mobile Safari/537.36 iPhone', 'Linux armv8l', 5, false],
  ['iPhone, Safari', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1', 'iPhone', 5, true],
  ['iPhone, Chrome (CriOS)', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/126.0.6478.153 Mobile/15E148 Safari/604.1', 'iPhone', 5, true],
  ['iPhone, Firefox (FxiOS)', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) FxiOS/127.0 Mobile/15E148 Safari/605.1.15', 'iPhone', 5, true],
  ['iPod touch', 'Mozilla/5.0 (iPod touch; CPU iPhone OS 15_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1', 'iPod', 5, true],
  // Chiusura stabile: l’iPod touch della prima generazione (2007) dice «iPod» e NON «iPhone» nell’user agent. Aggiunto perché la rottura
  // «l’iPod non è più riconosciuto» di mutation-check.mjs non veniva rilevata: l’iPod touch di sopra dice anche «iPhone OS» e passa comunque.
  ['iPod touch di prima generazione (nel nome c’è «iPod» ma non «iPhone»)', 'Mozilla/5.0 (iPod; U; CPU like Mac OS X; en) AppleWebKit/420.1 (KHTML, like Gecko) Version/3.0 Mobile/3A101a Safari/419.3', 'iPod', undefined, true],
  ['iPad con il nome all’antica (iPadOS 12 e prima)', 'Mozilla/5.0 (iPad; CPU OS 12_5_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/12.1.2 Mobile/15E148 Safari/604.1', 'iPad', 5, true],
  ['iPad moderno (iPadOS 13 e dopo): si presenta come un Mac, ma ha lo schermo a tocco', MAC, 'MacIntel', 5, true],
  ['iPad moderno, nome del sistema solo nella «platform»', 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36', 'MacIntel', 5, true],
  ['iPhone con «richiedi sito desktop»: si presenta come un Mac con lo schermo a tocco', MAC, 'MacIntel', 5, true],
  ['Mac con Safari (nessuno schermo a tocco): l’app si può usare', MAC, 'MacIntel', 0, false],
  ['Mac con Chrome (nessuno schermo a tocco)', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36', 'MacIntel', 0, false],
  ['Windows con Chrome', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36', 'Win32', 0, false],
  ['portatile Windows con schermo a tocco', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36', 'Win32', 10, false],
  ['Linux con Firefox', 'Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0', 'Linux x86_64', 0, false],
  ['Mac con un solo punto di contatto (non è un iPad)', MAC, 'MacIntel', 1, false],
  ['dati mancanti (nessun errore, nessun popup)', undefined, undefined, undefined, false],
  ['dati vuoti', '', '', 0, false],
];
for (const [name, ua, plat, touch, want] of CASES) ok((want ? 'popup: ' : 'niente popup: ') + name, isAppleMobile(ua, plat, touch) === want, 'ottenuto ' + isAppleMobile(ua, plat, touch));

// L’immagine dell’asino è incorporata davvero: un WebP di 720×733, di peso ragionevole; il segnaposto della build non è rimasto
const m = html.match(/const DONKEY_B64 = '([A-Za-z0-9+\/=]+)';/);
ok('l’immagine dell’asino è incorporata (non è rimasto il segnaposto della build)', !!m && !html.includes('__DONKEY_B64__'));
if (m) {
  const b = Buffer.from(m[1], 'base64');
  const w = b.length > 30 ? 1 + b.readUIntLE(24, 3) : 0, h = b.length > 30 ? 1 + b.readUIntLE(27, 3) : 0;
  ok('è un file WebP (RIFF … WEBP) con la trasparenza (VP8X)', b.toString('latin1', 0, 4) === 'RIFF' && b.toString('latin1', 8, 12) === 'WEBP' && b.toString('latin1', 12, 16) === 'VP8X' && (b[20] & 0x10) !== 0);
  ok('misura 720×733 (come scritto nell’HTML e nel CSS)', w === 720 && h === 733, w + '×' + h);
  ok('pesa fra 60 e 200 KB (l’originale ne pesa 2.500: non deve appesantire l’app)', b.length > 60 * 1024 && b.length < 200 * 1024, Math.round(b.length / 1024) + ' KB');
}
// Il popup si apre solo con iPhone/iPad (o con «#iphone», per vederlo dal computer o da Android) e solo una volta all’avvio
ok('all’avvio il popup si apre solo se isAppleMobile(...) oppure con «#iphone»', html.split("if (isAppleMobile(navigator.userAgent, navigator.platform, navigator.maxTouchPoints) || location.hash === '#iphone') showIosGate();").length === 2);
ok('il popup parte chiuso (hidden) nell’HTML e non ha un pulsante per chiuderlo', /<div class="iosgate" id="iosGate"[^>]* hidden>/.test(html) && (html.match(/id="iosGate"[\s\S]*?<\/div>/)[0].match(/<button/g) || []).length === 1);
console.log(fails ? '\n' + fails + ' controlli falliti.' : '\nTutto ok.');
process.exit(fails ? 1 : 0);
