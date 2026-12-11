"""Versione 1.3: due domande nuove e un valore predefinito diverso.
  1. Orizzontale a schermo intero (icona nella scheda Livella o «Orizzontale fisso» in Impostazioni): prima si chiede da che parte si ruota il telefono
     (a sinistra o a destra); la risposta cambia «Parte alta del telefono verso». Annulla, Esc o un tocco fuori non cambiano niente.
     Tornando in verticale la parte alta torna sempre verso la cabina. Con un sensore esterno non si chiede niente.
  2. Tolleranza (cursore in Impostazioni): il nuovo valore si usa e si salva solo se lo si conferma («Salva» / «Non salvare»);
     predefinita 0,7° (prima 0,6°); chi aveva ancora il vecchio predefinito passa a 0,7°.
Si controlla anche la finestra della domanda: dimensioni, tastiera, lettori di schermo, chiaro e scuro, inglese, schermi piccoli, tocchi veri."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json
from uihelp import *
from playwright.sync_api import sync_playwright

check = Checker()

# schermo intero e blocco della rotazione finti: il test controlla che l'app li chieda (e quando)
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

def make(browser, w=412, h=915, scheme='light', settings=None, locale='it-IT', extra=None, seed=None, fresh=False):
    ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True, locale=locale, color_scheme=scheme)
    ctx.add_init_script(theme_script(scheme))
    ctx.add_init_script(MOCK)
    page = ctx.new_page(); page.errors = []
    page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
    page.on('console', lambda m: page.errors.append(m.text) if m.type == 'error' and 'favicon' not in m.text else None)
    page.goto(URL)
    if not fresh:
        state = seed if seed is not None else json.dumps(dict({'settings': dict(settings or {}), 'planes': [PLANE], 'planeId': 'p1', 'orient': 'front'}, **(extra or {})))
        page.evaluate("(s) => localStorage.setItem('%s', s)" % LS, state)
        page.reload()
    page.wait_for_timeout(500)
    return page

# ---- piccole funzioni di lettura ----
def view(page): return page.evaluate('document.documentElement.dataset.view')
def saved_orient(page): return stored(page)['orient']
# V2.1: la scelta del verso in Impostazioni non c'è più (il verso viene dal piano memorizzato): si legge il riepilogo «Telefono verso» della scheda Livella
def radio(page): return page.text_content('#sumOrient')
LOCK = {'left': ['landscape-primary'], 'right': ['landscape-secondary']}   # V2.1: lo schermo si blocca dalla parte scelta (prima sempre «landscape»)
def mock(page): return page.evaluate('[window.__fs, window.__lock, window.__unlock]')
def active(page): return page.evaluate("() => { const a = document.activeElement; return a ? (a.dataset && a.dataset.v ? 'dlg:' + a.dataset.v : (a.id || a.tagName)) : null; }")
def inert(page): return page.evaluate("document.getElementById('app').inert")
def landscape(page, wait=500): page.set_viewport_size({'width': 915, 'height': 412}); page.wait_for_timeout(wait)
def portrait(page, wait=500): page.set_viewport_size({'width': 412, 'height': 915}); page.wait_for_timeout(wait)
def to_land(page, side, wait=900):
    page.tap('#goLandBtn'); dlg_answer(page, side, wait)
def banner(page): return page.get_attribute('#banner', 'data-state')
def sim_fine(page, p, r, wait=2300):
    """Come sim(), ma con valori fra un passo e l'altro del cursore del simulatore (0,65° non è un suo passo: il cursore lo arrotonderebbe)."""
    page.evaluate("() => { document.querySelector('#simP').step = 'any'; document.querySelector('#simR').step = 'any'; }")
    sim(page, p, r, wait)
def slide(page, v, change=True):
    page.evaluate("""([v, ch]) => { const e = document.querySelector('#fTol'); e.value = v;
      e.dispatchEvent(new Event('input', { bubbles: true })); if (ch) e.dispatchEvent(new Event('change', { bubbles: true })); }""", [v, change])
def tol_saved(page): return stored(page)['settings'].get('tol', 0.7)
def tol_ui(page): return (page.input_value('#fTol'), page.text_content('#fTolOut'))

# la finestra della domanda: come è fatta e dove sta
DLG = """() => { const r = document.getElementById('dlg'), c = r.querySelector('.dlgcard'), cr = c.getBoundingClientRect(), vw = innerWidth, vh = innerHeight;
  const btns = [...r.querySelectorAll('#dlgBtns button')].map(b => { const q = b.getBoundingClientRect(); return { v: b.dataset.v, label: b.textContent.trim(), w: q.width, h: q.height, l: q.left, t: q.top, r: q.right, b: q.bottom, sw: b.scrollWidth, cw: b.clientWidth }; });
  const hit = s => { const e = document.querySelector(s); if (!e) return null; const q = e.getBoundingClientRect(); if (!q.width) return null; const x = document.elementFromPoint(q.left + q.width / 2, q.top + q.height / 2); return !!(x && x.closest('#dlg')); };
  return { hidden: r.hidden, role: c.getAttribute('role'), modal: c.getAttribute('aria-modal'),
           lab: (document.getElementById(c.getAttribute('aria-labelledby')) || {}).textContent, desc: (document.getElementById(c.getAttribute('aria-describedby')) || {}).textContent,
           card: [cr.left, cr.top, cr.right, cr.bottom], vw, vh, cardScroll: [c.scrollWidth, c.clientWidth, c.scrollHeight, c.clientHeight],
           docW: document.documentElement.scrollWidth, btns, over: [hit('.tabbar button'), hit('#goLandBtn')].filter(v => v !== null),
           titleClip: [document.getElementById('dlgTitle').scrollWidth, document.getElementById('dlgTitle').clientWidth] }; }"""
CONTRAST = """() => {
  const rgb = s => (s.match(/[\\d.]+/g) || []).map(Number);
  const lin = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
  const L = a => 0.2126 * lin(a[0]) + 0.7152 * lin(a[1]) + 0.0722 * lin(a[2]);
  const cr = (a, b) => { const x = L(a), y = L(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const card = document.querySelector('.dlgcard'), bg = rgb(getComputedStyle(card).backgroundColor);
  const clear = a => a.length > 3 && a[3] === 0;
  return { card: bg, title: cr(rgb(getComputedStyle(card.querySelector('h2')).color), bg), text: cr(rgb(getComputedStyle(card.querySelector('p')).color), bg),
    btns: [...card.querySelectorAll('#dlgBtns button')].map(b => { const cs = getComputedStyle(b), bb = rgb(cs.backgroundColor); return [b.dataset.v, cr(rgb(cs.color), clear(bb) ? bg : bb)]; }) }; }"""
# trascina un dito sullo schermo (tocchi veri, non eventi finti) e dice di quanto è scorsa la pagina
def drag(page, cdp, x, y0, y1, steps=12):
    before = page.evaluate('window.scrollY')
    cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y0}]})
    for i in range(1, steps + 1):
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x, 'y': y0 + (y1 - y0) * i / steps}]})
        page.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    page.wait_for_timeout(500)
    return page.evaluate('window.scrollY') - before

with sync_playwright() as pw:
    browser = pw.chromium.launch(**LAUNCH, args=['--no-sandbox'])

    # ================= 1. «Da che parte ruoti il telefono?» =================
    page = make(browser)
    sim(page, 0, 0, 1200)
    page.tap('#goLandBtn'); page.wait_for_timeout(450)
    D = page.evaluate(DLG)
    check('1. un tocco sull’icona apre la domanda: finestra («dialog», modale) con titolo e testo collegati per i lettori di schermo', D['hidden'] is False and D['role'] == 'dialog' and D['modal'] == 'true' and D['lab'] == 'Da che parte ruoti il telefono?' and 'sinistra o a destra del camper' in D['desc'], (D['role'], D['modal'], D['lab'], D['desc']))
    check('1. tre scelte, in quest’ordine: «A sinistra», «A destra», «Annulla»', [b['label'] for b in D['btns']] == ['A sinistra', 'A destra', 'Annulla'] and [b['v'] for b in D['btns']] == ['left', 'right', 'cancel'], [(b['v'], b['label']) for b in D['btns']])
    check('1. i pulsanti si toccano bene (almeno 44 × 44 px) e il testo non è tagliato', all(b['w'] >= 44 and b['h'] >= 44 and b['sw'] <= b['cw'] + 1 for b in D['btns']), [(b['v'], round(b['w']), round(b['h']), b['sw'], b['cw']) for b in D['btns']])
    check('1. la finestra sta dentro lo schermo, senza scorrimento di lato', D['card'][0] >= 0 and D['card'][2] <= D['vw'] and D['card'][1] >= 0 and D['card'][3] <= D['vh'] and D['docW'] <= D['vw'] and D['cardScroll'][0] <= D['cardScroll'][1] + 1, D)
    check('1. il resto dell’app è fermo (inert) e il fuoco è sul primo pulsante', inert(page) is True and active(page) == 'dlg:left', (inert(page), active(page)))
    check('1. schede e icona restano sotto la finestra: nessun tocco le raggiunge', D['over'] != [] and all(D['over']), D['over'])
    check('1. finché non si risponde: ancora verticale, niente schermo intero, nessun blocco della rotazione', view(page) == 'portrait' and mock(page) == [0, [], 0], (view(page), mock(page)))
    seen = []
    for key in ['Tab'] * 5 + ['Shift+Tab'] * 5:
        page.keyboard.press(key); seen.append(page.evaluate("!!document.activeElement.closest('#dlg')"))
    check('1. da tastiera il fuoco resta dentro la finestra (Tab e Maiusc+Tab girano fra i tre pulsanti)', all(seen), seen)
    page.screenshot(path=f'{ROOT}/v13_dlg_land_light.png')

    # ---- «A sinistra» ----
    dlg_answer(page, 'left', 900)
    check('«A sinistra»: vista orizzontale fissa (salvata), schermo intero e blocco dalla parte sinistra (landscape-primary) chiesti una volta sola', view(page) == 'land' and settings(page)['view'] == 'land' and mock(page)[:2] == [1, LOCK['left']], (view(page), mock(page)))
    check('«A sinistra»: «Parte alta del telefono verso» diventa Sinistra e si salva', saved_orient(page) == 'left' and radio(page) == 'Sinistra', (saved_orient(page), radio(page)))
    check('«A sinistra»: la finestra si chiude e l’app torna attiva', not page.is_visible('#dlg') and inert(page) is False and page.evaluate("document.getElementById('dlgBtns').children.length") == 0)
    landscape(page)
    page.click('#exitLandBtn'); page.wait_for_timeout(800)
    portrait(page)
    check('«Verticale» dalla vista orizzontale: si torna alla vista di sempre e la parte alta torna verso la cabina (Cabina), salvato', view(page) == 'portrait' and saved_orient(page) == 'front' and radio(page) == 'Cabina', (view(page), saved_orient(page), radio(page)))
    check('«Verticale»: anche il riepilogo nella scheda Livella dice Cabina', 'Cabina' in page.text_content('#sumOrient'), page.text_content('#sumOrient'))

    # ---- «A destra» e «Torna a verticale» dall’invito a ruotare ----
    to_land(page, 'right')
    check('«A destra»: orizzontale e parte alta Destra (salvata)', view(page) == 'land' and saved_orient(page) == 'right' and radio(page) == 'Destra', (view(page), saved_orient(page), radio(page)))
    check('«A destra»: con lo schermo ancora in verticale compare l’invito a ruotare e la scelta resta Destra', page.is_visible('#rotHint') and saved_orient(page) == 'right')
    page.click('#rotExit'); page.wait_for_timeout(700)
    check('«Torna a verticale» dall’invito: Cabina di nuovo, verticale, icona di nuovo disponibile', view(page) == 'portrait' and saved_orient(page) == 'front' and radio(page) == 'Cabina' and page.is_visible('#goLandBtn'), (view(page), saved_orient(page)))

    # ---- il riavvio in orizzontale non fa domande e mantiene la scelta ----
    to_land(page, 'left')
    page.reload(); page.wait_for_timeout(800)
    check('riavvio con la vista orizzontale: resta orizzontale, la parte alta resta Sinistra e non si chiede niente', view(page) == 'land' and saved_orient(page) == 'left' and radio(page) == 'Sinistra' and not page.is_visible('#dlg'), (view(page), saved_orient(page)))
    page.click('#rotExit'); page.wait_for_timeout(700)
    check('...e tornando in verticale: Cabina', view(page) == 'portrait' and saved_orient(page) == 'front')
    check('1. nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    # ================= 2. Se prima era «Retro»: dalla V2.1 il verso «Retro» non si usa più, all’avvio diventa Cabina =================
    page = make(browser, extra={'orient': 'rear'})
    check('V2.1: chi aveva «Retro» salvato riparte con Cabina', radio(page) == 'Cabina', radio(page))
    to_land(page, 'right')
    check('rispondendo «A destra» la scelta diventa Destra', saved_orient(page) == 'right' and radio(page) == 'Destra')
    page.click('#rotExit'); page.wait_for_timeout(700)
    check('tornando in verticale diventa Cabina («sempre verso la cabina»)', saved_orient(page) == 'front' and radio(page) == 'Cabina', (saved_orient(page), radio(page)))
    page.context.close()

    # ================= 3. Annulla, Esc, tocco fuori: non cambia niente =================
    for how in ('Annulla', 'Esc', 'tocco fuori dalla finestra'):
        page = make(browser, extra={'orient': 'front'})
        page.tap('#goLandBtn'); page.wait_for_timeout(700)
        if how == 'Annulla': dlg_answer(page, 'cancel', 600)
        elif how == 'Esc': page.keyboard.press('Escape'); page.wait_for_timeout(600)
        else: page.tap('#dlg', position={'x': 6, 'y': 6}); page.wait_for_timeout(600)
        check(f'{how}: la domanda si chiude e non cambia niente (verticale, parte alta ancora Cabina, niente schermo intero né blocco)', not page.is_visible('#dlg') and inert(page) is False and view(page) == 'portrait' and saved_orient(page) == 'front' and mock(page) == [0, [], 0] and settings(page).get('view', 'portrait') == 'portrait', (view(page), saved_orient(page), mock(page)))
        page.tap('#goLandBtn'); page.wait_for_timeout(500)
        check(f'{how}: l’icona funziona ancora (la domanda si riapre)', page.is_visible('#dlg'))
        check(f'{how}: nessun errore in console', page.errors == [], page.errors)
        page.context.close()
    page = make(browser)
    page.focus('#goLandBtn'); page.keyboard.press('Enter'); page.wait_for_timeout(500)
    page.keyboard.press('Escape'); page.wait_for_timeout(400)
    check('da tastiera: chiusa con Esc, il fuoco torna sull’icona da cui era partita la domanda', not page.is_visible('#dlg') and active(page) == 'goLandBtn', active(page))
    page.tap('#goLandBtn'); page.tap('#dlg', position={'x': 6, 'y': 6})   # subito: è un doppio tocco, non una scelta
    check('un tocco fuori subito dopo l’apertura (doppio tocco per sbaglio) non chiude la domanda', page.is_visible('#dlg'))
    page.wait_for_timeout(700); page.tap('#dlg', position={'x': 6, 'y': 6}); page.wait_for_timeout(300)
    check('...dopo mezzo secondo il tocco fuori la chiude', not page.is_visible('#dlg') and view(page) == 'portrait')
    page.context.close()

    # ================= 4. Da Impostazioni › Visualizzazione =================
    page = make(browser, extra={'orient': 'front'})
    tab(page, 'setup')
    page.click('#viewSeg button[data-view="portrait"]'); page.wait_for_timeout(300)
    check('«Verticale» (già scelto): toccarlo non chiede niente e non cambia la parte alta (resta Cabina)', not page.is_visible('#dlg') and saved_orient(page) == 'front' and view(page) == 'portrait')
    page.click('#viewSeg button[data-view="land"]'); page.wait_for_timeout(450)
    D = page.evaluate(DLG)
    check('«Orizzontale fisso» in Impostazioni: la stessa domanda dell’icona', D['hidden'] is False and D['lab'] == 'Da che parte ruoti il telefono?' and [b['v'] for b in D['btns']] == ['left', 'right', 'cancel'])
    check('...e in Impostazioni la vista non cambia finché non si risponde', view(page) == 'portrait' and mock(page) == [0, [], 0] and saved_orient(page) == 'front')
    dlg_answer(page, 'right', 900, tap=False)
    check('...risposta «A destra»: orizzontale, scheda Livella, parte alta Destra, blocco a destra (landscape-secondary)', view(page) == 'land' and saved_orient(page) == 'right' and radio(page) == 'Destra' and mock(page)[:2] == [1, LOCK['right']], (view(page), saved_orient(page), mock(page)))
    page.context.close()

    # ================= 5. Con un sensore esterno non si chiede niente =================
    page = make(browser, extra={'src': 'ble', 'orient': 'rear'})
    check('si parte con un sensore esterno (Bluetooth) scelto', stored(page)['src'] == 'ble')
    page.tap('#goLandBtn'); page.wait_for_timeout(900)
    check('sensore esterno: l’icona porta subito all’orizzontale, senza domanda (schermo intero e blocco chiesti)', not page.is_visible('#dlg') and view(page) == 'land' and mock(page)[:2] == [1, ['landscape']], (view(page), mock(page)))
    check('sensore esterno: il verso salvato del telefono non si tocca (resta quello di prima) e il riepilogo parla del sensore', saved_orient(page) == 'rear' and page.text_content('#sumOrientK') == 'Sensore', (saved_orient(page), page.text_content('#sumOrientK')))
    page.click('#rotExit'); page.wait_for_timeout(700)
    check('sensore esterno: tornando in verticale non cambia niente (il verso salvato resta com’era)', view(page) == 'portrait' and saved_orient(page) == 'rear', saved_orient(page))
    check('sensore esterno: nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    # ================= 6. La finestra in tutte le misure e nei due temi =================
    for scheme in ('light', 'dark'):
        for w, h in ((320, 640), (360, 740), (412, 915)):
            page = make(browser, w, h, scheme)
            page.tap('#goLandBtn'); page.wait_for_timeout(500)
            D = page.evaluate(DLG); C = page.evaluate(CONTRAST)
            tag = f'{scheme} {w}×{h}'
            check(f'{tag}: la domanda sta nello schermo, non scorre di lato e nessun testo è tagliato', D['card'][0] >= 0 and D['card'][2] <= w and D['card'][1] >= 0 and D['card'][3] <= h and D['docW'] <= w and D['cardScroll'][0] <= D['cardScroll'][1] + 1 and D['cardScroll'][2] <= D['cardScroll'][3] + 1 and D['titleClip'][0] <= D['titleClip'][1] + 1, D)
            bs = D['btns']
            check(f'{tag}: i pulsanti non si sovrappongono e sono tutti da almeno 44 px', all(b['w'] >= 44 and b['h'] >= 44 for b in bs) and bs[0]['r'] <= bs[1]['l'] + 0.5 and bs[1]['b'] <= bs[2]['t'] + 0.5, [(b['v'], round(b['l']), round(b['t']), round(b['r']), round(b['b'])) for b in bs])
            check(f'{tag}: i testi si leggono (contrasto: titolo ≥ 3, testo ≥ 4,5, pulsanti ≥ 4,5)', C['title'] >= 3 and C['text'] >= 4.5 and all(c >= 4.5 for _, c in C['btns']), {k: (round(v, 2) if isinstance(v, float) else v) for k, v in C.items()})
            if w == 360: page.screenshot(path=f'{ROOT}/v13_dlg_land_{scheme}_{w}.png')
            check(f'{tag}: nessun errore in console', page.errors == [], page.errors)
            page.context.close()
    # il telefono viene ruotato mentre la domanda è aperta: la finestra resta usabile (scorre dentro se serve)
    page = make(browser)
    page.tap('#goLandBtn'); page.wait_for_timeout(500)
    landscape(page, 700)
    D = page.evaluate(DLG)
    check('telefono ruotato con la domanda aperta (915×412): la finestra sta nello schermo, o scorre al suo interno', D['hidden'] is False and D['card'][0] >= 0 and D['card'][2] <= D['vw'] and D['card'][1] >= 0 and D['card'][3] <= D['vh'] and D['docW'] <= D['vw'], D)
    page.screenshot(path=f'{ROOT}/v13_dlg_land_rotated.png')
    page.tap('#dlgBtns button[data-v="right"]'); page.wait_for_timeout(900)
    check('...e si può rispondere: «A destra» porta all’orizzontale, senza invito a ruotare', view(page) == 'land' and saved_orient(page) == 'right' and not page.is_visible('#rotHint'), (view(page), saved_orient(page)))
    page.context.close()

    # ================= 7. La pagina sotto la finestra resta ferma (tocchi veri) =================
    page = make(browser)
    tab(page, 'setup'); page.wait_for_timeout(300)
    cdp = page.context.new_cdp_session(page)
    moved = drag(page, cdp, 100, 700, 300)
    check('(prova del metodo) senza la domanda il dito fa scorrere la pagina', abs(moved) > 100, moved)
    slide(page, 1.4); page.wait_for_timeout(700)
    cb = page.evaluate("(() => { const r = document.querySelector('.dlgcard').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; })()")
    m1 = drag(page, cdp, cb[0] + cb[2] / 2, cb[1] + cb[3] - 20, cb[1] + 20)
    m2 = drag(page, cdp, cb[0] + cb[2] / 2, cb[1] + 20, cb[1] + cb[3] - 20)
    m3 = drag(page, cdp, 20, 700, 300)
    check('con la domanda aperta, trascinare il dito sulla finestra o sullo sfondo non fa scorrere la pagina sotto', (m1, m2, m3) == (0, 0, 0) and page.is_visible('#dlg'), (m1, m2, m3))
    page.keyboard.press('Escape'); page.wait_for_timeout(300)
    check('...chiusa la domanda la pagina scorre di nuovo', abs(drag(page, cdp, 100, 700, 300)) > 100)
    page.context.close()

    # ================= 8. Tolleranza: valore predefinito 0,7° =================
    page = make(browser, fresh=True)
    tab(page, 'setup')
    check('prima apertura, nessun dato salvato: cursore e valore a 0,7°', tol_ui(page) == ('0.7', '±0,7°'), tol_ui(page))
    page.context.close()
    page = make(browser)       # dati senza tolleranza → valori predefiniti
    sim_fine(page, 0.65, 0.0)
    # V1.6: con 0,65° (oltre ±0,5°) il sottotitolo ha una seconda riga, il consiglio «per stare ancora meglio» in grigio; la prima riga è quella di sempre
    check('predefinita ±0,7°: con 0,65° di inclinazione la livella dice «In piano» e il sottotitolo nomina ±0,7° (e, dalla V1.6, ±0,5° in grigio)', banner(page) == 'level' and page.text_content('#subTxt') == 'Inclinazione entro ±0,7°. Fermati qui.\nPer stare ancora meglio (±0,5°): cm in grigio.', (banner(page), page.text_content('#subTxt')))
    # dal verde si esce solo oltre 1,25 volte la tolleranza (isteresi): con ±0,7° oltre 0,875°
    check('...e con 0,95° (oltre il verde con la sua isteresi) non è più in piano', (sim_fine(page, 0.95, 0.0), banner(page))[1] != 'level', banner(page))
    page.context.close()
    page = make(browser, settings={'tol': 0.6}, extra={'dv': 1})
    sim_fine(page, 0.65, 0.0)
    check('0,6° scelto a mano (dati nuovi): vale il valore scelto, quindi 0,65° non è in piano', banner(page) != 'level', banner(page))
    page.context.close()

    # ================= 9. Tolleranza: «Salva» / «Non salvare» =================
    page = make(browser)
    tab(page, 'setup'); page.wait_for_timeout(300)
    slide(page, 1.2, change=False)
    check('mentre si trascina si vede il valore nuovo (±1,2°) ma non si salva né si usa', page.text_content('#fTolOut') == '±1,2°' and tol_saved(page) == 0.7 and not page.is_visible('#dlg'), (page.text_content('#fTolOut'), tol_saved(page)))
    slide(page, 1.2); page.wait_for_timeout(150)
    check('rilasciato il cursore la domanda non scatta subito (si aspetta un attimo, per chi lo muove a scatti)', not page.is_visible('#dlg'))
    page.wait_for_timeout(500)
    D = page.evaluate(DLG)
    check('poi arriva la domanda «Salvare la nuova tolleranza?» con il valore di prima e quello nuovo', D['hidden'] is False and D['lab'] == 'Salvare la nuova tolleranza?' and 'Da ±0,7° a ±1,2°' in D['desc'], (D['lab'], D['desc']))
    check('...con due scelte, «Non salvare» e «Salva», e il fuoco su «Non salvare» (la scelta sicura)', [b['label'] for b in D['btns']] == ['Non salvare', 'Salva'] and [b['v'] for b in D['btns']] == ['no', 'yes'] and active(page) == 'dlg:no' and all(b['w'] >= 44 and b['h'] >= 44 for b in D['btns']), ([b['label'] for b in D['btns']], active(page)))
    check('...e finché non si risponde non è salvato (resta 0,7°)', tol_saved(page) == 0.7 and inert(page) is True)
    page.screenshot(path=f'{ROOT}/v13_dlg_tol_light.png')
    dlg_answer(page, 'no', 600)
    check('«Non salvare»: il cursore torna a 0,7°, niente salvato, la domanda non si ripresenta', tol_ui(page) == ('0.7', '±0,7°') and tol_saved(page) == 0.7 and not page.is_visible('#dlg') and inert(page) is False, (tol_ui(page), tol_saved(page)))
    page.wait_for_timeout(700)
    check('...nemmeno dopo qualche istante', not page.is_visible('#dlg'))
    slide(page, 1.2); page.wait_for_timeout(700)
    dlg_answer(page, 'yes', 700)
    check('«Salva»: 1,2° salvato, il cursore e il valore lo mostrano, la domanda si chiude', tol_saved(page) == 1.2 and tol_ui(page) == ('1.2', '±1,2°') and not page.is_visible('#dlg') and stored(page)['dv'] == 1, (tol_saved(page), tol_ui(page)))
    page.reload(); page.wait_for_timeout(600)
    tab(page, 'setup')
    check('«Salva»: dopo il riavvio resta 1,2° (e non viene scambiato per il vecchio 0,6°)', tol_ui(page) == ('1.2', '±1,2°') and tol_saved(page) == 1.2, tol_ui(page))
    # Esc e tocco fuori = Non salvare
    for how in ('Esc', 'tocco fuori dalla finestra'):
        slide(page, 1.6); page.wait_for_timeout(1000)     # la domanda arriva dopo 0,35 s e un tocco fuori vale solo dopo mezzo secondo dall'apertura
        if how == 'Esc': page.keyboard.press('Escape')
        else: page.tap('#dlg', position={'x': 6, 'y': 6})
        page.wait_for_timeout(500)
        check(f'{how}: vale «Non salvare» (resta 1,2°, il cursore ci torna)', tol_ui(page) == ('1.2', '±1,2°') and tol_saved(page) == 1.2 and not page.is_visible('#dlg'), (tol_ui(page), tol_saved(page)))
    # più spostamenti di fila: una sola domanda, con l'ultimo valore
    slide(page, 0.9); page.wait_for_timeout(100); slide(page, 1.0); page.wait_for_timeout(100); slide(page, 1.3)
    page.wait_for_timeout(700)
    D = page.evaluate(DLG)
    check('più spostamenti ravvicinati: una domanda sola, con il valore dell’ultimo (da ±1,2° a ±1,3°)', D['hidden'] is False and 'Da ±1,2° a ±1,3°' in D['desc'], D['desc'])
    dlg_answer(page, 'no', 600); page.wait_for_timeout(700)
    check('...e dopo la risposta non ne arriva un’altra', not page.is_visible('#dlg') and tol_saved(page) == 1.2)
    # tornare al valore di partenza prima che scatti la domanda: niente domanda
    slide(page, 1.0); page.wait_for_timeout(100); slide(page, 1.2); page.wait_for_timeout(800)
    check('si torna al valore di prima prima che scatti la domanda: niente domanda e niente da salvare', not page.is_visible('#dlg') and tol_ui(page) == ('1.2', '±1,2°'), tol_ui(page))
    # cambio scheda prima che scatti la domanda
    slide(page, 0.9); tab(page, 'level'); page.wait_for_timeout(900)
    check('cambiando scheda subito dopo lo spostamento la domanda non scatta (la scheda Livella resta libera)', not page.is_visible('#dlg') and inert(page) is False)
    tab(page, 'setup'); page.wait_for_timeout(300)
    check('...e tornando in Impostazioni il cursore è sul valore salvato (1,2°)', tol_ui(page) == ('1.2', '±1,2°') and tol_saved(page) == 1.2, (tol_ui(page), tol_saved(page)))
    # tastiera
    page.focus('#fTol')
    for _ in range(3): page.keyboard.press('ArrowLeft')
    page.wait_for_timeout(800)
    D = page.evaluate(DLG)
    check('da tastiera: tre frecce di fila danno una sola domanda (da ±1,2° a ±0,9°)', D['hidden'] is False and 'Da ±1,2° a ±0,9°' in D['desc'], D['desc'])
    page.keyboard.press('Escape'); page.wait_for_timeout(400)
    check('...Esc la chiude, il cursore torna a 1,2° e il fuoco torna sul cursore', not page.is_visible('#dlg') and tol_ui(page) == ('1.2', '±1,2°') and active(page) == 'fTol', (tol_ui(page), active(page)))
    # ripristino delle impostazioni predefinite
    page.click('#resetBtn'); page.click('#resetBtn'); page.wait_for_timeout(300)
    check('«Ripristina impostazioni predefinite»: tolleranza di nuovo 0,7° (cursore, valore e dati)', tol_ui(page) == ('0.7', '±0,7°') and tol_saved(page) == 0.7, (tol_ui(page), tol_saved(page)))
    check('Tolleranza: nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    # un tocco vero sul cursore (come quando si scorre la pagina e il dito lo sfiora)
    page = make(browser)
    tab(page, 'setup'); page.wait_for_timeout(300)
    box = page.locator('#fTol').bounding_box()
    page.tap('#fTol', position={'x': box['width'] * 0.8, 'y': box['height'] / 2}); page.wait_for_timeout(900)
    v = float(page.input_value('#fTol'))
    check('un tocco sul cursore (anche per sbaglio) sposta il valore, ma si apre la domanda e niente è salvato', v > 1.2 and page.is_visible('#dlg') and tol_saved(page) == 0.7, (v, tol_saved(page)))
    dlg_answer(page, 'no', 600)
    check('...«Non salvare» annulla il tocco sbagliato: il cursore torna a 0,7°', tol_ui(page) == ('0.7', '±0,7°') and tol_saved(page) == 0.7, tol_ui(page))
    page.context.close()

    # inglese
    page = make(browser, settings={'lang': 'en'})
    tab(page, 'setup'); page.wait_for_timeout(300)
    slide(page, 1.2); page.wait_for_timeout(700)
    D = page.evaluate(DLG)
    check('inglese: «Save the new tolerance?» con «From ±0.7° to ±1.2°…» e i pulsanti «Don’t save» e «Save»', D['hidden'] is False and D['lab'] == 'Save the new tolerance?' and D['desc'] == 'From ±0.7° to ±1.2°. If you touched the slider by accident, choose Don’t save.' and [b['label'] for b in D['btns']] == ['Don’t save', 'Save'], (D['lab'], D['desc'], [b['label'] for b in D['btns']]))
    page.screenshot(path=f'{ROOT}/v13_dlg_tol_en.png')
    dlg_answer(page, 'yes', 700)
    check('inglese: Save salva 1,2° (valore con il punto: ±1.2°)', tol_saved(page) == 1.2 and page.text_content('#fTolOut') == '±1.2°', (tol_saved(page), page.text_content('#fTolOut')))
    check('inglese: nessun errore in console', page.errors == [], page.errors)
    page.context.close()
    # scuro
    page = make(browser, scheme='dark')
    tab(page, 'setup'); page.wait_for_timeout(300)
    slide(page, 1.2); page.wait_for_timeout(700)
    C = page.evaluate(CONTRAST)
    check('tema scuro: la domanda sulla tolleranza si legge (contrasto: titolo ≥ 3, testo ≥ 4,5, pulsanti ≥ 4,5)', C['title'] >= 3 and C['text'] >= 4.5 and all(c >= 4.5 for _, c in C['btns']), {k: (round(v, 2) if isinstance(v, float) else v) for k, v in C.items()})
    page.screenshot(path=f'{ROOT}/v13_dlg_tol_dark.png')
    page.keyboard.press('Escape')
    page.context.close()

    # ================= 10. Dati salvati con il vecchio predefinito 0,6° =================
    BASE = {'planes': [], 'planeId': None, 'orient': 'front'}
    for label, st, want in [
        ('dati della V1.2 (senza «dv») con 0,6°: passano a 0,7°', dict(BASE, settings={'tol': 0.6}), ('0.7', '±0,7°')),
        ('dati nuovi («dv» = 1) con 0,6° scelto a mano: restano 0,6°', dict(BASE, settings={'tol': 0.6}, dv=1), ('0.6', '±0,6°')),
        ('dati vecchi con 0,8°: restano 0,8°', dict(BASE, settings={'tol': 0.8}), ('0.8', '±0,8°')),
        ('dati vecchi con 0,7°: restano 0,7°', dict(BASE, settings={'tol': 0.7}), ('0.7', '±0,7°')),
        ('dati vecchi senza tolleranza: 0,7° (il nuovo predefinito)', dict(BASE, settings={'wheelbase': 340}), ('0.7', '±0,7°')),
        ('dati con «dv» rovinato («x») e 0,6°: contano come vecchi e passano a 0,7°', dict(BASE, settings={'tol': 0.6}, dv='x'), ('0.7', '±0,7°')),
    ]:
        pg = make(browser, seed=json.dumps(st))
        tab(pg, 'setup'); pg.wait_for_timeout(200)
        got = tol_ui(pg)
        pg.evaluate("() => { const e = document.querySelector('#fInvert'); e.checked = !e.checked; e.dispatchEvent(new Event('change', { bubbles: true })); }"); pg.wait_for_timeout(200)     # un salvataggio qualsiasi: i dati vengono riscritti con «dv» = 1
        s = stored(pg)
        check(f'{label}', got == want and s['dv'] == 1 and abs(s['settings']['tol'] - float(want[0])) < 1e-9 and pg.errors == [], (got, s.get('dv'), s['settings'].get('tol'), pg.errors))
        pg.context.close()
    page = make(browser)
    tab(page, 'setup'); page.click('#tab-setup details summary')
    bk = json.loads(page.input_value('#bkOut'))
    check('copia di sicurezza: ora contiene anche «dv» = 1', bk.get('dv') == 1 and bk['settings'].get('tol', 0.7) == 0.7, bk.get('dv'))
    old = {'app': 'camper-in-piano', 'v': 2, 'settings': {'tol': 0.6, 'wheelbase': 340}, 'planes': []}
    page.fill('#bkIn', json.dumps(old)); page.click('#bkImport'); page.wait_for_timeout(300)
    tab(page, 'setup')
    check('ripristino di una copia vecchia (senza «dv») con 0,6°: passa a 0,7° e il resto si ripristina (passo 340)', tol_ui(page) == ('0.7', '±0,7°') and page.input_value('#fWheelbase') == '340', (tol_ui(page), page.input_value('#fWheelbase')))
    tab(page, 'setup')
    page.fill('#bkIn', json.dumps(dict(old, dv=1))); page.click('#bkImport'); page.wait_for_timeout(300)
    tab(page, 'setup')
    check('ripristino di una copia nuova («dv» = 1) con 0,6°: resta 0,6°', tol_ui(page) == ('0.6', '±0,6°'), tol_ui(page))
    check('copie di sicurezza: nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    browser.close()

check.done()
