"""Versione 1.5: tema chiaro o scuro, a scelta in Impostazioni.
  - l'app parte SEMPRE scura, anche se il telefono è in tema chiaro; e se il telefono cambia tema mentre l'app è aperta, non cambia niente;
  - in Impostazioni, fra «Lingua» e «Visualizzazione», il riquadro «Tema» con due scelte: Scuro e Chiaro (tocco, mouse e tastiera);
  - la scelta si salva e resta alla riapertura; il primo disegno è già del tema giusto (lo prova una copia della pagina senza il programma principale);
  - ogni valore salvato che non sia esattamente «light» dà lo scuro; dati rovinati o memoria bloccata non fanno errori;
  - italiano e inglese: nomi del tema tradotti, tema invariato cambiando lingua;
  - «Ripristina impostazioni predefinite» e il ripristino di una copia di sicurezza non cambiano il tema (come per la lingua);
    la copia di sicurezza però contiene il tema;
  - 320, 360 e 412 px, tema scuro e chiaro, italiano e inglese: niente scorrimento di lato, pulsanti alti almeno 44 px, contrasto di testo e icone;
  - la prova della prova: lo script theme_script() di _paths.py (che fa girare in chiaro le altre prove) fa quello che dice.
Il telefono è finto (Chrome del computer con la sua modalità «tema chiaro/scuro del sistema»): su un telefono vero non è provato."""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json
from uihelp import *
from playwright.sync_api import sync_playwright

check = Checker()
DARK_BG, LIGHT_BG = 'rgb(13, 19, 16)', 'rgb(237, 241, 236)'          # #0D1310 e #EDF1EC
DARK_INK, LIGHT_INK = 'rgb(230, 238, 232)', 'rgb(22, 34, 28)'         # #E6EEE8 e #16221C
# le impostazioni di serie dell'app (DEFAULTS nel codice): ogni salvataggio dell'app le contiene tutte
DEFAULTS = {'wheelbase': 330, 'track': 170, 'step': 2.5, 'maxLift': 10, 'preset': 'custom', 'wedges': 3, 'tol': 0.7, 'alerts': False, 'bray': False, 'wake': True, 'invert': False, 'view': 'portrait', 'lang': 'it', 'theme': 'dark', 'drive': True, 'skin': 'classic'}
EXPECT = {'dark': (DARK_BG, DARK_INK, '#0D1310'), 'light': (LIGHT_BG, LIGHT_INK, '#EDF1EC')}   # sfondo, testo, colore della barra del browser

# conta le scritture nel salvataggio dell'app (ogni scrittura è un pezzo di testo in window.__sets)
COUNT = """(() => { window.__sets = []; const o = Storage.prototype.setItem;
  Storage.prototype.setItem = function (k, v) { if (k === 'camper-in-piano.v1') window.__sets.push(v); return o.apply(this, arguments); }; })();"""
# memoria locale bloccata come in una finestra privata molto severa: già solo toccare window.localStorage dà errore
BLOCK = """(() => { try { Object.defineProperty(window, 'localStorage', { configurable: true, get() { throw new DOMException('The operation is insecure.', 'SecurityError'); } }); } catch (e) { } })();"""

THEME = "document.documentElement.getAttribute('data-theme')"
BG = "getComputedStyle(document.body).backgroundColor"
INK = "getComputedStyle(document.body).color"
PHONE = "matchMedia('(prefers-color-scheme: light)').matches ? 'light' : (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : '?')"
METAS = """() => ({ cs: [...document.querySelectorAll('meta[name="color-scheme"]')].map(m => m.getAttribute('content')),
  tc: [...document.querySelectorAll('meta[name="theme-color"]')].map(m => m.getAttribute('content')), root: getComputedStyle(document.documentElement).colorScheme })"""
SEG = "() => [...document.querySelectorAll('#themeSeg button')].map(b => [b.dataset.th, b.getAttribute('aria-checked'), b.textContent.trim()])"
RAW = "localStorage.getItem('%s')" % LS

def make(browser, w=412, h=915, scheme='light', state=None, raw=None, init=()):
    """Una pagina nuova in un contesto nuovo. Senza state né raw è il PRIMO AVVIO (niente salvato). Niente theme_script: qui il tema lo decide l'app."""
    ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT', color_scheme=scheme)
    for s in init: ctx.add_init_script(s)
    page = ctx.new_page(); page.errors = []
    page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
    page.on('console', lambda m: page.errors.append(m.text) if m.type == 'error' and 'favicon' not in m.text else None)
    page.goto(URL)
    if state is not None or raw is not None: put(page, state, raw)
    else: page.wait_for_timeout(500)
    return page

def put(page, state=None, raw=None, wait=500):
    """Scrive il salvataggio (uno stato, oppure un testo qualunque con raw) e ricarica la pagina."""
    page.evaluate("([k, s]) => localStorage.setItem(k, s)", [LS, raw if raw is not None else json.dumps(state)])
    page.wait_for_timeout(100); page.reload(); page.wait_for_timeout(wait)   # la pausa: la memoria di Chrome non passa subito da una pagina alla successiva

def base(**settings): return {'settings': settings, 'planes': [PLANE], 'planeId': 'p1', 'orient': 'front'}
def th_btn(page, th): return page.locator(f'#themeSeg button[data-th="{th}"]')
def go_setup(page): tab(page, 'setup'); page.wait_for_timeout(150)
def sets(page): return page.evaluate('window.__sets.length')

def seen(page):
    m = page.evaluate(METAS)
    return {'theme': page.evaluate(THEME), 'bg': page.evaluate(BG), 'ink': page.evaluate(INK), 'cs': m['cs'], 'tc': m['tc'], 'root': m['root'], 'seg': page.evaluate(SEG)}
def is_th(page, th):
    """True se la pagina è tutta del tema th: data-theme, sfondo, testo, schema dei controlli, colore della barra, scelta attiva."""
    s = seen(page); bg, ink, bar = EXPECT[th]
    on = [x[0] for x in s['seg'] if x[1] == 'true']
    return s['theme'] == th and s['bg'] == bg and s['ink'] == ink and s['cs'] == [th] and s['tc'] == [bar] and s['root'] == th and on == [th], s
def is_check(name, page, th):
    ok, s = is_th(page, th)
    check(name, ok, '' if ok else s)

# misure del riquadro «Tema» (nella scheda Impostazioni aperta)
GEO = """() => {
  const q = s => document.querySelector(s), vw = innerWidth;
  const r = e => { const x = e.getBoundingClientRect(); return [x.left, x.top, x.right, x.bottom, x.width, x.height]; };
  const rgb = s => (s.match(/[\\d.]+/g) || []).map(Number);
  const lin = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
  const L = a => 0.2126 * lin(a[0]) + 0.7152 * lin(a[1]) + 0.0722 * lin(a[2]);
  const cr = (a, c) => { const x = L(a), y = L(c); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const btns = [...document.querySelectorAll('#themeSeg button')].map(b => {
    const cs = getComputedStyle(b), sp = b.querySelector('span'), sv = b.querySelector('svg');
    return { th: b.dataset.th, label: sp.textContent.trim(), rect: r(b), scroll: [b.scrollWidth, b.clientWidth, b.scrollHeight, b.clientHeight], svg: r(sv),
             text: cr(rgb(getComputedStyle(sp).color), rgb(cs.backgroundColor)), icon: cr(rgb(getComputedStyle(sv).stroke), rgb(cs.backgroundColor)), on: b.getAttribute('aria-checked') };
  });
  return { vw, docW: document.documentElement.scrollWidth, bodyW: document.body.scrollWidth, lang: r(q('#langPanel')), theme: r(q('#themePanel')), view: r(q('#viewPanel')),
           h2: q('#themePanel h2').textContent.trim(), aria: q('#themeSeg').getAttribute('aria-label'), btns }; }"""

def head_only_copy():
    """Una copia di index.html SENZA il programma principale (resta solo il piccolo script nella testa): serve a provare il primo disegno."""
    html = open(os.path.join(REL_DIR, 'index.html'), encoding='utf-8').read()
    i = html.index('// ==== I18N START ====')
    a = html.rfind('<script>', 0, i); b = html.index('</script>', i) + len('</script>')
    out = os.path.join(UI_OUT, 'tema_solo_testa.html')
    with open(out, 'w', encoding='utf-8') as f: f.write(html[:a] + html[b:])
    return html, out

with sync_playwright() as pw:
    browser = pw.chromium.launch(**LAUNCH, args=['--no-sandbox'])
    SRC, HEAD_ONLY = head_only_copy()

    # ================= 0. Il file: niente più tema del telefono nel codice =================
    check('nel file non c’è più nessuna regola «prefers-color-scheme» (il tema non segue più il telefono)', 'prefers-color-scheme' not in SRC)
    check('nella testa c’è un solo «theme-color» e un solo «color-scheme» (due colori della barra sarebbero ambigui)', len(re.findall(r'<meta name="theme-color"', SRC)) == 1 and len(re.findall(r'<meta name="color-scheme"', SRC)) == 1)
    check('il tema chiaro si accende con un solo selettore, :root[data-theme="light"]; lo scuro è il :root di serie', SRC.count(':root[data-theme="light"]{') == 1 and SRC.count('\n:root{') == 1)

    # ================= 1. Primo avvio: scuro, con il telefono in chiaro e in scuro =================
    for scheme in ('light', 'dark'):
        page = make(browser, scheme=scheme)
        check(f'telefono in tema {scheme}: la prova è vera (il browser dichiara davvero «{scheme}»)', page.evaluate(PHONE) == scheme, page.evaluate(PHONE))
        is_check(f'telefono {scheme}, primo avvio: l’app parte SCURA (data-theme, sfondo, testo, schema dei controlli, barra del browser, scelta «Scuro»)', page, 'dark')
        raw = page.evaluate(RAW)
        saved = json.loads(raw)['settings'].get('theme') if raw else None
        check(f'telefono {scheme}, primo avvio: se l’app salva qualcosa all’avvio, il tema salvato è «dark» (mai «light»)', saved in (None, 'dark'), raw)
        check(f'telefono {scheme}: nessun errore in console', page.errors == [], page.errors)
        page.context.close()

    # ================= 2. Il tema del telefono non conta, nemmeno cambiandolo ad app aperta =================
    page = make(browser, scheme='light')
    page.emulate_media(color_scheme='dark'); page.wait_for_timeout(300)
    is_check('il telefono passa a scuro con l’app aperta: l’app resta scura', page, 'dark')
    page.emulate_media(color_scheme='light'); page.wait_for_timeout(300)
    is_check('il telefono torna a chiaro: l’app resta scura', page, 'dark')
    go_setup(page); page.tap('#themeSeg button[data-th="light"]'); page.wait_for_timeout(250)
    page.emulate_media(color_scheme='dark'); page.wait_for_timeout(300)
    is_check('scelto «Chiaro» e il telefono passa a scuro: l’app resta chiara', page, 'light')
    page.emulate_media(color_scheme='no-preference'); page.wait_for_timeout(300)
    is_check('il telefono non dice più niente («no-preference»): l’app resta chiara', page, 'light')
    page.reload(); page.wait_for_timeout(500)
    is_check('dopo la riapertura con il telefono in tema diverso (qui «no-preference»): l’app è ancora chiara', page, 'light')
    page.context.close()

    # ================= 3. Il riquadro «Tema» in Impostazioni =================
    page = make(browser, scheme='light'); go_setup(page)
    P = page.evaluate("""() => { const q = s => document.querySelector(s);
      return { n: document.querySelectorAll('#themePanel').length, inSetup: !!q('#themePanel').closest('#tab-setup'), h2: q('#themePanel h2').textContent.trim(),
        aria: q('#themeSeg').getAttribute('aria-label'), role: q('#themeSeg').getAttribute('role'),
        btns: [...document.querySelectorAll('#themeSeg button')].map(b => [b.dataset.th, b.getAttribute('role'), b.type, b.textContent.trim(), !!b.querySelector('svg[aria-hidden="true"]')]),
        order: [...q('#tab-setup').querySelectorAll(':scope > .panel')].map(p => p.id || '·').slice(0, 4) }; }""")
    check('il riquadro «Tema» c’è una volta sola ed è nella scheda Impostazioni', P['n'] == 1 and P['inSetup'], P)
    check('V2.1: sta fra «Piani» e «Visualizzazione» (i primi riquadri: Lingua, Piani, Tema, Visualizzazione)', P['order'] == ['langPanel', 'planePanel', 'themePanel', 'viewPanel'], P['order'])
    check('titolo «Tema», gruppo di scelte per i lettori di schermo «Tema dell’app»', P['h2'] == 'Tema' and P['aria'] == 'Tema dell’app' and P['role'] == 'radiogroup', (P['h2'], P['aria'], P['role']))
    check('due scelte, nell’ordine Scuro e Chiaro: pulsanti veri (type=button, role=radio) con icona (nascosta ai lettori di schermo)',
          P['btns'] == [['dark', 'radio', 'button', 'Scuro', True], ['light', 'radio', 'button', 'Chiaro', True]], P['btns'])
    check('in nessun’altra scheda c’è un riquadro del tema', page.evaluate("() => [...document.querySelectorAll('.tab')].filter(t => t.id !== 'tab-setup' && t.querySelector('#themeSeg')).length") == 0)
    page.context.close()

    # ================= 4. L'interruttore: tocco, mouse, tastiera =================
    page = make(browser, scheme='light', init=[COUNT], state=base(wedges=2, tol=1.3, alerts=True)); go_setup(page)
    want = {**DEFAULTS, 'wedges': 2, 'tol': 1.3, 'alerts': True}   # la prova ha messo 3 voci; il resto è di serie
    page.evaluate('window.__sets = []')
    is_check('parte scuro (con il telefono chiaro)', page, 'dark')
    page.tap('#themeSeg button[data-th="light"]'); page.wait_for_timeout(250)
    is_check('un tocco su «Chiaro»: tutta l’app diventa chiara (data-theme, sfondo, testo, schema dei controlli, barra del browser, scelta attiva)', page, 'light')
    check('...e il salvataggio dice «light»; scritto una volta sola', settings(page).get('theme') == 'light' and sets(page) == 1, (settings(page), sets(page)))
    check('...e tutte le altre impostazioni sono rimaste come erano (2 cunei, tolleranza 1,3°, avvisi accesi, il resto di serie)', settings(page) == {**want, 'theme': 'light'}, settings(page))
    page.tap('#themeSeg button[data-th="light"]'); page.wait_for_timeout(250)
    check('un secondo tocco sulla scelta già attiva non cambia niente e non scrive di nuovo nel salvataggio', sets(page) == 1 and settings(page)['theme'] == 'light', (sets(page), settings(page)))
    is_check('...e l’app resta chiara', page, 'light')
    page.click('#themeSeg button[data-th="dark"]'); page.wait_for_timeout(250)
    is_check('un clic del mouse su «Scuro»: torna tutto scuro', page, 'dark')
    check('...e il salvataggio dice «dark» (scritto la seconda volta)', settings(page).get('theme') == 'dark' and sets(page) == 2, (settings(page), sets(page)))
    page.focus('#themeSeg button[data-th="light"]'); page.keyboard.press('Enter'); page.wait_for_timeout(250)
    is_check('tastiera: Invio su «Chiaro» lo sceglie', page, 'light')
    page.focus('#themeSeg button[data-th="dark"]'); page.keyboard.press('Space'); page.wait_for_timeout(250)
    is_check('tastiera: Spazio su «Scuro» lo sceglie', page, 'dark')
    check('...dopo tutti questi cambi di tema le altre impostazioni sono ancora quelle di prima', settings(page) == {**want, 'theme': 'dark'}, settings(page))
    check('...il piano salvato non è stato toccato', stored(page)['planes'][0]['id'] == 'p1' and stored(page)['planeId'] == 'p1', stored(page)['planes'])
    check('nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    # ================= 5. Resta dopo la chiusura, e il primo disegno è già giusto =================
    page = make(browser, scheme='dark'); go_setup(page)
    page.tap('#themeSeg button[data-th="light"]'); page.wait_for_timeout(250)
    page.reload(); page.wait_for_timeout(500)
    is_check('«Chiaro» scelto, pagina richiusa e riaperta (con il telefono in scuro): l’app è chiara', page, 'light')
    go_setup(page)
    check('...e in Impostazioni la scelta attiva è «Chiaro»', page.get_attribute('#themeSeg button[data-th="light"]', 'aria-checked') == 'true' and page.get_attribute('#themeSeg button[data-th="dark"]', 'aria-checked') == 'false')
    # la copia senza il programma principale: se è già chiara, a dirlo è lo script nella testa, prima del primo disegno
    page.goto('file://' + HEAD_ONLY); page.wait_for_timeout(300)
    check('copia SENZA il programma principale (nessuna scelta costruita): con «light» salvato è già chiara al primo disegno', page.evaluate("document.querySelectorAll('#themeSeg button').length") == 0 and page.evaluate(THEME) == 'light' and page.evaluate(BG) == LIGHT_BG, (page.evaluate(THEME), page.evaluate(BG)))
    for v, label in (('dark', 'con «dark» salvato'), ('Light', 'con «Light» (maiuscola) salvato'), (None, 'senza tema salvato')):
        st = base() if v is None else base(theme=v)
        page.goto(URL); page.evaluate("([k, s]) => localStorage.setItem(k, s)", [LS, json.dumps(st)])
        page.goto('file://' + HEAD_ONLY); page.wait_for_timeout(250)
        check(f'copia SENZA il programma principale, {label}: resta scura (nessun lampo chiaro)', page.evaluate(THEME) in (None, 'dark') and page.evaluate(BG) == DARK_BG, (page.evaluate(THEME), page.evaluate(BG)))
    page.context.close()

    # ================= 6. Valori salvati strani: tutto ciò che non è «light» è scuro =================
    page = make(browser, scheme='light')
    for label, v in (('«Light» con la maiuscola', 'Light'), ('«LIGHT»', 'LIGHT'), ('« light» con uno spazio', ' light'), ('«light » con uno spazio dopo', 'light '), ('«chiaro» (italiano)', 'chiaro'),
                     ('«auto»', 'auto'), ('«system»', 'system'), ('il numero 1', 1), ('true', True), ('null', None), ('un oggetto vuoto', {}), ('una lista', ['light']), ('«dark»', 'dark')):
        put(page, base(theme=v), wait=400)
        ok, s = is_th(page, 'dark')
        check(f'tema salvato {label}: l’app è scura (e «Scuro» è la scelta attiva)', ok and page.errors == [], (s, page.errors))
    put(page, base(theme='light'), wait=400)
    is_check('controllo positivo: «light» scritto giusto → chiaro', page, 'light')
    for label, st in (('«settings» è un testo', {'settings': 'light', 'planes': []}), ('«settings» è una lista', {'settings': ['light'], 'planes': []}), ('«settings» è null', {'settings': None, 'planes': []}),
                      ('«settings» manca', {'planes': []}), ('tutto il salvataggio è una lista', ['light']), ('tutto il salvataggio è il numero 5', 5)):
        put(page, st, wait=400)
        ok, s = is_th(page, 'dark')
        check(f'salvataggio strano ({label}): l’app è scura, senza errori', ok and page.errors == [], (s, page.errors))
    for label, raw in (('JSON troncato', '{"settings": {"theme": "light"'), ('testo che non è JSON', 'light'), ('«null»', 'null'), ('stringa vuota', '')):
        put(page, raw=raw, wait=400)
        ok, s = is_th(page, 'dark')
        check(f'salvataggio rovinato ({label}): l’app parte scura, senza errori', ok and page.errors == [], (s, page.errors))
    page.context.close()

    # ================= 7. Memoria del telefono bloccata =================
    page = make(browser, scheme='light', init=[BLOCK])
    is_check('memoria bloccata: l’app parte scura lo stesso', page, 'dark')
    check('...senza nessun errore (nemmeno dallo script nella testa)', page.errors == [], page.errors)
    check('...e l’app avvisa che il salvataggio non funziona (come prima)', page.evaluate("!document.getElementById('storeWarn').hidden") is True)
    go_setup(page); page.tap('#themeSeg button[data-th="light"]'); page.wait_for_timeout(250)
    is_check('memoria bloccata: «Chiaro» vale per la sessione (si vede subito)', page, 'light')
    page.tap('#themeSeg button[data-th="dark"]'); page.wait_for_timeout(250)
    is_check('...e «Scuro» lo riporta com’era', page, 'dark')
    check('...senza errori in console', page.errors == [], page.errors)
    page.context.close()

    # ================= 8. Italiano e inglese =================
    page = make(browser, scheme='light', state=base(theme='light')); go_setup(page)
    is_check('parte dal chiaro, in italiano', page, 'light')
    page.tap('#langSeg button[data-lang="en"]'); page.wait_for_timeout(500)
    G = page.evaluate(GEO)
    check('inglese: titolo «Theme», gruppo «App theme», scelte «Dark» e «Light»', (G['h2'], G['aria'], [b['label'] for b in G['btns']]) == ('Theme', 'App theme', ['Dark', 'Light']), (G['h2'], G['aria'], [b['label'] for b in G['btns']]))
    is_check('inglese: cambiare lingua non cambia il tema (resta chiaro, scelta «Light» attiva)', page, 'light')
    check('inglese: nessun testo senza traduzione in tutta l’app', page.evaluate('window.__i18nMiss || []') == [], page.evaluate('window.__i18nMiss || []'))
    page.tap('#themeSeg button[data-th="dark"]'); page.wait_for_timeout(250)
    is_check('inglese: «Dark» → scuro', page, 'dark')
    page.reload(); page.wait_for_timeout(500)
    check('inglese: dopo la riapertura la lingua e il tema scelti restano (inglese, scuro)', stored(page)['settings']['lang'] == 'en' and stored(page)['settings']['theme'] == 'dark' and page.evaluate(THEME) == 'dark')
    go_setup(page); page.tap('#themeSeg button[data-th="light"]'); page.wait_for_timeout(250)
    page.tap('#langSeg button[data-lang="it"]'); page.wait_for_timeout(500)
    G = page.evaluate(GEO)
    check('di nuovo italiano: «Tema», «Tema dell’app», «Scuro», «Chiaro», e il tema scelto (chiaro) è rimasto', (G['h2'], G['aria'], [b['label'] for b in G['btns']]) == ('Tema', 'Tema dell’app', ['Scuro', 'Chiaro']) and is_th(page, 'light')[0], G)
    check('nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    # ================= 9. «Ripristina impostazioni predefinite» e copia di sicurezza =================
    page = make(browser, scheme='dark', state=base(theme='light', lang='en', tol=1.3, wedges=2, alerts=True, invert=True)); go_setup(page)
    page.click('#resetBtn'); page.click('#resetBtn'); page.wait_for_timeout(300)
    s = settings(page)
    check('«Ripristina» riporta le impostazioni di serie (tolleranza 0,7°, 3 cunei, avvisi spenti, non invertita)…', (s['tol'], s['wedges'], s['alerts'], s['invert']) == (0.7, 3, False, False), s)
    check('…ma lascia la lingua (inglese) e il tema (chiaro) scelti', (s['lang'], s['theme']) == ('en', 'light') and is_th(page, 'light')[0], s)
    page.tap('#themeSeg button[data-th="dark"]'); page.wait_for_timeout(250)
    page.click('#resetBtn'); page.click('#resetBtn'); page.wait_for_timeout(300)
    check('…e con «dark» scelto, dopo il ripristino resta «dark»', settings(page)['theme'] == 'dark' and is_th(page, 'dark')[0], settings(page))
    check('nessun errore in console (ripristino)', page.errors == [], page.errors)
    page.context.close()

    page = make(browser, scheme='dark', state=base(theme='light', tol=1.1))
    tab(page, 'setup'); page.click('#tab-setup details summary')
    bk = json.loads(page.input_value('#bkOut'))
    check('copia di sicurezza: contiene il tema (light) insieme al resto delle impostazioni', bk['settings'].get('theme') == 'light' and bk['settings']['tol'] == 1.1 and bk['app'] == 'camper-in-piano', bk['settings'])
    DV = bk['dv']
    # copia arrivata da un altro telefono: chiara, mentre qui è scuro
    other = {'app': 'camper-in-piano', 'v': 2, 'dv': DV, 'settings': {'theme': 'dark', 'tol': 1.8, 'wedges': 2}, 'planes': [], 'ext': {}}
    page.fill('#bkIn', json.dumps(other)); page.click('#bkImport'); page.wait_for_timeout(300)
    s = settings(page)
    check('ripristino di una copia con tema «dark» mentre qui è «light»: le altre impostazioni arrivano (tolleranza 1,8°, 2 cunei)…', (s['tol'], s['wedges']) == (1.8, 2), s)
    check('…ma il tema di questo telefono non cambia (resta «light», e l’app resta chiara)', s['theme'] == 'light' and is_th(page, 'light')[0], s)
    other['settings']['theme'] = 'light'
    go_setup(page); page.tap('#themeSeg button[data-th="dark"]'); page.wait_for_timeout(250)
    tab(page, 'setup'); page.fill('#bkIn', json.dumps(other)); page.click('#bkImport'); page.wait_for_timeout(300)
    s = settings(page)
    check('ripristino di una copia con tema «light» mentre qui è «dark»: il tema di questo telefono resta «dark»', s['theme'] == 'dark' and is_th(page, 'dark')[0], s)
    old = {'app': 'camper-in-piano', 'v': 2, 'dv': DV, 'settings': {'tol': 0.9}, 'planes': [], 'ext': {}}   # come una copia della V1.4: senza «theme»
    page.fill('#bkIn', json.dumps(old)); page.click('#bkImport'); page.wait_for_timeout(300)
    s = settings(page)
    check('ripristino di una copia della V1.4 (senza il tema): il tema di questo telefono non cambia (dark) e il resto arriva (tolleranza 0,9°)', s['theme'] == 'dark' and s['tol'] == 0.9 and is_th(page, 'dark')[0], s)
    junk = {'app': 'camper-in-piano', 'v': 2, 'dv': DV, 'settings': {'theme': {'x': 1}, 'tol': 1.0}, 'planes': [], 'ext': {}}
    page.fill('#bkIn', json.dumps(junk)); page.click('#bkImport'); page.wait_for_timeout(300)
    check('ripristino di una copia con un tema senza senso: il tema di questo telefono non cambia', settings(page)['theme'] == 'dark' and is_th(page, 'dark')[0], settings(page))
    check('nessun errore in console (copia di sicurezza)', page.errors == [], page.errors)
    page.context.close()

    # ================= 10. Tutte le misure di schermo, scuro e chiaro, italiano e inglese =================
    for th in ('dark', 'light'):
        for lang in ('it', 'en'):
            for w, h in ((320, 568), (360, 740), (412, 915)):
                page = make(browser, w, h, 'light' if th == 'dark' else 'dark', state=base(theme=th, lang=lang))   # il telefono ha il tema opposto: non deve contare
                go_setup(page)
                G = page.evaluate(GEO); tag = f'{"scuro" if th == "dark" else "chiaro"} {lang} {w}×{h}'
                check(f'{tag}: l’app è del tema scelto, non di quello del telefono', is_th(page, th)[0], is_th(page, th)[1])
                btns = G['btns']
                check(f'{tag}: niente scorrimento di lato (pagina {G["docW"]} px su {G["vw"]})', G['docW'] <= G['vw'] and G['bodyW'] <= G['vw'], (G['docW'], G['bodyW'], G['vw']))
                check(f'{tag}: il riquadro e le due scelte stanno nello schermo, una accanto all’altra', G['theme'][0] >= 0 and G['theme'][2] <= G['vw'] + 0.5 and all(b['rect'][0] >= 0 and b['rect'][2] <= G['vw'] + 0.5 for b in btns) and abs(btns[0]['rect'][1] - btns[1]['rect'][1]) < 1 and btns[0]['rect'][2] <= btns[1]['rect'][0], (G['theme'], [b['rect'] for b in btns]))
                check(f'{tag}: ogni scelta è larga e alta almeno 44 px (si prende col dito)', all(b['rect'][4] >= 44 and b['rect'][5] >= 44 for b in btns), [b['rect'][4:] for b in btns])
                check(f'{tag}: il testo e l’icona non sono tagliati', all(b['scroll'][0] <= b['scroll'][1] + 1 and b['scroll'][2] <= b['scroll'][3] + 1 for b in btns), [b['scroll'] for b in btns])
                check(f'{tag}: i testi sono quelli della lingua ({"Scuro/Chiaro" if lang == "it" else "Dark/Light"})', [b['label'] for b in btns] == (['Scuro', 'Chiaro'] if lang == 'it' else ['Dark', 'Light']), [b['label'] for b in btns])
                check(f'{tag}: ordine in verticale Lingua, Tema, Visualizzazione, senza sovrapporsi', G['lang'][3] < G['theme'][1] and G['theme'][3] < G['view'][1], (G['lang'][3], G['theme'][1:4:2], G['view'][1]))
                check(f'{tag}: il testo si legge (contrasto almeno 4,5:1: {min(b["text"] for b in btns):.1f}) e l’icona si vede (almeno 3:1: {min(b["icon"] for b in btns):.1f}), nella scelta attiva e in quella no', all(b['text'] >= 4.5 and b['icon'] >= 3 for b in btns), [(b['th'], round(b['text'], 2), round(b['icon'], 2)) for b in btns])
                page.context.close()

    # ================= 11. I colori sono quelli di sempre =================
    VARS = ['--bg', '--panel', '--ink', '--ink-2', '--rule', '--vial', '--vial-edge', '--bubble', '--go', '--go-bg', '--lift', '--lift-bg', '--warn', '--stop', '--stop-bg', '--btn', '--btn-ink', '--tyre']
    WANT = {'dark': ['#0D1310', '#16201A', '#E6EEE8', '#9BAEA2', '#27352C', '#6E8420', '#A7BE3A', '#F2F8CF', '#4BD488', '#11301F', '#FF8A3D', '#3B2312', '#FDBA74', '#FF7085', '#3A121A', '#E6EEE8', '#0D1310', '#62786A'],
            'light': ['#EDF1EC', '#FAFBF8', '#16221C', '#4F6158', '#CBD6CE', '#D9E77A', '#8FA52C', '#FBFFE6', '#17803F', '#D9F2E2', '#C84700', '#FFE6D4', '#9A3412', '#C0102B', '#FFE4E8', '#16221C', '#FAFBF8', '#16221C']}
    for th in ('dark', 'light'):
        page = make(browser, scheme='light', state=base(theme=th))
        got = page.evaluate("(v) => v.map(n => getComputedStyle(document.documentElement).getPropertyValue(n).trim().toUpperCase())", VARS)
        check(f'tema {"scuro" if th == "dark" else "chiaro"}: i {len(VARS)} colori della tavolozza sono quelli attesi (quelli di sempre: il confronto con la V1.4 sta in upgrade_from_1_4.py)', got == WANT[th], [(n, g, w) for n, g, w in zip(VARS, got, WANT[th]) if g != w])
        page.context.close()

    # ================= 12. La prova della prova: theme_script() =================
    PROBE = os.path.join(UI_OUT, 'tema_sonda.html')
    with open(PROBE, 'w', encoding='utf-8') as f: f.write('<!doctype html><meta charset="utf-8"><title>sonda</title><p>sonda</p>')
    def sonda(theme, raw=None, key=LS):
        """Apre la pagina vuota con theme_script(theme), vi mette raw (se c'è) e la ricarica. Ritorna: cosa vede l'app leggendo il salvataggio,
        cosa c'è DAVVERO scritto (letto senza passare da getItem) e quante voci ci sono nella memoria."""
        ctx = browser.new_context(viewport={'width': 412, 'height': 915}, locale='it-IT', color_scheme='light')
        ctx.add_init_script(theme_script(theme))
        pg = ctx.new_page(); pg.goto('file://' + PROBE)
        if raw is not None:
            pg.evaluate("([k, s]) => localStorage.setItem(k, s)", [key, raw])
            pg.wait_for_timeout(150); pg.reload(); pg.wait_for_timeout(150)
        out = pg.evaluate("([k]) => [localStorage.getItem(k), localStorage[k] === undefined ? null : localStorage[k], localStorage.length]", [key])
        ctx.close(); return out
    seen_, phys, n = sonda('light')
    check('theme_script(«light») su un telefono vuoto: l’app leggendo vede il tema chiaro e basta', json.loads(seen_) == {'settings': {'theme': 'light'}}, seen_)
    check('...ma non scrive niente nella memoria (le scritture all’apertura della pagina si perdevano: vedi _paths.py)', phys is None and n == 0, (phys, n))
    seen_, phys, n = sonda('dark')
    check('theme_script(«dark») su un telefono vuoto: l’app vede il tema scuro e basta', json.loads(seen_) == {'settings': {'theme': 'dark'}}, seen_)
    full = {'dv': 3, 'settings': {'tol': 1.3, 'theme': 'dark'}, 'planes': [PLANE], 'planeId': 'p1'}
    seen_, phys, n = sonda('light', json.dumps(full))
    check('theme_script con un salvataggio già pieno: cambia solo il tema visto dall’app, il resto (tolleranza, piani) resta', json.loads(seen_) == {**full, 'settings': {'tol': 1.3, 'theme': 'light'}}, seen_)
    check('...e quello che c’è davvero scritto non cambia', phys == json.dumps(full) and n == 1, (phys, n))
    for label, raw in (('JSON rovinato', '{"settings": {"tol"'), ('una lista', '[1, 2]'), ('il numero 5', '5'), ('«null»', 'null'), ('«settings» è un numero', '{"settings": 5}'),
                       ('«settings» è null', '{"settings": null}'), ('«settings» è una lista', '{"settings": []}'), ('«settings» è un testo', '{"settings": "light"}')):
        seen_, phys, n = sonda('light', raw)
        check(f'theme_script con un salvataggio non adatto ({label}): l’app lo vede com’è, senza modifiche', seen_ == raw and phys == raw, (seen_, phys))
    seen_, phys, n = sonda('light', json.dumps({'planes': []}))
    check('theme_script con un salvataggio senza «settings»: l’app vede «settings» con il solo tema', json.loads(seen_) == {'planes': [], 'settings': {'theme': 'light'}}, seen_)
    seen_, phys, n = sonda('light', 'x', key='altra-chiave')
    check('theme_script non tocca le altre voci della memoria', seen_ == 'x' and phys == 'x', (seen_, phys))
    # ... e a fare davvero girare in chiaro l'app (è lo scopo), anche con il telefono scuro, e a non perdere il salvataggio preparato dalla prova
    ctx = browser.new_context(viewport={'width': 412, 'height': 915}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT', color_scheme='dark')
    ctx.add_init_script(theme_script('light'))
    page = ctx.new_page(); page.errors = []
    page.on('pageerror', lambda e: page.errors.append(str(e)))
    page.goto(URL); page.wait_for_timeout(400)
    page.evaluate("([k, s]) => localStorage.setItem(k, s)", [LS, json.dumps(base(tol=1.3))]); page.reload(); page.wait_for_timeout(500)
    ok, s_ = is_th(page, 'light')
    check('con theme_script(«light») l’app gira chiara anche se il telefono è scuro, e il salvataggio preparato (tolleranza 1,3°, un piano) c’è', ok and settings(page)['tol'] == 1.3 and 'Prova' in page.text_content('#sumPlane') and page.errors == [], (s_, settings(page), page.errors))
    go_setup(page); page.fill('#fWheelbase', '345'); page.dispatch_event('#fWheelbase', 'change'); page.wait_for_timeout(300)
    physical = json.loads(page.evaluate("[localStorage['%s']][0]" % LS))
    check('...e quando l’app salva, il tema chiaro finisce davvero nella memoria insieme al resto', physical['settings'].get('theme') == 'light' and physical['settings'].get('wheelbase') == 345 and physical['settings'].get('tol') == 1.3, physical['settings'])
    ctx.close()

    # ================= 13. Schermate per i documenti (si salvano in tests/ui/_out) =================
    for th in ('dark', 'light'):
        page = make(browser, 412, 915, 'dark' if th == 'light' else 'light', state=base(theme=th)); go_setup(page)
        page.evaluate('window.scrollTo(0, 0)'); page.wait_for_timeout(200)
        out = os.path.join(UI_OUT, f'tema_impostazioni_{"scuro" if th == "dark" else "chiaro"}.png')
        page.screenshot(path=out)
        check(f'schermata di Impostazioni in tema {"scuro" if th == "dark" else "chiaro"} salvata (824×1830 pixel)', os.path.getsize(out) > 20000, out)
        page.context.close()

    browser.close()
check.done()
