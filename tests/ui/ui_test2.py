import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json, math, sys
from playwright.sync_api import sync_playwright
from uihelp import wizard

ROOT = UI_OUT
URL = 'file://' + OFFICIAL_HTML
G = 9.80665
fails = []

def check(name, cond, extra=''):
    print(('OK   ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra != '' else ''))
    if not cond:
        fails.append(name)

TICKER = """
() => {
  window.__g = [0, 0, 9.80665];
  window.__lin = 0;
  if (window.__ticker) clearInterval(window.__ticker);
  window.__ticker = setInterval(() => {
    const n = () => (Math.random() - 0.5) * 0.004;
    const e = new DeviceMotionEvent('devicemotion', {
      accelerationIncludingGravity: { x: window.__g[0] + n(), y: window.__g[1] + n(), z: window.__g[2] + n() },
      acceleration: { x: window.__lin, y: 0, z: 0 },
      interval: 16 });
    window.dispatchEvent(e);
  }, 16);
}
"""

def set_g(page, x, y, z):
    page.evaluate('([x,y,z]) => { window.__g = [x,y,z]; }', [x, y, z])

def vec(pitch_deg, roll_deg, off_p=0.7, off_r=-0.4):
    X = math.sin(math.radians(pitch_deg + off_p))
    Y = math.sin(math.radians(roll_deg + off_r))
    Z = math.sqrt(max(0, 1 - X * X - Y * Y))
    return [-Y * G, X * G, Z * G]

def new_ctx(browser, w=412, h=915, scheme='light'):
    ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              color_scheme=scheme, locale='it-IT')
    ctx.add_init_script(theme_script(scheme))   # dalla V1.5 il tema non segue il telefono: va scelto (vedi _paths.py)
    return ctx

with sync_playwright() as p:
    browser = p.chromium.launch(**LAUNCH, args=['--no-sandbox'])
    ctx = new_ctx(browser)
    page = ctx.new_page()
    errors = []
    page.on('console', lambda m: errors.append(m.text) if m.type in ('error', 'warning') else None)
    page.on('pageerror', lambda e: errors.append('PAGEERROR ' + str(e)))
    page.goto(URL)

    # 1. senza sensori
    page.wait_for_timeout(3000)
    check('senza sensori: chip', page.text_content('#chipTxt') == 'Nessun sensore', page.text_content('#chipTxt'))
    check('senza sensori: banner', page.text_content('#bigTxt') == 'Nessun dato', page.text_content('#bigTxt'))
    check('senza sensori: messaggio', len(page.text_content('#subTxt')) > 10, page.text_content('#subTxt'))
    check('senza sensori: pulsante simulazione NON visibile (dalla 2.2 la simulazione è nascosta)', not page.is_visible('#simBtn'))
    check('riepilogo: nessun piano', page.text_content('#sumPlane') == 'Nessuno', page.text_content('#sumPlane'))
    check('riepilogo: orientamento cabina', page.text_content('#sumOrient') == 'Cabina')
    check('comandi chiusi di default', not page.evaluate("() => document.getElementById('ctrlBox').open"))
    page.screenshot(path=f'{ROOT}/t0_nodata.png')

    # 2. sensori (eventi veri)
    page.evaluate(TICKER)
    set_g(page, *vec(0, 0))
    page.wait_for_timeout(1500)
    check('con sensori: chip', page.text_content('#chipTxt') == 'Sensori attivi', page.text_content('#chipTxt'))
    check('senza piano: beccheggio ~0,7', page.text_content('#pN').startswith('0,7'), page.text_content('#pN'))
    check('prima volta visibile', page.is_visible('#firstRun'))

    # 3. memorizza il piano
    wizard(page, 'front')   # V2.1: percorso guidato, nome automatico
    msg = page.text_content('#capMsg')
    check('piano memorizzato', 'memorizzato' in msg, msg)
    stored = page.evaluate("() => JSON.parse(localStorage.getItem('camper-in-piano.v1'))")
    check('localStorage ha 1 piano', stored and len(stored['planes']) == 1 and stored['planes'][0].get('auto') is True and stored['planes'][0]['orient'] == 'front')
    check('piano attivo', stored['planeId'] == stored['planes'][0]['id'])
    check('piano non marcato come simulato', stored['planes'][0].get('sim') is False)
    page.click('.tabbar button[data-tab="level"]')
    page.wait_for_timeout(1200)
    check('riepilogo: Piano fronte', page.text_content('#sumPlane') == 'Piano fronte', page.text_content('#sumPlane'))
    check('in piano: banner', page.text_content('#bigTxt') == 'In piano', page.text_content('#bigTxt'))
    check('in piano: nessuna riga cunei', page.locator('#lifts .lift').count() == 0)
    page.screenshot(path=f'{ROOT}/t2_level.png')

    # 5. inclinato
    set_g(page, *vec(1.2, 1.0))
    page.wait_for_timeout(2600)   # V2.1: il messaggio cambia solo se la situazione dura 1 secondo
    rows = page.locator('#lifts .lift')
    check('inclinato: 2 righe (le due ruote dietro)', rows.count() == 2, rows.count())
    texts = [rows.nth(i).inner_text().replace('\n', ' ') for i in range(rows.count())]
    check('post. destra 4 gradini (10 cm; V2.1: in verde con i gradini si vede il numero di gradini)', any('Posteriore destra' in t and '4 gradini' in t for t in texts), texts)
    check('post. sinistra 2 gradini (5 cm: 3,94 cm di differenza, per eccesso al gradino da 2,5)', any('Posteriore sinistra' in t and '2 gradini' in t for t in texts), texts)
    check('davanti nessun cuneo', not any('Anteriore' in t for t in texts), texts)
    check('banner solleva 2 ruote', page.text_content('#bigTxt') == 'Solleva 2 ruote', page.text_content('#bigTxt'))
    check('banner con nomi brevi', 'Post. destra' in page.text_content('#subTxt') and 'Post. sinistra' in page.text_content('#subTxt'), page.text_content('#subTxt'))
    check('beccheggio 1,2', page.text_content('#pN').startswith('1,2'), page.text_content('#pN'))
    check('rollio 1,0', page.text_content('#rN').startswith('1,0'), page.text_content('#rN'))
    page.screenshot(path=f'{ROOT}/t3_tilted.png')
    # la schermata principale mostra bolla e numeri senza scorrere (viewport 915 meno ~130 di interfaccia Chrome)
    box = page.evaluate("() => { const r = document.getElementById('rN').getBoundingClientRect(); return r.bottom; }")
    check('rollio visibile entro 800px senza scorrere', box < 800, round(box))

    # 6. in movimento
    page.evaluate('() => { window.__lin = 0.8; }')
    page.wait_for_timeout(1200)
    check('in movimento: segnalato', page.evaluate("() => document.getElementById('app').classList.contains('is-moving')"))
    check('V2.1: in movimento la scritta «In movimento» non compare più', not page.is_visible('#mvTxt'))
    page.evaluate('() => { window.__lin = 0; }')
    page.wait_for_timeout(1200)
    check('fermo di nuovo', not page.evaluate("() => document.getElementById('app').classList.contains('is-moving')"))

    # 7. orientamento: "destra"
    def rot(pp, rr):   # telefono con la parte alta verso destra (ruotato di 90°)
        X = math.sin(math.radians(pp + 0.7)); Y = math.sin(math.radians(rr - 0.4)); Z = math.sqrt(1 - X * X - Y * Y)
        return [-X * G, -Y * G, Z * G]
    set_g(page, *rot(0, 0)); page.wait_for_timeout(1200)
    wizard(page, 'right')   # V2.1: il piano laterale destro si memorizza con il camper in piano
    set_g(page, *rot(1.2, 1.0))   # V2.1: il verso si sceglie memorizzando il piano laterale destro
    page.click('.tabbar button[data-tab="level"]')
    page.click('#ctrlBox summary')
    page.wait_for_timeout(1500)
    check('orientamento destra: riepilogo', page.text_content('#sumOrient') == 'Destra')
    check('V2.1: accanto al camper il nome del piano laterale destro', 'laterale destro' in page.text_content('#planeTag'), page.text_content('#planeTag'))
    check('orientamento destra: stesso beccheggio', page.text_content('#pN').startswith('1,2'), page.text_content('#pN'))
    check('orientamento destra: stesso rollio', page.text_content('#rN').startswith('1,0'), page.text_content('#rN'))
    page.screenshot(path=f'{ROOT}/t3b_controls_open.png')
    page.click('#planeSeg button:has-text("Piano fronte")')   # V2.1: si torna al piano fronte dal selettore in Livella
    page.click('#ctrlBox summary')
    set_g(page, *vec(1.2, 1.0))

    # 8. oltre il cuneo
    set_g(page, *vec(3.0, 0.0))
    page.wait_for_timeout(2600)
    check('V2.1: 3° di beccheggio, oltre la portata dei cunei per ±0,7°: arancione «Piano sconsigliato» con i gradini', page.text_content('#bigTxt') == 'Piano sconsigliato' and page.locator('#lifts .lift').count() > 0, page.text_content('#bigTxt'))
    set_g(page, *vec(0, 0))
    page.wait_for_timeout(1200)

    # 9. impostazioni
    page.click('.tabbar button[data-tab="setup"]')
    page.fill('#fWheelbase', '300'); page.dispatch_event('#fWheelbase', 'change')
    page.fill('#fStep', '0'); page.dispatch_event('#fStep', 'change')
    s = page.evaluate("() => JSON.parse(localStorage.getItem('camper-in-piano.v1')).settings")
    check('impostazioni salvate', s['wheelbase'] == 300 and s['step'] == 0, s)
    page.fill('#fWheelbase', '330'); page.dispatch_event('#fWheelbase', 'change')
    page.fill('#fStep', '2,5'); page.dispatch_event('#fStep', 'change')
    s = page.evaluate("() => JSON.parse(localStorage.getItem('camper-in-piano.v1')).settings")
    check('virgola decimale accettata', s['step'] == 2.5, s['step'])
    page.click('label.switch:has(#fAlerts)')
    page.wait_for_timeout(300)
    s = page.evaluate("() => JSON.parse(localStorage.getItem('camper-in-piano.v1')).settings")
    check('avvisi attivati senza errori', s['alerts'] is True)
    set_g(page, *vec(1.2, 1.0)); page.wait_for_timeout(700)
    set_g(page, *vec(0, 0)); page.wait_for_timeout(1500)   # passa da "da sollevare" a "in piano" con gli avvisi accesi
    page.click('label.switch:has(#fAlerts)')
    page.screenshot(path=f'{ROOT}/t4_setup.png')

    # 10. gestione piani
    page.click('.tabbar button[data-tab="setup"]')
    page.click('details:has(#bkOut) summary')
    check('V2.1: due piani in elenco (fronte e laterale destro), senza Rinomina', page.locator('#planeList .prow').count() == 2 and page.locator('#planeList button:has-text("Rinomina")').count() == 0)
    page.click('#planeList .prow:has-text("laterale destro") button:has-text("Elimina")')
    page.click('#planeList button:has-text("Tocca per confermare")')
    check('badge "In uso" leggibile (colore diverso dallo sfondo)',
          page.evaluate("() => { const b = document.querySelector('.badge'); const s = getComputedStyle(b); return s.color !== s.backgroundColor; }"))
    backup = page.input_value('#bkOut')
    check('backup è JSON valido e aggiornato (solo il piano fronte)', [p['orient'] for p in json.loads(backup)['planes']] == ['front'])
    page.click('#planeList button:has-text("Elimina")')
    page.click('#planeList button:has-text("Tocca per confermare")')
    check('elimina', page.locator('#planeList .prow').count() == 0)
    page.fill('#bkIn', backup)
    page.click('#bkImport')
    check('ripristino', page.locator('#planeList .prow').count() == 1, page.text_content('#bkMsg'))
    page.fill('#bkIn', 'non json')
    page.click('#bkImport')
    check('ripristino testo non valido', 'non valido' in page.text_content('#bkMsg'), page.text_content('#bkMsg'))

    # 11. ricarica
    page.reload()
    page.wait_for_timeout(500)
    page.evaluate(TICKER)
    set_g(page, *vec(1.2, 1.0))
    page.wait_for_timeout(1500)
    check('dopo ricarica il piano è ancora attivo', page.text_content('#sumPlane') == 'Piano fronte', page.text_content('#sumPlane'))
    check('dopo ricarica stessi cunei', page.locator('#lifts .lift').count() == 2, page.locator('#lifts .lift').count())

    # 12. schermo piccolo e scuro
    ctx2 = new_ctx(browser, 360, 740, 'dark')
    page2 = ctx2.new_page()
    page2.on('pageerror', lambda e: errors.append('PAGEERROR2 ' + str(e)))
    page2.goto(URL)
    page2.evaluate(TICKER)
    set_g(page2, *vec(1.2, 1.0))
    page2.wait_for_timeout(1200)
    page2.screenshot(path=f'{ROOT}/t5_dark_small.png')
    overflow = page2.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
    check('nessuno scorrimento orizzontale a 360px', overflow <= 0, overflow)

    # 13. simulazione dalla UI + piano marcato come prova
    page3 = new_ctx(browser).new_page()
    page3.on('pageerror', lambda e: errors.append('PAGEERROR3 ' + str(e)))
    page3.goto(URL)
    page3.wait_for_timeout(3000)
    page3.eval_on_selector('#simBtn', 'el => el.click()')   # dalla 2.2 il pulsante è nascosto: il codice resta
    page3.wait_for_timeout(1200)
    check('simulazione: chip', page3.text_content('#chipTxt') == 'Simulazione', page3.text_content('#chipTxt'))
    wizard(page3, 'front')
    check('simulazione: piano memorizzato', 'memorizzato' in page3.text_content('#capMsg'), page3.text_content('#capMsg'))
    check('simulazione: piano marcato come prova', 'creato in simulazione' in page3.text_content('#planeList'), page3.text_content('#planeList')[:120])
    check('simulazione: riepilogo con (prova)', '(prova)' in page3.text_content('#sumPlane'), page3.text_content('#sumPlane'))
    page3.click('.tabbar button[data-tab="setup"]')
    page3.eval_on_selector('#simP', "el => { el.value = 1.5; el.dispatchEvent(new Event('input', {bubbles:true})); }")
    page3.eval_on_selector('#simR', "el => { el.value = -2; el.dispatchEvent(new Event('input', {bubbles:true})); }")
    page3.click('.tabbar button[data-tab="level"]')
    page3.wait_for_timeout(1300)
    check('simulazione: beccheggio 1,5', page3.text_content('#pN').startswith('1,5'), page3.text_content('#pN'))
    check('simulazione: rollio 2,0', page3.text_content('#rN').startswith('2,0'), page3.text_content('#rN'))
    check('simulazione: destra più alta', 'destra più alta' in page3.text_content('#rD'), page3.text_content('#rD'))
    page3.screenshot(path=f'{ROOT}/t6_sim.png')

    # 14. sensori via deviceorientation (senza devicemotion)
    page4 = new_ctx(browser).new_page()
    page4.on('pageerror', lambda e: errors.append('PAGEERROR4 ' + str(e)))
    page4.goto(URL)
    page4.evaluate("""() => { window.__b = 2; window.__gm = 1;
      setInterval(() => window.dispatchEvent(new DeviceOrientationEvent('deviceorientation', {alpha: 0, beta: window.__b, gamma: window.__gm})), 16); }""")
    page4.wait_for_timeout(1500)
    check('orientation: chip', page4.text_content('#chipTxt') == 'Sensori attivi', page4.text_content('#chipTxt'))
    check('orientation: beccheggio 2,0 (muso su)', page4.text_content('#pN').startswith('2,0') and 'muso più alto' in page4.text_content('#pD'), page4.text_content('#pN') + ' ' + page4.text_content('#pD'))
    check('orientation: rollio 1,0 (sinistra su)', page4.text_content('#rN').startswith('1,0') and 'sinistra più alta' in page4.text_content('#rD'), page4.text_content('#rN') + ' ' + page4.text_content('#rD'))

    # 15. segno invertito
    page5 = new_ctx(browser).new_page()
    page5.on('pageerror', lambda e: errors.append('PAGEERROR5 ' + str(e)))
    page5.goto(URL)
    page5.evaluate(TICKER)
    set_g(page5, 0.0, 0.0, -G)
    page5.wait_for_timeout(1500)
    check('schermo in giù: avviso con indicazione', 'Inverti' in page5.text_content('#notice'), page5.text_content('#notice'))
    page5.click('.tabbar button[data-tab="setup"]')
    page5.click('#diagBox summary')
    page5.wait_for_timeout(500)
    check('diagnostica mostra dati', 'Sorgente: motion' in page5.text_content('#diagTxt'), page5.text_content('#diagTxt')[:80])
    page5.click('label.switch:has(#fInvert)')
    page5.click('.tabbar button[data-tab="level"]')
    page5.wait_for_timeout(1500)
    check('inversione: avviso sparito', page5.is_hidden('#notice'), page5.text_content('#notice'))

    real_errors = [e for e in errors if 'favicon' not in e]
    check('nessun errore in console', not real_errors, real_errors[:5])
    browser.close()

print('\n' + (str(len(fails)) + ' test falliti: ' + ', '.join(fails) if fails else 'Tutti i test superati'))
sys.exit(1 if fails else 0)
