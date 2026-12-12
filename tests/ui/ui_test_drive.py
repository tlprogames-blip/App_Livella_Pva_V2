"""V1.9: sicurezza in viaggio e motore acceso, con sensori e GPS finti (Chrome del computer, non un telefono vero).
- Silenzio mentre si memorizza un piano: nessun bip, nessuna vibrazione, nessun raglio durante il conto alla rovescia e la misura.
- Motore acceso: con una vibrazione finta di 27 Hz si accende l'icona neon nella cabina, la bolla non risulta «in movimento»
  («filtro motori vintage») e un piano si memorizza; senza vibrazione l'icona si spegne.
- In viaggio: con il GPS finto oltre 40 km/h (2.5; prima 10) compare la schermata di sicurezza (italiano/inglese, verticale/orizzontale),
  sotto 35 km/h torna la schermata di prima; senza posizioni, con il permesso negato o con l'interruttore spento non compare."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json
from uihelp import wizard, dlg_answer   # V2.1: memorizzare un piano = procedura guidata
from playwright.sync_api import sync_playwright

URL = 'file://' + OFFICIAL_HTML
fails = []

def check(name, cond, extra=''):
    print(('OK   ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra != '' else ''))
    if not cond:
        fails.append(name)

# GPS finto: watchPosition registra le funzioni dell'app; la prova manda le posizioni con window.__fix(kmh) o un errore con window.__geoErr(code).
GEO = """
(() => {
  window.__geo = { watches: {}, next: 1, calls: 0, cleared: 0 };
  const g = {
    watchPosition(ok, err) { const id = window.__geo.next++; window.__geo.watches[id] = { ok, err }; window.__geo.calls++; return id; },
    clearWatch(id) { if (window.__geo.watches[id]) window.__geo.cleared++; delete window.__geo.watches[id]; },
    getCurrentPosition() {}
  };
  Object.defineProperty(navigator, 'geolocation', { configurable: true, get: () => g });
  window.__fix = (kmh) => { const ts = Date.now(); Object.values(window.__geo.watches).forEach(w => w.ok({ timestamp: ts, coords: { latitude: 45, longitude: 9, accuracy: 5, speed: kmh == null ? null : kmh / 3.6 } })); };
  window.__geoErr = (code) => Object.values(window.__geo.watches).forEach(w => w.err && w.err({ code }));
  window.__vib = [];
  const v = navigator.vibrate ? navigator.vibrate.bind(navigator) : null;
  navigator.vibrate = (p) => { window.__vib.push(JSON.stringify(p)); return true; };
})();
"""
# Sensore finto a 60 misure al secondo; window.__amp è la vibrazione del motore (m/s², 27 Hz).
TICKER = """
() => {
  window.__g = [0, 0, 9.80665]; window.__amp = 0;
  if (window.__ticker) clearInterval(window.__ticker);
  let t = 0;
  window.__ticker = setInterval(() => {
    t += 16; const n = () => (Math.random() - 0.5) * 0.004, v = window.__amp * Math.sin(2 * Math.PI * 27 * t / 1000 + Math.random());
    window.dispatchEvent(new DeviceMotionEvent('devicemotion', {
      accelerationIncludingGravity: { x: window.__g[0] + n() + v * 0.6, y: window.__g[1] + n() + v * 0.5, z: window.__g[2] + n() + v },
      acceleration: { x: v * 0.6, y: v * 0.5, z: v }, interval: 16 }));
  }, 16);
}
"""
def tab(page, name):
    page.click('.tabbar button[data-tab="%s"]' % name); page.wait_for_timeout(300)
def locked(page):
    return page.is_visible('#driveLock')
def visible_img(page):
    return page.evaluate("""() => { const v = [...document.querySelectorAll('#driveLock img')].filter(i => getComputedStyle(i).display !== 'none');
      return v.map(i => ({ id: i.id, src: i.src.slice(0, 30), len: i.src.length, w: i.naturalWidth, h: i.naturalHeight })); }""")
def save_settings(page, **kw):
    page.evaluate("(kw) => { const o = JSON.parse(localStorage.getItem('camper-in-piano.v1') || '{}'); o.settings = Object.assign({}, o.settings, kw); localStorage.setItem('camper-in-piano.v1', JSON.stringify(o)); }", kw)

with sync_playwright() as p:
    browser = p.chromium.launch(**LAUNCH, args=['--no-sandbox'])
    ctx = browser.new_context(viewport={'width': 412, 'height': 915}, device_scale_factor=1, is_mobile=True, has_touch=True, locale='it-IT')
    ctx.add_init_script(theme_script('dark'))
    ctx.add_init_script(GEO)
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(URL); page.evaluate(TICKER); page.wait_for_timeout(1500)

    # ---------- In viaggio ----------
    check('di serie la sicurezza in viaggio è accesa e il GPS è in ascolto', page.evaluate('window.__geo.calls') == 1 and len(page.evaluate('Object.keys(window.__geo.watches)')) == 1)
    tab(page, 'setup')
    check('interruttore in Impostazioni › Uso, acceso', page.is_checked('#fDrive') and 'oltre 40 km/h' in page.text_content('label:has(#fDrive)'), page.text_content('label:has(#fDrive)'))
    tab(page, 'level')
    check('senza posizioni: nessuna schermata scura', not locked(page))
    page.evaluate('window.__fix(null)'); page.evaluate('window.__fix(null)'); page.wait_for_timeout(300)
    check('posizioni senza velocità: nessuna schermata scura', not locked(page))
    page.evaluate('window.__fix(50)'); page.wait_for_timeout(250)
    check('50 km/h una volta: ancora la bolla (serve conferma)', not locked(page))
    page.evaluate('window.__fix(50)'); page.wait_for_timeout(250)
    check('50 km/h due volte: schermata di sicurezza', locked(page))
    imgs = visible_img(page)
    check('verticale, italiano: si vede una sola immagine, quella verticale italiana (756×1344)', len(imgs) == 1 and imgs[0]['id'] == 'driveImgP' and imgs[0]['w'] == 756 and imgs[0]['h'] == 1344, imgs)
    check('la schermata copre tutto lo schermo', page.evaluate("() => { const r = document.getElementById('driveLock').getBoundingClientRect(); return r.width === innerWidth && r.height === innerHeight; }"))
    check('l’app sotto è ferma (inert) e nascosta ai lettori di schermo', page.evaluate("() => document.getElementById('app').inert === true && document.getElementById('app').getAttribute('aria-hidden') === 'true'"))
    check('nome per i lettori di schermo', page.get_attribute('#driveLock', 'aria-label') == 'Ciuchino Level: disponibile solo quando rallenterai', page.get_attribute('#driveLock', 'aria-label'))
    page.screenshot(path=f'{UI_OUT}/drive_1_it_verticale.png')
    page.evaluate('window.__fix(37)'); page.wait_for_timeout(250)
    check('37 km/h: resta bloccata (si sblocca sotto 35)', locked(page))
    page.evaluate('window.__fix(20)'); page.wait_for_timeout(250)
    check('20 km/h: torna la schermata di prima', not locked(page) and page.evaluate("() => document.getElementById('app').inert === false"))
    page.set_viewport_size({'width': 915, 'height': 412}); page.wait_for_timeout(300)
    page.evaluate('window.__fix(60)'); page.evaluate('window.__fix(60)'); page.wait_for_timeout(250)
    imgs = visible_img(page)
    check('orizzontale, italiano: l’immagine orizzontale italiana nuova della V1.10 (1344×756)', locked(page) and len(imgs) == 1 and imgs[0]['id'] == 'driveImgL' and imgs[0]['w'] == 1344 and imgs[0]['len'] != 0, imgs)
    page.screenshot(path=f'{UI_OUT}/drive_2_it_orizzontale.png')
    # senza posizioni per più di 20 secondi: libera (si simula spostando indietro l'ora dell'ultima posizione)
    page.wait_for_timeout(200)
    page.evaluate('window.__fix(0)'); page.wait_for_timeout(250)
    check('ferma: torna la bolla', not locked(page))
    page.evaluate('window.__fix(60)'); page.evaluate('window.__fix(60)'); page.wait_for_timeout(250)
    page.evaluate('window.__geoErr(1)'); page.wait_for_timeout(250)
    check('permesso negato durante il viaggio: nessuna schermata scura', not locked(page))
    page.set_viewport_size({'width': 412, 'height': 915}); page.wait_for_timeout(200)
    tab(page, 'setup')
    check('permesso negato: lo dice in Impostazioni', 'Il GPS è bloccato per questo sito' in page.text_content('#driveMsg'), page.text_content('#driveMsg'))
    page.click('label:has(#fDrive)'); page.wait_for_timeout(200)
    check('interruttore spento: salvato; dalla 2.2 il GPS resta in ascolto (altitudine e velocità dell’inclinometro)', len(page.evaluate('Object.keys(window.__geo.watches)')) == 1 and page.evaluate("JSON.parse(localStorage.getItem('camper-in-piano.v1')).settings.drive") is False)
    page.reload(); page.evaluate(TICKER); page.wait_for_timeout(800)
    check('spento e riaperto: il GPS parte lo stesso (dalla 2.2, per l’inclinometro), ma senza blocco', page.evaluate('window.__geo.calls') == 1)
    page.evaluate('window.__fix(50)'); page.evaluate('window.__fix(50)'); page.wait_for_timeout(200)
    check('spento: nessuna schermata anche a 50 km/h', not locked(page))
    save_settings(page, drive=True, lang='en'); page.reload(); page.evaluate(TICKER); page.wait_for_timeout(800)
    page.evaluate('window.__fix(60)'); page.evaluate('window.__fix(60)'); page.wait_for_timeout(250)
    imgs = visible_img(page)
    check('inglese, verticale: immagine inglese verticale', locked(page) and len(imgs) == 1 and imgs[0]['id'] == 'driveImgP' and imgs[0]['w'] == 756, imgs)
    check('inglese: nome per i lettori di schermo', page.get_attribute('#driveLock', 'aria-label') == 'Donkey Level: locked until you slow down')
    en_p = page.evaluate("document.getElementById('driveImgP').src.length")
    page.screenshot(path=f'{UI_OUT}/drive_3_en_verticale.png')
    page.set_viewport_size({'width': 915, 'height': 412}); page.wait_for_timeout(300)
    imgs = visible_img(page)
    check('inglese, orizzontale: immagine inglese orizzontale (1344×756)', len(imgs) == 1 and imgs[0]['id'] == 'driveImgL' and imgs[0]['w'] == 1344, imgs)
    page.screenshot(path=f'{UI_OUT}/drive_4_en_orizzontale.png')
    page.evaluate('window.__fix(2)'); page.wait_for_timeout(200)
    page.set_viewport_size({'width': 412, 'height': 915})
    page.evaluate("() => document.dispatchEvent(new Event('visibilitychange'))")
    save_settings(page, lang='it'); page.reload(); page.evaluate(TICKER); page.wait_for_timeout(800)
    page.evaluate('window.__fix(60)'); page.evaluate('window.__fix(60)'); page.wait_for_timeout(250)
    check('di nuovo in italiano: immagine italiana (diversa dall’inglese)', locked(page) and page.evaluate("document.getElementById('driveImgP').src.length") != en_p)
    page.evaluate('window.__fix(0)'); page.wait_for_timeout(200)

    # ---------- Motore acceso ----------
    page.wait_for_timeout(1200)
    check('motore spento: nessuna icona', not page.is_visible('#engIco'))
    page.evaluate('window.__amp = 0.25'); page.wait_for_timeout(1500)
    check('vibrazione da 1,5 s: icona ancora spenta', not page.is_visible('#engIco'))
    page.wait_for_timeout(2500)
    check('vibrazione da 4 s: icona del motore accesa', page.is_visible('#engIco'))
    check('con il filtro la bolla non è «in movimento»', not page.evaluate("document.getElementById('app').classList.contains('is-moving')"))
    check('in piano, banner verde', page.text_content('#bigTxt') == 'In piano', page.text_content('#bigTxt'))
    box = page.evaluate("() => { const r = document.querySelector('#engIco').getBoundingClientRect(), c = document.querySelector('#rig .body rect').getBoundingClientRect(); return { r: [r.left, r.top, r.right, r.bottom], c: [c.left, c.top, c.right, c.bottom] }; }")
    r, c = box['r'], box['c']
    check('l’icona sta dentro la cabina', r[0] >= c[0] and r[2] <= c[2] and r[1] >= c[1] and r[3] <= c[3] + 2, box)
    page.locator('figure.fig').screenshot(path=f'{UI_OUT}/drive_5_motore_scuro.png')
    tab(page, 'setup')
    page.evaluate("() => { document.getElementById('diagBox').open = true; }"); page.wait_for_timeout(400)
    check('diagnostica: mostra la vibrazione e «motore: acceso»', 'motore: acceso' in page.text_content('#diagBox'), '')
    wizard(page, 'front')   # V2.1: procedura guidata, nome automatico
    check('con il motore acceso il piano si memorizza', 'memorizzato e attivo' in page.text_content('#capMsg'), page.text_content('#capMsg'))
    tab(page, 'level')
    page.evaluate('window.__amp = 0'); page.wait_for_timeout(1000)
    check('vibrazione finita da 1 s: icona ancora accesa (niente lampeggi)', page.is_visible('#engIco'))
    page.wait_for_timeout(1700)
    check('V1.10: vibrazione finita da 2,7 s (0,5 s di misura + 1,5 s sotto la soglia): icona spenta', not page.is_visible('#engIco'))
    page.evaluate('window.__amp = 0.25'); page.wait_for_timeout(500)
    for _ in range(12):
        page.evaluate("() => { window.__g = [Math.random() * 2 - 1, Math.random() * 2 - 1, 9.7]; }"); page.wait_for_timeout(300)
    check('vibrazione ma telefono mosso a mano: icona spenta', not page.is_visible('#engIco'))
    page.evaluate("() => { window.__amp = 0; window.__g = [0, 0, 9.80665]; }"); page.wait_for_timeout(1000)

    # tema chiaro: l'icona
    save_settings(page, theme='light'); page.evaluate("() => { document.documentElement.dataset.theme = 'light'; }")
    page.evaluate('window.__amp = 0.25'); page.wait_for_timeout(3500)
    page.locator('figure.fig').screenshot(path=f'{UI_OUT}/drive_6_motore_chiaro.png')
    page.evaluate("() => { window.__amp = 0; document.documentElement.dataset.theme = 'dark'; }"); page.wait_for_timeout(5000)

    # ---------- Silenzio mentre si memorizza ----------
    save_settings(page, alerts=True, theme='dark'); page.reload(); page.evaluate(TICKER)
    page.evaluate("() => { window.__g = [0, 0.9, 9.76]; }")   # ~5° di beccheggio: non in piano
    page.mouse.click(10, 10); page.wait_for_timeout(1200)
    page.evaluate('window.__vib = []')
    tab(page, 'setup'); page.click('#capBtn'); dlg_answer(page, 'phone', 300, False); dlg_answer(page, 'front', 300, False); dlg_answer(page, 'go', 400, False)   # V2.1: procedura guidata
    page.evaluate("() => { window.__g = [0, 0, 9.80665]; }")   # durante il conto alla rovescia il camper risulta in piano
    page.wait_for_timeout(1500)
    vib_during = page.evaluate('window.__vib')
    page.wait_for_timeout(4000)
    check('durante «Memorizza piano»: nessuna vibrazione (solo lo stop)', all(v == '0' for v in page.evaluate('window.__vib')), page.evaluate('window.__vib'))
    check('il piano si è memorizzato', 'memorizzato e attivo' in page.text_content('#capMsg'), page.text_content('#capMsg'))
    tab(page, 'level'); page.evaluate("() => { window.__g = [0, 0.9, 9.76]; }"); page.wait_for_timeout(1500)
    page.evaluate("() => { window.__g = [0, 0, 9.80665]; }"); page.wait_for_timeout(1500)
    check('fuori dalla misura gli avvisi tornano (vibrazione «in piano»)', '[120,80,120]' in page.evaluate('window.__vib'), page.evaluate('window.__vib'))

    # ---------- V1.10: il «?» delle istruzioni ----------
    save_settings(page, alerts=False, lang='it', view='portrait'); page.set_viewport_size({'width': 412, 'height': 915}); page.reload(); page.evaluate(TICKER); page.wait_for_timeout(800)
    hb = page.evaluate("() => { const b = document.getElementById('helpBtn').getBoundingClientRect(), r = document.getElementById('rig').getBoundingClientRect(); return { b: [b.left, b.top, b.right, b.bottom], r: [r.left, r.top, r.right, r.bottom] }; }")
    b, r = hb['b'], hb['r']
    check('verticale: il «?» è in basso a destra del disegno del camper, 44×44', page.is_visible('#helpBtn') and abs(b[2] - r[2]) < 2 and abs(b[3] - r[3]) < 2 and round(b[2] - b[0]) == 44, hb)
    check('nome per i lettori di schermo', page.get_attribute('#helpBtn', 'aria-label') == 'Istruzioni: come mettere in piano il camper')
    page.click('#helpBtn'); page.wait_for_timeout(400)
    info = page.evaluate("() => { const i = document.querySelector('#dlgRich img.comic'); return i && { w: i.naturalWidth, h: i.naturalHeight, shown: i.getBoundingClientRect().width, alt: i.alt, title: document.getElementById('dlgTitle').textContent, vis: !document.getElementById('dlg').hidden }; }")
    check('un tocco apre il fumetto italiano (734×732) con il titolo', info and info['vis'] and info['w'] == 734 and info['title'] == 'Come mettere in piano il camper' and info['shown'] > 300, info)
    check('il fumetto ha la descrizione per i lettori di schermo', info and 'retromarcia' in info['alt'])
    page.screenshot(path=f'{UI_OUT}/help_1_it_verticale.png')
    page.click('#dlgBtns button'); page.wait_for_timeout(300)
    check('«Chiudi» lo chiude', page.evaluate("document.getElementById('dlg').hidden"))
    page.screenshot(path=f'{UI_OUT}/help_0_icona_verticale.png')
    save_settings(page, lang='en', view='land'); page.evaluate("() => { const o = JSON.parse(localStorage.getItem('camper-in-piano.v1')); o.orient = 'left'; localStorage.setItem('camper-in-piano.v1', JSON.stringify(o)); }")
    page.set_viewport_size({'width': 915, 'height': 412}); page.reload(); page.evaluate(TICKER); page.wait_for_timeout(1000)
    hb = page.evaluate("() => { const b = document.getElementById('helpBtn').getBoundingClientRect(), r = document.getElementById('rig').getBoundingClientRect(); return { b: [b.left, b.top, b.right, b.bottom], r: [r.left, r.top, r.right, r.bottom], vw: innerWidth }; }")
    b, r = hb['b'], hb['r']
    check('orizzontale: il «?» è in basso a sinistra, accanto al camper', page.is_visible('#helpBtn') and b[0] < r[0] + 40 and b[3] > r[3] - 60 and b[2] < hb['vw'] / 2, hb)
    page.screenshot(path=f'{UI_OUT}/help_2_icona_orizzontale.png')
    page.click('#helpBtn'); page.wait_for_timeout(400)
    W = """() => { const i = document.querySelector('#dlgRich img.comic'), n = document.querySelector('.comicnav'), c = document.querySelector('#dlgBtns button').getBoundingClientRect(), r = i.getBoundingClientRect();
      return { w: i.naturalWidth, h: i.naturalHeight, src: i.src.length, alt: i.alt, title: document.getElementById('dlgTitle').textContent, nav: n && n.className, navLabel: n && n.getAttribute('aria-label'), close: document.querySelector('#dlgBtns button').textContent, closeIn: c.bottom <= innerHeight && c.top >= 0, imgIn: r.bottom <= innerHeight, imgW: r.width }; }"""
    p1 = page.evaluate(W)
    check('V2.0, orizzontale inglese: prima striscia (900×450) con la freccia per andare avanti', p1['w'] == 900 and p1['h'] == 450 and 'next' in p1['nav'] and p1['navLabel'] == 'Panels 3 and 4' and p1['title'] == 'How to level the camper', p1)
    check('V2.0: «Close» visibile già sulla prima striscia, e la striscia sta nello schermo', p1['close'] == 'Close' and p1['closeIn'] and p1['imgIn'] and p1['imgW'] > 500, p1)
    page.screenshot(path=f'{UI_OUT}/help_3_en_orizzontale_1.png')
    page.click('.comicnav'); page.wait_for_timeout(300)
    p2 = page.evaluate(W)
    check('la freccia porta alla seconda striscia (immagine diversa), con la freccia per tornare', p2['src'] != p1['src'] and 'prev' in p2['nav'] and p2['navLabel'] == 'Panels 1 and 2' and 'chocks' in p2['alt'] and p2['closeIn'], p2)
    page.screenshot(path=f'{UI_OUT}/help_4_en_orizzontale_2.png')
    page.click('.comicnav'); page.wait_for_timeout(300)
    check('e di nuovo alla prima', page.evaluate(W)['src'] == p1['src'])
    page.keyboard.press('Escape'); page.wait_for_timeout(300)
    check('Esc lo chiude', page.evaluate("document.getElementById('dlg').hidden"))
    save_settings(page, lang='it'); page.reload(); page.evaluate(TICKER); page.wait_for_timeout(800)
    page.click('#helpBtn'); page.wait_for_timeout(400)
    p3 = page.evaluate(W)
    check('orizzontale italiano: striscia italiana, «Chiudi» visibile', p3['w'] == 900 and p3['close'] == 'Chiudi' and p3['closeIn'] and 'retromarcia' in p3['alt'], p3)
    page.screenshot(path=f'{UI_OUT}/help_5_it_orizzontale_1.png')
    page.keyboard.press('Escape'); page.wait_for_timeout(200)

    check('nessun errore della pagina', not errors, errors)
    browser.close()

print('\n' + ('FALLITI: ' + str(len(fails)) if fails else 'Tutti i controlli superati.'))
sys.exit(1 if fails else 0)
