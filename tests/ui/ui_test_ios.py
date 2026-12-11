"""Versione 1.3.3: il popup dell'asino per iPhone e iPad.
Su iPhone e iPad all'avvio compare l'asino a tutto schermo («Sorry, I only work with Android!»): l'app resta sotto, visibile ma ferma e coperta,
e non si può usare; toccando l'asino si sente il raglio. Su Android (e su Mac, Windows, Linux) il popup NON deve comparire mai.
Si prova con Chrome del computer che finge di essere un iPhone, un iPad (anche quello che si presenta come un Mac) o un Pixel; il «#iphone» in fondo
all'indirizzo fa comparire il popup anche altrove. NON si prova su un vero iPhone o iPad: lì restano da vedere il raglio (interruttore del silenzioso,
volume) e il comportamento di Safari."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json
from uihelp import *
from playwright.sync_api import sync_playwright

check = Checker()

PIXEL = 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Mobile Safari/537.36'
IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1'
MAC = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15'
# Spia: conta le partenze del raglio (con la durata del suono)
SPY = r"""(() => { window.__brays = []; const S = window.AudioBufferSourceNode;
  if (S) { const o = S.prototype.start; S.prototype.start = function (...a) { try { window.__brays.push({ dur: this.buffer ? this.buffer.duration : null }); } catch (e) {} return o.apply(this, a); }; } })();"""
def device(platform, touch): return "Object.defineProperty(navigator, 'platform', { get: () => '%s' }); Object.defineProperty(navigator, 'maxTouchPoints', { get: () => %d });" % (platform, touch)

GEO = """() => {
  const q = s => document.querySelector(s), r = e => { const x = e.getBoundingClientRect(); return [x.left, x.top, x.right, x.bottom, x.width, x.height]; };
  const gate = q('#iosGate'), btn = q('#iosDonkey'), img = q('#iosImg'), app = q('#app'), tabs = [...document.querySelectorAll('.tabbar button')];
  const inGate = e => !!e && !!e.closest('#iosGate');
  const at = e => { const x = e.getBoundingClientRect(); return document.elementFromPoint(x.left + x.width / 2, x.top + x.height / 2); };
  return { vw: innerWidth, vh: innerHeight, shown: !gate.hidden && getComputedStyle(gate).display !== 'none', btn: r(btn), natW: img.naturalWidth, natH: img.naturalHeight, complete: img.complete,
    src: img.getAttribute('src') ? img.getAttribute('src').slice(0, 23) : null, inert: app.inert, aria: app.getAttribute('aria-hidden'), bg: getComputedStyle(gate).backgroundColor,
    rig: r(q('#rig')), tabsCovered: tabs.map(t => inGate(at(t))), rigCovered: inGate(at(q('#rig'))), label: btn.getAttribute('aria-label'),
    active: document.activeElement ? (document.activeElement.id || document.activeElement.tagName) : '', tabLevel: !q('#tab-level').hidden, tabSetup: !q('#tab-setup').hidden }; }"""

# Chiusura stabile: il popup deve stare SOPRA la barra delle schede anche per ordine di sovrapposizione (z-index), non solo perché l'app sotto è «inert»
# (un'app ferma non riceve i tocchi: senza questa prova un popup finito dietro la barra, con la barra bene in vista sopra il velo, passava inosservato).
# Si toglie «inert» per un istante, dentro la stessa chiamata, e si rimette com'era: niente cambia per chi guarda.
NOINERT = """() => {
  const q = s => document.querySelector(s), app = q('#app'), tabs = [...document.querySelectorAll('.tabbar button')];
  const inGate = e => !!e && !!e.closest('#iosGate');
  const at = e => { const x = e.getBoundingClientRect(); return document.elementFromPoint(x.left + x.width / 2, x.top + x.height / 2); };
  const was = app.inert; app.inert = false;
  try { return { tabs: tabs.map(t => inGate(at(t))), rig: inGate(at(q('#rig'))) }; } finally { app.inert = was; } }"""

def open_app(browser, ua, w, h, dsf=2, touch=True, mobile=True, init=None, hash_='', lang=None):
    ctx = browser.new_context(user_agent=ua, viewport={'width': w, 'height': h}, device_scale_factor=dsf, is_mobile=mobile, has_touch=touch, locale='it-IT')
    ctx.add_init_script(SPY)
    if init: ctx.add_init_script(init)
    page = ctx.new_page(); page.errors = []
    page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
    page.on('console', lambda m: page.errors.append(m.text) if m.type == 'error' and 'favicon' not in m.text else None)
    page.goto(URL + hash_)
    st = {'settings': ({'lang': lang} if lang else {}), 'planes': [PLANE], 'planeId': 'p1', 'orient': 'front'}
    page.evaluate("(s) => localStorage.setItem('%s', s)" % LS, json.dumps(st))
    page.reload(); page.wait_for_timeout(700)
    return page
def brays(page): return page.evaluate('window.__brays')
def tap_at(page, x, y): page.touchscreen.tap(x, y); page.wait_for_timeout(150)

with sync_playwright() as pw:
    browser = pw.chromium.launch(**LAUNCH, args=['--no-sandbox'])

    # ============ 1. Pixel (Android): il popup non compare e l'app si usa come sempre ============
    page = open_app(browser, PIXEL, 412, 915)
    G = page.evaluate(GEO)
    check('Android (Pixel): niente popup, l’app non è bloccata né nascosta (né inert né aria-hidden)', not G['shown'] and G['inert'] is False and G['aria'] is None, (G['shown'], G['inert'], G['aria']))
    check('Android: l’immagine dell’asino non viene nemmeno caricata (nessun «src»: non pesa sul telefono)', G['src'] is None, G['src'])
    page.tap('.tabbar button[data-tab="setup"]'); page.wait_for_timeout(250)
    ok_tab = page.evaluate("() => !document.querySelector('#tab-setup').hidden")
    page.tap('.tabbar button[data-tab="setup"]'); page.wait_for_timeout(250)
    ok_tab2 = page.evaluate("() => !document.querySelector('#tab-setup').hidden")
    page.tap('.tabbar button[data-tab="level"]'); page.wait_for_timeout(250)
    check('Android: si passa da una scheda all’altra (Impostazioni, Livella; V2.1: niente scheda Piani) toccando la barra', ok_tab and ok_tab2 and page.evaluate("() => !document.querySelector('#tab-level').hidden"))
    check('Android: nessun errore in console e il raglio non parte da solo', page.errors == [] and brays(page) == [], (page.errors, brays(page)))
    page.context.close()

    # ============ 2. Mac, Windows, Linux: niente popup ============
    for name, ua, plat, touch in (('Mac (Safari, nessuno schermo a tocco)', MAC, 'MacIntel', 0), ('Windows con schermo a tocco', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36', 'Win32', 10)):
        page = open_app(browser, ua, 1280, 800, 1, touch > 0, False, device(plat, touch))
        G = page.evaluate(GEO)
        check(name + ': niente popup, app libera', not G['shown'] and G['inert'] is False and G['src'] is None, (G['shown'], G['inert']))
        page.context.close()

    # ============ 3. iPhone: il popup, l'app bloccata, il raglio ============
    page = open_app(browser, IPHONE, 390, 664, 3, True, True, device('iPhone', 5))
    G = page.evaluate(GEO)
    check('iPhone: all’avvio compare il popup con l’asino (immagine caricata, 720 px)', G['shown'] and G['complete'] and G['natW'] == 720 and G['natH'] == 733 and (G['src'] or '').startswith('data:image/webp;base64'), (G['shown'], G['complete'], G['natW'], G['src']))
    b = G['btn']
    check('l’asino sta tutto nello schermo, centrato, con le proporzioni giuste (720:733) e grande (almeno il 90% della larghezza libera)', b[0] >= 0 and b[2] <= G['vw'] and b[1] >= 0 and b[3] <= G['vh'] and abs((b[0] + b[2]) / 2 - G['vw'] / 2) <= 1 and abs(b[4] / b[5] - 720 / 733) < 0.01 and b[4] >= 0.9 * (G['vw'] - 32), b)
    alpha = float(G['bg'].replace('rgba(', '').replace(')', '').split(',')[3]) if G['bg'].startswith('rgba') else 1.0
    check('l’app resta visibile sullo sfondo (sfondo del popup semitrasparente, la livella ha ancora le sue misure)', 0.3 < alpha < 0.9 and G['rig'][4] > 100, (G['bg'], G['rig']))
    check('l’app è ferma: inert e nascosta ai lettori di schermo (aria-hidden)', G['inert'] is True and G['aria'] == 'true', (G['inert'], G['aria']))
    NI = page.evaluate(NOINERT)
    check('non ci si arriva: in ogni punto delle due schede della barra e della livella c’è il popup, non l’app (anche togliendo «inert» per prova: il popup sta sopra anche per ordine di sovrapposizione)',
          all(G['tabsCovered']) and G['rigCovered'] and len(G['tabsCovered']) == 2 and all(NI['tabs']) and len(NI['tabs']) == 2 and NI['rig'], (G['tabsCovered'], G['rigCovered'], NI))
    # provare a usare l'app: toccare la scheda «Impostazioni» (dove si vedrebbe) non fa nulla
    tabs = page.evaluate("() => [...document.querySelectorAll('.tabbar button')].map(t => { const r = t.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; })")
    tap_at(page, *tabs[1]); tap_at(page, *tabs[0])
    G = page.evaluate(GEO)
    check('toccare la barra delle schede non cambia scheda: si resta su «Livella» e il popup è ancora lì', G['shown'] and G['tabLevel'] and not G['tabSetup'], (G['shown'], G['tabLevel'], G['tabSetup']))
    # non si chiude: tocco sullo sfondo, Esc, Tab
    tap_at(page, 6, 6); tap_at(page, G['vw'] - 6, G['vh'] - 6)
    page.keyboard.press('Escape'); page.keyboard.press('Tab'); page.keyboard.press('Tab'); page.keyboard.press('Shift+Tab'); page.wait_for_timeout(150)
    G = page.evaluate(GEO)
    check('il popup non si chiude (tocco sullo sfondo, Esc, Tab): resta lì, la tastiera resta sull’asino, nessun raglio', G['shown'] and G['active'] == 'iosDonkey' and brays(page) == [], (G['shown'], G['active'], brays(page)))
    # il tocco sull'asino: il raglio
    c = G['btn']; tap_at(page, (c[0] + c[2]) / 2, (c[1] + c[3]) / 2); page.wait_for_timeout(1200)
    br = brays(page)
    check('toccando l’asino si sente il raglio (parte il suono del raglio, lungo più di mezzo secondo)', len(br) == 1 and (br[0]['dur'] or 0) > 0.5, br)
    check('dopo il tocco il popup è ancora lì e l’app resta ferma', page.evaluate(GEO)['shown'] and page.evaluate(GEO)['inert'] is True)
    tap_at(page, (c[0] + c[2]) / 2, (c[1] + c[3]) / 2); page.wait_for_timeout(600)
    check('un altro tocco: il raglio riparte (ogni tocco un raglio)', len(brays(page)) == 2, brays(page))
    page.keyboard.press('Enter'); page.wait_for_timeout(600)
    check('con la tastiera (Invio sull’asino) il raglio parte lo stesso', len(brays(page)) == 3, brays(page))
    check('nessun errore in console', page.errors == [], page.errors)
    page.reload(); page.wait_for_timeout(700)
    G = page.evaluate(GEO)
    check('non si ricorda niente: riaprendo l’app il popup compare di nuovo (stesso asino, app ferma)', G['shown'] and G['inert'] is True and G['complete'], (G['shown'], G['inert']))
    import re
    keys = list(settings(page).keys())
    check('il popup non scrive nulla fra i dati salvati (nessuna impostazione nuova; i piani restano com’erano)', not any(re.search('ios|gate|donkey|asino', k, re.I) for k in keys) and stored(page)['planes'][0]['id'] == 'p1', keys)
    page.context.close()

    # ============ 4. iPhone in orizzontale, iPhone in inglese, iPhone piccolo ============
    page = open_app(browser, IPHONE, 844, 390, 3, True, True, device('iPhone', 5))
    G = page.evaluate(GEO); b = G['btn']
    check('iPhone in orizzontale (844×390): l’asino sta tutto nello schermo (alto al massimo quanto lo schermo meno i margini)', G['shown'] and b[1] >= 0 and b[3] <= G['vh'] and b[0] >= 0 and b[2] <= G['vw'] and b[5] <= G['vh'] - 32 + 0.5 and abs(b[4] / b[5] - 720 / 733) < 0.01, b)
    page.context.close()
    page = open_app(browser, IPHONE, 320, 568, 2, True, True, device('iPhone', 5))
    G = page.evaluate(GEO); b = G['btn']
    check('iPhone piccolo (320×568): l’asino sta tutto nello schermo', G['shown'] and b[0] >= 0 and b[2] <= G['vw'] and b[1] >= 0 and b[3] <= G['vh'] and abs(b[4] / b[5] - 720 / 733) < 0.01, b)
    page.context.close()
    page = open_app(browser, IPHONE, 390, 664, 3, True, True, device('iPhone', 5), lang='en')
    G = page.evaluate(GEO)
    check('inglese: l’etichetta per i lettori di schermo è in inglese («Donkey with sunglasses…»)', G['shown'] and (G['label'] or '').startswith('Donkey with sunglasses: “Sorry, I only work with Android!”'), G['label'])
    page.context.close()
    page = open_app(browser, IPHONE, 390, 664, 3, True, True, device('iPhone', 5))
    G = page.evaluate(GEO)
    check('italiano: l’etichetta per i lettori di schermo è in italiano (dice anche di toccare per il raglio)', (G['label'] or '').startswith('Ciuchino con gli occhiali da sole') and 'raglio' in G['label'], G['label'])
    page.context.close()

    # ============ 5. iPad moderno (si presenta come un Mac, ma ha lo schermo a tocco) ============
    page = open_app(browser, MAC, 820, 1180, 2, True, True, device('MacIntel', 5))
    G = page.evaluate(GEO); b = G['btn']
    check('iPad moderno (nome da Mac + schermo a tocco): compare il popup, l’app è ferma', G['shown'] and G['inert'] is True and G['complete'], (G['shown'], G['inert']))
    check('iPad: l’asino è grande ma non enorme (al massimo 560 px), centrato e tutto nello schermo', b[4] <= 560.5 and b[4] >= 500 and abs((b[0] + b[2]) / 2 - G['vw'] / 2) <= 1 and b[1] >= 0 and b[3] <= G['vh'], b)
    NI = page.evaluate(NOINERT)
    check('iPad: tutte e due le schede (V2.1: niente scheda Piani) sono coperte dal popup (anche togliendo «inert» per prova: conta l’ordine di sovrapposizione)', all(G['tabsCovered']) and all(NI['tabs']) and len(NI['tabs']) == 2, (G['tabsCovered'], NI))
    page.context.close()
    page = open_app(browser, IPHONE.replace('iPhone; CPU iPhone OS', 'iPad; CPU OS'), 820, 1180, 2, True, True, device('iPad', 5))
    check('iPad con il nome all’antica («iPad» nel nome del browser): compare il popup', page.evaluate(GEO)['shown'])
    page.context.close()

    # ============ 6. «#iphone» per vedere il popup su Android o sul computer ============
    page = open_app(browser, PIXEL, 412, 915, hash_='#iphone')
    G = page.evaluate(GEO)
    check('con «#iphone» in fondo all’indirizzo il popup compare anche su Android (per vederlo senza un iPhone)', G['shown'] and G['inert'] is True and G['complete'], (G['shown'], G['inert']))
    c = G['btn']; tap_at(page, (c[0] + c[2]) / 2, (c[1] + c[3]) / 2); page.wait_for_timeout(1200)
    check('...e toccando l’asino si sente il raglio', len(brays(page)) == 1, brays(page))
    page.context.close()
    page = open_app(browser, PIXEL, 412, 915, hash_='#altro')
    check('con un altro «#» (non «#iphone») su Android non cambia niente: niente popup', not page.evaluate(GEO)['shown'])
    page.context.close()

    browser.close()

check.done()
