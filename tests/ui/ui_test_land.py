"""Prove della visualizzazione orizzontale a schermo fisso: nessuno scorrimento, niente fuori dal palco, niente sovrapposizioni,
su schermi di forme diverse e negli stati peggiori; poi il comportamento (impostazione, salvataggio, ritorno a verticale, avviso di rotazione)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json, sys
from playwright.sync_api import sync_playwright

ROOT = UI_OUT
URL = sys.argv[1] if len(sys.argv) > 1 else 'file://' + os.path.join(REL_DIR, 'index.html')
LS = 'camper-in-piano.v1'
fails = []
def check(name, cond, extra=''):
    print(('OK   ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra != '' else ''))
    if not cond: fails.append(name)

# schermo intero e blocco della rotazione finti: il test controlla che l'app li chieda
MOCK = """
(() => {
  window.__fs = 0; window.__lock = []; window.__unlock = 0;
  const fsEl = v => Object.defineProperty(document, 'fullscreenElement', { configurable: true, get: () => v });
  fsEl(null);
  Element.prototype.requestFullscreen = function () { window.__fs++; fsEl(document.documentElement); document.dispatchEvent(new Event('fullscreenchange')); return Promise.resolve(); };
  document.exitFullscreen = function () { fsEl(null); document.dispatchEvent(new Event('fullscreenchange')); return Promise.resolve(); };
  try {
    Object.defineProperty(screen.orientation, 'lock', { configurable: true, value: o => { window.__lock.push(o); return Promise.resolve(); } });
    Object.defineProperty(screen.orientation, 'unlock', { configurable: true, value: () => { window.__unlock++; } });
  } catch (e) { window.__mockErr = String(e); }
})();
"""

GEOM = """
() => {
  const app = document.querySelector('#app'), A = app.getBoundingClientRect();
  const vis = e => { const cs = getComputedStyle(e); return cs.display !== 'none' && cs.visibility !== 'hidden' && e.getClientRects().length > 0; };
  const k = A.width / 960;
  const outside = [];
  document.querySelectorAll('#app *').forEach(e => {
    if (!vis(e)) return;
    if (e.closest('#neon') && e.id !== 'neon') return;   // la luce del neon è più grande del palco di proposito: la ritaglia .app (overflow nascosto); il box dell'svg invece deve restare dentro
    const r = e.getBoundingClientRect();
    if (!r.width && !r.height) return;
    if (r.left < A.left - 1 || r.right > A.right + 1 || r.top < A.top - 1 || r.bottom > A.bottom + 1)
      outside.push((e.id || e.tagName.toLowerCase() + '.' + (e.getAttribute('class') || '')) + ' [' + [r.left, r.top, r.right, r.bottom].map(v => Math.round(v)).join(',') + ']');
  });
  const col = ['#banner', '#mvTxt', '#notice', '#sigBtns', '.readouts', '#ctrlBox'].map(s => document.querySelector(s)).filter(e => e && vis(e)).map(e => [e.id || e.className, e.getBoundingClientRect()]);
  const overlap = [];
  for (let i = 0; i < col.length; i++) for (let j = i + 1; j < col.length; j++) {
    const a = col[i][1], b = col[j][1];
    if (a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 1 && b.top < a.bottom - 1) overlap.push(col[i][0] + '/' + col[j][0]);
  }
  // testi tagliati: lo scorrimento interno di ciò che ha un limite di righe
  const clipped = [];
  const big = document.querySelector('#bigTxt'), sub = document.querySelector('#subTxt'), nt = document.querySelector('#notice');
  if (big.scrollWidth > big.clientWidth + 1) clipped.push('#bigTxt larghezza ' + big.scrollWidth + '>' + big.clientWidth);
  if (big.scrollHeight > big.clientHeight + 0.3 * parseFloat(getComputedStyle(big).fontSize)) clipped.push('#bigTxt altezza ' + big.scrollHeight + '>' + big.clientHeight);
  const subCut = sub.scrollHeight > sub.clientHeight + 1;
  if (vis(nt) && nt.scrollHeight > nt.clientHeight + 1) clipped.push('#notice ' + nt.scrollHeight + '>' + nt.clientHeight);
  // corpo del testo più piccolo, in pixel reali sullo schermo
  let minPx = 999, minWho = '';
  document.querySelectorAll('#app h1, #app .banner *, #app .readouts *, #app .chip *, #app #ctrlBox summary *, #app .landbtns *, #rig text, #rig tspan').forEach(e => {
    if (!vis(e) || !e.textContent.trim()) return;
    let fs = parseFloat(getComputedStyle(e).fontSize);
    const svg = e.closest('svg');
    const sc = svg && e.getScreenCTM ? e.getScreenCTM().a : k;
    const px = fs * (svg ? sc : k);
    if (px < minPx) { minPx = px; minWho = (e.id || e.getAttribute('class') || e.tagName) + ':' + e.textContent.trim().slice(0, 14); }
  });
  const vv = { w: innerWidth, h: innerHeight };
  return {
    scrollW: document.documentElement.scrollWidth, scrollH: document.documentElement.scrollHeight, scrollY: scrollY, vw: vv.w, vh: vv.h,
    stage: [A.left, A.top, A.right, A.bottom].map(v => +v.toFixed(1)), k: +k.toFixed(3), outside, overlap, clipped, minPx: +minPx.toFixed(1), minWho,
    compact: document.querySelector('#tab-level').className,
    subCut: subCut, big: document.querySelector('#bigTxt').textContent, sub: document.querySelector('#subTxt').textContent.slice(0, 60),
    notice: !document.querySelector('#notice').hidden, sig: !document.querySelector('#sigBtns').hidden,
    rot: !document.querySelector('#rotHint').hidden
  };
}
"""

def new_page(browser, w, h, scheme='light', view='land', seed=None):
    mobile = w <= 1000
    ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=mobile, has_touch=mobile, locale='it-IT', color_scheme=scheme)
    ctx.add_init_script(theme_script(scheme))
    ctx.add_init_script(MOCK)
    page = ctx.new_page()
    page.errors = []
    page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
    page.on('console', lambda m: page.errors.append(m.text) if m.type == 'error' else None)
    page.goto(URL)
    if seed is None:
        page.evaluate("""(v) => { localStorage.setItem('%s', JSON.stringify({ settings: { view: v } })); }""" % LS, view)
    else:
        page.evaluate("""(s) => { localStorage.setItem('%s', s); }""" % LS, seed)
    page.reload()
    page.wait_for_timeout(500)
    return page

def sim(page, p, r):
    page.evaluate("""([p, r]) => {
      const c = document.querySelector('#simOn');
      if (!c.checked) { c.checked = true; c.dispatchEvent(new Event('change')); }
      const set = (id, v) => { const e = document.querySelector(id); e.value = v; e.dispatchEvent(new Event('input')); };
      set('#simP', p); set('#simR', r);
    }""", [p, r])
    page.wait_for_timeout(2200)   # V2.1: il messaggio cambia dopo 1 s di calma (prima 450 ms)

def geom(page): return page.evaluate(GEOM)

STATES = [
    ('nodata', None),          # senza sensori: avviso e pulsanti
    ('level', (0.0, 0.0)),     # in piano
    ('lift', (1.2, -0.8)),     # due ruote da sollevare (la v6 ne chiedeva tre)
    ('worst', (3.0, -2.0)),    # oltre il cuneo, con avviso
]
VIEWPORTS = [(915, 412), (915, 345), (1280, 720), (800, 480), (640, 360), (2400, 1080), (1000, 300), (1920, 1080), (915, 332)]
SHOTS = {(915, 412): ['nodata', 'level', 'lift', 'worst'], (800, 480): ['lift'], (1280, 720): ['lift'], (640, 360): ['worst'], (915, 345): ['worst']}

with sync_playwright() as p:
    browser = p.chromium.launch(**LAUNCH, args=['--no-sandbox'])

    # ---------- A. geometria su schermi diversi e stati diversi ----------
    for (w, h) in VIEWPORTS:
        page = new_page(browser, w, h)
        check(f'{w}x{h}: vista orizzontale attiva', page.evaluate("document.documentElement.dataset.view") == 'land')
        for name, vals in STATES:
            if vals is None:
                page.wait_for_timeout(2600)   # dopo 2,5 s il telefono senza sensori passa da "cerco" a "Nessun dato"
            else:
                sim(page, *vals)
            g = geom(page)
            tag = f'{w}x{h} {name}'
            check(f'{tag}: nessuno scorrimento', g['scrollW'] <= g['vw'] and g['scrollH'] <= g['vh'] and g['scrollY'] == 0, (g['scrollW'], g['scrollH'], g['vw'], g['vh']))
            sx0, sy0, sx1, sy1 = g['stage']
            check(f'{tag}: palco dentro lo schermo', sx0 >= -0.5 and sy0 >= -0.5 and sx1 <= g['vw'] + 0.5 and sy1 <= g['vh'] + 0.5, g['stage'])
            # il palco usa lo schermo: in larghezza oppure in altezza deve arrivare ai bordi (a meno del limite d'altezza del palco)
            fills = abs((sx1 - sx0) - g['vw']) < 1.5 or abs((sy1 - sy0) - g['vh']) < 1.5
            check(f'{tag}: il palco riempie lo schermo in una dimensione', fills, g['stage'])
            check(f'{tag}: niente fuori dal palco', g['outside'] == [], g['outside'][:4])
            check(f'{tag}: colonna di destra senza sovrapposizioni', g['overlap'] == [], g['overlap'])
            check(f'{tag}: nessun testo tagliato', g['clipped'] == [], (g['clipped'], g['compact'], g['big']))
            if name != 'nodata':
                check(f'{tag}: sottotitolo del banner intero', not g['subCut'], (g['sub'], g['compact']))
            print(f'     {tag}: scala {g["k"]}, testo minimo {g["minPx"]} px ({g["minWho"]}), compattazione "{g["compact"]}", banner "{g["big"]}" avviso={g["notice"]} pulsanti={g["sig"]}')
            if (w, h) in SHOTS and name in SHOTS[(w, h)]:
                page.screenshot(path=f'{ROOT}/L_{w}x{h}_{name}.png')
        # il testo più piccolo deve restare leggibile (in pixel reali) sugli schermi da telefono
        if (w, h) in [(915, 412), (800, 480)]:
            check(f'{w}x{h}: testo minimo almeno 11 px reali', g['minPx'] >= 11, (g['minPx'], g['minWho']))
        check(f'{w}x{h}: nessun errore in console', page.errors == [], page.errors)
        page.context.close()

    # ---------- A2. con 2 cunei: due ruote, un cuneo solo («Basta un cuneo») e oltre il cuneo ----------
    SEED2 = json.dumps({'settings': {'view': 'land', 'wedges': 2}})
    STATES2 = [('2cunei-lift', (1.2, -0.8)),    # due ruote da sollevare
               ('1cuneo', (0.1, 1.95)),         # in diagonale (il telefono senza piano vede già +0,7° / −0,4°: in tutto ~0,8° e 1,6°, cioè gli stessi cm su passo e carreggiata): basta un cuneo solo, sulla ruota più bassa
               ('2cunei-peggio', (4.0, -2.0))]  # oltre il cuneo: avviso lungo
    for (w, h) in VIEWPORTS:
        page = new_page(browser, w, h, seed=SEED2)
        for name, vals in STATES2:
            sim(page, *vals)
            page.wait_for_timeout(900)   # la media degli ultimi 0,8 s deve assestarsi sul nuovo valore
            g = geom(page)
            tag = f'{w}x{h} {name}'
            check(f'{tag}: nessuno scorrimento', g['scrollW'] <= g['vw'] and g['scrollH'] <= g['vh'] and g['scrollY'] == 0, (g['scrollW'], g['scrollH'], g['vw'], g['vh']))
            check(f'{tag}: niente fuori dal palco', g['outside'] == [], g['outside'][:4])
            check(f'{tag}: colonna di destra senza sovrapposizioni', g['overlap'] == [], g['overlap'])
            check(f'{tag}: nessun testo tagliato', g['clipped'] == [], (g['clipped'], g['compact'], g['big']))
            check(f'{tag}: sottotitolo del banner intero', not g['subCut'], (g['sub'], g['compact']))
            if name == '2cunei-lift': check(f'{tag}: banner «Solleva 2 ruote»', g['big'] == 'Solleva 2 ruote', g['big'])
            if name == '1cuneo':
                check(f'{tag}: banner «Solleva 1 ruota» e «Basta un cuneo»', g['big'] == 'Solleva 1 ruota' and g['sub'].startswith('Basta un cuneo'), (g['big'], g['sub']))
                check(f'{tag}: una sola riga di cuneo sul disegno', page.locator('#lifts .lift').count() == 1, page.locator('#lifts .lift').count())
            if (w, h) in [(915, 412), (915, 345), (640, 360)]:
                page.screenshot(path=f'{ROOT}/L_{w}x{h}_{name}.png')
            print(f'     {tag}: testo minimo {g["minPx"]} px ({g["minWho"]}), compattazione "{g["compact"]}", banner "{g["big"]}"')
        if (w, h) in [(915, 412), (800, 480)]:
            check(f'{w}x{h} con 2 cunei: testo minimo almeno 11 px reali', g['minPx'] >= 11, (g['minPx'], g['minWho']))
        check(f'{w}x{h} con 2 cunei: nessun errore in console', page.errors == [], page.errors)
        page.context.close()

    # ---------- B. riquadro a comparsa di piano e telefono ----------
    page = new_page(browser, 915, 412)
    sim(page, 1.2, -0.8)
    page.click('#ctrlBox summary'); page.wait_for_timeout(250)
    g = geom(page)
    check('comparsa aperta: dentro il palco', g['outside'] == [], g['outside'][:4])
    check('comparsa aperta (V2.1): si vedono i piani memorizzati (#planeSeg) e «Memorizza piano»; il verso del telefono è nel riepilogo, solo da leggere', page.is_visible('#planeSeg') and page.is_visible('#ctrlBox [data-wizard]') and page.text_content('#sumOrient') == 'Cabina', page.text_content('#sumOrient'))
    check('comparsa: niente scelta dell’orientamento né pulsante «Cambia» (le Impostazioni non ci sono in orizzontale)', page.locator('#ctrlBox [data-orient]').count() == 0 and not page.is_visible('#ctrlBox .goto-orient'))
    page.screenshot(path=f'{ROOT}/L_popover.png')
    page.mouse.click(300, 200); page.wait_for_timeout(200)   # tocco fuori: si chiude
    check('tocco fuori chiude la comparsa', page.evaluate("document.querySelector('#ctrlBox').open") is False)
    check('nessun errore in console (comparsa)', page.errors == [], page.errors)
    page.context.close()

    # ---------- C. impostazione, salvataggio, ritorno a verticale ----------
    page = new_page(browser, 412, 915, view='portrait')
    check('si parte in verticale', page.evaluate("document.documentElement.dataset.view") == 'portrait' and page.is_visible('.tabbar'))
    page.click('.tabbar button[data-tab="setup"]')
    h2s = page.locator('#tab-setup .panel h2')
    check('Impostazioni (V2.1): il primo pannello è «Lingua · Language», poi «Piani», poi «Tema»', h2s.nth(0).text_content() == 'Lingua · Language' and h2s.nth(1).text_content() == 'Piani' and h2s.nth(2).text_content() == 'Tema', [h2s.nth(i).text_content() for i in range(3)])
    check('Impostazioni: due voci, Verticale scelta', [b.get_attribute('aria-checked') for b in page.locator('#viewSeg button').all()] == ['true', 'false'], page.locator('#viewSeg button').all_inner_texts())
    page.set_viewport_size({'width': 915, 'height': 412})
    page.wait_for_timeout(200)
    page.click('#viewSeg button[data-view="land"]')
    page.wait_for_selector('#dlg:not([hidden])', timeout=4000); page.click('#dlgBtns button[data-v="right"]'); page.wait_for_timeout(500)   # dalla V1.3 prima chiede da che parte ruoti il telefono
    check('scelta Orizzontale: vista attiva e schede nascoste', page.evaluate("document.documentElement.dataset.view") == 'land' and not page.is_visible('.tabbar') and not page.is_visible('#tab-setup') and page.is_visible('#tab-level'))
    check('scelta Orizzontale con il telefono a destra (V2.1): chiesti schermo intero e blocco sul lato scelto (landscape-secondary)', page.evaluate("[window.__fs, window.__lock]") == [1, ['landscape-secondary']], page.evaluate("[window.__fs, window.__lock, window.__mockErr || '']"))
    saved = json.loads(page.evaluate("localStorage.getItem('%s')" % LS))
    check('scelta salvata', saved['settings']['view'] == 'land', saved['settings'])
    check('pulsante Schermo intero: premuto dopo la richiesta', page.get_attribute('#fsBtn', 'aria-pressed') == 'true')
    page.click('#fsBtn'); page.wait_for_timeout(200)
    check('pulsante Schermo intero: esce dallo schermo intero', page.get_attribute('#fsBtn', 'aria-pressed') == 'false' and page.evaluate("document.fullscreenElement") is None)
    page.click('#fsBtn'); page.wait_for_timeout(200)
    check('pulsante Schermo intero: rientra', page.get_attribute('#fsBtn', 'aria-pressed') == 'true')

    page.reload(); page.wait_for_timeout(600)
    check('dopo il riavvio resta orizzontale', page.evaluate("document.documentElement.dataset.view") == 'land')
    check('al riavvio: blocco sul lato scelto riprovato (landscape-secondary), schermo intero no (serve un tocco)', page.evaluate("[window.__fs, window.__lock]") == [0, ['landscape-secondary']], page.evaluate("[window.__fs, window.__lock]"))
    page.click('#exitLandBtn'); page.wait_for_timeout(400)
    check('Verticale: torna la vista di sempre', page.evaluate("document.documentElement.dataset.view") == 'portrait' and page.is_visible('.tabbar') and not page.get_attribute('#app', 'style'))
    check('Verticale: sblocca la rotazione', page.evaluate("window.__unlock") >= 1)
    check('Verticale: lo schema torna alla vista originale', page.get_attribute('#rig', 'viewBox') == '0 0 360 366')
    check('Verticale: la pagina può di nuovo scorrere', page.evaluate("getComputedStyle(document.body).overflow") != 'hidden')
    saved = json.loads(page.evaluate("localStorage.getItem('%s')" % LS))
    check('Verticale salvata', saved['settings']['view'] == 'portrait')
    check('nessun errore in console (impostazione)', page.errors == [], page.errors)
    page.context.close()

    # ---------- D. telefono ancora in verticale con la vista orizzontale ----------
    page = new_page(browser, 412, 915)
    g = geom(page)
    check('verticale + vista orizzontale: appare l’invito a ruotare', g['rot'] and page.is_visible('#rotHint') and not page.is_visible('#app'), g['rot'])
    page.screenshot(path=f'{ROOT}/L_rotate_hint.png')
    page.set_viewport_size({'width': 915, 'height': 412}); page.wait_for_timeout(400)
    g = geom(page)
    check('ruotando il telefono l’invito sparisce e il palco appare', (not g['rot']) and page.is_visible('#app') and g['outside'] == [], g['stage'])
    page.set_viewport_size({'width': 412, 'height': 915}); page.wait_for_timeout(400)
    page.click('#rotExit'); page.wait_for_timeout(400)
    check('“Torna a verticale” dall’invito', page.evaluate("document.documentElement.dataset.view") == 'portrait' and page.is_visible('.tabbar') and not page.is_visible('#rotHint'))
    page.context.close()

    # ---------- E. dati vecchi o rovinati, copia di sicurezza ----------
    old = json.dumps({'settings': {'wheelbase': 340, 'track': 175, 'step': 2.5, 'maxLift': 10, 'tol': 0.6, 'alerts': False, 'wake': True, 'invert': False}, 'planes': [], 'planeId': None, 'orient': 'front'})
    page = new_page(browser, 412, 915, seed=old)
    check('dati della versione precedente (senza impostazione): verticale', page.evaluate("document.documentElement.dataset.view") == 'portrait')
    check('dati della versione precedente: misure conservate', page.evaluate("document.querySelector('#fWheelbase').value") == '340')
    page.context.close()
    page = new_page(browser, 412, 915, seed=json.dumps({'settings': {'view': 'sideways'}}))
    check('valore non valido: verticale', page.evaluate("document.documentElement.dataset.view") == 'portrait')
    page.context.close()

    page = new_page(browser, 412, 915, view='portrait')
    page.click('.tabbar button[data-tab="setup"]')
    page.click('#tab-setup details summary')
    bk = json.loads(page.input_value('#bkOut'))
    check('copia di sicurezza: contiene l’impostazione', bk['settings'].get('view') == 'portrait', bk['settings'])
    bk['settings']['view'] = 'land'
    page.fill('#bkIn', json.dumps(bk)); page.click('#bkImport'); page.wait_for_timeout(300)
    check('ripristino di una copia fatta in orizzontale: la vista in uso non cambia', page.evaluate("document.documentElement.dataset.view") == 'portrait' and page.is_visible('.tabbar'))
    page.click('.tabbar button[data-tab="setup"]')
    page.click('#resetBtn'); page.click('#resetBtn'); page.wait_for_timeout(200)
    check('Ripristina impostazioni: l’app resta in verticale e funziona', page.evaluate("document.documentElement.dataset.view") == 'portrait' and page.evaluate("document.querySelector('#fWheelbase').value") == '330')
    check('nessun errore in console (dati)', page.errors == [], page.errors)
    page.context.close()

    # ---------- F. tema scuro ----------
    page = new_page(browser, 915, 412, scheme='dark')
    sim(page, 1.2, -0.8)
    g = geom(page)
    check('tema scuro: niente fuori dal palco e nessuno scorrimento', g['outside'] == [] and g['scrollH'] <= g['vh'])
    page.screenshot(path=f'{ROOT}/L_dark.png')
    page.context.close()
    browser.close()

print()
print('TUTTO OK' if not fails else ('FALLITE: ' + '; '.join(fails)))
sys.exit(0 if not fails else 1)
