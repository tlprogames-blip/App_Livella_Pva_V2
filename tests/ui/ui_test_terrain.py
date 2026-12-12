"""Versione 1.7: tolleranza automatica dal terreno (Mapbox Tilequery v8), provata nella pagina con un GPS finto e un Mapbox finto.
  - di serie è spenta: cursore della tolleranza libero, niente icona, niente GPS e niente richieste;
  - in Impostazioni l'interruttore «Tolleranza automatica (dal terreno)»: la prima volta una domanda che dice che cosa si manda a Mapbox (poi non più),
    il campo del token (un token segreto sk./tk. o non valido è rifiutato; «Prova il token» manda UNA richiesta a un punto fisso e rispetta i 15 secondi),
    il cursore diventa grigio e non si muove, con la spiegazione;
  - sulla pagina del camper l'icona del terreno (6 terreni + «?», niente rete, niente GPS, in attesa, spento) con il nome e la tolleranza; la tolleranza
    va da ±0,5° (asfalto) a ±2° (roccia) e si vede nell'anello della bolla e nel verde o arancione della livella;
  - un tocco sull'icona spegne l'automatico (torna la tolleranza delle impostazioni), un altro lo riaccende; l'icona resta; spento dall'interruttore l'icona sparisce;
  - la richiesta parte solo con il camper fermo, mai due a meno di 15 secondi (anche spegnendo e riaccendendo), dopo gli errori si aspetta di più;
  - risposte inattese (forma sbagliata, vuota, token rifiutato, troppe richieste, errore del server, rete caduta) = icona «?» o «niente rete» e la
    tolleranza delle impostazioni (anche se è l'ultima scelta a mano, non quella di serie);
  - rete assente, GPS negato / assente / debole / perso, pagina nascosta (GPS e richieste si fermano), ripristino delle impostazioni (spento, il token resta),
    il token non entra nella copia di sicurezza, italiano e inglese, 320 / 360 / 412 px, tema scuro e chiaro, orizzontale, contrasto, tocchi di almeno 44 px;
  - i bip di richiamo (se attivi) seguono la tolleranza che vale adesso, quella del terreno se c'è (scenario «alerts», aggiunto dopo la serie principale).
  - V1.7.1: il pulsante INFO accanto a «Token Mapbox» e il suo popup con le istruzioni, solo come si vedono e come si chiudono (scenario «info»).
GPS, rete e Mapbox sono finti e l'orologio della pagina è fermo e lo si fa avanzare a comando (page.clock): i 15 secondi si provano in un attimo. Il servizio
vero di Mapbox NON viene chiamato (serve un token dell'utente): le risposte finte seguono lo schema documentato. È Chrome del computer, non un telefono."""
import os, sys, re, json, math, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
from uihelp import *
from playwright.sync_api import sync_playwright

import subprocess
check = Checker()
_NODE = r"""const html = require('fs').readFileSync(process.argv[1], 'utf8');
const m = html.match(/\/\/ ==== TERRAIN START ====([\s\S]*?)\/\/ ==== TERRAIN END ====/);
const T = new Function(m[1] + '; return { TERRAIN_ICON };')();
console.log(JSON.stringify(T.TERRAIN_ICON));"""
ICONS = json.loads(subprocess.run(['node', '-e', _NODE, os.path.join(REL_DIR, 'index.html')], capture_output=True, text=True, check=True).stdout)   # i disegni, come sono scritti nel codice
T0 = datetime.datetime(2026, 1, 1, 8, 0, 0)
START = 30                 # secondi finti già passati quando la prova comincia (l'orologio si ferma a 30 000 ms)
TOKEN, TOKEN2 = 'pk.' + 'a' * 40, 'pk.' + 'b' * 40
CORS = {'access-control-allow-origin': '*'}
ON = {'on': True, 'btn': True, 'ok': True, 'token': TOKEN}          # acceso, avviso già letto, token messo
OFF_BTN = {'on': False, 'btn': True, 'ok': True, 'token': TOKEN}    # spento ma con l'icona (dopo un tocco sull'icona)
IDS = ['asfalto', 'ghiaia', 'terra', 'sabbia', 'dissestato', 'roccia']
TOL = {'asfalto': 0.5, 'ghiaia': 0.8, 'terra': 1.0, 'sabbia': 1.2, 'dissestato': 1.5, 'roccia': 2.0}
NAME = {'it': {'asfalto': 'Asfalto', 'ghiaia': 'Ghiaia', 'terra': 'Terra o erba', 'sabbia': 'Sabbia', 'dissestato': 'Dissestato', 'roccia': 'Roccia',
               'wait': 'In attesa', 'nopos': 'Niente GPS', 'offline': 'Senza rete', 'unknown': 'Sconosciuto', 'off': 'Auto spento'},
        'en': {'asfalto': 'Asphalt', 'ghiaia': 'Gravel', 'terra': 'Dirt or grass', 'sabbia': 'Sand', 'dissestato': 'Rough', 'roccia': 'Rock',
               'wait': 'Waiting', 'nopos': 'No GPS', 'offline': 'No network', 'unknown': 'Unknown', 'off': 'Auto off'}}
KINDS = ['wait', 'nopos', 'offline', 'unknown', 'off']

def f1(x, lang='it'):
    s = '%.1f' % x
    return s.replace('.', ',') if lang == 'it' else s
def ring(tol, terrain):
    """Raggio dell'anello della tolleranza nella bolla: con il terreno la scala è fissa (4°), altrimenti segue la tolleranza (come il codice dell'app)."""
    return tol / (4 if terrain else max(3, tol * 3)) * 49

# ---------- GPS finto, richieste registrate, visibilità della pagina ----------
GEO_JS = r"""(() => {
  const g = { watches: new Map(), n: 0, pos: { lat: 45.0, lon: 11.0, acc: 5, speed: null }, calls: { watch: 0, clear: 0 }, opts: null, denied: __DENIED__ };
  window.__geo = g;
  g.deliver = () => { if (g.denied) return; for (const w of [...g.watches.values()]) w.ok({ coords: { latitude: g.pos.lat, longitude: g.pos.lon, accuracy: g.pos.acc, speed: g.pos.speed, heading: null, altitude: null, altitudeAccuracy: null }, timestamp: Date.now() }); };
  // 2.5: dalla 2.2 il GPS della sicurezza in viaggio / inclinometro (driveOnFix) è sempre acceso: riceve le posizioni ma non entra nei conti,
  // che restano quelli del solo terreno (terrOnFix), come nelle prove scritte per la V1.7.
  g.other = new Set();
  g.size = () => [...g.watches.keys()].filter(id => !g.other.has(id)).length;
  const api = {
    watchPosition(ok, err, opts) { const id = ++g.n; g.watches.set(id, { ok, err }); if (ok && ok.name === 'driveOnFix') { g.other.add(id); } else { g.calls.watch++; g.opts = opts; } if (g.denied) setTimeout(() => { err && err({ code: 1, message: 'User denied Geolocation' }); }, 0); return id; },
    clearWatch(id) { if (!g.other.has(id)) g.calls.clear++; g.watches.delete(id); g.other.delete(id); } };
  Object.defineProperty(navigator, 'geolocation', { configurable: true, value: __NOAPI__ ? undefined : api });
  const of = window.fetch; window.__fetches = [];
  window.fetch = function (u, o) { try { window.__fetches.push({ t: performance.now(), url: String((u && u.url) || u), cache: o && o.cache, cred: o && o.credentials, sig: !!(o && o.signal) }); } catch (e) { } return of.apply(this, arguments); };
  window.__hidden = false;
  Object.defineProperty(document, 'visibilityState', { configurable: true, get: () => (window.__hidden ? 'hidden' : 'visible') });
  Object.defineProperty(document, 'hidden', { configurable: true, get: () => window.__hidden });
})();"""

# ---------- risposte finte di Mapbox, nella forma documentata (FeatureCollection con properties.tilequery.{layer, distance}) ----------
def fc(*features): return {'type': 'FeatureCollection', 'features': list(features)}
def ft(layer, dist, **props):
    p = {'tilequery': {'layer': layer, 'distance': dist, 'geometry': 'linestring' if layer == 'road' else 'polygon'}}
    p.update(props)
    return {'type': 'Feature', 'properties': p}
def road(dist, cls, **kw): return ft('road', dist, **{'class': cls}, **kw)
def land(dist, cls): return ft('landuse', dist, **{'class': cls})
BODIES = {
    'asfalto': fc(road(2, 'street')),
    'ghiaia': fc(road(2, 'track', type='track:grade2')),
    'terra': fc(land(0, 'grass')),
    'sabbia': fc(land(0, 'sand')),
    'dissestato': fc(road(2, 'track', type='track:grade5')),
    'roccia': fc(land(0, 'rock')),
    'vuota': fc(),
    'inutile': fc(road(1, 'path'), land(0, 'cemetery')),
    'schema': {'message': 'Not Authorized - Invalid Token'},
    'schema2': {'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'class': 'street'}}]},
}

def make(browser, w=412, h=915, scheme='light', terrain=None, settings=None, noapi=False, denied=False, planes=True):
    """Una pagina nuova con GPS finto, Mapbox finto e orologio fermo a 30 s. terrain = come il salvataggio dell'app (None = primo avvio)."""
    ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT', color_scheme=scheme)
    ctx.add_init_script(theme_script(scheme))
    ctx.add_init_script(GEO_JS.replace('__DENIED__', 'true' if denied else 'false').replace('__NOAPI__', 'true' if noapi else 'false'))
    page = ctx.new_page(); page.errors = []; page.mb = {'mode': 'asfalto', 'n': 0}
    page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
    page.on('console', lambda m: page.errors.append(m.text) if m.type == 'error' and 'favicon' not in m.text else None)
    def handler(route):
        page.mb['n'] += 1
        m = page.mb['mode']
        if m == 'abort': return route.abort('connectionfailed')
        if m == 'hang': return
        if isinstance(m, int): return route.fulfill(status=m, content_type='application/json', headers=CORS, body=json.dumps({'message': 'errore finto'}))
        if m == 'html': return route.fulfill(status=200, content_type='text/html', headers=CORS, body='<html><body>non è JSON</body></html>')
        return route.fulfill(status=200, content_type='application/json', headers=CORS, body=json.dumps(BODIES[m]))
    ctx.route('https://api.mapbox.com/**', handler)
    page.clock.install(time=T0)
    page.goto(URL)
    # V1.9: la sicurezza in viaggio usa un suo GPS (acceso di serie). Qui si contano solo gli ascolti del GPS del terreno: la si spegne
    # (salvo che la prova la chieda). Le sue prove sono in ui_test_drive.py.
    state = {'settings': {'drive': False, **dict(settings or {})}, 'planes': [PLANE] if planes else [], 'planeId': 'p1' if planes else None, 'orient': 'front'}
    if terrain is not None: state['terrain'] = terrain
    page.evaluate("(s) => localStorage.setItem('%s', s)" % LS, json.dumps(state))
    page.reload()
    page.clock.pause_at(T0 + datetime.timedelta(seconds=START))
    page.wait_for_timeout(250)
    return page

def run(page, secs, fix=True, wait=25):
    """Fa passare `secs` secondi FINTI, uno alla volta: a ogni secondo il GPS finto manda una posizione (se fix) e si lascia arrivare la risposta finta."""
    for _ in range(int(round(secs))):
        page.clock.run_for(1000)
        if fix: page.evaluate('__geo.deliver()')
        if wait: page.wait_for_timeout(wait)
SIMJS = """([p, r]) => {
  const c = document.querySelector('#simOn');
  if (!c.checked) { c.checked = true; c.dispatchEvent(new Event('change')); }
  const set = (id, v) => { const e = document.querySelector(id); e.value = v; e.dispatchEvent(new Event('input')); };
  set('#simP', p); set('#simR', r); }"""
def simset(page, p, r, secs=1):
    page.evaluate(SIMJS, [p, r]); run(page, secs, fix=False, wait=0)
def move(page, dlat=0.001):
    """Sposta il GPS finto (0,001° di latitudine = circa 111 m) e lascia passare un secondo."""
    page.evaluate('(d) => { __geo.pos.lat += d; }', dlat)

BADGE = """() => { const b = document.querySelector('#terrBtn'), r = b.getBoundingClientRect();
  return { hidden: b.hidden, k: b.dataset.k || '', name: document.querySelector('#terrName').textContent, tol: document.querySelector('#terrTolTxt').textContent,
    ico: document.querySelector('#terrIco').innerHTML, label: b.getAttribute('aria-label') || '', pressed: b.getAttribute('aria-pressed'), title: b.getAttribute('title') || '',
    rect: [r.left, r.top, r.width, r.height], attr: !document.querySelector('#terrAttr').hidden,
    stat: document.querySelector('#terrStat').dataset.state, statT: document.querySelector('#terrStatT').textContent, statD: document.querySelector('#terrStatD').textContent }; }"""
def badge(page): return page.evaluate(BADGE)
def ico(page, key):
    """Il disegno atteso di uno stato, nella forma che il browser rilegge dopo averlo inserito (per confrontarlo con quello dell'icona)."""
    return page.evaluate("(s) => { const e = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); e.innerHTML = s; return e.innerHTML; }", ICONS[key])
def ring_r(page): return float(page.get_attribute('#tolRing', 'r'))
def fetches(page): return page.evaluate('window.__fetches')
def geo(page): return page.evaluate('({ watch: __geo.calls.watch, clear: __geo.calls.clear, size: __geo.size(), opts: __geo.opts })')
def terr_saved(page): return stored(page).get('terrain')
def spacing(page): f = fetches(page); return [round(f[i + 1]['t'] - f[i]['t']) for i in range(len(f) - 1)]
def banner(page): return page.evaluate("document.querySelector('#banner').dataset.state")
def near(a, b, e=0.08): return abs(a - b) <= e
def errs(page, net_ok=False):
    return [e for e in page.errors if not (net_ok and ('Failed to load resource' in e or 'net::ERR' in e))]
def switch(page): return page.locator('label.switch', has=page.locator('#fAutoTol'))
def go_setup(page): tab(page, 'setup'); run(page, 1, fix=False, wait=0)
def go_level(page): tab(page, 'level'); run(page, 1, fix=False, wait=0)
def put_token(page, v):
    page.fill('#fMbToken', v); page.locator('#fMbToken').blur(); run(page, 1, fix=False, wait=0)
def mbmsg(page): return page.evaluate("({ t: document.querySelector('#mbMsg').textContent, err: document.querySelector('#mbMsg').classList.contains('err') })")

# ===================================================================== S1: di serie è spento
def sc_default(browser):
    page = make(browser)
    run(page, 20)
    b = badge(page)
    go_setup(page)
    check('di serie: l\'interruttore è spento, il riquadro del token chiuso', not page.is_checked('#fAutoTol') and not page.is_visible('#autoBox'))
    check('di serie: il cursore della tolleranza è libero (0,7°) e con il suo testo', not page.is_disabled('#fTol') and page.input_value('#fTol') == '0.7' and page.is_visible('#tolHint') and not page.is_visible('#tolAutoHint')
          and 'dim' not in (page.get_attribute('#tolField', 'class') or ''), (page.input_value('#fTol'), page.get_attribute('#tolField', 'class')))
    check('di serie: niente icona del terreno e niente nota sui dati di Mapbox', b['hidden'] and not b['attr'], b['hidden'])
    check('di serie: nessun uso del GPS e nessuna richiesta in 20 secondi', geo(page)['watch'] == 0 and fetches(page) == [] and page.mb['n'] == 0, (geo(page), fetches(page)))
    go_level(page); simset(page, 0, 0)
    check('di serie: l\'anello della bolla segue la tolleranza delle impostazioni (0,7° → 11,4)', near(ring_r(page), ring(0.7, False)), ring_r(page))
    check('di serie: il salvataggio non contiene niente del terreno finché non lo si usa', 'terrain' not in stored(page) or terr_saved(page) == {'on': False, 'btn': False, 'ok': False, 'token': ''}, terr_saved(page))
    check('di serie: nessun errore in console', errs(page) == [], errs(page))
    page.context.close()

# ===================================================================== S2: accendere dalle Impostazioni, avviso, token, «Prova il token»
def sc_enable(browser):
    page = make(browser)
    go_setup(page)
    sw = switch(page)
    sw.click(); page.wait_for_selector('#dlg:not([hidden])', timeout=4000)
    txt = page.text_content('#dlg')
    check('prima attivazione: la domanda dice che cosa si manda a Mapbox (token, coordinate, ogni 15 secondi, GPS) e che le risposte non si salvano',
          all(s in txt for s in ('Attivare la tolleranza automatica?', 'Mapbox', 'token', 'coordinate', '15 secondi', 'GPS', 'non vengono salvate')), txt[:200])
    btns = page.evaluate("[...document.querySelectorAll('#dlgBtns button')].map(b => [b.dataset.v, b.textContent.trim()])")
    check('la domanda ha «Annulla» e «Attiva»', btns == [['no', 'Annulla'], ['yes', 'Attiva']], btns)
    dlg_answer(page, 'no')
    check('«Annulla»: l\'interruttore resta spento, niente GPS, niente richieste, niente salvato come acceso', not page.is_checked('#fAutoTol') and geo(page)['watch'] == 0 and fetches(page) == [] and not (terr_saved(page) or {}).get('on'), (terr_saved(page), geo(page)))
    sw.click(); page.wait_for_selector('#dlg:not([hidden])', timeout=4000); dlg_answer(page, 'yes')
    run(page, 1, fix=False, wait=0)
    check('«Attiva»: l\'interruttore è acceso e il riquadro del token si apre', page.is_checked('#fAutoTol') and page.is_visible('#autoBox'))
    check('acceso: il cursore della tolleranza è disabilitato e grigio (classe dim), con la spiegazione al posto del testo di prima',
          page.is_disabled('#fTol') and 'dim' in (page.get_attribute('#tolField', 'class') or '') and not page.is_visible('#tolHint') and page.is_visible('#tolAutoHint')
          and float(page.evaluate("getComputedStyle(document.querySelector('#fTol')).opacity")) < 0.6, page.evaluate("getComputedStyle(document.querySelector('#fTol')).opacity"))
    check('acceso: il valore del cursore resta quello delle impostazioni (0,7°)', page.input_value('#fTol') == '0.7' and page.text_content('#fTolOut') == '±0,7°', (page.input_value('#fTol'), page.text_content('#fTolOut')))
    check('salvato: acceso, con l\'icona, avviso letto, senza token', terr_saved(page) == {'on': True, 'btn': True, 'ok': True, 'token': ''}, terr_saved(page))
    b = badge(page)
    check('senza token: l\'icona c\'è e dice «Sconosciuto» (?), con la tolleranza delle impostazioni ±0,7°', not b['hidden'] and b['k'] == 'unknown' and b['name'] == 'Sconosciuto' and b['tol'] == '±0,7°' and b['ico'] == ico(page, 'unknown'), b)
    check('senza token: lo stato in Impostazioni dice che manca il token; il GPS non è acceso', 'Manca il token' in b['statD'] and b['stat'] == 'error' and geo(page)['watch'] == 0, (b['statD'], geo(page)))
    # token: segreto, non valido, valido, cancellato
    put_token(page, 'sk.' + 'x' * 40)
    m = mbmsg(page)
    check('token segreto (sk.): rifiutato con la spiegazione, non si salva (il testo resta nel campo, così si corregge)', 'segreto' in m['t'] and m['err'] and page.input_value('#fMbToken').startswith('sk.') and terr_saved(page)['token'] == '', (m, terr_saved(page)))
    put_token(page, 'tk.' + 'x' * 40)
    check('token temporaneo (tk.): rifiutato come il segreto', 'segreto' in mbmsg(page)['t'] and terr_saved(page)['token'] == '')
    put_token(page, 'pk.corto')
    m = mbmsg(page)
    check('token non valido: rifiutato («deve cominciare con pk.»), non si salva', 'Non sembra un token pubblico' in m['t'] and m['err'] and terr_saved(page)['token'] == '', m)
    put_token(page, '  ' + TOKEN + '  ')
    m = mbmsg(page)
    check('token pubblico (con spazi attorno): salvato senza spazi, messaggio «Token salvato.»', m['t'] == 'Token salvato.' and not m['err'] and terr_saved(page)['token'] == TOKEN, (m, terr_saved(page)))
    check('con il token il GPS si accende (alta precisione, nessuna posizione vecchia)', geo(page)['watch'] == 1 and geo(page)['opts'].get('enableHighAccuracy') is True and geo(page)['opts'].get('maximumAge') == 0, geo(page))
    check('il token non è nel testo della pagina (solo nel campo), e il campo è un campo normale senza compilazione automatica', TOKEN not in page.evaluate("document.body.innerText") and page.get_attribute('#fMbToken', 'autocomplete') == 'off', page.get_attribute('#fMbToken', 'autocomplete'))
    put_token(page, '')
    check('token cancellato: «Token cancellato.», salvato vuoto, GPS spento', mbmsg(page)['t'] == 'Token cancellato.' and terr_saved(page)['token'] == '' and geo(page)['size'] == 0 and geo(page)['clear'] == 1, (mbmsg(page), geo(page)))
    put_token(page, TOKEN)
    # «Prova il token»: una richiesta a un punto fisso, senza la posizione dell'utente, ogni 15 secondi al massimo
    page.mb['mode'] = 'asfalto'
    n0 = len(fetches(page))
    page.click('#mbTest'); run(page, 1, fix=False, wait=80)
    f = fetches(page)
    check('«Prova il token»: una sola richiesta, al punto fisso di Roma (12,49640 e 41,90280), con il token, senza cache né cookie', len(f) == n0 + 1 and 'tilequery/12.49640,41.90280.json' in f[-1]['url'] and 'access_token=' + TOKEN in f[-1]['url']
          and f[-1]['cache'] == 'no-store' and f[-1]['cred'] == 'omit' and f[-1]['sig'] is True, f[-1:])
    check('«Prova il token»: «Il token funziona: Mapbox ha risposto.» e il pulsante torna attivo', mbmsg(page)['t'] == 'Il token funziona: Mapbox ha risposto.' and not mbmsg(page)['err'] and not page.is_disabled('#mbTest'), mbmsg(page))
    page.click('#mbTest'); run(page, 1, fix=False, wait=80)
    check('un secondo tocco dopo pochi secondi: «Aspetta qualche secondo…», nessuna richiesta nuova', 'Aspetta qualche secondo' in mbmsg(page)['t'] and len(fetches(page)) == n0 + 1, (mbmsg(page), len(fetches(page))))
    cases = [(401, 'Mapbox rifiuta il token (401)'), (403, 'Mapbox rifiuta il token (403)'), (429, 'Troppe richieste a Mapbox: riprova fra un minuto.'), (500, 'Mapbox ha risposto con un errore (500).'),
             ('html', 'Mapbox ha risposto in modo inatteso.'), ('schema', 'Mapbox ha risposto in modo inatteso.'), ('abort', 'Nessuna risposta da Mapbox: controlla la rete.'), ('asfalto', 'Il token funziona')]
    n = len(fetches(page)); last = fetches(page)[-1]['t']
    for mode, want in cases:
        page.mb['mode'] = mode
        run(page, 16, fix=False, wait=0)
        page.click('#mbTest'); run(page, 1, fix=False, wait=80)
        m = mbmsg(page)
        check('«Prova il token» con risposta %s: «%s»' % (mode, want), want in m['t'] and m['err'] == (mode != 'asfalto'), m)
        n += 1
    f = fetches(page)
    check('«Prova il token»: tra una richiesta e la successiva mai meno di 15 secondi', all(f[i + 1]['t'] - f[i]['t'] >= 15000 for i in range(len(f) - 1)), spacing(page))
    run(page, 16, fix=False, wait=0)
    page.context.set_offline(True); page.wait_for_timeout(100)
    n1 = len(fetches(page)); page.click('#mbTest'); run(page, 1, fix=False, wait=60)
    check('«Prova il token» senza rete: «Nessuna rete: non posso provare il token adesso.», nessuna richiesta', 'Nessuna rete' in mbmsg(page)['t'] and mbmsg(page)['err'] and len(fetches(page)) == n1, (mbmsg(page), len(fetches(page)) - n1))
    page.context.set_offline(False); page.wait_for_timeout(100)
    put_token(page, 'pk.corto')
    n2 = len(fetches(page)); page.click('#mbTest'); run(page, 1, fix=False, wait=60)
    check('«Prova il token» con un campo non valido (pk.corto): dice perché e non chiede niente', 'Non sembra un token pubblico' in mbmsg(page)['t'] and mbmsg(page)['err'] and len(fetches(page)) == n2, (mbmsg(page), len(fetches(page)) - n2))
    page.fill('#fMbToken', 'sk.' + 'z' * 40); n2 = len(fetches(page)); page.click('#mbTest'); run(page, 1, fix=False, wait=60)
    check('«Prova il token» con un token segreto nel campo (anche toccando subito il pulsante): rifiutato, nessuna richiesta, il token salvato non cambia',
          'segreto' in mbmsg(page)['t'] and mbmsg(page)['err'] and len(fetches(page)) == n2 and terr_saved(page)['token'] == TOKEN, (mbmsg(page), len(fetches(page)) - n2, terr_saved(page)))
    # avviso già letto: spegnere e riaccendere dall'interruttore non lo chiede più, e l'icona sparisce da spento
    page.fill('#fMbToken', TOKEN); page.locator('#fMbToken').blur()
    sw.click(); run(page, 1, fix=False, wait=0)
    check('spento dall\'interruttore: l\'icona sparisce, il cursore torna libero e nero, il riquadro del token si chiude', not page.is_checked('#fAutoTol') and badge(page)['hidden'] and not page.is_disabled('#fTol') and not page.is_visible('#autoBox') and page.is_visible('#tolHint')
          and 'dim' not in (page.get_attribute('#tolField', 'class') or ''), (badge(page)['hidden'], terr_saved(page)))
    check('spento dall\'interruttore: salvato spento e senza icona, il token resta; il GPS è spento', terr_saved(page) == {'on': False, 'btn': False, 'ok': True, 'token': TOKEN} and geo(page)['size'] == 0, (terr_saved(page), geo(page)))
    sw.click(); run(page, 1, fix=False, wait=0)
    check('riacceso: niente domanda (l\'avviso è già stato letto), l\'icona torna, il GPS riparte', not page.is_visible('#dlg') and page.is_checked('#fAutoTol') and not badge(page)['hidden'] and geo(page)['size'] == 1, (page.is_visible('#dlg'), geo(page)))
    check('nessun errore in pagina', errs(page, net_ok=True) == [], errs(page, net_ok=True))
    page.context.close()

# ===================================================================== S3: i sei terreni, uno dopo l'altro (anche il «?» e l'attesa fra uno e l'altro)
def sc_terrains(browser):
    page = make(browser, terrain=ON)
    simset(page, 0, 0)
    b = badge(page)
    check('appena acceso, prima della prima risposta: «In attesa» con la tolleranza delle impostazioni (±0,7°)', b['k'] == 'wait' and b['name'] == 'In attesa' and b['tol'] == '±0,7°' and b['ico'] == ico(page, 'wait') and not b['hidden'], b)
    icos = {}
    for i, tid in enumerate(IDS):
        page.mb['mode'] = tid
        if i: move(page, 0.001)
        run(page, 4)
        mid = badge(page)
        if i:
            check('%s: appena spostato il camper l\'icona dice «In attesa» (la risposta di prima non vale più) e la tolleranza torna a ±0,7°' % tid, mid['k'] == 'wait' and mid['tol'] == '±0,7°', mid)
        run(page, 20)
        b = badge(page)
        check('%s: icona «%s», tolleranza ±%s° (da %s)' % (tid, NAME['it'][tid], f1(TOL[tid]), 'tabella'), b['k'] == 'terrain' and b['name'] == NAME['it'][tid] and b['tol'] == '±' + f1(TOL[tid]) + '°' and b['pressed'] == 'true', b)
        check('%s: il disegno è quello del terreno (e non quello degli altri stati)' % tid, b['ico'] == ico(page, tid) and b['ico'] not in [ico(page, k) for k in ('unknown', 'offline', 'nopos', 'wait', 'off')], b['ico'][:60])
        check('%s: l\'anello della bolla è di %.1f° → raggio %.1f (scala fissa)' % (tid, TOL[tid], ring(TOL[tid], True)), near(ring_r(page), ring(TOL[tid], True), 0.12), ring_r(page))
        check('%s: lo stato in Impostazioni è verde («live») con la descrizione lunga e la tolleranza' % tid, badge(page)['stat'] == 'live' and ('±' + f1(TOL[tid]) + '°') in b['statD'], (b['stat'], b['statD']))
        check('%s: il nome per lo schermo (aria-label) dice terreno, tolleranza e che un tocco spegne' % tid, NAME['it'][tid] in b['label'] and ('±' + f1(TOL[tid]) + '°') in b['label'] and 'spegnere' in b['label'] and b['label'] == b['title'], b['label'])
        icos[tid] = b['ico']
    check('i sei terreni hanno sei disegni diversi', len(set(icos.values())) == 6)
    f = fetches(page)
    check('6 terreni = 6 richieste (una per posto), tutte con le coordinate del GPS, il token, 25 m, 30 elementi, solo strade e aree', len(f) == 6 and all('access_token=' + TOKEN in x['url'] and 'radius=25' in x['url'] and 'limit=30' in x['url'] and 'layers=road,landuse' in x['url'] and 'dedupe=true' in x['url'] for x in f), len(f))
    check('le richieste partono dalla posizione del GPS (longitudine 11, latitudine che sale di 0,001° alla volta)', all('/tilequery/11.00000,%.5f.json' % (45 + 0.001 * i) in f[i]['url'] for i in range(6)), [x['url'][60:100] for x in f])
    check('mai due richieste a meno di 15 secondi', all(s >= 15000 for s in spacing(page)), spacing(page))
    check('la nota «Terreno: dati © Mapbox © OpenStreetMap» è sulla pagina del camper', badge(page)['attr'] and '© Mapbox © OpenStreetMap' in page.text_content('#terrAttr'), page.text_content('#terrAttr'))
    page.screenshot(path=f'{ROOT}/terrain_roccia.png')
    check('nessun errore in pagina', errs(page) == [], errs(page))
    page.context.close()

# ===================================================================== S4: un tocco sull'icona spegne e riaccende
def sc_badge_tap(browser):
    page = make(browser, terrain=ON)
    simset(page, 0, 0); page.mb['mode'] = 'sabbia'
    run(page, 8)
    b = badge(page)
    check('acceso: icona «Sabbia ±1,2°», anello 1,2° (raggio %.1f), cursore disabilitato' % ring(1.2, True), b['k'] == 'terrain' and b['name'] == 'Sabbia' and near(ring_r(page), ring(1.2, True), 0.12) and page.evaluate("document.querySelector('#fTol').disabled"), (b, ring_r(page)))
    nf = len(fetches(page)); g0 = geo(page)
    page.tap('#terrBtn'); run(page, 1, fix=False, wait=0)
    b = badge(page)
    check('un tocco sull\'icona: l\'automatico si spegne, l\'icona RESTA e dice «Auto spento» con la tolleranza delle impostazioni ±0,7°', not b['hidden'] and b['k'] == 'off' and b['name'] == 'Auto spento' and b['tol'] == '±0,7°' and b['pressed'] == 'false' and b['ico'] == ico(page, 'off'), b)
    check('spento dall\'icona: la tolleranza torna quella delle impostazioni (anello %.1f), l\'icona ha il tratteggio, il testo dice come riaccendere' % ring(0.7, False), near(ring_r(page), ring(0.7, False)) and 'accendere' in b['label'], (ring_r(page), b['label']))
    check('spento dall\'icona: salvato «spento ma con l\'icona», token e avviso restano', terr_saved(page) == OFF_BTN, terr_saved(page))
    check('spento dall\'icona: il GPS si ferma e non partono richieste in 60 secondi', geo(page)['size'] == 0 and geo(page)['clear'] == g0['clear'] + 1 and (run(page, 60) or True) and len(fetches(page)) == nf and geo(page)['watch'] == g0['watch'], (geo(page), len(fetches(page)) - nf))
    go_setup(page)
    check('spento dall\'icona: in Impostazioni l\'interruttore è spento, il cursore libero, il riquadro del token chiuso', not page.is_checked('#fAutoTol') and not page.is_disabled('#fTol') and not page.is_visible('#autoBox'), page.is_checked('#fAutoTol'))
    go_level(page)
    page.tap('#terrBtn'); run(page, 1, fix=False, wait=0)
    b = badge(page)
    check('un altro tocco: si riaccende (senza domande), «In attesa» e il GPS riparte', not page.is_visible('#dlg') and b['pressed'] == 'true' and b['k'] == 'wait' and geo(page)['size'] == 1 and geo(page)['watch'] == g0['watch'] + 1, (b['k'], b['pressed'], geo(page)))
    run(page, 20)
    b = badge(page)
    check('riacceso: dopo la risposta torna «Sabbia ±1,2°»', b['k'] == 'terrain' and b['name'] == 'Sabbia' and near(ring_r(page), ring(1.2, True), 0.12), (b['k'], b['name']))
    sp = spacing(page)
    check('spegnere e riaccendere NON permette di chiedere più spesso: tra le due richieste almeno 15 secondi', len(fetches(page)) == nf + 1 and fetches(page)[-1]['t'] - fetches(page)[-2]['t'] >= 15000, (len(fetches(page)) - nf, sp))
    go_setup(page)
    check('riacceso: in Impostazioni l\'interruttore è di nuovo acceso e il cursore grigio', page.is_checked('#fAutoTol') and page.is_disabled('#fTol') and page.is_visible('#autoBox'))
    check('l\'icona è un pulsante vero: si raggiunge con la tastiera e Invio lo accende/spegne', page.evaluate("document.querySelector('#terrBtn').tagName") == 'BUTTON' and page.evaluate("document.querySelector('#terrBtn').type") == 'button', '')
    go_level(page)
    page.focus('#terrBtn'); page.keyboard.press('Enter'); run(page, 1, fix=False, wait=0)
    check('Invio sull\'icona: spegne', badge(page)['k'] == 'off', badge(page)['k'])
    page.keyboard.press('Space'); run(page, 1, fix=False, wait=0)
    check('Spazio sull\'icona: riaccende', badge(page)['pressed'] == 'true', badge(page)['k'])
    check('nessun errore in pagina', errs(page) == [], errs(page))
    page.context.close()

# ===================================================================== S4b: spegnere e riaccendere in fretta non fa chiedere più spesso
def sc_toggle_gap(browser):
    page = make(browser, terrain=ON)
    simset(page, 0, 0); page.mb['mode'] = 'ghiaia'
    run(page, 8)
    f0 = fetches(page)
    check('la prima richiesta è partita (Ghiaia)', len(f0) == 1 and badge(page)['name'] == 'Ghiaia', (len(f0), badge(page)['name']))
    t1 = f0[0]['t']
    # spento e riacceso subito dall'icona: il camper è fermo e il GPS manda le posizioni, ma dalla prima richiesta non sono passati 15 secondi
    page.tap('#terrBtn'); run(page, 1); page.tap('#terrBtn')
    now = page.evaluate('performance.now()')
    run(page, max(1, int((t1 + 13000 - now) // 1000)))
    now = page.evaluate('performance.now()')
    check('13 secondi dopo la prima richiesta (riacceso, camper fermo da oltre 3 secondi): ancora nessuna richiesta nuova, icona «In attesa»', len(fetches(page)) == 1 and 12000 <= now - t1 < 15000 and badge(page)['k'] == 'wait', (len(fetches(page)), now - t1, badge(page)['k']))
    run(page, max(1, int((t1 + 17000 - now) // 1000)))
    f = fetches(page)
    check('appena passano i 15 secondi parte la seconda richiesta (né prima né molto dopo) e torna il terreno', len(f) == 2 and 15000 <= f[1]['t'] - f[0]['t'] <= 17000 and badge(page)['name'] == 'Ghiaia', (len(f), spacing(page), badge(page)['name']))
    # una raffica di spegnimenti e accensioni, dall'icona e dall'interruttore: non fa mai chiedere più spesso
    for i in range(3):
        page.tap('#terrBtn'); run(page, 1); page.tap('#terrBtn'); run(page, 1)
    go_setup(page)
    for i in range(3):
        switch(page).click(); run(page, 1); switch(page).click(); run(page, 1)
    go_level(page)
    run(page, 40)
    f = fetches(page); sp = spacing(page)
    check('dopo 12 spegnimenti e accensioni di fila: ogni richiesta dista dalla precedente almeno 15 secondi', len(f) >= 3 and all(x >= 15000 for x in sp), sp)
    check('dopo la raffica il terreno è tornato e c\'è un solo GPS acceso (nessuno in più a ogni accensione)', badge(page)['k'] == 'terrain' and geo(page)['size'] == 1, (badge(page)['k'], geo(page)))
    check('nessun errore in pagina', errs(page) == [], errs(page))
    page.context.close()

# ===================================================================== S5: il camper si muove / è fermo
def sc_moving(browser):
    page = make(browser, terrain=ON)
    simset(page, 0, 0)
    page.mb['mode'] = 'roccia'
    page.evaluate('__geo.pos.speed = 14')       # 50 km/h
    for i in range(30):
        move(page, 0.000126); run(page, 1)
    b = badge(page)
    check('in marcia a 50 km/h per 30 secondi: nessuna richiesta a Mapbox', fetches(page) == [] and page.mb['n'] == 0, len(fetches(page)))
    check('in marcia: l\'icona dice «In attesa» con la tolleranza delle impostazioni, e lo stato spiega che il camper si muove', b['k'] == 'wait' and b['tol'] == '±0,7°' and 'si muove' in b['statD'], (b['k'], b['statD']))
    check('in marcia: l\'anello della bolla è quello delle impostazioni', near(ring_r(page), ring(0.7, False)), ring_r(page))
    page.evaluate('__geo.pos.speed = null')
    run(page, 2)
    check('appena si ferma ma da meno di 3 secondi: ancora nessuna richiesta', fetches(page) == [], len(fetches(page)))
    run(page, 12)
    b = badge(page)
    check('fermo da una decina di secondi: una richiesta e il terreno «Roccia ±2,0°»', len(fetches(page)) == 1 and b['k'] == 'terrain' and b['name'] == 'Roccia' and b['tol'] == '±2,0°', (len(fetches(page)), b['k'], b['name']))
    # lentissimo (0,5 m/s): per il GPS è fermo, ma dopo 10 metri si chiede di nuovo
    page.evaluate('__geo.pos.speed = 0.4')
    n = len(fetches(page))
    for i in range(60):
        move(page, 0.4 / 111320); run(page, 1)
    f = fetches(page)
    check('a passo d\'uomo (0,4 m/s, 24 m in un minuto): una richiesta nuova dopo i primi 10 metri, non una al secondo', 1 <= len(f) - n <= 3 and all(s >= 15000 for s in spacing(page)), (len(f) - n, spacing(page)))
    check('nessun errore in pagina', errs(page) == [], errs(page))
    page.context.close()

# ===================================================================== S6: rete assente
def sc_network(browser):
    page = make(browser, terrain=ON)
    simset(page, 0, 0)
    page.context.set_offline(True); page.wait_for_timeout(150); run(page, 12)
    b = badge(page)
    check('senza rete: l\'icona è il simbolo «nessuna rete», nome «Senza rete», tolleranza delle impostazioni', b['k'] == 'offline' and b['name'] == 'Senza rete' and b['tol'] == '±0,7°' and b['ico'] == ico(page, 'offline'), b)
    check('senza rete: nessuna richiesta, anche con il camper fermo da 12 secondi', fetches(page) == [] and page.mb['n'] == 0, len(fetches(page)))
    check('senza rete: lo stato spiega che non si può chiedere il terreno; anello = impostazioni', 'Nessuna rete' in b['statD'] and b['stat'] == 'error' and near(ring_r(page), ring(0.7, False)), (b['statD'], ring_r(page)))
    page.screenshot(path=f'{ROOT}/terrain_offline.png')
    page.context.set_offline(False); page.wait_for_timeout(150); run(page, 5)
    b = badge(page)
    check('torna la rete: la richiesta parte da sola e arriva il terreno', len(fetches(page)) == 1 and b['k'] == 'terrain' and b['name'] == 'Asfalto', (len(fetches(page)), b['k'], b['name']))
    page.context.set_offline(True); page.wait_for_timeout(150); run(page, 3)
    check('rete che cade con un terreno già trovato: si vede «Senza rete» e vale la tolleranza delle impostazioni', badge(page)['k'] == 'offline' and badge(page)['tol'] == '±0,7°' and near(ring_r(page), ring(0.7, False)), badge(page))
    page.context.set_offline(False); page.wait_for_timeout(150); run(page, 3)
    check('e quando torna la rete lo stesso posto: di nuovo «Asfalto» senza una nuova richiesta', badge(page)['k'] == 'terrain' and len(fetches(page)) == 1, (badge(page)['k'], len(fetches(page))))
    check('nessun errore in pagina', errs(page, True) == [], errs(page, True))
    page.context.close()
    # la rete cade DURANTE la richiesta (il telefono dice «online» ma Mapbox non risponde): dopo gli errori si aspetta 15, 30, 60 secondi
    page = make(browser, terrain=ON)
    simset(page, 0, 0); page.mb['mode'] = 'abort'
    run(page, 150)
    b = badge(page); sp = spacing(page)
    check('richieste che falliscono: l\'icona è «Senza rete» (anche se il telefono si crede online) con la tolleranza delle impostazioni', b['k'] == 'offline' and b['tol'] == '±0,7°', b)
    check('richieste che falliscono: distanze di 15, 30 e poi 60 secondi', len(sp) >= 3 and 15000 <= sp[0] <= 17500 and 30000 <= sp[1] <= 32500 and 60000 <= sp[2] <= 62500, sp)
    page.mb['mode'] = 'terra'; run(page, 62)
    b = badge(page)
    check('quando Mapbox torna a rispondere: il terreno, e la serie degli errori riparte da zero', b['k'] == 'terrain' and b['name'] == 'Terra o erba', (b['k'], b['name']))
    page.context.close()
    # Mapbox non risponde mai: dopo 10 secondi la richiesta si interrompe
    page = make(browser, terrain=ON)
    simset(page, 0, 0); page.mb['mode'] = 'hang'
    run(page, 9)
    check('Mapbox che non risponde: per 6 secondi dopo la richiesta si aspetta, l\'icona dice «In attesa»', len(fetches(page)) == 1 and badge(page)['k'] == 'wait', (len(fetches(page)), badge(page)['k']))
    run(page, 8)
    b = badge(page)
    check('dopo 10 secondi senza risposta la richiesta si annulla e l\'icona diventa «Senza rete»', b['k'] == 'offline', b['k'])
    page.context.unroute_all(behavior='ignoreErrors')    # la risposta finta «in sospeso» si lascia cadere, senza il rumore di Playwright alla chiusura
    page.context.close()

# ===================================================================== S7: GPS negato, assente, debole, perso
def sc_gps(browser):
    page = make(browser, terrain=ON, denied=True)
    run(page, 12)
    b = badge(page)
    check('GPS negato dal telefono: icona «Niente GPS» (posizione sbarrata), tolleranza delle impostazioni, nessuna richiesta', b['k'] == 'nopos' and b['name'] == 'Niente GPS' and b['tol'] == '±0,7°' and b['ico'] == ico(page, 'nopos') and fetches(page) == [], b)
    check('GPS negato: lo stato spiega che il telefono non permette di usare la posizione', 'non permette' in b['statD'] and b['stat'] == 'error', b['statD'])
    page.context.close()
    page = make(browser, terrain=ON, noapi=True)
    run(page, 6)
    b = badge(page)
    check('telefono senza posizione: «Niente GPS» e lo stato dice che non è offerta', b['k'] == 'nopos' and 'non offre la posizione' in b['statD'] and fetches(page) == [], (b['k'], b['statD']))
    page.context.close()
    page = make(browser, terrain=ON)
    page.evaluate('__geo.pos.acc = 80')
    run(page, 12)
    b = badge(page)
    check('GPS debole (80 m di incertezza): «Niente GPS», nessuna richiesta, lo stato dice «troppo debole»', b['k'] == 'nopos' and 'troppo debole' in b['statD'] and fetches(page) == [], (b['k'], b['statD']))
    page.evaluate('__geo.pos.acc = 30'); run(page, 6)
    check('GPS a 30 m di incertezza: va ancora bene, la richiesta parte', len(fetches(page)) == 1 and badge(page)['k'] == 'terrain', (len(fetches(page)), badge(page)['k']))
    page.evaluate('__geo.pos.acc = 31'); move(page, 0.001); run(page, 20)
    check('GPS a 31 m: non va più bene, niente richiesta nuova e «Niente GPS»', len(fetches(page)) == 1 and badge(page)['k'] == 'nopos', (len(fetches(page)), badge(page)['k']))
    page.evaluate('__geo.pos.acc = 5')
    run(page, 12, fix=False)
    b = badge(page)
    check('il GPS smette di mandare posizioni per 12 secondi: «Niente GPS», lo stato dice che non c\'è una posizione recente', b['k'] == 'nopos' and 'recente' in b['statD'], (b['k'], b['statD']))
    run(page, 25)
    check('tornano le posizioni: si riparte (una richiesta nuova per il posto nuovo) e torna il terreno', badge(page)['k'] == 'terrain' and len(fetches(page)) == 2, (badge(page)['k'], len(fetches(page))))
    check('nessun errore in pagina', errs(page) == [], errs(page))
    page.context.close()

# ===================================================================== S8: risposte inattese = «?» e la tolleranza delle impostazioni (anche se non è quella di serie)
def sc_unexpected(browser):
    cases = [('schema', 'La risposta di Mapbox è diversa', 'schema'), ('schema2', 'La risposta di Mapbox è diversa', 'schema'), ('html', 'La risposta di Mapbox è diversa', 'schema'),
             ('vuota', 'non ha strade né aree', 'empty'), ('inutile', 'non dicono niente sul terreno', 'unknown'),
             (401, 'rifiuta il token (401)', 'auth'), (403, 'rifiuta il token (403)', 'auth'), (429, 'Troppe richieste a Mapbox: aspetto un minuto', 'rate'),
             (500, 'errore (500)', 'http'), (404, 'errore (404)', 'http'), (503, 'errore (503)', 'http')]
    for mode, want, why in cases:
        page = make(browser, terrain=ON, settings={'tol': 1.3}); page.mb['mode'] = mode
        simset(page, 0, 0)
        run(page, 8)
        b = badge(page)
        tag = 'risposta «%s»' % mode
        check('%s: icona «?» (Sconosciuto) e tolleranza delle impostazioni ±1,3° (l\'ultima scelta, non quella di serie)' % tag, b['k'] == 'unknown' and b['name'] == 'Sconosciuto' and b['tol'] == '±1,3°' and b['ico'] == ico(page, 'unknown'), b)
        check('%s: anello della bolla = impostazioni (±1,3° → %.1f, non quello di un terreno)' % (tag, ring(1.3, False)), near(ring_r(page), ring(1.3, False)), ring_r(page))
        check('%s: lo stato in Impostazioni lo dice a parole («%s…»)' % (tag, want), want in b['statD'] and b['stat'] == 'error' and b['statT'] == 'Terreno non riconosciuto', (b['statT'], b['statD']))
        check('%s: una sola richiesta, nessun errore nella pagina' % tag, len(fetches(page)) == 1 and errs(page, net_ok=True) == [], (len(fetches(page)), errs(page, True)))
        if mode in (401, 403):
            run(page, 90)
            check('%s: token rifiutato = non si insiste (nessuna richiesta nuova in 90 secondi)' % tag, len(fetches(page)) == 1, len(fetches(page)))
            go_setup(page); page.mb['mode'] = 'sabbia'; put_token(page, TOKEN2)
            go_level(page); run(page, 20)
            f = fetches(page); b = badge(page)
            check('%s: cambiando il token si riprova (con il token nuovo, ≥ 15 secondi dopo) e arriva il terreno' % tag, len(f) == 2 and 'access_token=' + TOKEN2 in f[1]['url'] and f[1]['t'] - f[0]['t'] >= 15000 and b['k'] == 'terrain' and b['name'] == 'Sabbia', (len(f), b['k']))
        if mode == 429:
            run(page, 100)
            f = fetches(page)
            check('%s: dopo «troppe richieste» la richiesta successiva è almeno un minuto dopo' % tag, len(f) >= 2 and f[1]['t'] - f[0]['t'] >= 60000, spacing(page))
        if mode in (500, 'schema'):
            page.mb['mode'] = 'ghiaia'; run(page, 40)
            b = badge(page)
            check('%s: poi Mapbox risponde bene: torna il terreno (Ghiaia ±0,8°, anello %.1f)' % (tag, ring(0.8, True)), b['k'] == 'terrain' and b['name'] == 'Ghiaia' and near(ring_r(page), ring(0.8, True), 0.12), (b['k'], b['name']))
        page.context.close()
    # l'elemento di una risposta che sembra giusta ma ha un campo fuori posto non fa decidere niente
    page = make(browser, terrain=ON, settings={'tol': 1.3}); page.mb['mode'] = 'schema2'
    run(page, 8)
    check('risposta con un elemento senza «tilequery»: «?», non un terreno inventato', badge(page)['k'] == 'unknown' and badge(page)['tol'] == '±1,3°', badge(page)['k'])
    page.context.close()

# ===================================================================== S9: la tolleranza decide davvero «in piano», in più e in meno
def sc_level(browser):
    page = make(browser, terrain=ON)
    simset(page, 0.9, 0, 2)
    check('prima della risposta vale ±0,7°: a 0,9° di beccheggio non è in piano (arancione, ruote da alzare)', banner(page) == 'lift', banner(page))
    page.mb['mode'] = 'sabbia'; run(page, 10)
    check('Sabbia (±1,2°): lo stesso 0,9° ora è «In piano» (verde) e l\'anello si allarga', banner(page) == 'level' and badge(page)['name'] == 'Sabbia' and near(ring_r(page), ring(1.2, True), 0.12), (banner(page), ring_r(page)))
    page.tap('#terrBtn'); run(page, 2, fix=False, wait=0)
    check('un tocco sull\'icona (auto spento): torna ±0,7° e a 0,9° non è più in piano', banner(page) == 'lift', banner(page))
    page.tap('#terrBtn'); run(page, 20)
    check('un altro tocco: di nuovo Sabbia e di nuovo «In piano»', banner(page) == 'level', banner(page))
    page.mb['mode'] = 'asfalto'; move(page, 0.001); run(page, 24)
    check('Asfalto (±0,5°): a 0,9° non è in piano (anello stretto: %.1f)' % ring(0.5, True), badge(page)['name'] == 'Asfalto' and banner(page) == 'lift' and near(ring_r(page), ring(0.5, True), 0.12), (badge(page)['name'], banner(page), ring_r(page)))
    simset(page, 0.6, 0, 2)
    check('Asfalto: a 0,6° (che con ±0,7° andrebbe bene) NON è in piano: su strada buona si è più severi', banner(page) == 'lift', banner(page))
    page.mb['mode'] = 'roccia'; move(page, 0.001); run(page, 24)
    simset(page, 1.9, 0, 2)
    check('Roccia (±2,0°): anche a 1,9° è «In piano», l\'anello è il più largo (%.1f)' % ring(2, True), badge(page)['name'] == 'Roccia' and banner(page) == 'level' and near(ring_r(page), ring(2, True), 0.12), (badge(page)['name'], banner(page), ring_r(page)))
    page.mb['mode'] = 'schema'; move(page, 0.001); run(page, 24)
    simset(page, 0.6, 0, 2)
    check('risposta inattesa: «?» e vale la tolleranza delle impostazioni (a 0,6° è in piano con ±0,7°)', badge(page)['k'] == 'unknown' and banner(page) == 'level', (badge(page)['k'], banner(page)))
    check('nessun errore in pagina', errs(page) == [], errs(page))
    page.context.close()

# ===================================================================== S10: pagina nascosta, ripristino, copia di sicurezza
def sc_lifecycle(browser):
    page = make(browser, terrain=ON)
    simset(page, 0, 0); page.mb['mode'] = 'terra'
    run(page, 8)
    g0 = geo(page); nf = len(fetches(page))
    check('prima: «Terra o erba», una richiesta, GPS acceso', badge(page)['name'] == 'Terra o erba' and nf == 1 and g0['size'] == 1, (badge(page)['name'], nf, g0))
    page.evaluate("() => { window.__hidden = true; document.dispatchEvent(new Event('visibilitychange')); }")
    run(page, 90)
    check('pagina nascosta per 90 secondi (telefono in tasca): il GPS si ferma, nessuna richiesta', geo(page)['size'] == 0 and geo(page)['clear'] == g0['clear'] + 1 and len(fetches(page)) == nf, (geo(page), len(fetches(page))))
    page.evaluate("() => { window.__hidden = false; document.dispatchEvent(new Event('visibilitychange')); }")
    run(page, 1)
    check('di nuovo visibile: il GPS riparte (una sola volta)', geo(page)['size'] == 1 and geo(page)['watch'] == g0['watch'] + 1, geo(page))
    run(page, 8)
    check('stesso posto: torna «Terra o erba» senza una nuova richiesta (la risposta è ancora in memoria e vale)', badge(page)['name'] == 'Terra o erba' and len(fetches(page)) == nf, (badge(page)['name'], len(fetches(page)) - nf))
    # ripristino delle impostazioni: spento, il token resta
    go_setup(page)
    page.click('#resetBtn'); page.click('#resetBtn'); run(page, 1, fix=False, wait=0)
    # V1.9: le impostazioni di serie riaccendono la sicurezza in viaggio, che ha il suo GPS: resta acceso solo quello (uno)
    check('«Ripristina impostazioni predefinite»: l\'automatico torna spento, l\'icona sparisce, il cursore è libero; il GPS del terreno si ferma (quello della sicurezza in viaggio e dell’inclinometro resta acceso, ma non entra nei conti)', not page.is_checked('#fAutoTol') and not page.is_disabled('#fTol') and badge(page)['hidden'] and geo(page)['size'] == 0 and page.is_checked('#fDrive'), (page.is_checked('#fAutoTol'), geo(page)))
    check('dopo il ripristino: il token resta (è del telefono, non un\'impostazione) e l\'avviso già letto resta', terr_saved(page) == {'on': False, 'btn': False, 'ok': True, 'token': TOKEN}, terr_saved(page))
    # copia di sicurezza
    page.evaluate("document.querySelector('#bkOut').closest('details').open = true") if page.evaluate("!!document.querySelector('#bkOut').closest('details')") else None
    tab(page, 'setup'); page.evaluate("(() => { const d = document.querySelector('#bkOut').closest('details'); if (d) d.open = true; })()"); run(page, 1, fix=False, wait=0)
    bk = page.input_value('#bkOut')
    check('la copia di sicurezza NON contiene il token né niente del terreno', TOKEN not in bk and 'terrain' not in bk.lower() and 'mapbox' not in bk.lower() and 'token' not in bk.lower(), bk[:200])
    page.close()

def sc_backup_restore(browser):
    page = make(browser, terrain=ON)
    run(page, 1, fix=False, wait=0)
    tab(page, 'setup'); page.evaluate("(() => { const d = document.querySelector('#bkIn').closest('details'); if (d) d.open = true; })()")
    bk = json.dumps({'app': 'camper-in-piano', 'v': 2, 'dv': 2, 'settings': {'tol': 1.1, 'step': 3}, 'planes': [], 'ext': {}, 'terrain': {'on': False, 'btn': False, 'ok': True, 'token': TOKEN2}})
    page.fill('#bkIn', bk); page.click('#bkImport'); run(page, 1, fix=False, wait=0)
    check('una copia di sicurezza ripristinata cambia le impostazioni (tolleranza 1,1°)', settings(page).get('tol') == 1.1, settings(page))
    check('...ma non tocca il terreno: resta acceso con il SUO token (anche se la copia ne portava un altro)', terr_saved(page) == ON, terr_saved(page))
    page.context.close()

# ===================================================================== S11: italiano e inglese
def sc_lang(browser):
    for lang in ('en', 'it'):
        page = make(browser, terrain=ON, settings={'lang': lang})
        simset(page, 0, 0)
        L = NAME[lang]
        check('%s: prima della risposta l\'icona dice «%s»' % (lang, L['wait']), badge(page)['name'] == L['wait'], badge(page)['name'])
        for tid in IDS:
            page.mb['mode'] = tid; move(page, 0.001); run(page, 24)
            b = badge(page)
            check('%s: %s → «%s» e tolleranza ±%s°' % (lang, tid, L[tid], f1(TOL[tid], lang)), b['name'] == L[tid] and b['tol'] == '±' + f1(TOL[tid], lang) + '°', (b['name'], b['tol']))
        b = badge(page)
        check('%s: l\'aria-label è nella lingua dell\'app' % lang, ('Tap to turn off' if lang == 'en' else 'Tocca per spegnere') in b['label'] and ('tolerance' if lang == 'en' else 'tolleranza') in b['label'], b['label'])
        page.mb['mode'] = 'schema'; move(page, 0.001); run(page, 24)
        b = badge(page)
        check('%s: risposta inattesa → «%s», lo stato lo dice nella lingua' % (lang, L['unknown']), b['name'] == L['unknown'] and ('different from the expected one' if lang == 'en' else 'diversa da quella attesa') in b['statD'], (b['name'], b['statD']))
        # cambiando lingua con l'app aperta cambia tutto subito
        other = 'it' if lang == 'en' else 'en'
        go_setup(page)
        page.click('#langSeg button[data-lang="%s"]' % other); run(page, 1, fix=False, wait=0)
        b = badge(page)
        check('%s→%s: cambiando lingua l\'icona e lo stato si riscrivono subito' % (lang, other), b['name'] == NAME[other]['unknown'] and ('different from the expected one' if other == 'en' else 'diversa da quella attesa') in b['statD'], (b['name'], b['statD']))
        lab = page.evaluate("[document.querySelector('label.switch:has(#fAutoTol) span:last-child').textContent, document.querySelector('label[for=fMbToken]').textContent, document.querySelector('#mbTest').textContent]")
        want = (['Automatic tolerance (from the ground)', 'Mapbox token', 'Test the token'] if other == 'en' else ['Tolleranza automatica (dal terreno)', 'Token Mapbox', 'Prova il token'])
        check('%s→%s: interruttore, campo e pulsante del token tradotti' % (lang, other), lab == want, lab)
        check('%s→%s: i messaggi del token e le note sui dati sono nella nuova lingua' % (lang, other), ('Map data' if other == 'en' else 'Dati della mappa') in page.text_content('#autoBox') and ('Ground: data' if other == 'en' else 'Terreno: dati') in page.text_content('#terrAttr'), page.text_content('#terrAttr'))
        check('%s: nessun errore in pagina' % lang, errs(page, True) == [], errs(page, True))
        page.context.close()
    # le frasi della domanda in inglese
    page = make(browser, settings={'lang': 'en'}); go_setup(page)
    switch(page).click(); page.wait_for_selector('#dlg:not([hidden])', timeout=4000)
    txt = page.text_content('#dlg')
    check('en: la domanda della prima attivazione è in inglese e dice che cosa si manda', all(s in txt for s in ('Turn on automatic tolerance?', 'Mapbox', 'token', 'coordinates', '15 seconds', 'not saved')) and 'Attiva' not in txt, txt[:160])
    check('en: i pulsanti sono «Cancel» e «Turn on»', page.evaluate("[...document.querySelectorAll('#dlgBtns button')].map(b => b.textContent.trim())") == ['Cancel', 'Turn on'], page.evaluate("[...document.querySelectorAll('#dlgBtns button')].map(b => b.textContent.trim())"))
    dlg_answer(page, 'no'); page.context.close()

# ===================================================================== S12: schermi stretti, temi, orizzontale, contrasto, tocchi
def lum(c):
    def ch(v):
        v /= 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(c[0]) + 0.7152 * ch(c[1]) + 0.0722 * ch(c[2])
def contrast(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)
def rgb(s):
    m = re.findall(r'[\d.]+', s)
    return [float(x) for x in m[:3]]
JOURNEY = IDS[:]     # l'ordine dei terreni nel percorso
def journey(page, visit):
    """Porta la pagina (servizio acceso, con il token) per tutti gli 11 stati dell'icona, con le richieste finte di Mapbox, e chiama visit(chiave) in ognuno:
    prima «In attesa» (nessuna posizione ancora), poi i sei terreni (spostando il camper di ~110 m e lasciando passare 24 secondi), poi «?» (risposta inattesa),
    «Niente GPS» (GPS debole), «Senza rete» e infine «Auto spento» (un tocco sull'icona)."""
    simset(page, 0, 0)
    visit('wait')
    for i, tid in enumerate(IDS):
        page.mb['mode'] = tid
        if i: move(page, 0.001)
        run(page, 24)
        visit(tid)
    page.mb['mode'] = 'schema'; move(page, 0.001); run(page, 24); visit('unknown')
    page.evaluate('__geo.pos.acc = 80'); run(page, 3); visit('nopos'); page.evaluate('__geo.pos.acc = 5'); run(page, 2)
    page.context.set_offline(True); page.wait_for_timeout(120); run(page, 2); visit('offline')
    page.context.set_offline(False); page.wait_for_timeout(120)
    page.tap('#terrBtn'); run(page, 1, fix=False, wait=0); visit('off')

LAYOUT = """() => {
  const b = document.querySelector('#terrBtn'), br = b.getBoundingClientRect(), name = document.querySelector('#terrName'), tol = document.querySelector('#terrTolTxt');
  const fig = document.querySelector('.fig').getBoundingClientRect();
  const hit = [];
  for (const e of document.querySelectorAll('#rig text, #goLandBtn, .fsland')) {
    const r = e.getBoundingClientRect(); if (!r.width || !r.height || !(e.textContent || e.tagName).trim()) continue;
    if (br.left < r.right - 1 && r.left < br.right - 1 && br.top < r.bottom - 1 && r.top < br.bottom - 1) hit.push((e.id || e.getAttribute('class') || e.tagName) + ':' + (e.textContent || '').trim().slice(0, 12));
  }
  const bs = getComputedStyle(b), nm = getComputedStyle(name), tl = getComputedStyle(tol);
  return { k: b.dataset.k, name: name.textContent, sw: document.documentElement.scrollWidth, vw: innerWidth, rect: [br.left, br.top, br.width, br.height], fig: [fig.left, fig.top, fig.right, fig.bottom], hit,
    cut: name.scrollWidth > name.clientWidth + 1 || tol.scrollWidth > tol.clientWidth + 1, nameClip: [name.scrollWidth, name.clientWidth],
    bg: bs.backgroundColor, ink: nm.color, ink2: tl.color, border: bs.borderTopColor, bw: bs.borderTopWidth }; }"""
def sc_layout(browser):
    for scheme in ('dark', 'light'):
        for w, h in ((320, 640), (360, 740), (412, 915)):
            for lang in ('it', 'en'):
                page = make(browser, w, h, scheme, terrain=ON, settings={'lang': lang})
                R = {'bad': [], 'cuts': [], 'hits': [], 'lows': [], 'small': [], 'names': {}}
                def visit(k):
                    g = page.evaluate(LAYOUT)
                    R['names'][k] = (g['k'], g['name'])
                    if g['sw'] > g['vw']: R['bad'].append((k, 'scorre di lato'))
                    if g['cut']: R['cuts'].append((k, g['name'], g['nameClip']))
                    if g['hit']: R['hits'].append((k, g['hit']))
                    cb, ci2 = contrast(rgb(g['ink']), rgb(g['bg'])), contrast(rgb(g['ink2']), rgb(g['bg']))
                    if cb < 4.5 or ci2 < 4.5: R['lows'].append((k, round(cb, 2), round(ci2, 2)))
                    if g['rect'][3] < 44 or g['rect'][2] < 44: R['small'].append((k, g['rect'][2:]))
                    if not (g['fig'][0] - 1 <= g['rect'][0] and g['rect'][0] + g['rect'][2] <= g['fig'][2] + 1 and g['fig'][1] - 1 <= g['rect'][1] and g['rect'][1] + g['rect'][3] <= g['fig'][3] + 1): R['bad'].append((k, 'fuori dal riquadro', g['rect'], g['fig']))
                    if (w, scheme, lang, k) == (360, 'dark', 'it', 'sabbia'): page.screenshot(path=f'{ROOT}/terrain_360_dark.png')
                    if (w, scheme, lang, k) == (320, 'light', 'en', 'terra'): page.screenshot(path=f'{ROOT}/terrain_320_light_en.png')
                    if (w, scheme, lang, k) == (412, 'dark', 'it', 'unknown'): page.screenshot(path=f'{ROOT}/terrain_unknown.png')
                    if (w, scheme, lang, k) == (412, 'dark', 'it', 'offline'): page.screenshot(path=f'{ROOT}/terrain_offline_dark.png')
                    if (w, scheme, lang, k) == (412, 'light', 'it', 'nopos'): page.screenshot(path=f'{ROOT}/terrain_nopos_light.png')
                journey(page, visit)
                tag = '%dpx %s %s' % (w, scheme, lang)
                want_names = {k: ('terrain' if k in IDS else k, NAME[lang][k]) for k in IDS + KINDS}
                check('%s: il percorso passa davvero per i 11 stati, ognuno con il suo nome (%s)' % (tag, NAME[lang]['sabbia']), {k: tuple(v) for k, v in R['names'].items()} == want_names, {k: v for k, v in R['names'].items() if tuple(v) != want_names.get(k)})
                check('%s: in nessuno stato scorre di lato, e l\'icona sta dentro il riquadro della figura' % tag, R['bad'] == [], R['bad'])
                check('%s: il nome e la tolleranza non vengono tagliati (nessun «…»)' % tag, R['cuts'] == [], R['cuts'])
                check('%s: l\'icona non copre nessuna scritta della figura (ruote, «FRONTE») né il pulsante dell\'orizzontale' % tag, R['hits'] == [], R['hits'])
                check('%s: contrasto del nome e della tolleranza sullo sfondo almeno 4,5:1' % tag, R['lows'] == [], R['lows'])
                check('%s: pulsante alto e largo almeno 44 px' % tag, R['small'] == [], R['small'])
                check('%s: nessun errore in pagina' % tag, errs(page, True) == [], errs(page, True))
                page.context.close()

def sc_settings_layout(browser):
    for scheme in ('dark', 'light'):
        for w, h in ((320, 640), (360, 740), (412, 915)):
            page = make(browser, w, h, scheme, terrain=ON)
            go_setup(page)
            r = page.evaluate("""() => { const q = s => document.querySelector(s), box = e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; };
              return { sw: document.documentElement.scrollWidth, vw: innerWidth, test: box(q('#mbTest')), sw1: box(q('label.switch:has(#fAutoTol)')), tok: box(q('#fMbToken')), autoBox: box(q('#autoBox')),
                out: [...q('#autoBox').querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.right > innerWidth + 1 || r.left < -1); }).map(e => e.tagName + '#' + e.id) }; }""")
            tag = '%dpx %s' % (w, scheme)
            check('%s: Impostazioni con l\'automatico acceso: nessuno scorrimento di lato, niente fuori dallo schermo' % tag, r['sw'] <= r['vw'] and r['out'] == [], (r['sw'], r['vw'], r['out']))
            check('%s: interruttore, campo del token e «Prova il token» alti almeno 44 px' % tag, r['sw1'][3] >= 44 and r['tok'][3] >= 44 and r['test'][3] >= 44, (r['sw1'][3], r['tok'][3], r['test'][3]))
            if (w, scheme) == (360, 'dark'):
                page.screenshot(path=f'{ROOT}/terrain_settings_dark.png', full_page=True)
            if (w, scheme) == (412, 'light'):
                page.screenshot(path=f'{ROOT}/terrain_settings_light.png', full_page=True)
            page.context.close()

LANDGEOM = """() => { const b = document.querySelector('#terrBtn'), r = b.getBoundingClientRect(), s = document.querySelector('#rig').getBoundingClientRect();
  const hit = []; for (const e of document.querySelectorAll('#rig text, .top *, #banner, #notice, .readouts, #ctrlBox, #sigBtns')) { const q = e.getBoundingClientRect(); if (!q.width || !q.height) continue;
    if (r.left < q.right - 1 && q.left < r.right - 1 && r.top < q.bottom - 1 && q.top < r.bottom - 1 && !e.contains(b) && !b.contains(e)) hit.push((e.id || e.className || e.tagName) + ':' + (e.textContent || '').trim().slice(0, 10)); }
  const name = document.querySelector('#terrName');
  return { k: b.dataset.k, vis: !b.hidden && r.width > 0, inside: r.left >= s.left - 1 && r.right <= s.right + 1 && r.top >= s.top - 1 && r.bottom <= s.bottom + 1, hit,
    cut: name.scrollWidth > name.clientWidth + 1, sw: document.documentElement.scrollWidth <= innerWidth, sh: document.documentElement.scrollHeight <= innerHeight, rect: [r.left, r.top, r.width, r.height], rig: [s.left, s.top, s.right, s.bottom] }; }"""
def sc_land(browser):
    for w, h in ((915, 412), (800, 480), (640, 360), (915, 345), (1280, 720)):
        page = make(browser, w, h, 'dark', terrain=ON, settings={'view': 'land'})
        res = {}
        def visit(k):
            res[k] = page.evaluate(LANDGEOM)
            if (w, h, k) == (915, 412, 'sabbia'): page.screenshot(path=f'{ROOT}/terrain_land.png')
            if (w, h, k) == (915, 412, 'offline'): page.screenshot(path=f'{ROOT}/terrain_land_offline.png')
        journey(page, visit)
        tag = 'orizzontale %dx%d' % (w, h)
        check('%s: il percorso passa per i 11 stati e l\'icona si vede in tutti, dentro la figura' % tag, sorted(res) == sorted(IDS + KINDS) and all(x['vis'] and x['inside'] for x in res.values()), [k for k, x in res.items() if not (x['vis'] and x['inside'])] or sorted(res))
        check('%s: non copre né il titolo, né il banner, né le scritte delle ruote, né i comandi' % tag, all(x['hit'] == [] for x in res.values()), [(k, x['hit']) for k, x in res.items() if x['hit']][:3])
        check('%s: nome e tolleranza interi, nessuno scorrimento' % tag, all(not x['cut'] and x['sw'] and x['sh'] for x in res.values()), [k for k, x in res.items() if x['cut'] or not (x['sw'] and x['sh'])])
        check('%s: nessun errore in pagina' % tag, errs(page, True) == [], errs(page, True))
        page.context.close()
    # in orizzontale funziona anche davvero: il servizio gira, e il tocco spegne
    page = make(browser, 915, 412, 'dark', terrain=ON, settings={'view': 'land'})
    page.mb['mode'] = 'dissestato'; simset(page, 0, 0); run(page, 8)
    check('orizzontale: «Dissestato ±1,5°» con il servizio acceso e anello %.1f' % ring(1.5, True), badge(page)['name'] == 'Dissestato' and badge(page)['tol'] == '±1,5°' and near(ring_r(page), ring(1.5, True), 0.12), (badge(page)['name'], ring_r(page)))
    page.click('#terrBtn'); run(page, 1, fix=False, wait=0)
    check('orizzontale: un tocco sull\'icona spegne l\'automatico (l\'icona resta)', badge(page)['k'] == 'off' and not badge(page)['hidden'] and near(ring_r(page), ring(0.7, False)), (badge(page)['k'], ring_r(page)))
    page.context.close()

# ===================================================================== S17: i bip (se attivi) seguono la tolleranza efficace (aggiunta dopo la serie principale, §3.5 del verbale)
# alertsTick(done, err, now, tol): il bip di richiamo (660 Hz) viene ripetuto ogni clamp(220 + (err − tol)·420, 220, 1600) ms, dove err è l'inclinazione
# ancora da togliere e tol la tolleranza che vale ADESSO (quella del terreno, se c'è). La pagina disegna ogni ~96 ms (rAF a 16 ms, soglia 90 ms):
# la distanza vera fra due bip è quindi il primo multiplo di 96 ms oltre il valore della formula (entro 110 ms sopra, mai sotto).
ERR_BEEP = 2.5
# Il codice dell'app sta in una funzione chiusa: `beep` non si può sostituire da fuori. Si sostituisce quello che usa, l'AudioContext: un finto che è
# subito «running» e annota l'istante (dell'orologio finto) e la frequenza di ogni oscillatore che parte. Non si sente niente: si guarda quando l'app chiama.
AUDIOJS = """() => {
  window.__beeps = [];
  window.AudioContext = class {
    constructor() { this.state = 'running'; this.currentTime = 0; this.destination = {}; }
    addEventListener() {}
    resume() { return Promise.resolve(); }
    createGain() { return { gain: { setValueAtTime() {}, exponentialRampToValueAtTime() {} }, connect() {} }; }
    createOscillator() { return { frequency: { value: 0 }, connect() {}, stop() {}, start() { window.__beeps.push([performance.now(), this.frequency.value]); } }; }
  };
  window.dispatchEvent(new Event('pointerdown'));   // «il primo tocco»: l'app crea il suo AudioContext (quello finto)
}"""
def beep_hook(page): page.evaluate(AUDIOJS)
def beep_gap(page, secs=10):
    """Lascia passare `secs` secondi finti con la livella fuori piano e dà la distanza media fra due bip di richiamo (660 Hz) e quanti ne sono stati."""
    page.evaluate('() => { window.__beeps = []; }'); run(page, secs)
    b = [t for t, f in page.evaluate('window.__beeps') if abs(f - 660) < 1]
    gaps = [b[i + 1] - b[i] for i in range(len(b) - 1)]
    return (sum(gaps) / len(gaps) if gaps else None), len(b)
def beep_ok(g, tol): return g is not None and 220 + (ERR_BEEP - tol) * 420 <= g <= 220 + (ERR_BEEP - tol) * 420 + 110
def sc_alerts(browser):
    page = make(browser, settings={'alerts': True}); beep_hook(page); simset(page, ERR_BEEP, 0, 2)
    g, n = beep_gap(page)
    check('servizio spento: i bip hanno il ritmo di sempre, con la tolleranza delle impostazioni (±0,7°: uno ogni %d ms circa)' % (220 + (ERR_BEEP - 0.7) * 420), beep_ok(g, 0.7) and n >= 8, (g, n))
    page.context.close()
    page = make(browser, terrain=ON, settings={'alerts': True}); beep_hook(page); simset(page, ERR_BEEP, 0, 2)
    page.mb['mode'] = 'sabbia'; run(page, 10)
    g, n = beep_gap(page)
    check('Sabbia (±1,2°): i bip seguono il terreno, più ravvicinati che con le impostazioni (uno ogni %d ms circa invece di %d)' % (220 + (ERR_BEEP - 1.2) * 420, 220 + (ERR_BEEP - 0.7) * 420),
          badge(page)['name'] == 'Sabbia' and beep_ok(g, 1.2) and n >= 10, (badge(page)['name'], g, n))
    page.mb['mode'] = 'roccia'; move(page, 0.001); run(page, 24)
    g, n = beep_gap(page)
    check('Roccia (±2,0°): ancora più ravvicinati (uno ogni %d ms circa)' % (220 + (ERR_BEEP - 2.0) * 420), badge(page)['name'] == 'Roccia' and beep_ok(g, 2.0) and n >= 15, (badge(page)['name'], g, n))
    page.tap('#terrBtn'); run(page, 2, fix=False, wait=0)
    g, n = beep_gap(page)
    check('un tocco sull\'icona (auto spento): tornano il ritmo e la tolleranza delle impostazioni (±0,7°)', badge(page)['k'] == 'off' and beep_ok(g, 0.7) and n >= 8, (badge(page)['k'], g, n))
    check('nessun errore in pagina', errs(page) == [], errs(page))
    page.context.close()

# ===================================================================== S18 (V1.7.1): il pulsante INFO accanto a «Token Mapbox» e il suo popup
# Solo la visualizzazione, come chiesto: il pulsante nella riga dell'etichetta, a destra; il popup con le istruzioni (testo, elenco, collegamento); come si chiude.
# Il collegamento NON viene toccato (aprirebbe un sito vero): si controllano indirizzo, scheda nuova e rel.
INFO_TXT = {
    'it': {'btn': 'INFO', 'aria': 'Info: come ottenere il token Mapbox', 'lbl': 'Token Mapbox', 'close': 'Chiudi', 'title': 'Creare l’account Mapbox e ottenere il token',
           'steps': ['Vai alla registrazione: Apri account.mapbox.com/auth/signup/ dal browser.',
                     'Inserisci i dati: Compila username, email e password, poi accetta i termini di servizio. Nota sulla carta di credito: per il piano gratuito standard (Pay-as-you-go con soglia gratuita mensile fino a 100.000 richieste Tilequery), di norma basta confermare l’indirizzo email senza dover inserire metodi di pagamento.',
                     'Conferma l’email: Apri la mail ricevuta da Mapbox e clicca sul link di verifica.',
                     'Copia il token dalla Dashboard: Appena entri su console.mapbox.com (o nella sezione Tokens / Access tokens): Trovi subito il riquadro Default public token con una stringa che inizia con pk.eyJ1.... Clicca sull’icona Copy per copiarlo e inseriscilo nel riquadro di Ciuchino Level! Funziona!']},
    'en': {'btn': 'Info', 'aria': 'Info: how to get the Mapbox token', 'lbl': 'Mapbox token', 'close': 'Close', 'title': 'Create a Mapbox account and get the token',
           'steps': ['Go to sign-up: Open account.mapbox.com/auth/signup/ in your browser.',
                     'Enter your details: Fill in username, email and password, then accept the terms of service. Note on the credit card: for the standard free plan (pay-as-you-go with a free monthly allowance of up to 100,000 Tilequery requests), you usually only need to confirm your email address, without having to enter any payment method.',
                     'Confirm your email: Open the email you received from Mapbox and click the verification link.',
                     'Copy the token from the Dashboard: As soon as you sign in at console.mapbox.com (or in the Tokens / Access tokens section): You will see the Default public token box right away, with a string that starts with pk.eyJ1.... Click the Copy icon to copy it and paste it into the Donkey Level box. It works!']},
}
INFO_GEOM = r"""() => {
  const q = s => document.querySelector(s), r = e => { const b = e.getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom]; };
  const lbl = q('label[for=fMbToken]'), btn = q('#mbInfo'), inp = q('#fMbToken'), bs = getComputedStyle(btn);
  let e = btn, bg = 'rgba(0, 0, 0, 0)';
  while (e) { bg = getComputedStyle(e).backgroundColor; if (bg && !/rgba\(0, 0, 0, 0\)|transparent/.test(bg)) break; e = e.parentElement; }
  return { sw: document.documentElement.scrollWidth, vw: innerWidth, lbl: r(lbl), btn: r(btn), inp: r(inp), lblCut: lbl.scrollWidth > lbl.clientWidth + 1,
    text: btn.textContent.trim(), shown: btn.innerText.trim(), aria: btn.getAttribute('aria-label'), type: btn.type, svg: !!btn.querySelector('svg[aria-hidden=true]'),
    lblText: lbl.textContent.trim(), vis: !btn.hidden && btn.offsetWidth > 0, ink: bs.color, bg }; }"""
INFO_POP = r"""() => {
  const q = s => document.querySelector(s), R = e => { if (!e) return null; const b = e.getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom]; };
  const card = q('.dlgcard'), rich = q('#dlgRich'), txt = q('#dlgText'), btn = q('#dlgBtns button'), cs = e => getComputedStyle(e);
  const norm = s => s.split(/\s+/).filter(Boolean).join(' ');
  const lis = [...rich.querySelectorAll(':scope > ol > li')], links = [...rich.querySelectorAll('a')];
  return { open: !q('#dlg').hidden, cls: card.className, role: card.getAttribute('role'), desc: card.getAttribute('aria-describedby'), inert: q('#app').inert,
    title: q('#dlgTitle').textContent, txtHidden: txt.hidden && cs(txt).display === 'none', richHidden: rich.hidden,
    steps: lis.map(l => norm(l.innerText)), nUl: rich.querySelectorAll('ul > li').length, nNota: rich.querySelectorAll('.nota').length,
    links: links.map(a => ({ href: a.getAttribute('href'), target: a.target, rel: a.rel, text: a.textContent })),
    card: R(card), rich: R(rich), btn: R(btn), btnText: btn.textContent.trim(), vw: innerWidth, vh: innerHeight,
    sw: rich.scrollWidth, cw: rich.clientWidth, cardSw: card.scrollWidth, cardCw: card.clientWidth, cardSh: card.scrollHeight, cardCh: card.clientHeight, pageSw: document.documentElement.scrollWidth,
    linkBad: (() => { const bad = []; if (!links[0]) return bad; const tw = document.createTreeWalker(links[0], NodeFilter.SHOW_TEXT); let top = null, prev = '', n;
      while ((n = tw.nextNode())) for (let i = 0; i < n.length; i++) { const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + 1); const b = r.getBoundingClientRect();
        if (top !== null && b.top > top + 3 && prev !== '/') bad.push(prev + '|' + n.data[i]); top = b.top; prev = n.data[i]; } return bad; })(),
    linkLines: links[0] ? new Set([...links[0].getClientRects()].map(q => Math.round(q.top))).size : 0,
    liInk: lis[0] ? cs(lis[0]).color : '', bInk: lis[0] ? cs(lis[0].querySelector('b')).color : '', aInk: links[0] ? cs(links[0]).color : '', panel: cs(card).backgroundColor, fs: lis[0] ? cs(lis[0]).fontSize : '' }; }"""
INFO_SCROLL = r"""() => { const rich = document.querySelector('#dlgRich'), first = rich.querySelector('ol > li'), last = rich.querySelector('ol > li:last-child > ul > li:last-child');
  const inside = e => { const a = e.getBoundingClientRect(), b = rich.getBoundingClientRect(); return a.top >= b.top - 1 && a.bottom <= b.bottom + 1; };
  rich.scrollTop = 0; const topOk = inside(first); rich.scrollTop = rich.scrollHeight; const botOk = inside(last); const over = rich.scrollHeight > rich.clientHeight + 1; rich.scrollTop = 0;
  return { topOk, botOk, over, sh: rich.scrollHeight, ch: rich.clientHeight }; }"""
INFO_FOCUS = r"""() => { const a = document.activeElement; return a.tagName + ':' + (a.closest('#dlgRich') ? 'rich' : a.closest('#dlgBtns') ? 'btns' : (a.id || 'altro')); }"""
INFO_AFTER = r"""() => ({ hidden: document.querySelector('#dlg').hidden, focus: document.activeElement.id, inert: document.querySelector('#app').inert, empty: document.querySelector('#dlgRich').childNodes.length === 0 })"""
INFO_DLG = r"""() => { const q = s => document.querySelector(s), card = q('.dlgcard'); return { title: q('#dlgTitle').textContent, text: q('#dlgText').textContent.length,
  txtShown: !q('#dlgText').hidden && getComputedStyle(q('#dlgText')).display !== 'none', richHidden: q('#dlgRich').hidden, richEmpty: q('#dlgRich').childNodes.length === 0,
  rich: card.classList.contains('rich'), desc: card.getAttribute('aria-describedby'), btns: [...document.querySelectorAll('#dlgBtns button')].map(b => b.textContent.trim()) }; }"""
def chk(name, cond, why=''): check(name, cond, '' if cond else why)

def info_row(page, tag, lang):
    """La riga «Token Mapbox · INFO» nelle Impostazioni."""
    T = INFO_TXT[lang]
    g = page.evaluate(INFO_GEOM); lb, bt, ip = g['lbl'], g['btn'], g['inp']
    chk('%s: INFO c\'è accanto a «%s», è un vero pulsante (type=button) col nome per i lettori di schermo nella lingua, l\'icona è solo un disegno' % (tag, T['lbl']),
        g['vis'] and g['text'] == T['btn'] and g['shown'].upper() == 'INFO' and g['type'] == 'button' and g['aria'] == T['aria'] and g['svg'] and g['lblText'] == T['lbl'], g)
    chk('%s: sta a destra dell\'etichetta, sulla sua riga, con il bordo destro del campo, e sopra il campo senza toccarlo' % tag,
        bt[1] < lb[3] and lb[1] < bt[3] and bt[0] >= lb[2] and abs(bt[2] - ip[2]) <= 1.5 and bt[3] <= ip[1] + 1, (lb, bt, ip))
    chk('%s: alto e largo almeno 44 px (%.0f × %.0f)' % (tag, bt[2] - bt[0], bt[3] - bt[1]), bt[2] - bt[0] >= 44 and bt[3] - bt[1] >= 44, bt)
    chk('%s: nessuno scorrimento di lato, etichetta intera, pulsante dentro lo schermo' % tag, g['sw'] <= g['vw'] and not g['lblCut'] and bt[0] >= 0 and bt[2] <= g['vw'] + 0.5, (g['sw'], g['vw'], g['lblCut'], bt))
    c = contrast(rgb(g['ink']), rgb(g['bg']))
    chk('%s: contrasto del testo di INFO sullo sfondo %.1f:1 (almeno 4,5)' % (tag, c), c >= 4.5, (g['ink'], g['bg']))

def info_popup(page, tag, lang):
    """Tocca INFO e controlla il popup aperto (lo lascia aperto)."""
    T = INFO_TXT[lang]
    page.tap('#mbInfo'); page.wait_for_selector('#dlg:not([hidden])', timeout=4000); page.wait_for_timeout(300)
    p = page.evaluate(INFO_POP)
    chk('%s: toccando INFO si apre il popup «%s» (role=dialog, descritto dal corpo), il resto della pagina resta fermo, il testo semplice è nascosto' % (tag, T['title']),
        p['open'] and p['title'] == T['title'] and p['role'] == 'dialog' and p['desc'] == 'dlgRich' and 'rich' in p['cls'].split() and p['inert'] is True and p['txtHidden'] and not p['richHidden'], p)
    chk('%s: le istruzioni sono quelle, parola per parola: 4 passi, la nota sulla carta di credito dentro il 2°, due punti dentro il 4°' % tag,
        p['steps'] == T['steps'] and p['nUl'] == 2 and p['nNota'] == 1, [(a, b) for a, b in zip(p['steps'], T['steps']) if a != b] or (len(p['steps']), p['nUl'], p['nNota']))
    L = p['links']
    chk('%s: un solo collegamento, a https://account.mapbox.com/auth/signup/, in un\'altra scheda e senza passare l\'indirizzo della pagina (noopener noreferrer)' % tag,
        len(L) == 1 and L[0]['href'] == 'https://account.mapbox.com/auth/signup/' and L[0]['target'] == '_blank' and {'noopener', 'noreferrer'} <= set(L[0]['rel'].split()) and L[0]['text'] == 'account.mapbox.com/auth/signup/', L)
    chk('%s: se il collegamento va a capo (%d righe), lo fa solo dopo una barra, mai in mezzo a una parola' % (tag, p['linkLines']), p['linkBad'] == [], p['linkBad'])
    c, b = p['card'], p['btn']
    chk('%s: la finestra sta tutta dentro lo schermo (%.0f × %.0f px su %d × %d)' % (tag, c[2] - c[0], c[3] - c[1], p['vw'], p['vh']), c[0] >= -0.5 and c[1] >= -0.5 and c[2] <= p['vw'] + 0.5 and c[3] <= p['vh'] + 0.5, (c, p['vw'], p['vh']))
    chk('%s: «%s» si vede dentro la finestra, alto almeno 44 px' % (tag, T['close']), p['btnText'] == T['close'] and b[3] - b[1] >= 44 and b[1] >= c[1] and b[3] <= c[3] + 0.5 and b[3] <= p['vh'] + 0.5, (p['btnText'], b, c))
    chk('%s: nessuno scorrimento di lato (pagina, finestra, corpo) e la finestra non taglia niente: scorre solo il corpo' % tag, p['pageSw'] <= p['vw'] and p['sw'] <= p['cw'] + 1 and p['cardSw'] <= p['cardCw'] + 1 and p['cardSh'] <= p['cardCh'] + 1, (p['pageSw'], p['vw'], p['sw'], p['cw'], p['cardSh'], p['cardCh']))
    s = page.evaluate(INFO_SCROLL)
    chk('%s: si legge tutto: in cima il primo passo, in fondo l\'ultimo punto (%s)' % (tag, 'scorrendo il corpo: %d px in %d' % (s['sh'], s['ch']) if s['over'] else 'sta tutto senza scorrere'), s['topOk'] and s['botOk'], s)
    cp = [contrast(rgb(p[k]), rgb(p['panel'])) for k in ('liInk', 'bInk', 'aInk')]
    chk('%s: contrasto di testo, grassetti e collegamento sullo sfondo del popup almeno 4,5:1 (%s) e testo da 16 px' % (tag, ' · '.join('%.1f' % x for x in cp)), min(cp) >= 4.5 and p['fs'] == '16px', (cp, p['fs']))
    return p

def drag(page, x, y0, y1, steps=14):
    """Trascina un dito da (x, y0) a (x, y1) con eventi di tocco veri (touchStart, touchMove, touchEnd). Il gesto «sintetico» di Chrome (Input.synthesizeScrollGesture)
    in questo ambiente non muove nemmeno la pagina, quindi non si usa: prima di fidarsi del dito sul popup si controlla che lo stesso trascinamento muova la pagina."""
    cdp = page.context.new_cdp_session(page)
    cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y0, 'id': 1}]})
    for i in range(1, steps + 1):
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x, 'y': y0 + (y1 - y0) * i / steps, 'id': 1}]})
        page.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    page.wait_for_timeout(250)
    cdp.detach()
def swipe_control(page, tag, w, h):
    """Controllo del controllo: lo stesso trascinamento, sulle Impostazioni, deve far scorrere la pagina (altrimenti la prova sul popup non vale niente)."""
    s0 = page.evaluate('document.scrollingElement.scrollTop')
    drag(page, w / 2, h / 2 + 100, h / 2 - 100)
    s1 = page.evaluate('document.scrollingElement.scrollTop')
    chk('%s: (controllo della prova) lo stesso trascinamento fa scorrere la pagina delle Impostazioni (da %.0f a %.0f px)' % (tag, s0, s1), s1 > s0 + 20, (s0, s1))
    page.evaluate("document.querySelector('.lblrow').scrollIntoView({ block: 'center' })"); page.wait_for_timeout(200)

def info_behavior(page, tag, lang, swipe=False):
    """Con il popup aperto: tastiera, dito, i tre modi di chiuderlo, il fuoco che torna su INFO."""
    T = INFO_TXT[lang]
    f = []
    f.append(page.evaluate(INFO_FOCUS)); page.keyboard.press('Tab'); f.append(page.evaluate(INFO_FOCUS)); page.keyboard.press('Tab'); f.append(page.evaluate(INFO_FOCUS)); page.keyboard.press('Shift+Tab'); f.append(page.evaluate(INFO_FOCUS))
    chk('%s: la tastiera resta nel popup: il fuoco parte su «%s», Tab va al collegamento e poi torna, Maiusc+Tab torna indietro' % (tag, T['close']), f == ['BUTTON:btns', 'A:rich', 'BUTTON:btns', 'A:rich'], f)
    if swipe:
        sc = page.evaluate("() => { const r = document.querySelector('#dlgRich'), b = r.getBoundingClientRect(); return { x: (b.left + b.right) / 2, y: (b.top + b.bottom) / 2, h: b.bottom - b.top, over: r.scrollHeight > r.clientHeight + 1, top: r.scrollTop }; }")
        if sc['over']:
            half = min(75, sc['h'] / 2 - 12)           # il dito resta dentro il corpo del popup anche quando è basso (schermo orizzontale)
            drag(page, sc['x'], sc['y'] + half, sc['y'] - half)
            after = page.evaluate("document.querySelector('#dlgRich').scrollTop")
            chk('%s: con un dito il corpo del popup scorre (da %.0f a %.0f px)' % (tag, sc['top'], after), after > sc['top'] + 20, (sc, after))
        else:
            check('%s: (il corpo sta tutto senza scorrere: niente da far scorrere con il dito)' % tag, True)
    page.tap('#dlgBtns button'); page.wait_for_timeout(400)
    a = page.evaluate(INFO_AFTER)
    chk('%s: «%s» chiude; il fuoco torna su INFO, la pagina riprende a rispondere, il corpo è svuotato' % (tag, T['close']), a['hidden'] and a['focus'] == 'mbInfo' and a['inert'] is False and a['empty'], a)
    page.tap('#mbInfo'); page.wait_for_selector('#dlg:not([hidden])', timeout=4000); page.wait_for_timeout(200)
    page.keyboard.press('Escape'); page.wait_for_timeout(300)
    a = page.evaluate(INFO_AFTER)
    chk('%s: Esc chiude (fuoco su INFO)' % tag, a['hidden'] and a['focus'] == 'mbInfo' and a['inert'] is False and a['empty'], a)
    page.tap('#mbInfo'); page.wait_for_selector('#dlg:not([hidden])', timeout=4000); run(page, 1, fix=False, wait=0)
    page.touchscreen.tap(3, 3); page.wait_for_timeout(300)
    a = page.evaluate(INFO_AFTER)
    chk('%s: un tocco fuori dalla finestra chiude (fuoco su INFO)' % tag, a['hidden'] and a['focus'] == 'mbInfo' and a['inert'] is False and a['empty'], a)

def sc_info(browser):
    BEH = {(360, 'dark', 'it'): False, (320, 'light', 'en'): True}         # dove si provano anche tastiera, dito e le chiusure
    SHOT = {(360, 'dark', 'it'): 'info_360_dark_it', (320, 'light', 'en'): 'info_320_light_en', (412, 'light', 'it'): 'info_412_light_it', (412, 'dark', 'en'): 'info_412_dark_en'}
    for scheme in ('dark', 'light'):
        for w, h in ((320, 640), (360, 740), (412, 915)):
            for lang in ('it', 'en'):
                page = make(browser, w, h, scheme, terrain=ON, settings={'lang': lang})
                tag = '%dpx %s %s' % (w, scheme, lang)
                go_setup(page)
                page.evaluate("document.querySelector('.lblrow').scrollIntoView({ block: 'center' })"); page.wait_for_timeout(200)
                info_row(page, tag, lang)
                key = (w, scheme, lang)
                if BEH.get(key): swipe_control(page, tag, w, h)
                if key in SHOT: page.screenshot(path=f'{ROOT}/{SHOT[key]}_riga.png')
                ls0 = page.evaluate("(k) => localStorage.getItem(k)", LS)
                info_popup(page, tag, lang)
                if key in SHOT: page.screenshot(path=f'{ROOT}/{SHOT[key]}_popup.png')
                if key in BEH: info_behavior(page, tag, lang, swipe=BEH[key])
                else:
                    page.tap('#dlgBtns button'); page.wait_for_timeout(300)
                chk('%s: aprire e chiudere il popup non scrive niente nel telefono, non chiama Mapbox e non dà errori in pagina' % tag,
                    page.evaluate("(k) => localStorage.getItem(k)", LS) == ls0 and page.mb['n'] == 0 and fetches(page) == [] and errs(page, True) == [], (page.mb['n'], fetches(page), errs(page, True)))
                page.context.close()
    # telefono orizzontale (schermo basso): il corpo deve scorrere e «Chiudi» restare in vista
    for scheme, lang, (w, h) in (('dark', 'it', (640, 360)), ('light', 'en', (915, 345))):
        page = make(browser, w, h, scheme, terrain=ON, settings={'lang': lang})
        tag = 'orizzontale %dx%d %s %s' % (w, h, scheme, lang)
        go_setup(page)
        page.evaluate("document.querySelector('.lblrow').scrollIntoView({ block: 'center' })"); page.wait_for_timeout(200)
        info_row(page, tag, lang)
        swipe_control(page, tag, w, h)
        info_popup(page, tag, lang)
        if w == 640: page.screenshot(path=f'{ROOT}/info_orizzontale_popup.png')
        info_behavior(page, tag, lang, swipe=True)
        chk('%s: nessun errore in pagina' % tag, errs(page, True) == [], errs(page, True))
        page.context.close()
    # dopo il popup le altre domande sono come prima: attivo (domanda 1, normale), INFO, chiudo, spengo, cambio la tolleranza (domanda 2, normale)
    page = make(browser); go_setup(page)
    switch(page).click(); page.wait_for_selector('#dlg:not([hidden])', timeout=4000)
    d1 = page.evaluate(INFO_DLG)
    chk('prima del popup la domanda dell\'attivazione è la solita: testo semplice visibile, nessun elenco, descritta dal testo', d1['title'] == 'Attivare la tolleranza automatica?' and d1['text'] > 100 and d1['txtShown'] and d1['richHidden'] and d1['richEmpty'] and not d1['rich'] and d1['desc'] == 'dlgText', d1)
    dlg_answer(page, 'yes')
    page.tap('#mbInfo'); page.wait_for_selector('#dlg:not([hidden])', timeout=4000); page.wait_for_timeout(200)
    check('(il popup INFO si apre anche qui, dopo l\'attivazione)', page.evaluate(INFO_DLG)['rich'] is True)
    page.tap('#dlgBtns button'); page.wait_for_timeout(400)
    switch(page).click(); run(page, 1, fix=False, wait=0)                      # spento: il riquadro del token si chiude
    page.evaluate("() => { const e = document.querySelector('#fTol'); e.value = '1.2'; e.dispatchEvent(new Event('input')); e.dispatchEvent(new Event('change')); }")
    run(page, 1, fix=False, wait=0); page.wait_for_selector('#dlg:not([hidden])', timeout=4000)
    d2 = page.evaluate(INFO_DLG)
    chk('dopo il popup INFO la domanda «Salvare la nuova tolleranza?» è quella di prima: testo semplice visibile, nessun elenco, descritta dal testo, due pulsanti', d2['title'] == 'Salvare la nuova tolleranza?' and d2['text'] > 20 and d2['txtShown'] and d2['richHidden'] and d2['richEmpty'] and not d2['rich'] and d2['desc'] == 'dlgText' and d2['btns'] == ['Non salvare', 'Salva'], d2)
    dlg_answer(page, 'no')
    chk('nessun errore in pagina (domande)', errs(page, True) == [], errs(page, True))
    page.context.close()

SCENARIOS = [('default', sc_default), ('enable', sc_enable), ('terrains', sc_terrains), ('tap', sc_badge_tap), ('toggle_gap', sc_toggle_gap), ('moving', sc_moving), ('network', sc_network), ('gps', sc_gps),
             ('unexpected', sc_unexpected), ('level', sc_level), ('lifecycle', sc_lifecycle), ('backup', sc_backup_restore), ('lang', sc_lang), ('layout', sc_layout),
             ('settings_layout', sc_settings_layout), ('land', sc_land), ('alerts', sc_alerts), ('info', sc_info)]
want = [a for a in sys.argv[1:] if not a.startswith('-')]
with sync_playwright() as p:
    browser = p.chromium.launch(**LAUNCH, args=['--no-sandbox'])
    for name, fn in SCENARIOS:
        if want and name not in want: continue
        print('--- ' + name)
        fn(browser)
    browser.close()
check.done()
