import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import subprocess, time, json, os
from playwright.sync_api import sync_playwright

SP = UI_OUT
PORT = 8766
DIR = REL_DIR
URL = f'http://localhost:{PORT}/'
fails = []
def check(name, cond, extra=''):
    print(('OK   ' if cond else 'FAIL ') + name + (('  ' + str(extra).replace('\n', ' ⏎ ')) if extra != '' else ''))
    if not cond: fails.append(name)

srv = subprocess.Popen(['python3', '-m', 'http.server', str(PORT), '--bind', '127.0.0.1', '--directory', DIR], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
REAL_MANIFEST = json.load(open(DIR + '/manifest.webmanifest'))

STANDALONE_JS = """(() => {
  const orig = window.matchMedia.bind(window);
  window.matchMedia = q => /display-mode:\\s*standalone/.test(q)
    ? { matches: true, media: q, onchange: null, addEventListener() {}, removeEventListener() {}, addListener() {}, removeListener() {}, dispatchEvent() { return false; } }
    : orig(q);
})();"""

def make_page(browser, w=412, h=915, scheme='light', init=None, sw=True):
    # sw=False: i service worker sono bloccati, così le risposte finte di page.route arrivano davvero alla pagina
    ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT', color_scheme=scheme, service_workers='allow' if sw else 'block')
    ctx.add_init_script(theme_script(scheme))
    if init: ctx.add_init_script(init)
    page = ctx.new_page()
    page.errs = []; page.heads = []
    page.on('pageerror', lambda e: page.errs.append(str(e)))
    page.on('request', lambda r: page.heads.append(r.url) if r.method == 'HEAD' else None)
    return ctx, page

def txt(page, sel): return (page.text_content(sel) or '').strip()
def open_setup(page, url=URL):
    page.goto(url)
    page.click('.tabbar button[data-tab="setup"]')
def wait_done(page, timeout=20000):
    page.wait_for_function("(() => { const t = document.querySelector('#appChecks').textContent.trim(); return t !== 'Nessun controllo ancora.' && t !== 'Controllo in corso…'; })()", timeout=timeout)
def open_det(page): page.evaluate("document.querySelector('#appDet').open = true")
def state(page): return page.get_attribute('#appStat', 'data-state')
def fire_prompt(page, outcome='accepted', mode='normal'):
    return page.evaluate("""([outcome, mode]) => {
      const e = new Event('beforeinstallprompt', { cancelable: true });
      window.__n = 0;
      const choice = { outcome, platform: 'web' };
      e.userChoice = Promise.resolve(choice);
      if (mode === 'normal') e.prompt = () => { window.__n++; return Promise.resolve(choice); };
      else if (mode === 'void') e.prompt = () => { window.__n++; };
      else if (mode === 'reject') e.prompt = () => { window.__n++; return Promise.reject(new Error('no')); };
      window.dispatchEvent(e);
      return e.defaultPrevented;
    }""", [outcome, mode])

def route_status(page, pattern, status):
    page.route(pattern, lambda r: r.fulfill(status=status, body='non trovato', content_type='text/plain'))

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(**LAUNCH, args=['--no-sandbox', '--no-proxy-server'])

        # ---------- 1. Tutto a posto ----------
        print('\n== 1. pacchetto completo')
        ctx, page = make_page(browser)
        open_setup(page)
        check('subito dopo l’apertura: «Controllo in corso…» e stato neutro', txt(page, '#appTitle') == 'Controllo in corso…' and state(page) == 'idle')
        check('il pannello sta in Impostazioni, sotto «Visualizzazione», prima di «Il tuo camper»', page.evaluate("""() => { const ids = [...document.querySelectorAll('#tab-setup > .panel')].map(e => e.querySelector('h2') ? e.querySelector('h2').textContent : ''); const a = ids.indexOf('Visualizzazione'), b = ids.indexOf('Installa come app'), c = ids.indexOf('Il tuo camper'); return a >= 0 && b === a + 1 && c === b + 1; }"""))
        wait_done(page)
        title, detail, checks = txt(page, '#appTitle'), txt(page, '#appDetail'), txt(page, '#appChecks')
        print('     ', title, '|', detail); print('      ' + checks.replace('\n', '\n      '))
        check('titolo «Controlli superati», stato neutro', title == 'Controlli superati' and state(page) == 'idle', (title, state(page)))
        check('spiega dove toccare: menu ⋮, «Installa app»', '⋮' in detail and 'Installa app' in detail and 'dall’icona' in detail, detail)
        for line in ['✓ Indirizzo sicuro (https)', '✓ Manifest letto: «Donkey Level»', '✓ Icone raggiungibili (4 su 4)', '✓ Pagina iniziale raggiungibile', '✓ Funzionamento senza rete attivo']:
            check('dettaglio: ' + line, line in checks.split('\n'), checks)
        check('nessuna riga con ✗ né avvisi', '✗' not in checks and '·' not in checks, checks)
        check('pulsante «Installa l’app» nascosto (nessun avviso dal telefono)', not page.is_visible('#appInstall'))
        check('spiegazione sulla scorciatoia visibile', page.is_visible('#appHint') and 'scorciatoia' in txt(page, '#appHint'))
        check('«Ricontrolla» attivo a controllo finito', page.is_enabled('#appRecheck'))
        check('controlli fatti con richieste HEAD alle icone e alla pagina', len([h for h in page.heads if h.endswith('.png')]) == 4 and any(h.endswith('/') for h in page.heads), page.heads)
        check('versione 1.10 nel piè di pagina', 'versione 1.10' in page.text_content('#tab-setup'))
        check('nessuna eccezione in pagina', not page.errs, page.errs)

        # ---------- 2. L’avviso del telefono e il pulsante ----------
        print('\n== 2. avviso di installazione (beforeinstallprompt)')
        prevented = fire_prompt(page)
        check('l’avviso viene trattenuto (niente banner del browser)', prevented is True)
        check('titolo «Pronta da installare», stato verde', txt(page, '#appTitle') == 'Pronta da installare' and state(page) == 'live', (txt(page, '#appTitle'), state(page)))
        check('pulsante «Installa l’app» visibile', page.is_visible('#appInstall') and txt(page, '#appInstall') == 'Installa l’app')
        page.click('#appInstall')
        page.wait_for_function("document.querySelector('#appMsg').textContent !== ''", timeout=3000)
        check('il tocco chiama prompt() una volta sola', page.evaluate('window.__n') == 1)
        check('messaggio: installazione avviata', txt(page, '#appMsg').startswith('Installazione avviata'), txt(page, '#appMsg'))
        check('dopo l’uso l’avviso non c’è più: pulsante nascosto', not page.is_visible('#appInstall') and txt(page, '#appTitle') == 'Controlli superati')
        page.evaluate("window.dispatchEvent(new Event('appinstalled'))")
        check('a installazione finita: «App installata», verde, senza pulsante', txt(page, '#appTitle') == 'App installata' and state(page) == 'live' and not page.is_visible('#appInstall') and txt(page, '#appMsg') == '')
        page.screenshot(path=SP + '/I_after_install.png')
        ctx.close()

        ctx, page = make_page(browser)
        open_setup(page); wait_done(page)
        fire_prompt(page, 'dismissed'); page.click('#appInstall'); page.wait_for_function("document.querySelector('#appMsg').textContent !== ''", timeout=3000)
        check('installazione annullata: messaggio con il menu ⋮', txt(page, '#appMsg').startswith('Installazione annullata') and '⋮' in txt(page, '#appMsg'), txt(page, '#appMsg'))
        fire_prompt(page, 'accepted', 'void'); page.click('#appInstall'); page.wait_for_function("document.querySelector('#appMsg').textContent.startsWith('Installazione avviata')", timeout=3000)
        check('prompt() che non ritorna nulla: si usa userChoice', page.evaluate('window.__n') == 1 and txt(page, '#appMsg').startswith('Installazione avviata'), txt(page, '#appMsg'))
        fire_prompt(page, 'accepted', 'reject'); page.click('#appInstall'); page.wait_for_function("document.querySelector('#appMsg').textContent.startsWith('Il telefono non ha avviato')", timeout=3000)
        check('prompt() che fallisce: messaggio con la strada dal menu', 'Installa app' in txt(page, '#appMsg'), txt(page, '#appMsg'))
        check('nessuna eccezione non gestita', not page.errs, page.errs)
        ctx.close()

        # avviso che arriva a controlli ancora in corso / con problemi: vale l’avviso del telefono
        ctx, page = make_page(browser, sw=False)
        route_status(page, '**/manifest.webmanifest', 404)
        page.goto(URL); page.click('.tabbar button[data-tab="setup"]')
        fire_prompt(page)
        check('avviso arrivato subito: «Pronta da installare» anche a controlli non finiti', txt(page, '#appTitle') == 'Pronta da installare')
        wait_done(page, 20000); page.wait_for_timeout(300)
        check('i controlli finiti con problemi non scavalcano l’avviso del telefono', txt(page, '#appTitle') == 'Pronta da installare' and page.is_visible('#appInstall'), txt(page, '#appTitle'))
        check('…ma i problemi restano scritti nei dettagli', '✗ Manca il file manifest.webmanifest' in txt(page, '#appChecks'), txt(page, '#appChecks'))
        ctx.close()

        # ---------- 3. Cosa manca ----------
        print('\n== 3. file mancanti o sbagliati (come sul tuo GitHub)')
        def scenario(name, setup, expect_title, expect_state, detail_has=(), checks_has=(), detail_not=()):
            ctx, page = make_page(browser, sw=False)
            setup(page)
            open_setup(page); wait_done(page)
            t, d, c = txt(page, '#appTitle'), txt(page, '#appDetail'), txt(page, '#appChecks')
            print(f'     [{name}]', t, '|', d)
            check(f'{name}: titolo «{expect_title}»', t == expect_title, t)
            check(f'{name}: stato {expect_state}', state(page) == expect_state, state(page))
            for s in detail_has: check(f'{name}: il testo dice «{s}»', s in d, d)
            for s in detail_not: check(f'{name}: il testo NON dice «{s}»', s not in d, d)
            for s in checks_has: check(f'{name}: nei dettagli «{s}»', s in c, c)
            check(f'{name}: nessun pulsante di installazione', not page.is_visible('#appInstall'))
            check(f'{name}: nessuna eccezione', not page.errs, page.errs)
            page.screenshot(path=SP + '/I_' + name.split(' ')[0] + '.png')
            ctx.close()

        scenario('manifest-assente', lambda pg: route_status(pg, '**/manifest.webmanifest', 404), 'Qualcosa impedisce l’installazione', 'error',
                 ['Manca il file manifest.webmanifest', 'errore 404', 'nella stessa cartella di index.html'], ['✗ Manca il file manifest.webmanifest', '✓ Indirizzo sicuro (https)'])
        scenario('manifest-illeggibile', lambda pg: pg.route('**/manifest.webmanifest', lambda r: r.fulfill(status=200, body='questo non è json', content_type='application/manifest+json')), 'Qualcosa impedisce l’installazione', 'error',
                 ['non è leggibile'], ['✗ Il file manifest.webmanifest non è leggibile'])
        def display_browser(pg):
            m = dict(REAL_MANIFEST); m['display'] = 'browser'
            pg.route('**/manifest.webmanifest', lambda r: r.fulfill(status=200, body=json.dumps(m), content_type='application/manifest+json'))
        scenario('display-browser', display_browser, 'Qualcosa impedisce l’installazione', 'error', ['«display» deve essere «standalone»'], ['✓ Manifest letto'])
        scenario('icone-assenti', lambda pg: route_status(pg, '**/icon-*.png', 404), 'Qualcosa impedisce l’installazione', 'error',
                 ['Mancano le icone', 'icon-192.png (errore 404)'], ['✗ Mancano le icone'])
        scenario('maschere-assenti', lambda pg: route_status(pg, '**/icon-maskable-*.png', 404), 'Controlli superati', 'idle',
                 [], ['· Icona non trovata: icon-maskable-192.png (errore 404), icon-maskable-512.png (errore 404).', '✓ Manifest letto'])
        scenario('sw-assente', lambda pg: route_status(pg, '**/sw.js', 404), 'Installabile, ma senza rete non si aprirebbe', 'error',
                 ['Manca il file sw.js (errore 404)', 'senza, l’app non si apre quando non c’è rete', 'index.html'], ['✗ Manca il file sw.js', '✓ Manifest letto'])
        def start_missing(pg):
            def h(route):
                if route.request.method == 'HEAD': route.fulfill(status=404, body='no', content_type='text/plain')
                else: route.continue_()
            pg.route(lambda u: u.endswith(f':{PORT}/'), h)
        scenario('pagina-iniziale-assente', start_missing, 'Qualcosa impedisce l’installazione', 'error',
                 ['La pagina iniziale non si trova', 'index.html', 'stessa cartella del manifest'], ['✗ La pagina iniziale non si trova (/, errore 404)'])
        def head_not_allowed(pg):
            def h(route):
                if route.request.method == 'HEAD': route.fulfill(status=405, body='', content_type='text/plain')
                else: route.continue_()
            pg.route('**/icon-*.png', h)
        scenario('head-non-ammesso', head_not_allowed, 'Controlli superati', 'idle', [], ['✓ Icone raggiungibili (4 su 4)'])
        def many(pg):
            route_status(pg, '**/manifest.webmanifest', 404); route_status(pg, '**/sw.js', 404)
        scenario('piu-problemi', many, 'Qualcosa impedisce l’installazione', 'error', ['Gli altri problemi sono nei dettagli.'], ['✗ Manca il file manifest.webmanifest', '✗ Manca il file sw.js'])

        # avviso del telefono con sw.js assente: si può installare, ma il titolo avverte
        ctx, page = make_page(browser, sw=False)
        route_status(page, '**/sw.js', 404)
        open_setup(page); wait_done(page); fire_prompt(page)
        check('avviso del telefono ma sw.js assente: il titolo avverte, arancione', txt(page, '#appTitle') == 'Installabile, ma senza rete non si aprirebbe' and state(page) == 'error', (txt(page, '#appTitle'), state(page)))
        check('…e il pulsante «Installa l’app» resta disponibile', page.is_visible('#appInstall'))
        check('…con il perché e cosa fare', 'Manca il file sw.js' in txt(page, '#appDetail') and 'Ricontrolla' in txt(page, '#appDetail'), txt(page, '#appDetail'))
        ctx.close()

        # ---------- 4. Già nell’app ----------
        print('\n== 4. aperta come app installata (display-mode: standalone)')
        ctx, page = make_page(browser, init=STANDALONE_JS)
        open_setup(page); page.wait_for_timeout(2600)
        check('«Stai usando l’app installata», verde', txt(page, '#appTitle') == 'Stai usando l’app installata' and state(page) == 'live', (txt(page, '#appTitle'), state(page)))
        check('niente spiegazioni né dettagli né pulsante', not page.is_visible('#appHint') and not page.is_visible('#appDet') and not page.is_visible('#appInstall'))
        check('nessun controllo di rete (nessuna richiesta HEAD)', page.heads == [], page.heads)
        fire_prompt(page)
        check('un avviso di installazione arrivato per sbaglio non cambia nulla', txt(page, '#appTitle') == 'Stai usando l’app installata' and not page.is_visible('#appInstall'))
        page.screenshot(path=SP + '/I_standalone.png')
        check('nessuna eccezione', not page.errs, page.errs)
        ctx.close()

        # ---------- 5. Aperta come file ----------
        print('\n== 5. aperta come file (file://)')
        ctx, page = make_page(browser)
        page.goto('file://' + DIR + '/index.html'); page.click('.tabbar button[data-tab="setup"]'); page.wait_for_timeout(2500)
        check('«Aperta come file, non da internet», errore', txt(page, '#appTitle') == 'Aperta come file, non da internet' and state(page) == 'error', (txt(page, '#appTitle'), state(page)))
        check('dice che serve l’indirizzo https', 'https' in txt(page, '#appDetail'), txt(page, '#appDetail'))
        check('«Ricontrolla» spento e dettaglio che spiega', not page.is_enabled('#appRecheck') and 'Da un file' in txt(page, '#appChecks'), txt(page, '#appChecks'))
        check('nessuna richiesta di controllo', page.heads == [], page.heads)
        check('nessuna eccezione', not page.errs, page.errs)
        ctx.close()

        # ---------- 6. Senza rete e ricontrollo ----------
        print('\n== 6. senza rete, ricontrollo')
        ctx, page = make_page(browser)
        open_setup(page); wait_done(page)
        open_det(page)
        ctx.set_offline(True)
        page.click('#appRecheck'); wait_done(page)
        t = txt(page, '#appTitle')
        check('senza rete: «Controllo non possibile senza rete», neutro', t == 'Controllo non possibile senza rete' and state(page) == 'idle', (t, state(page)))
        check('senza rete: dice cosa fare', 'Ricontrolla' in txt(page, '#appDetail'), txt(page, '#appDetail'))
        check('senza rete: nessun ✗ (non è colpa dei file)', '✗' not in txt(page, '#appChecks'), txt(page, '#appChecks'))
        ctx.set_offline(False)
        page.click('#appRecheck')
        page.wait_for_function("document.querySelector('#appTitle').textContent === 'Controlli superati'", timeout=20000)
        check('tornata la rete: «Ricontrolla» ridà «Controlli superati»', txt(page, '#appTitle') == 'Controlli superati')
        # il pulsante non fa partire due controlli insieme
        before = len(page.heads)
        dis = page.evaluate("""() => { const b = document.querySelector('#appRecheck'); b.click(); const d1 = b.disabled; b.click(); return d1; }""")
        check('durante il controllo «Ricontrolla» è spento (letto subito dopo il tocco)', dis is True)
        page.wait_for_function("document.querySelector('#appRecheck').disabled === false", timeout=20000)
        page.wait_for_timeout(200)
        check('due tocchi di fila = un solo controllo (4 icone + pagina iniziale + sw.js = 6 richieste HEAD)', len(page.heads) - before == 6, len(page.heads) - before)
        check('nessuna eccezione', not page.errs, page.errs)
        ctx.close()

        # ---------- 7. Aspetto ----------
        print('\n== 7. aspetto su schermi piccoli, chiaro e scuro')
        for (w, h, scheme) in [(412, 915, 'light'), (360, 780, 'dark')]:
            ctx, page = make_page(browser, w, h, scheme)
            open_setup(page); wait_done(page)
            fire_prompt(page)
            page.locator('#appPanel').scroll_into_view_if_needed()
            ov = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
            check(f'{w}px {scheme}: nessuno scorrimento orizzontale', ov <= 0, ov)
            box = page.locator('#appPanel').bounding_box()
            check(f'{w}px {scheme}: il pannello sta nello schermo', box['x'] >= 0 and box['x'] + box['width'] <= w + 0.5, box)
            btn = page.locator('#appInstall').bounding_box()
            check(f'{w}px {scheme}: il pulsante è alto almeno 44 px', btn['height'] >= 44, btn)
            page.evaluate("document.querySelector('#appDet').open = true")
            page.locator('#appPanel').screenshot(path=SP + f'/I_panel_{w}_{scheme}.png')
            ctx.close()
        browser.close()
finally:
    srv.terminate()

print()
print('TUTTO OK' if not fails else ('FALLITE: ' + '; '.join(fails)))
