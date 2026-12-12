"""V1.8: piano «da cruscotto». Telefono in piedi (schermo verso il posto di guida) con sensori finti:
prima del piano compare l'avviso di sempre; il piano si memorizza; la livella legge beccheggio e rollio giusti;
il piano resta dopo la riapertura e passa dalla copia di sicurezza. Prove su Chrome del computer, non su un telefono vero."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json, math
from uihelp import wizard, dlg_answer   # V2.1: memorizzare un piano = procedura guidata
from playwright.sync_api import sync_playwright

URL = 'file://' + OFFICIAL_HTML
G = 9.80665
fails = []

def check(name, cond, extra=''):
    print(('OK   ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra != '' else ''))
    if not cond:
        fails.append(name)

TICKER = """
() => {
  window.__g = [0, 9.80665, 0];
  if (window.__ticker) clearInterval(window.__ticker);
  window.__ticker = setInterval(() => {
    const n = () => (Math.random() - 0.5) * 0.004;
    window.dispatchEvent(new DeviceMotionEvent('devicemotion', {
      accelerationIncludingGravity: { x: window.__g[0] + n(), y: window.__g[1] + n(), z: window.__g[2] + n() },
      acceleration: { x: 0, y: 0, z: 0 }, interval: 16 }));
  }, 16);
}
"""

def upright(pitch, roll, tilt=90):
    """Telefono alzato di «tilt» gradi dal piatto (parte alta verso la cabina, schermo verso il posto di guida), camper inclinato."""
    p, r, a = math.radians(pitch), math.radians(roll), math.radians(tilt)
    u = [math.tan(p), math.tan(r), 1.0]
    k = math.sqrt(sum(v * v for v in u)); u = [v / k for v in u]
    xd = [0, -1, 0]; yd = [math.cos(a), 0, math.sin(a)]; zd = [-math.sin(a), 0, math.cos(a)]
    dot = lambda v, w: sum(i * j for i, j in zip(v, w))
    return [dot(u, xd) * G, dot(u, yd) * G, dot(u, zd) * G]

def set_g(page, g):
    page.evaluate('(g) => { window.__g = g; }', g)

def tab(page, name):
    page.click('.tabbar button[data-tab="%s"]' % name); page.wait_for_timeout(300)

def num(s):
    return float(s.replace('°', '').replace(',', '.').replace('−', '-').strip())

with sync_playwright() as p:
    browser = p.chromium.launch(**LAUNCH, args=['--no-sandbox'])
    ctx = browser.new_context(viewport={'width': 412, 'height': 915}, device_scale_factor=1, is_mobile=True, has_touch=True, locale='it-IT')
    ctx.add_init_script(theme_script('dark'))
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(URL)
    page.evaluate(TICKER)
    set_g(page, upright(0, 0, 80))
    page.wait_for_timeout(1500)
    note = page.text_content('#notice') if page.is_visible('#notice') else ''
    check('senza piano, telefono in piedi: avviso «Appoggia il telefono in piano»', 'Appoggia il telefono in piano' in note, note)

    tab(page, 'setup')
    # V2.1: il riquadro con i passi scritti (#stp2, «può stare anche in piedi») non c'è più: si memorizza con la procedura guidata e il nome è automatico
    wizard(page, 'front')
    msg = page.text_content('#capMsg')
    check('piano memorizzato con il telefono in piedi, con l’avviso di precisione', 'memorizzato e attivo. Con il telefono in piedi è meno preciso di un piano fatto con il telefono piatto, ma si può usare' in msg, msg)
    st = page.evaluate("() => JSON.parse(localStorage.getItem('camper-in-piano.v1'))")
    pl = st['planes'][0] if st and st.get('planes') else {}
    check('salvato con la matrice del cruscotto', isinstance(pl.get('dash'), list) and len(pl['dash']) == 3, pl.get('dash'))
    page.screenshot(path=f'{UI_OUT}/dash_1_saved.png')

    tab(page, 'level'); page.wait_for_timeout(1200)
    check('in piano: banner', page.text_content('#bigTxt') == 'In piano', page.text_content('#bigTxt'))
    check('nessun avviso «Appoggia in piano» con il piano da cruscotto', not page.is_visible('#notice') or 'Appoggia' not in page.text_content('#notice'))

    set_g(page, upright(2.0, -1.5, 80)); page.wait_for_timeout(1600)
    pv, rv = num(page.text_content('#pN')), num(page.text_content('#rN'))
    check('muso su 2°: beccheggio 2,0', abs(abs(pv) - 2.0) <= 0.11, page.text_content('#pN'))
    check('destra su 1,5°: rollio 1,5', abs(abs(rv) - 1.5) <= 0.11, page.text_content('#rN'))
    check('ci sono ruote da alzare', page.locator('#lifts .lift').count() >= 1, page.locator('#lifts .lift').count())
    page.screenshot(path=f'{UI_OUT}/dash_2_tilted.png')

    # stessa inclinazione con il telefono piatto (piano di sempre) per confrontare i segni
    page2 = ctx.new_page(); page2.goto(URL); page2.evaluate(TICKER)
    page2.evaluate("() => { localStorage.removeItem('camper-in-piano.v1'); }")
    page2.reload(); page2.evaluate(TICKER)
    def flat(pitch, roll):
        a, b = math.sin(math.radians(pitch)), math.sin(math.radians(roll))
        return [-b * G, a * G, math.sqrt(1 - a * a - b * b) * G]
    set_g(page2, flat(2.0, -1.5)); page2.wait_for_timeout(1600)
    check('stessi numeri e segni del telefono piatto (beccheggio)', page2.text_content('#pN') == page.text_content('#pN'), page2.text_content('#pN') + ' / ' + page.text_content('#pN'))
    check('stessi numeri e segni del telefono piatto (rollio)', page2.text_content('#rN') == page.text_content('#rN'), page2.text_content('#rN') + ' / ' + page.text_content('#rN'))
    page2.close()

    # copia di sicurezza
    page.goto(URL); page.evaluate(TICKER)
    page.evaluate("() => { localStorage.setItem('camper-in-piano.v1', JSON.stringify(%s)); }" % json.dumps(st))
    page.reload(); page.evaluate(TICKER); set_g(page, upright(2.0, -1.5, 80)); page.wait_for_timeout(1600)
    check('dopo la riapertura il piano da cruscotto vale ancora', abs(abs(num(page.text_content('#pN'))) - 2.0) <= 0.11, page.text_content('#pN'))

    # vista «Orizzontale fisso» con il piano da cruscotto attivo: si chiede un altro piano; e lì non se ne memorizza uno in piedi
    page.evaluate("() => { const o = JSON.parse(localStorage.getItem('camper-in-piano.v1')); o.settings.view = 'land'; o.orient = 'left'; localStorage.setItem('camper-in-piano.v1', JSON.stringify(o)); }")
    page.set_viewport_size({'width': 915, 'height': 412}); page.reload(); page.evaluate(TICKER); set_g(page, upright(0, 0, 80)); page.wait_for_timeout(1600)
    view = page.evaluate('document.documentElement.dataset.view')
    land_note = page.text_content('#notice') if page.is_visible('#notice') else ''
    # V2.1: il piano in uso segue il verso del telefono. In orizzontale con la parte alta a sinistra il piano da cruscotto (verso Cabina) non si usa:
    # non c'è un piano «laterale sinistro», quindi l'app chiede di appoggiare il telefono in piano (fino alla 2.0: «vale solo in verticale, memorizza un altro piano»)
    check('vista orizzontale (verso sinistra) con solo il piano da cruscotto: quel piano non si usa e l’app chiede di appoggiare il telefono in piano', view == 'land' and 'Appoggia il telefono in piano' in land_note, (view, land_note))
    page.screenshot(path=f'{UI_OUT}/dash_3_land.png')
    page.evaluate("() => document.querySelector('#ctrlBox [data-wizard]').click()"); dlg_answer(page, 'phone', 400, False); dlg_answer(page, 'left', 400, False); dlg_answer(page, 'go', 5800, False)
    # V2.1: «Memorizza piano» riporta prima in verticale, quindi il blocco «in orizzontale solo con il telefono piatto» non scatta più da qui.
    # Punto aperto (scritto nel CHANGELOG): così un piano in piedi si memorizza anche scegliendo «laterale sinistro». Il test registra com'è oggi.
    check('V2.1: «Memorizza piano» dalla vista orizzontale torna prima in verticale', page.evaluate('document.documentElement.dataset.view') == 'portrait', page.evaluate('document.documentElement.dataset.view'))
    check('2.2 (punto aperto della 2.1 chiuso): il piano in piedi si memorizza solo come «Piano fronte»; con «laterale sinistro» l’app chiede di appoggiare il telefono piatto', 'Piano laterale sinistro' not in page.text_content('#capMsg') and 'Con il telefono in piedi scegli' in page.text_content('#capMsg'), page.text_content('#capMsg'))
    page.evaluate("() => { const o = JSON.parse(localStorage.getItem('camper-in-piano.v1')); o.settings.view = 'portrait'; o.orient = 'front'; localStorage.setItem('camper-in-piano.v1', JSON.stringify(o)); }")
    page.set_viewport_size({'width': 412, 'height': 915}); page.reload(); page.evaluate(TICKER); set_g(page, upright(0, 0, 80)); page.wait_for_timeout(1600)
    check('di nuovo in verticale: nessun avviso', not page.is_visible('#notice') or 'Appoggia' not in page.text_content('#notice') and 'verticale' not in page.text_content('#notice'))
    tab(page, 'setup'); page.click('#tab-setup details summary')
    bk = json.loads(page.input_value('#bkOut'))
    check('la copia di sicurezza contiene la matrice', bk['planes'][0].get('dash') == pl.get('dash'))
    broken = json.loads(json.dumps(bk)); broken['planes'][0]['dash'] = [[1, 0, 0], [1, 0, 0], [0, 0, 1]]; broken['planes'][0]['id'] = 'rovinato'
    page.fill('#bkIn', json.dumps(broken)); page.click('#bkImport'); page.wait_for_timeout(300)
    st2 = page.evaluate("() => JSON.parse(localStorage.getItem('camper-in-piano.v1'))")
    check('copia con matrice rovinata (telefono in piedi): quel piano non entra', 'rovinato' not in [x['id'] for x in st2['planes']] and pl['id'] in [x['id'] for x in st2['planes']], [x['id'] for x in st2['planes']])
    page.evaluate("() => { localStorage.removeItem('camper-in-piano.v1'); }"); page.reload(); page.evaluate(TICKER)
    tab(page, 'setup'); page.click('#tab-setup details summary')
    page.fill('#bkIn', json.dumps(bk)); page.click('#bkImport'); page.wait_for_timeout(300)
    st3 = page.evaluate("() => JSON.parse(localStorage.getItem('camper-in-piano.v1'))")
    check('copia buona: il piano da cruscotto torna', any(x['id'] == pl['id'] and x.get('dash') == pl.get('dash') for x in st3['planes']), [x['id'] for x in st3['planes']])

    # telefono a faccia in giù: resta l'errore di sempre
    page.evaluate("() => { localStorage.removeItem('camper-in-piano.v1'); }"); page.reload(); page.evaluate(TICKER)
    set_g(page, [0, 0.5, -9.7]); page.wait_for_timeout(1300)
    wizard(page, 'front')
    check('a faccia in giù: non si memorizza', 'Appoggia il telefono in piano' in page.text_content('#capMsg'), page.text_content('#capMsg'))

    # telefono in piedi ma girato di lato (orizzontale): non si memorizza
    set_g(page, [9.0, 1.0, 3.5]); page.wait_for_timeout(1300)
    wizard(page, 'front')
    check('telefono in piedi girato di lato: non si memorizza', 'solo in verticale' in page.text_content('#capMsg'), page.text_content('#capMsg'))

    # inglese
    page.evaluate("() => { const o = JSON.parse(localStorage.getItem('camper-in-piano.v1') || '{}'); o.settings = Object.assign({}, o.settings, { lang: 'en' }); localStorage.setItem('camper-in-piano.v1', JSON.stringify(o)); }")
    page.reload(); page.evaluate(TICKER); set_g(page, upright(0, 0, 85)); page.wait_for_timeout(1200)
    wizard(page, 'front')
    check('inglese: messaggio del piano in piedi', 'less accurate than a reference saved with the phone lying flat' in page.text_content('#capMsg'), page.text_content('#capMsg'))

    check('nessun errore della pagina', not errors, errors)
    browser.close()

print('\n' + ('FALLITI: ' + str(len(fails)) if fails else 'Tutti i controlli superati.'))
sys.exit(1 if fails else 0)
