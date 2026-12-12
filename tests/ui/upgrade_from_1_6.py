#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""V1.7 — prova a parte dell'AGGIORNAMENTO dalla V1.6 alla V1.7, con dei dati già salvati sul «telefono» (piano, impostazioni, tema scelto).

NON fa parte di run-ui.py: ha bisogno della cartella release/ della V1.6 (i 7 file; sta nella cartella della V1.6 e nel suo ZIP),
che si passa come argomento:

    python3 tests/ui/upgrade_from_1_6.py CARTELLA_RELEASE_DELLA_1.6

Che cosa fa (tutto su un server locale, quindi con un service worker vero; resta una simulazione su un computer, non un telefono):
  A. Mette i file della V1.6 su un «sito» locale, con un telefono finto in tema SCURO; apre l'app, sceglie «Chiaro» in Impostazioni, crea un piano con i
     pulsanti (in simulazione) e salva delle impostazioni (gradino 3, passo 345, tolleranza ±2°). Con questi dati misura che cosa fa la V1.6 con 5,5° di
     beccheggio (arancione, ruote da alzare) e con 1,9° (verde con il consiglio in grigio). Controlla anche che sw.js, manifest e icone della V1.7 siano
     uguali a quelli della V1.6 (cambia solo il nome della memoria).
  B. Sostituisce i file del sito con quelli della V1.7 (release/ di questo progetto) e riapre l'app come farebbe l'utente.
  C. Controlla che: la vecchia memoria «donkey-level-v1.6» sia sparita e resti solo «donkey-level-v1.7»; i dati salvati siano IDENTICI (stesso testo nel
     salvataggio: l'aggiornamento non scrive niente); il tema scelto (Chiaro) resti quello anche con il telefono in scuro; piano e impostazioni ci siano;
     la novità sia SPENTA: interruttore spento, cursore libero con la vecchia tolleranza, nessuna icona del terreno, nessun uso del GPS, nessuna richiesta a
     Mapbox; con gli stessi dati la V1.7 si comporta come la V1.6 (stessi stati a 5,5° e a 1,9°); senza rete l'app si apre ancora.
     Poi si accende la novità (con GPS e Mapbox finti): si vede il terreno, la bolla usa la sua tolleranza (a 1,9° con la sabbia ±1,2° NON è più in piano, con
     ±2° delle impostazioni sì), un tocco sull'icona riporta ±2°, e il salvataggio cambia solo per la chiave nuova «terrain» (piani e impostazioni restano
     uguali). Le risposte di Mapbox non finiscono nelle memorie dell'app.
  D. Una copia di sicurezza fatta dalla V1.6 si ripristina nella V1.7 senza cambiare il tema del telefono nuovo, e la novità resta spenta.
  E. I colori sono gli stessi: i 18 colori di ognuno dei due temi, letti dalla V1.6 e dalla V1.7.
Il sito risponde con «Cache-Control: no-cache» (così la prova non dipende dal tempo di attesa di un hosting vero, che con GitHub Pages può essere
di una decina di minuti). Il servizio vero di Mapbox NON viene chiamato (serve un token dell'utente): la risposta è finta e segue lo schema documentato.
Non scrive nulla nelle cartelle del progetto né in quella della V1.6: lavora in una cartella temporanea."""
import os, sys, json, shutil, hashlib, tempfile, threading, functools, http.server, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
from playwright.sync_api import sync_playwright

FILES = ['index.html', 'sw.js', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'icon-maskable-192.png', 'icon-maskable-512.png']
LS = 'camper-in-piano.v1'
DARK_BG, LIGHT_BG = 'rgb(13, 19, 16)', 'rgb(237, 241, 236)'
BIG, SMALL = 5.5, 1.9      # beccheggio (°) delle due prove di confronto, con tolleranza ±2°, gradino 3 cm (3-6-9), passo 345 cm
TOKEN = 'pk.' + 'a' * 40
CORS = {'access-control-allow-origin': '*'}
SAND = {'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'class': 'sand', 'tilequery': {'layer': 'landuse', 'distance': 0, 'geometry': 'polygon'}}}]}

if len(sys.argv) != 2:
    print(__doc__); sys.exit(2)
OLD = os.path.abspath(sys.argv[1])
missing = [f for f in FILES if not os.path.isfile(os.path.join(OLD, f))]
if missing:
    print('MANCANO nella cartella indicata (serve la release/ della V1.6):', missing); sys.exit(2)
if 'Ciuchino Level · versione 1.6 · i dati restano su questo telefono' not in open(os.path.join(OLD, 'index.html'), encoding='utf-8').read():
    print('La cartella indicata non è la release/ della V1.6 (il piè di pagina non dice «Ciuchino Level · versione 1.6»).'); sys.exit(2)

fails = []; n_checks = [0]
def check(name, cond, extra=''):
    n_checks[0] += 1
    print(('OK   ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra != '' else ''), flush=True)
    if not cond: fails.append(name)
def info(msg): print('INFO ' + msg, flush=True)
def sha(path): return hashlib.sha256(open(path, 'rb').read()).hexdigest()

SITE = tempfile.mkdtemp(prefix='upgrade_site_')
for f in FILES: shutil.copyfile(os.path.join(OLD, f), os.path.join(SITE, f))

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Handler, directory=SITE))
PORT = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://localhost:{PORT}/'

# il telefono finto è in tema SCURO e l'utente ha scelto «Chiaro» nell'app: la V1.6 e la V1.7 non seguono il tema del telefono, vale la scelta
CTX = dict(viewport={'width': 412, 'height': 915}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT', color_scheme='dark')
SW_READY = "async () => { const r = await navigator.serviceWorker.ready; return r.active ? r.active.state : 'none'; }"
CACHES = "async () => (await caches.keys()).sort()"
CACHED_URLS = "async () => { const out = []; for (const k of await caches.keys()) { const c = await caches.open(k); for (const r of await c.keys()) out.push(r.url); } return out; }"
BODY = "document.body.textContent"
BG = "getComputedStyle(document.body).backgroundColor"
THEME = "document.documentElement.dataset.theme || ''"
def theme_ui(page):
    return page.evaluate("() => [...document.querySelectorAll('#themeSeg button')].map(b => [b.dataset.th, b.getAttribute('aria-checked')])")

# GPS finto: conta le chiamate e manda una posizione al secondo a chi la chiede (la V1.7 la chiede solo con la novità accesa)
GEO_JS = r"""(() => {
  const g = { watches: new Map(), n: 0, watch: 0, once: 0, pos: { lat: 45.0, lon: 11.0, acc: 5 } };
  window.__geo = g;
  const send = ok => ok({ coords: { latitude: g.pos.lat, longitude: g.pos.lon, accuracy: g.pos.acc, speed: null, heading: null, altitude: null, altitudeAccuracy: null }, timestamp: Date.now() });
  const api = {
    watchPosition(ok, err, opts) { const id = ++g.n; g.watches.set(id, ok); g.watch++; setTimeout(() => send(ok), 50); return id; },
    getCurrentPosition(ok) { g.once++; setTimeout(() => send(ok), 50); },
    clearWatch(id) { g.watches.delete(id); } };
  Object.defineProperty(navigator, 'geolocation', { configurable: true, value: api });
  setInterval(() => { for (const ok of [...g.watches.values()]) send(ok); }, 1000);
})();"""
GEO_STATE = "() => ({ watch: window.__geo.watch, once: window.__geo.once, open: window.__geo.watches.size })"

SIM = """([p, r]) => {
  const c = document.querySelector('#simOn');
  if (!c.checked) { c.checked = true; c.dispatchEvent(new Event('change')); }
  const set = (id, v) => { const e = document.querySelector(id); e.value = v; e.dispatchEvent(new Event('input')); };
  set('#simP', p); set('#simR', r); }"""
STATE = """() => { const g = id => document.getElementById(id), n = g('neon');
  const soft = [...document.querySelectorAll('.wheel.soft')].map(e => e.dataset.w).sort();
  const lift = [...document.querySelectorAll('.wheel.lift')].map(e => e.dataset.w).sort();
  const cm = {}; for (const k of ['FL', 'FR', 'RL', 'RR']) cm[k] = g('wn-' + k).textContent;
  return { banner: g('banner').dataset.state, big: g('bigTxt').textContent, sub: g('subTxt').textContent, neon: n.dataset.neon || '', soft, lift, cm,
           head: (document.querySelector('#lifts .softh') || {}).textContent || null, rows: document.querySelectorAll('#lifts .lift').length,
           notice: g('notice').hidden ? '' : g('notice').textContent }; }"""
def tilt(page, p, r=0, wait=2000):
    page.evaluate(SIM, [p, r]); page.wait_for_timeout(wait)
    return page.evaluate(STATE)
TERR = """() => { const b = document.querySelector('#terrBtn'), ring = document.querySelector('#tolRing');
  return { hidden: b.hidden, k: b.dataset.k || '', name: document.querySelector('#terrName').textContent, tol: document.querySelector('#terrTolTxt').textContent,
           ring: ring ? parseFloat(ring.getAttribute('r')) : null }; }"""

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(**LAUNCH, args=['--no-sandbox', '--no-proxy-server'])
        ctx = browser.new_context(**CTX)
        ctx.add_init_script(GEO_JS)
        mb = {'n': 0, 'headers': []}
        def mapbox(route):
            mb['n'] += 1; mb['headers'].append(route.request.headers)
            route.fulfill(status=200, content_type='application/json', headers=CORS, body=json.dumps(SAND))
        ctx.route('https://api.mapbox.com/**', mapbox)
        page = ctx.new_page(); errs = []
        page.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))

        # ---------- A. la V1.6 sul «telefono» (in tema scuro), con dei dati ----------
        page.goto(URL); page.wait_for_timeout(3200)
        check('V1.6: service worker attivo', page.evaluate(SW_READY) == 'activated')
        check('V1.6: una sola memoria, «donkey-level-v1.6»', page.evaluate(CACHES) == ['donkey-level-v1.6'], page.evaluate(CACHES))
        check('V1.6: intestazione «Ciuchino Level» e piè di pagina «versione 1.6»', page.text_content('h1') == 'Ciuchino Level' and 'Ciuchino Level · versione 1.6' in page.evaluate(BODY), page.text_content('h1'))
        check('V1.6: non c\'è niente della tolleranza automatica (né interruttore né icona)', page.evaluate("document.querySelector('#fAutoTol') === null && document.querySelector('#terrBtn') === null"))
        check('V1.6: parte scura, e in Impostazioni c\'è la scelta del tema', page.evaluate(BG) == DARK_BG and page.evaluate(THEME) == 'dark' and page.evaluate("document.querySelector('#themeSeg') !== null"), (page.evaluate(BG), page.evaluate(THEME)))
        # i file che NON devono cambiare: manifest e icone uguali byte per byte, sw.js uguale tranne il nome della memoria
        same = [f for f in FILES if f not in ('index.html', 'sw.js') and sha(os.path.join(OLD, f)) == sha(os.path.join(REL_DIR, f))]
        check('manifest e le 4 icone della V1.7 sono IDENTICI a quelli della V1.6 (la V1.7 non cambia come si installa)', len(same) == 5, same)
        sw_old = open(os.path.join(OLD, 'sw.js'), encoding='utf-8').read(); sw_new = open(os.path.join(REL_DIR, 'sw.js'), encoding='utf-8').read()
        check('sw.js della V1.7 = sw.js della V1.6 con il solo nome della memoria cambiato (v1.6 → v1.7): le richieste di altri siti (Mapbox) non passano dal service worker e non si salvano',
              sw_old.replace('donkey-level-v1.6', 'donkey-level-v1.7') == sw_new and "origin !== self.location.origin) return" in sw_new, '')
        page.eval_on_selector('#simBtn', 'el => el.click()'); page.wait_for_timeout(1200)
        page.click('.tabbar button[data-tab="setup"]'); page.click('#themeSeg button[data-th="light"]'); page.wait_for_timeout(300)
        check('V1.6: scelto «Chiaro»: l\'app è chiara anche con il telefono in scuro', page.evaluate(BG) == LIGHT_BG and page.evaluate(THEME) == 'light', (page.evaluate(BG), page.evaluate(THEME)))
        page.click('.tabbar button[data-tab="planes"]')
        page.fill('#planeName', 'Posto di casa')
        page.click('#capBtn'); page.wait_for_timeout(5800)
        check('V1.6: piano «Posto di casa» memorizzato con i pulsanti', 'memorizzato' in page.text_content('#capMsg'), page.text_content('#capMsg'))
        # impostazioni diverse da quelle predefinite, scritte come le scrive l'app stessa: gradino 3 (cunei da 3-6-9), passo 345, tolleranza ±2°
        page.evaluate("""(k) => { const o = JSON.parse(localStorage.getItem(k)); o.settings.step = 3; o.settings.wheelbase = 345; o.settings.tol = 2; localStorage.setItem(k, JSON.stringify(o)); }""", LS)
        page.reload(); page.wait_for_timeout(1500)
        check('V1.6: dopo il riavvio il piano, il gradino 3, il passo 345 e la tolleranza ±2° ci sono', 'Posto di casa' in page.text_content('#sumPlane') and page.input_value('#fStep') == '3' and page.input_value('#fWheelbase') == '345' and page.input_value('#fTol') == '2', (page.text_content('#sumPlane'), page.input_value('#fStep'), page.input_value('#fWheelbase'), page.input_value('#fTol')))
        page.click('.tabbar button[data-tab="level"]')
        v16_big = tilt(page, BIG); v16_small = tilt(page, SMALL)
        info('V1.6 a %.1f°: %s / %s %s · a %.1f°: %s %s' % (BIG, v16_big['banner'], v16_big['neon'] or '-', v16_big['cm'], SMALL, v16_small['banner'], v16_small['soft']))
        check('V1.6 a %.1f° (tolleranza ±2°): ARANCIONE, ruote posteriori da alzare' % BIG, v16_big['banner'] == 'lift' and v16_big['neon'] == 'orange' and v16_big['lift'] == ['RL', 'RR'], v16_big)
        check('V1.6 a %.1f°: verde «In piano» con il consiglio in grigio (9,0 cm sulle ruote posteriori)' % SMALL, v16_small['banner'] == 'level' and v16_small['soft'] == ['RL', 'RR'] and v16_small['cm']['RL'] == '9,0', v16_small)
        tilt(page, 0, 0, 800)
        page.reload(); page.wait_for_timeout(1500)
        raw_before = page.evaluate("(k) => localStorage.getItem(k)", LS)
        saved = json.loads(raw_before)
        check('V1.6: nel salvataggio ci sono il tema «light», il gradino 3, il passo 345, la tolleranza 2 e un piano, e NIENTE «terrain»', saved['settings'].get('theme') == 'light' and saved['settings']['step'] == 3 and saved['settings']['wheelbase'] == 345 and saved['settings']['tol'] == 2 and len(saved['planes']) == 1 and 'terrain' not in saved, raw_before[:160])
        sum_before = page.text_content('#sumPlane')
        page.click('.tabbar button[data-tab="planes"]')
        page.evaluate("document.querySelector('#bkOut').closest('details').open = true"); page.wait_for_timeout(150)
        backup = page.input_value('#bkOut')
        check('V1.6: copia di sicurezza con il campo app «camper-in-piano», un piano e il tema «light»', json.loads(backup).get('app') == 'camper-in-piano' and len(json.loads(backup).get('planes', [])) == 1 and json.loads(backup).get('settings', {}).get('theme') == 'light', backup[:100])
        check('V1.6: nessun errore in pagina', not errs, errs)

        # ---------- B. l'utente pubblica la V1.7: si sostituiscono i file del sito ----------
        for f in FILES: shutil.copyfile(os.path.join(REL_DIR, f), os.path.join(SITE, f))   # copyfile: data di modifica nuova, come un caricamento vero
        page.reload(); page.wait_for_timeout(600)
        info('prima apertura dopo la pubblicazione: il piè di pagina dice «%s» (atteso: ancora la versione vecchia, la nuova si scarica adesso)' % ('versione 1.7' if 'versione 1.7' in page.evaluate(BODY) else 'versione 1.6'))
        opens = 1
        names = page.evaluate(CACHES)
        while names != ['donkey-level-v1.7'] and opens < 4:
            t0 = time.time()
            while names != ['donkey-level-v1.7'] and time.time() - t0 < 8:
                page.wait_for_timeout(250); names = page.evaluate(CACHES)
            if names != ['donkey-level-v1.7']:
                page.reload(); page.wait_for_timeout(600); opens += 1; names = page.evaluate(CACHES)
        check('V1.7: la memoria vecchia è stata cancellata, resta solo «donkey-level-v1.7»', names == ['donkey-level-v1.7'], names)
        info('aperture servite per arrivarci: %d' % opens)
        page.reload(); page.wait_for_timeout(1200)

        # ---------- C. com'è la V1.7 con i dati di prima ----------
        check('V1.7: service worker attivo', page.evaluate(SW_READY) == 'activated')
        check('V1.7: titolo «Donkey Level», intestazione «Ciuchino Level»', page.title() == 'Donkey Level' and page.text_content('h1') == 'Ciuchino Level', (page.title(), page.text_content('h1')))
        check('V1.7: piè di pagina «Ciuchino Level · versione 1.7 · …»', 'Ciuchino Level · versione 1.7 · i dati restano su questo telefono' in page.evaluate(BODY))
        check('V1.7: il testo del salvataggio nel telefono è IDENTICO a prima (l\'aggiornamento non scrive niente)', page.evaluate("(k) => localStorage.getItem(k)", LS) == raw_before)
        check('V1.7: il piano di prima si vede nel riepilogo', page.text_content('#sumPlane') == sum_before and 'Posto di casa' in sum_before, (page.text_content('#sumPlane'), sum_before))
        check('V1.7: le impostazioni di prima (gradino 3, passo 345, tolleranza ±2°) ci sono', page.input_value('#fStep') == '3' and page.input_value('#fWheelbase') == '345' and page.input_value('#fTol') == '2', (page.input_value('#fStep'), page.input_value('#fWheelbase'), page.input_value('#fTol')))
        check('V1.7: il telefono è in tema scuro ma l\'app resta CHIARA, come l\'utente aveva scelto (sfondo chiaro, tema «light», colore della barra chiaro)', page.evaluate(BG) == LIGHT_BG and page.evaluate(THEME) == 'light' and page.evaluate("document.querySelector('meta[name=theme-color]').content").upper() == '#EDF1EC', (page.evaluate(BG), page.evaluate(THEME), page.evaluate("document.querySelector('meta[name=theme-color]').content")))
        page.click('.tabbar button[data-tab="setup"]')
        check('V1.7: in Impostazioni la scelta del tema dice «Chiaro»', theme_ui(page) == [['dark', 'false'], ['light', 'true']], theme_ui(page))
        check('V1.7: la tolleranza automatica è SPENTA: interruttore spento, riquadro del token chiuso, cursore libero con la tolleranza di prima (±2°)',
              not page.is_checked('#fAutoTol') and not page.is_visible('#autoBox') and not page.is_disabled('#fTol') and page.input_value('#fTol') == '2' and page.text_content('#fTolOut') == '±2,0°' and page.is_visible('#tolHint'),
              (page.is_checked('#fAutoTol'), page.input_value('#fTol'), page.text_content('#fTolOut')))
        check('V1.7: guardare le Impostazioni non scrive niente nel telefono', page.evaluate("(k) => localStorage.getItem(k)", LS) == raw_before)
        cdp = ctx.new_cdp_session(page)
        man = json.loads(cdp.send('Page.getAppManifest')['data'])
        check('V1.7: manifest «Donkey Level», schermata di avvio e barra scure (#0D1310), senza id', man['name'] == 'Donkey Level' and man['short_name'] == 'Donkey Level' and 'id' not in man and man['start_url'] == './' and man['scope'] == './' and man['background_color'].lower() == '#0d1310' and man['theme_color'].lower() == '#0d1310', man)
        page.click('.tabbar button[data-tab="level"]')
        t = page.evaluate(TERR)
        check('V1.7: sulla pagina del camper non c\'è l\'icona del terreno', t['hidden'] and not page.is_visible('#terrAttr'), t)
        v17_big = tilt(page, BIG); v17_small = tilt(page, SMALL)
        info('V1.7 a %.1f°: %s / %s %s · a %.1f°: %s %s' % (BIG, v17_big['banner'], v17_big['neon'] or '-', v17_big['cm'], SMALL, v17_small['banner'], v17_small['soft']))
        check('V1.7 con gli stessi dati si comporta ESATTAMENTE come la V1.6 a %.1f° (arancione, stesse ruote, stessi centimetri, stesso avviso)' % BIG, v17_big == v16_big, [(k, v16_big[k], v17_big[k]) for k in v16_big if v16_big[k] != v17_big[k]])
        check('V1.7 con gli stessi dati si comporta ESATTAMENTE come la V1.6 a %.1f° (verde con il consiglio in grigio)' % SMALL, v17_small == v16_small, [(k, v16_small[k], v17_small[k]) for k in v16_small if v16_small[k] != v17_small[k]])
        check('V1.7 spenta: l\'anello della bolla segue la tolleranza ±2° (raggio 49·2/6 = 16,3)', abs(page.evaluate(TERR)['ring'] - 16.33) < 0.15, page.evaluate(TERR))
        check('V1.7 spenta: nessun uso del GPS e nessuna richiesta a Mapbox', page.evaluate(GEO_STATE) == {'watch': 0, 'once': 0, 'open': 0} and mb['n'] == 0, (page.evaluate(GEO_STATE), mb['n']))
        check('V1.7: guardare la pagina del camper non scrive niente nel telefono (i dati sono sempre quelli di prima)', page.evaluate("(k) => localStorage.getItem(k)", LS) == raw_before)
        ctx.set_offline(True)
        page.reload(); page.wait_for_timeout(1200)
        check('V1.7 senza rete: l\'app si apre ancora (dalla memoria nuova), chiara come scelto', page.title() == 'Donkey Level' and page.text_content('h1') == 'Ciuchino Level' and page.is_visible('.tabbar') and page.evaluate(THEME) == 'light', (page.title(), page.text_content('h1'), page.evaluate(THEME)))
        ctx.set_offline(False)
        page.reload(); page.wait_for_timeout(1200)

        # ---- la novità, accesa dall'utente: GPS e Mapbox finti, sabbia sotto il camper ----
        page.click('.tabbar button[data-tab="setup"]')
        page.locator('label.switch', has=page.locator('#fAutoTol')).click()
        page.wait_for_selector('#dlg:not([hidden])', timeout=4000)
        check('accendendo la novità si legge che cosa va a Mapbox (token, coordinate, ogni 15 secondi, GPS) e che le risposte non si salvano', all(s in page.text_content('#dlg') for s in ('Attivare la tolleranza automatica?', 'Mapbox', 'coordinate', '15 secondi', 'GPS', 'non vengono salvate')), page.text_content('#dlg')[:160])
        page.tap('#dlgBtns button[data-v="yes"]'); page.wait_for_timeout(500)
        check('acceso: il cursore diventa grigio e fermo ma mostra ancora ±2° (la tolleranza delle impostazioni resta quella)', page.is_checked('#fAutoTol') and page.is_disabled('#fTol') and page.input_value('#fTol') == '2' and page.text_content('#fTolOut') == '±2,0°', (page.input_value('#fTol'), page.text_content('#fTolOut')))
        page.fill('#fMbToken', TOKEN); page.locator('#fMbToken').blur(); page.wait_for_timeout(400)
        check('token pubblico messo: «Token salvato.» e il GPS si accende', page.text_content('#mbMsg') == 'Token salvato.' and page.evaluate(GEO_STATE)['open'] == 1, (page.text_content('#mbMsg'), page.evaluate(GEO_STATE)))
        page.click('.tabbar button[data-tab="level"]')
        tilt(page, SMALL, 0, 300)
        t0 = time.time(); t = page.evaluate(TERR)
        while t['k'] != 'terrain' and time.time() - t0 < 20:
            page.wait_for_timeout(500); t = page.evaluate(TERR)
        info('terreno comparso dopo %.1f s (GPS e Mapbox finti, camper fermo)' % (time.time() - t0))
        check('arriva il terreno: «Sabbia ±1,2°», una sola richiesta a Mapbox', t['k'] == 'terrain' and t['name'] == 'Sabbia' and t['tol'] == '±1,2°' and mb['n'] == 1, (t, mb['n']))
        s = page.evaluate(STATE)
        check('con la sabbia (±1,2°) a %.1f° la bolla NON è più in piano (con ±2° delle impostazioni sì): «Solleva 2 ruote», le posteriori' % SMALL, s['banner'] == 'lift' and s['lift'] == ['RL', 'RR'] and s['big'] == 'Solleva 2 ruote', s)
        check('l\'anello della bolla è quello della sabbia (1,2° su una scala fissa di 4°: raggio 14,7)', abs(page.evaluate(TERR)['ring'] - 14.7) < 0.15, page.evaluate(TERR))
        h = mb['headers'][0]
        check('la richiesta a Mapbox: nessun cookie, e il token è nell\'indirizzo (pk. pubblico)', 'cookie' not in h and 'authorization' not in h, sorted(h))
        cached = page.evaluate(CACHED_URLS)
        check('le risposte di Mapbox NON sono nelle memorie dell\'app (solo i file dell\'app)', cached and not any('mapbox' in u.lower() for u in cached), cached)
        page.tap('#terrBtn'); page.wait_for_timeout(700)
        t = page.evaluate(TERR); s = page.evaluate(STATE)
        check('un tocco sull\'icona: torna la tolleranza delle impostazioni ±2° (verde con il consiglio in grigio come prima) e l\'icona dice «Auto spento»', t['k'] == 'off' and t['tol'] == '±2,0°' and s['banner'] == 'level' and abs(t['ring'] - 16.33) < 0.15, (t, s['banner']))
        check('un tocco sull\'icona: il GPS si ferma', page.evaluate(GEO_STATE)['open'] == 0, page.evaluate(GEO_STATE))
        after = json.loads(page.evaluate("(k) => localStorage.getItem(k)", LS)); before = json.loads(raw_before)
        check('nel salvataggio è entrata solo la chiave nuova «terrain» (acceso/spento, avviso letto, token)', set(after) - set(before) == {'terrain'} and after['terrain']['ok'] is True and after['terrain']['token'] == TOKEN and after['terrain']['on'] is False and after['terrain']['btn'] is True, (set(after) ^ set(before), after.get('terrain')))
        after_wo = {k: v for k, v in after.items() if k != 'terrain'}
        check('tutto il resto del salvataggio è identico a prima (piani, impostazioni, tema, sorgente, sensore)', after_wo == before, [k for k in set(after_wo) | set(before) if after_wo.get(k) != before.get(k)])
        check('V1.7: nessun errore in pagina', [e for e in errs if 'PAGEERROR' in e] == [], errs)
        # tutto spento: il telefono torna com'era (e l'icona sparisce dall'interruttore)
        page.click('.tabbar button[data-tab="setup"]')
        page.locator('label.switch', has=page.locator('#fAutoTol')).click(); page.wait_for_timeout(300)
        check('acceso dall\'interruttore dopo il tocco sull\'icona: nessuna nuova domanda (l\'avviso è già stato letto) e l\'icona c\'è', page.is_checked('#fAutoTol') and not page.is_visible('#dlg') and page.evaluate(GEO_STATE)['open'] == 1, (page.is_checked('#fAutoTol'), page.evaluate(GEO_STATE)))
        page.locator('label.switch', has=page.locator('#fAutoTol')).click(); page.wait_for_timeout(300)
        check('spento dall\'interruttore: il cursore è di nuovo libero con ±2°, il GPS è spento', not page.is_checked('#fAutoTol') and not page.is_disabled('#fTol') and page.input_value('#fTol') == '2' and page.evaluate(GEO_STATE)['open'] == 0, (page.input_value('#fTol'), page.evaluate(GEO_STATE)))
        ctx.close()

        # ---------- D. la copia di sicurezza della V1.6 si ripristina nella V1.7 e il tema del telefono nuovo non cambia ----------
        ctx2 = browser.new_context(**CTX)
        ctx2.add_init_script(GEO_JS)
        ctx2.route('https://api.mapbox.com/**', mapbox)
        n_mb = mb['n']
        page2 = ctx2.new_page(); errs2 = []
        page2.on('pageerror', lambda e: errs2.append('PAGEERROR ' + str(e)))
        page2.goto(URL); page2.wait_for_timeout(1500)
        check('telefono nuovo con la V1.7: nessun piano, app scura (di serie), novità spenta', page2.text_content('#sumPlane') == 'Nessuno' and page2.evaluate(THEME) == 'dark' and page2.evaluate("document.querySelector('#terrBtn').hidden"), (page2.text_content('#sumPlane'), page2.evaluate(THEME)))
        page2.click('.tabbar button[data-tab="planes"]')
        page2.evaluate("document.querySelector('#bkIn').closest('details').open = true"); page2.wait_for_timeout(150)
        page2.fill('#bkIn', backup); page2.click('#bkImport'); page2.wait_for_timeout(400)
        check('copia della V1.6 ripristinata nella V1.7: «Ripristinati 1 piano.»', page2.text_content('#bkMsg') == 'Ripristinati 1 piano.', page2.text_content('#bkMsg'))
        check('...il piano «Posto di casa» c\'è', 'Posto di casa' in page2.text_content('#planeList') and 'Posto di casa' in page2.text_content('#sumPlane'), page2.text_content('#sumPlane'))
        check('...il gradino 3, il passo 345 e la tolleranza ±2° della copia sono applicati', page2.input_value('#fStep') == '3' and page2.input_value('#fWheelbase') == '345' and page2.input_value('#fTol') == '2', (page2.input_value('#fStep'), page2.input_value('#fWheelbase'), page2.input_value('#fTol')))
        check('...il tema di questo telefono (Scuro) NON è cambiato dalla copia (che diceva «Chiaro»)', page2.evaluate(THEME) == 'dark' and json.loads(page2.evaluate("(k) => localStorage.getItem(k)", LS))['settings']['theme'] == 'dark', page2.evaluate(THEME))
        page2.click('.tabbar button[data-tab="setup"]')
        check('...la tolleranza automatica resta spenta, senza GPS e senza richieste a Mapbox', not page2.is_checked('#fAutoTol') and not page2.is_disabled('#fTol') and page2.evaluate(GEO_STATE) == {'watch': 0, 'once': 0, 'open': 0} and mb['n'] == n_mb, (page2.evaluate(GEO_STATE), mb['n'] - n_mb))
        check('...nessun errore in pagina', not errs2, errs2)
        ctx2.close()

        # ---------- E. i colori sono GLI STESSI della V1.6: i 18 colori di ogni tema, letti dalle due versioni ----------
        VARS = ['--bg', '--panel', '--ink', '--ink-2', '--rule', '--vial', '--vial-edge', '--bubble', '--go', '--go-bg', '--lift', '--lift-bg', '--warn', '--stop', '--stop-bg', '--btn', '--btn-ink', '--tyre']
        READ = "(v) => v.map(n => getComputedStyle(document.documentElement).getPropertyValue(n).trim().toUpperCase())"
        def palette(html_file, chosen):
            """I colori letti dalla pagina aperta da file con il tema `chosen` scelto in Impostazioni (il telefono è in scuro e non conta)."""
            c = browser.new_context(viewport={'width': 412, 'height': 915}, locale='it-IT', color_scheme='dark')
            pg = c.new_page(); pg.goto('file://' + html_file)
            pg.evaluate("([k, t]) => localStorage.setItem(k, JSON.stringify({ settings: { theme: t } }))", [LS, chosen]); pg.wait_for_timeout(150); pg.reload()
            pg.wait_for_timeout(500)
            out = pg.evaluate(READ, VARS); c.close(); return out
        old_html, new_html = os.path.join(OLD, 'index.html'), os.path.join(REL_DIR, 'index.html')
        p16_light, p16_dark = palette(old_html, 'light'), palette(old_html, 'dark')
        p17_light, p17_dark = palette(new_html, 'light'), palette(new_html, 'dark')
        check('la prova non è vuota: la V1.6 ha 18 colori in ognuno dei due temi, e i due temi sono diversi', len(p16_light) == len(VARS) == len(p16_dark) and all(p16_light) and all(p16_dark) and p16_light != p16_dark, (p16_light[:3], p16_dark[:3]))
        check('i 18 colori del tema CHIARO della V1.7 sono quelli della V1.6', p17_light == p16_light, [(n, a, b) for n, a, b in zip(VARS, p17_light, p16_light) if a != b])
        check('i 18 colori del tema SCURO della V1.7 sono quelli della V1.6', p17_dark == p16_dark, [(n, a, b) for n, a, b in zip(VARS, p17_dark, p16_dark) if a != b])
        browser.close()
finally:
    srv.shutdown()
    shutil.rmtree(SITE, ignore_errors=True)

print()
if fails:
    print('FALLITI %d controlli su %d:' % (len(fails), n_checks[0]))
    for f in fails: print('  - ' + f)
    sys.exit(1)
print('TUTTO OK: %d controlli superati.' % n_checks[0])
