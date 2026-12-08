import { readFileSync } from 'node:fs';

// Prova della lettura del manifest (il pezzo di logica del pannello «Installa come app»): niente rete, solo dati.
const REL = new URL('../release/', import.meta.url);
const html = readFileSync(new URL('index.html', REL), 'utf8');
const blk = html.match(/\/\/ ==== PWA START ====([\s\S]*?)\/\/ ==== PWA END ====/);
if (!blk) throw new Error('blocco PWA non trovato');
const { pwaReadManifest } = new Function(blk[1] + '; return { pwaReadManifest };')();
const real = JSON.parse(readFileSync(new URL('manifest.webmanifest', REL), 'utf8'));

let fails = 0;
const ok = (name, cond, extra = '') => { if (!cond) fails++; console.log((cond ? 'OK   ' : 'FAIL ') + name + (extra ? '  ' + extra : '')); };
const codes = r => r.problems.map(p => p.code).join(',') + (r.warns.length ? ' | avvisi: ' + r.warns.map(p => p.code).join(',') : '');
const clone = o => JSON.parse(JSON.stringify(o));

const M = 'https://tiziano.github.io/camper/manifest.webmanifest';
const P = 'https://tiziano.github.io/camper/';

// 1. Il manifest vero, su GitHub Pages in una sottocartella
{
  const r = pwaReadManifest(real, M, P);
  ok('manifest vero: nessun problema e nessun avviso', r.problems.length === 0 && r.warns.length === 0, codes(r));
  ok('nome letto', r.name === 'Donkey Level', r.name);
  ok('pagina iniziale = la cartella dell’app', r.startUrl === 'https://tiziano.github.io/camper/', r.startUrl);
  ok('ambito = la cartella dell’app', r.scopeUrl === 'https://tiziano.github.io/camper/', r.scopeUrl);
  ok('quattro icone, indirizzi risolti accanto al manifest', r.icons.length === 4 && r.icons.every(i => i.url.startsWith('https://tiziano.github.io/camper/icon-')), JSON.stringify(r.icons.map(i => i.url.split('/').pop())));
  ok('due icone «any» e due «maskable», 192 e 512', r.icons.filter(i => i.purpose.includes('any')).length === 2 && r.icons.filter(i => i.purpose.includes('maskable')).length === 2 && r.icons.map(i => i.size).sort().join() === '192,192,512,512');
}
// 2. Aperta con un altro nome di file, o alla radice del sito
{
  ok('pagina donkey-level.html nella stessa cartella: tutto a posto', (() => { const r = pwaReadManifest(real, M, P + 'donkey-level.html'); return r.problems.length === 0 && r.warns.length === 0; })());
  ok('sito alla radice (utente.github.io): tutto a posto', (() => { const r = pwaReadManifest(real, 'https://tiziano.github.io/manifest.webmanifest', 'https://tiziano.github.io/'); return r.problems.length === 0 && r.warns.length === 0 && r.startUrl === 'https://tiziano.github.io/'; })());
  ok('http://localhost:8000 (prove): tutto a posto', (() => { const r = pwaReadManifest(real, 'http://localhost:8000/manifest.webmanifest', 'http://localhost:8000/'); return r.problems.length === 0 && r.warns.length === 0; })());
  const r = pwaReadManifest(real, M, 'https://tiziano.github.io/altro/');
  ok('pagina fuori dalla cartella del manifest: solo un avviso', r.problems.length === 0 && r.warns.some(w => w.code === 'page-scope'), codes(r));
}
// 3. Nome
{
  const m = clone(real); delete m.name;
  ok('solo short_name: va bene', pwaReadManifest(m, M, P).problems.length === 0);
  delete m.short_name;
  ok('senza nome: problema', pwaReadManifest(m, M, P).problems.some(p => p.code === 'name'));
}
// 4. Modo di visualizzazione
{
  for (const [d, esito] of [['standalone', true], ['fullscreen', true], ['minimal-ui', true], ['browser', false], [undefined, false], ['', false]]) {
    const m = clone(real); if (d === undefined) delete m.display; else m.display = d;
    const r = pwaReadManifest(m, M, P);
    ok(`display «${d}»: ${esito ? 'ammesso' : 'problema'}`, r.problems.some(p => p.code === 'display') === !esito, codes(r));
  }
  const m = clone(real); m.display = 'browser'; m.display_override = ['standalone'];
  ok('display «browser» ma display_override «standalone»: ammesso', !pwaReadManifest(m, M, P).problems.some(p => p.code === 'display'));
}
// 5. Icone
{
  const only = icons => { const m = clone(real); m.icons = icons; return pwaReadManifest(m, M, P); };
  ok('nessuna icona: problema', only([]).problems.some(p => p.code === 'icon-192'));
  ok('icone assenti dal manifest: problema', (() => { const m = clone(real); delete m.icons; return pwaReadManifest(m, M, P).problems.some(p => p.code === 'icon-192'); })());
  ok('solo 192: va, ma con avviso sul 512', (() => { const r = only([{ src: 'a.png', sizes: '192x192', type: 'image/png' }]); return r.problems.length === 0 && r.warns.some(w => w.code === 'icon-512'); })());
  ok('solo 144: problema', only([{ src: 'a.png', sizes: '144x144' }]).problems.some(p => p.code === 'icon-192'));
  ok('più misure nella stessa icona («48x48 192x192 512x512»): contano', only([{ src: 'a.png', sizes: '48x48 192x192 512x512', purpose: 'any' }]).problems.length === 0);
  ok('solo «maskable» 192 e 512: valide', only([{ src: 'a.png', sizes: '192x192', purpose: 'maskable' }, { src: 'b.png', sizes: '512x512', purpose: 'maskable' }]).problems.length === 0);
  ok('solo «monochrome»: non conta', only([{ src: 'a.png', sizes: '512x512', purpose: 'monochrome' }]).problems.some(p => p.code === 'icon-192'));
  ok('senza «purpose» vale «any»', only([{ src: 'a.png', sizes: '192x192' }, { src: 'b.png', sizes: '512x512' }]).problems.length === 0);
  ok('misura «any» (SVG) da sola non conta come 192', only([{ src: 'a.svg', sizes: 'any' }]).problems.some(p => p.code === 'icon-192'));
  ok('voci rotte (null, numeri, senza src) ignorate senza errori', (() => { const r = only([null, 5, {}, { src: 3 }, { src: 'a.png', sizes: '192x192' }]); return r.icons.length === 1; })());
  ok('senza «maskable»: avviso', only([{ src: 'a.png', sizes: '192x192' }, { src: 'b.png', sizes: '512x512' }]).warns.some(w => w.code === 'maskable'));
  ok('icona su un altro sito: indirizzo completo conservato', only([{ src: 'https://cdn.example/x.png', sizes: '192x192' }]).icons[0].url === 'https://cdn.example/x.png');
}
// 6. Pagina iniziale e ambito
{
  const m = clone(real); m.start_url = 'https://altro.example/';
  ok('start_url su un altro sito: problema', pwaReadManifest(m, M, P).problems.some(p => p.code === 'start-origin'));
  const m2 = clone(real); m2.scope = './app/';
  ok('start_url fuori dallo scope: problema', pwaReadManifest(m2, M, P).problems.some(p => p.code === 'start-scope'));
  const m3 = clone(real); delete m3.start_url; delete m3.scope;
  const r3 = pwaReadManifest(m3, M, P);
  ok('senza start_url né scope: usa la cartella del manifest', r3.problems.length === 0 && r3.startUrl === P && r3.scopeUrl === P, r3.startUrl);
  const m4 = clone(real); m4.start_url = 'index.html?source=pwa'; delete m4.scope;
  const r4 = pwaReadManifest(m4, M, P);
  ok('start_url con parametri: ambito = cartella', r4.problems.length === 0 && r4.scopeUrl === P && r4.startUrl === P + 'index.html?source=pwa', r4.startUrl);
  const m5 = clone(real); m5.start_url = 'http://[bad';
  ok('start_url che non è un indirizzo: problema, nessuna eccezione', pwaReadManifest(m5, M, P).problems.some(p => p.code === 'start-url'));
}
// 7. Dati che non sono un manifest
{
  for (const v of [null, undefined, [], 'testo', 42, true]) {
    const r = pwaReadManifest(v, M, P);
    ok(`non è un manifest (${JSON.stringify(v)}): problema «format», nessuna eccezione`, r.problems.length === 1 && r.problems[0].code === 'format');
  }
  ok('pagina con indirizzo rotto: nessuna eccezione', (() => { try { const r = pwaReadManifest(real, M, 'non un indirizzo'); return r.problems.length === 0; } catch (e) { return false; } })());
  ok('testi dei problemi sempre in italiano e non vuoti', (() => { const m = {}; const r = pwaReadManifest(m, M, P); return r.problems.length >= 3 && r.problems.every(p => typeof p.text === 'string' && p.text.length > 10); })());
}

// 8. Colori del tema (V1.5): lo scuro è il tema di serie, quindi la schermata di avvio e la barra del sistema (il manifest) sono scure;
//    la barra nella testa della pagina e il colore dello scuro nel codice sono lo stesso colore; il colore della barra del chiaro è lo sfondo del chiaro.
{
  const hex = x => (x || '').toLowerCase();
  const barHead = [...html.matchAll(/<meta name="theme-color" content="(#[0-9A-Fa-f]{6})">/g)].map(m => m[1]);
  const tc = /const THEME_COLOR = \{ dark: '(#[0-9A-Fa-f]{6})', light: '(#[0-9A-Fa-f]{6})' \};/.exec(html);
  const bgDark = /:root\{\s*--bg:(#[0-9A-Fa-f]{6});/.exec(html), bgLight = /:root\[data-theme="light"\]\{\s*--bg:(#[0-9A-Fa-f]{6});/.exec(html);
  ok('colori del tema trovati nel codice (barra del browser, sfondo scuro, sfondo chiaro)', !!(tc && bgDark && bgLight), String([!!tc, !!bgDark, !!bgLight]));
  if (tc && bgDark && bgLight) {
    ok('manifest: schermata di avvio e barra del sistema scure (#0D1310), uguali fra loro', hex(real.background_color) === '#0d1310' && hex(real.theme_color) === '#0d1310', real.background_color + ' ' + real.theme_color);
    ok('nella testa c’è un solo colore di barra e ha il colore dello scuro del manifest', barHead.length === 1 && hex(barHead[0]) === hex(real.theme_color), barHead.join());
    ok('nel codice la barra dello scuro è quella del manifest ed è lo sfondo dello scuro', hex(tc[1]) === hex(real.theme_color) && hex(tc[1]) === hex(bgDark[1]), tc[1] + ' ' + bgDark[1]);
    ok('nel codice la barra del chiaro è lo sfondo del chiaro (e non è quella dello scuro)', hex(tc[2]) === hex(bgLight[1]) && hex(tc[2]) !== hex(tc[1]), tc[2] + ' ' + bgLight[1]);
  }
}

console.log(fails ? '\nCI SONO ' + fails + ' ERRORI' : '\nTutte le prove sono passate');
process.exit(fails ? 1 : 0);
