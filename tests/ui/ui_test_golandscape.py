"""Icona «schermo intero in orizzontale» nella scheda Livella in verticale (versione 1.2; dalla 1.3 prima chiede da che parte ruoti il telefono).
Il tocco apre la domanda «da che parte ruoti il telefono?»; la risposta porta alla vista orizzontale fissa, a schermo intero e con la rotazione bloccata in orizzontale, come «Orizzontale fisso» in Impostazioni.
Si controlla: dove sta, quanto è grande, che non copra niente, che si veda in chiaro e in scuro, che si usi anche da tastiera, che sparisca in orizzontale
e fuori dalla scheda Livella, il nome per i lettori di schermo nelle due lingue, il ritorno a verticale."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json, sys
from uihelp import *
from playwright.sync_api import sync_playwright

check = Checker()

# schermo intero e blocco della rotazione finti: il test controlla che l'app li chieda
MOCK = """
(() => {
  window.__fs = 0; window.__lock = []; window.__unlock = 0; window.__exit = 0;
  const fsEl = v => Object.defineProperty(document, 'fullscreenElement', { configurable: true, get: () => v });
  fsEl(null);
  Element.prototype.requestFullscreen = function () { window.__fs++; fsEl(document.documentElement); document.dispatchEvent(new Event('fullscreenchange')); return Promise.resolve(); };
  document.exitFullscreen = function () { window.__exit++; fsEl(null); document.dispatchEvent(new Event('fullscreenchange')); return Promise.resolve(); };
  try {
    Object.defineProperty(screen.orientation, 'lock', { configurable: true, value: o => { window.__lock.push(o); return Promise.resolve(); } });
    Object.defineProperty(screen.orientation, 'unlock', { configurable: true, value: () => { window.__unlock++; } });
  } catch (e) { window.__mockErr = String(e); }
})();
"""

def make(browser, w=412, h=915, scheme='light', settings=None, locale='it-IT'):
    ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True, locale=locale, color_scheme=scheme)
    ctx.add_init_script(theme_script(scheme))
    ctx.add_init_script(MOCK)
    page = ctx.new_page(); page.errors = []
    page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
    page.on('console', lambda m: page.errors.append(m.text) if m.type == 'error' and 'favicon' not in m.text else None)
    page.goto(URL)
    page.evaluate("(s) => localStorage.setItem('%s', s)" % LS, json.dumps({'settings': dict(settings or {}), 'planes': [PLANE], 'planeId': 'p1', 'orient': 'front'}))
    page.reload(); page.wait_for_timeout(500)
    return page

BOX = """() => { const b = document.getElementById('goLandBtn'), f = b.closest('.fig').getBoundingClientRect(), r = b.getBoundingClientRect(), cs = getComputedStyle(b);
  return { disp: cs.display, vis: cs.visibility, w: r.width, h: r.height, l: r.left, t: r.top, r: r.right, b: r.bottom, fig: [f.left, f.top, f.right, f.bottom],
           label: b.getAttribute('aria-label'), title: b.getAttribute('title'), tag: b.tagName, type: b.type }; }"""
# ciò che il bottone potrebbe coprire: testi del disegno e dei lati ruota (lasciando fuori lo sfondo e il neon)
UNDER = """() => { const b = document.getElementById('goLandBtn').getBoundingClientRect(), hit = [];
  const x = (a, c) => a.left < c.right && c.left < a.right && a.top < c.bottom && c.top < a.bottom;
  document.querySelectorAll('#rig text, #rig .wheel, #rig .tire, #rig .bubble, #rig .vial, #lifts, .readouts, #banner, #bigTxt').forEach(e => {
    if (e.closest('#neon')) return; const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (e.tagName === 'text' && !e.textContent.trim()) return;
    const r = e.getBoundingClientRect(); if (r.width && r.height && x(b, r)) hit.push((e.id || e.tagName + '.' + (e.getAttribute('class') || '')) + ' «' + (e.textContent || '').trim().slice(0, 18) + '»'); });
  return hit; }"""
# contrasto fra l'icona e lo sfondo del pulsante (WCAG 1.4.11: almeno 3:1)
CONTRAST = """() => { const b = document.getElementById('goLandBtn'), cs = getComputedStyle(b);
  const rgb = s => (s.match(/[\\d.]+/g) || []).slice(0, 3).map(Number);
  const lin = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
  const L = a => 0.2126 * lin(a[0]) + 0.7152 * lin(a[1]) + 0.0722 * lin(a[2]);
  const f = rgb(getComputedStyle(b.querySelector('svg')).stroke), g = rgb(cs.backgroundColor), k = rgb(cs.borderTopColor);
  const cr = (a, c) => { const x = L(a), y = L(c); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  return { icon: cr(f, g), border: cr(k, g), fg: f, bg: g, br: k }; }"""

with sync_playwright() as pw:
    browser = pw.chromium.launch(**LAUNCH, args=['--no-sandbox'])

    # ---------- 1. dov'è, quanto è grande, come si chiama ----------
    page = make(browser)
    sim(page, 0, 0, 1500)
    b = page.evaluate(BOX)
    check('l’icona c’è nella scheda Livella in verticale: è un vero pulsante visibile', b['tag'] == 'BUTTON' and b['type'] == 'button' and b['disp'] != 'none' and b['vis'] == 'visible' and page.is_visible('#goLandBtn'), b)
    check('si tocca bene: almeno 44 × 44 px', b['w'] >= 44 and b['h'] >= 44, (b['w'], b['h']))
    check('sta nell’angolo in alto a destra del disegno, dentro il suo riquadro', b['r'] <= b['fig'][2] and b['t'] >= b['fig'][1] and b['l'] > (b['fig'][0] + b['fig'][2]) / 2, (b, ))
    check('nome per i lettori di schermo e suggerimento: «Schermo intero in orizzontale»', b['label'] == 'Schermo intero in orizzontale' and b['title'] == 'Schermo intero in orizzontale', (b['label'], b['title']))
    check('è raggiungibile da tastiera (si può mettere a fuoco)', page.evaluate("() => { const b = document.getElementById('goLandBtn'); b.focus(); return document.activeElement === b; }"))
    page.screenshot(path=f'{ROOT}/golandscape_portrait_light.png')

    # ---------- 2. non copre niente (testi del disegno, ruote, elenco, bolla) negli stati peggiori ----------
    for name, (p_, r_) in (('in piano', (0, 0)), ('davanti a destra più bassa (FR)', (-2, -2)), ('davanti a sinistra più bassa (FL)', (-2, 2)), ('rosso', (4, 4)), ('rosso, destra', (-4, -4))):
        sim(page, p_, r_, 2600)
        hit = page.evaluate(UNDER)
        check(f'{name}: il pulsante non copre testi né ruote', hit == [], hit)
    # senza segnale
    page.evaluate("() => { const c = document.getElementById('simOn'); c.checked = false; c.dispatchEvent(new Event('change', { bubbles: true })); }")
    page.wait_for_timeout(1500)
    hit = page.evaluate(UNDER); check('senza segnale: non copre niente', hit == [], hit)
    page.context.close()

    for w, h in ((360, 740), (412, 915), (448, 960)):
        pg = make(browser, w, h)
        sim(pg, -2, -2, 1800)
        hit = pg.evaluate(UNDER); bx = pg.evaluate(BOX)
        check(f'{w}px, FR da alzare: il pulsante non copre testi né ruote', hit == [], hit)
        check(f'{w}px: il pulsante sta dentro lo schermo (nessuno scorrimento di lato)', bx['r'] <= w and pg.evaluate('document.documentElement.scrollWidth') <= w, (bx['r'], w))
        if w == 360: pg.screenshot(path=f'{ROOT}/golandscape_360_lift.png')
        pg.context.close()

    # ---------- 3. chiaro e scuro: l'icona si vede (contrasto almeno 3:1) ----------
    for scheme in ('light', 'dark'):
        pg = make(browser, scheme=scheme)
        sim(pg, 0, 0, 1200)
        c = pg.evaluate(CONTRAST)
        check(f'tema {scheme}: il contrasto dell’icona sul suo sfondo è almeno 3:1', c['icon'] >= 3, {k: (round(v, 2) if isinstance(v, float) else v) for k, v in c.items()})
        pg.screenshot(path=f'{ROOT}/golandscape_portrait_{scheme}.png', clip={'x': 0, 'y': 0, 'width': 412, 'height': 700})
        pg.context.close()

    # ---------- 4. un tocco: vista orizzontale fissa + schermo intero + rotazione bloccata ----------
    page = make(browser)
    sim(page, 0, 0, 1200)
    check('prima del tocco: verticale, niente schermo intero, nessun blocco', page.evaluate('document.documentElement.dataset.view') == 'portrait' and page.evaluate('window.__fs') == 0 and page.evaluate('window.__lock.length') == 0)
    page.tap('#goLandBtn'); page.wait_for_timeout(500)
    check('un tocco sull’icona: prima la domanda «da che parte ruoti il telefono?» (ancora verticale, niente schermo intero, nessun blocco)', page.is_visible('#dlg') and page.evaluate('document.documentElement.dataset.view') == 'portrait' and page.evaluate('window.__fs') == 0 and page.evaluate('window.__lock.length') == 0)
    ask_land(page, 'right', 900)
    check('risposto: vista orizzontale fissa attiva e salvata', page.evaluate('document.documentElement.dataset.view') == 'land' and settings(page)['view'] == 'land', settings(page).get('view'))
    check('...a schermo intero (chiesto una volta)', page.evaluate('window.__fs') == 1 and page.evaluate('!!document.fullscreenElement'), page.evaluate('window.__fs'))
    check('...con la rotazione bloccata in orizzontale dalla parte scelta (V2.1: «A destra» = landscape-secondary)', page.evaluate('window.__lock') == ['landscape-secondary'], page.evaluate('window.__lock'))
    check('...e l’icona non c’è più', not page.is_visible('#goLandBtn'))
    check('...con lo schermo ancora in verticale compare l’invito a ruotare e «Torna a verticale»', page.is_visible('#rotHint') and page.is_visible('#rotExit'))
    check('...senza errori in console', page.errors == [], page.errors)
    # il telefono viene ruotato: ora si vede l'app orizzontale, con «Verticale» per tornare indietro
    page.set_viewport_size({'width': 915, 'height': 412}); page.wait_for_timeout(600)
    check('ruotato il telefono: niente più invito, c’è «Verticale» e non c’è l’icona', not page.is_visible('#rotHint') and page.is_visible('#exitLandBtn') and not page.is_visible('#goLandBtn'))
    page.click('#exitLandBtn'); page.wait_for_timeout(800)
    check('«Verticale»: si torna alla vista di sempre, fuori dallo schermo intero e con la rotazione sbloccata', page.evaluate('document.documentElement.dataset.view') == 'portrait' and settings(page)['view'] == 'portrait' and page.evaluate('!!document.fullscreenElement') is False and page.evaluate('window.__unlock') >= 1 and page.evaluate('window.__exit') >= 1, (page.evaluate('window.__unlock'), page.evaluate('window.__exit')))
    page.set_viewport_size({'width': 412, 'height': 915}); page.wait_for_timeout(500)
    check('...e l’icona torna disponibile', page.is_visible('#goLandBtn'))
    page.tap('#goLandBtn'); ask_land(page, 'left', 700)
    check('si può rientrare con l’icona più volte (secondo tocco e risposta: di nuovo orizzontale, schermo intero chiesto di nuovo)', page.evaluate('document.documentElement.dataset.view') == 'land' and page.evaluate('window.__fs') == 2 and page.evaluate('window.__lock') == ['landscape-secondary', 'landscape-primary'], (page.evaluate('window.__fs'), page.evaluate('window.__lock')))
    page.click('#rotExit'); page.wait_for_timeout(600)
    check('«Torna a verticale» dall’invito a ruotare: di nuovo verticale e l’icona c’è', page.evaluate('document.documentElement.dataset.view') == 'portrait' and page.is_visible('#goLandBtn'))
    page.context.close()

    # ---------- 5. stesso effetto di «Orizzontale fisso» dalle Impostazioni ----------
    page = make(browser)
    tab(page, 'setup'); page.click('#viewSeg button >> nth=1'); ask_land(page, 'right', 800, tap=False)
    a = (page.evaluate('document.documentElement.dataset.view'), page.evaluate('window.__fs'), page.evaluate('window.__lock'), settings(page)['view'])
    page.context.close()
    page = make(browser)
    page.tap('#goLandBtn'); ask_land(page, 'right', 800)
    b2 = (page.evaluate('document.documentElement.dataset.view'), page.evaluate('window.__fs'), page.evaluate('window.__lock'), settings(page)['view'])
    check('icona e «Orizzontale fisso» in Impostazioni fanno la stessa cosa (vista, schermo intero, blocco, impostazione salvata)', a == b2 == ('land', 1, ['landscape-secondary'], 'land'), (a, b2))
    page.context.close()

    # ---------- 6. da tastiera ----------
    page = make(browser)
    page.focus('#goLandBtn'); page.keyboard.press('Enter'); page.wait_for_timeout(500)
    check('da tastiera (Invio sull’icona): si apre la domanda e il fuoco passa al primo pulsante («A sinistra»)', page.is_visible('#dlg') and page.evaluate("document.activeElement.dataset.v") == 'left', page.evaluate("document.activeElement.dataset.v"))
    page.keyboard.press('Enter'); page.wait_for_timeout(700)
    check('da tastiera (Invio sulla risposta): vista orizzontale, telefono ruotato a sinistra', page.evaluate('document.documentElement.dataset.view') == 'land' and stored(page)['orient'] == 'left', stored(page)['orient'])
    page.context.close()
    page = make(browser)
    page.focus('#goLandBtn'); page.keyboard.press('Space'); page.wait_for_timeout(500)
    page.keyboard.press('Tab'); page.keyboard.press('Space'); page.wait_for_timeout(700)
    check('da tastiera (Spazio sull’icona, Tab, Spazio sulla risposta «A destra»): vista orizzontale, telefono ruotato a destra', page.evaluate('document.documentElement.dataset.view') == 'land' and stored(page)['orient'] == 'right', stored(page)['orient'])
    page.context.close()

    # ---------- 7. solo nella scheda Livella; mai in orizzontale ----------
    page = make(browser)
    for tb in ('setup',):
        tab(page, tb); page.wait_for_timeout(200)
        check(f'scheda {tb}: l’icona non si vede', not page.is_visible('#goLandBtn'))
    tab(page, 'level'); page.wait_for_timeout(200)
    check('tornati su Livella: l’icona si vede', page.is_visible('#goLandBtn'))
    page.context.close()
    page = make(browser, 915, 412, settings={'view': 'land'})
    check('in orizzontale fisso l’icona è nascosta', not page.is_visible('#goLandBtn') and page.evaluate("getComputedStyle(document.getElementById('goLandBtn')).display") == 'none')
    page.context.close()

    # ---------- 8. con l'inglese il nome per i lettori di schermo è inglese ----------
    page = make(browser, settings={'lang': 'en'})
    b = page.evaluate(BOX)
    check('inglese: «Landscape full screen» come nome e suggerimento', b['label'] == 'Landscape full screen' and b['title'] == 'Landscape full screen', (b['label'], b['title']))
    page.tap('#goLandBtn'); page.wait_for_timeout(500)
    check('inglese: la domanda è in inglese («Which way do you turn the phone?», «To the left», «To the right», «Cancel»)', page.text_content('#dlgTitle') == 'Which way do you turn the phone?' and [x.strip() for x in page.locator('#dlgBtns button').all_text_contents()] == ['To the left', 'To the right', 'Cancel'], (page.text_content('#dlgTitle'), page.locator('#dlgBtns button').all_text_contents()))
    ask_land(page, 'left', 700)
    check('inglese: l’icona porta all’orizzontale anche in inglese', page.evaluate('document.documentElement.dataset.view') == 'land')
    page.context.close()

    # ---------- 9. senza schermo intero disponibile (iPhone/altri browser): si passa comunque alla vista orizzontale ----------
    ctx = browser.new_context(viewport={'width': 412, 'height': 915}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT')
    ctx.add_init_script("""(() => { Element.prototype.requestFullscreen = undefined; try { Object.defineProperty(document.documentElement, 'requestFullscreen', { value: undefined }); } catch (e) {}
      try { Object.defineProperty(screen.orientation, 'lock', { configurable: true, value: () => Promise.reject(new Error('NotSupported')) }); } catch (e) {} })();""")
    page = ctx.new_page(); page.errors = []
    page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
    page.goto(URL); page.evaluate("(s) => localStorage.setItem('%s', s)" % LS, json.dumps({'settings': {}, 'planes': [PLANE], 'planeId': 'p1', 'orient': 'front'})); page.reload(); page.wait_for_timeout(500)
    page.tap('#goLandBtn'); ask_land(page, 'right', 700)
    check('senza schermo intero o blocco della rotazione: la vista orizzontale parte lo stesso e non ci sono errori', page.evaluate('document.documentElement.dataset.view') == 'land' and page.errors == [], page.errors)
    ctx.close()

    browser.close()

check.done()
