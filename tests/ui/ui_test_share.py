"""Versione 1.3.2: «Dillo ad un amico!», la scelta a destra del pulsante «Ti piace Ciuchino Level?» in Impostazioni.
(La 1.3.1 aveva un pulsante solo, «Ti piace Ciuchino? Dillo ad un amico!»; la condivisione è rimasta la stessa, ora sta dietro il pulsante che apre le due scelte.)
  - Manda il link https://tlprogames-blip.github.io/App_Livella_Pva_V2/ con il menu «Condividi» del telefono (navigator.share).
  - Se il menu non c'è o non si apre: copia il link e lo dice («Link copiato.»); se nemmeno la copia funziona, mostra il link da copiare a mano.
  - Se il menu si chiude senza scegliere niente: nessun messaggio e nessuna copia.
Il menu «Condividi» e gli appunti sono FINTI (Chrome del computer): si controlla che l'app li chieda nel modo giusto, con il link giusto,
non che WhatsApp o Gmail ricevano il link: quello si prova solo sul telefono.
Il posto delle due scelte, l'apertura e la chiusura e il pulsante «Dona con PayPal» si provano in ui_test_support.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json
from uihelp import *
from playwright.sync_api import sync_playwright

check = Checker()
LINK = 'https://tlprogames-blip.github.io/App_Livella_Pva_V2/'   # il link scelto da Tiziano: deve restare identico, lettera per lettera

MOCK = """
(() => {
  window.__shares = []; window.__clip = []; window.__shareMode = 'ok'; window.__clipMode = 'ok';
  Object.defineProperty(navigator, 'share', { configurable: true, writable: true, value: async d => {
    window.__shares.push(JSON.parse(JSON.stringify(d)));
    if (window.__shareMode === 'abort') throw new DOMException('Share canceled', 'AbortError');
    if (window.__shareMode === 'denied') throw new DOMException('Permission denied', 'NotAllowedError');
    if (window.__shareMode === 'busy') throw new DOMException('An earlier share has not yet completed', 'InvalidStateError');
  } });
  Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: async t => {
    window.__clip.push(t);
    if (window.__clipMode === 'fail') throw new DOMException('Write permission denied', 'NotAllowedError');
  } } });
})();
"""

def make(browser, w=412, h=915, scheme='light', lang=None, noshare=False, clip='ok', share='ok'):
    ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT', color_scheme=scheme)
    ctx.add_init_script(theme_script(scheme))
    ctx.add_init_script(MOCK)
    page = ctx.new_page(); page.errors = []
    page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
    page.on('console', lambda m: page.errors.append(m.text) if m.type == 'error' and 'favicon' not in m.text else None)
    page.goto(URL)
    st = {'settings': ({'lang': lang} if lang else {}), 'planes': [PLANE], 'planeId': 'p1', 'orient': 'front'}
    page.evaluate("(s) => localStorage.setItem('%s', s)" % LS, json.dumps(st))
    page.reload(); page.wait_for_timeout(500)
    page.evaluate("""([s, c, n]) => { window.__shareMode = s; window.__clipMode = c;
      if (n) Object.defineProperty(navigator, 'share', { configurable: true, value: undefined }); }""", [share, clip, noshare])
    tab(page, 'setup'); page.wait_for_timeout(250)
    return page

def mode(page, share=None, clip=None):
    page.evaluate("([s, c]) => { if (s) window.__shareMode = s; if (c) window.__clipMode = c; }", [share, clip])
def shares(page): return page.evaluate('window.__shares')
def clip(page): return page.evaluate('window.__clip')
def msg(page): return page.evaluate("() => { const m = document.getElementById('shareMsg'); return [m.textContent, getComputedStyle(m).display !== 'none' && m.getBoundingClientRect().height > 0]; }")
def is_open(page): return page.evaluate("() => !document.getElementById('supportRow').hidden")
def open_row(page):
    """Le due scelte partono chiuse: si aprono col pulsante «Ti piace Ciuchino Level?» (se sono già aperte non si tocca niente)."""
    if not is_open(page):
        page.tap('#supportBtn'); page.wait_for_timeout(200)
def tap(page, wait=250):
    """Tocca «Dillo ad un amico!» (aprendo prima le due scelte, se servono)."""
    open_row(page)
    page.tap('#shareBtn'); page.wait_for_timeout(wait)
def bottom(page):
    page.evaluate('window.scrollTo(0, document.documentElement.scrollHeight)'); page.wait_for_timeout(150)

# misure di «Dillo ad un amico!», della riga con le due scelte, del messaggio e della riga della versione
GEO = """() => {
  const q = s => document.querySelector(s), vw = innerWidth;
  const r = e => { const x = e.getBoundingClientRect(); return [x.left, x.top, x.right, x.bottom, x.width, x.height]; };
  const b = q('#shareBtn'), m = q('#shareMsg');
  const rgb = s => (s.match(/[\\d.]+/g) || []).map(Number);
  const lin = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
  const L = a => 0.2126 * lin(a[0]) + 0.7152 * lin(a[1]) + 0.0722 * lin(a[2]);
  const cr = (a, c) => { const x = L(a), y = L(c); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const cs = getComputedStyle(b);
  return { btn: r(b), btnScroll: [b.scrollWidth, b.clientWidth, b.scrollHeight, b.clientHeight],
           msg: r(m).slice(0, 4), msgDisplay: getComputedStyle(m).display, msgScroll: [m.scrollWidth, m.clientWidth],
           hint: r(q('#tab-setup > p.hint')).slice(0, 4), reset: r(q('#resetBtn')).slice(0, 4), main: r(q('#supportBtn')).slice(0, 4), row: r(q('#supportRow')).slice(0, 4), bar: r(q('.tabbar')).slice(0, 4),
           docW: document.documentElement.scrollWidth, vw, contrast: cr(rgb(cs.color), rgb(cs.backgroundColor)), size: cs.fontSize }; }"""

with sync_playwright() as pw:
    browser = pw.chromium.launch(**LAUNCH, args=['--no-sandbox'])

    # ================= 1. Il pulsante «Dillo ad un amico!» e il suo messaggio =================
    page = make(browser)
    check('«Dillo ad un amico!» non si vede finché le scelte sono chiuse (si apre col pulsante «Ti piace Ciuchino Level?»)', not page.is_visible('#shareBtn') and not is_open(page))
    open_row(page)
    check('aperte le scelte, il pulsante mostra «DILLO AD UN AMICO!» (scritto in minuscolo nel codice, maiuscolo a schermo come tutti i pulsanti)', page.inner_text('#shareBtn').strip() == 'DILLO AD UN AMICO!', page.inner_text('#shareBtn'))
    check('è un vero pulsante (type=button, non invia moduli), ha lo stile pieno degli altri pulsanti principali e sta dentro la riga delle due scelte', page.evaluate("() => { const b = document.getElementById('shareBtn'); return b.tagName === 'BUTTON' && b.type === 'button' && b.className === 'btn' && b.parentElement.id === 'supportRow'; }"))
    check('il messaggio parte vuoto e nascosto, ed è una zona «stato» per i lettori di schermo', msg(page) == ['', False] and page.get_attribute('#shareMsg', 'role') == 'status', msg(page))
    G = page.evaluate(GEO)
    check('messaggio vuoto = nessuno spazio vuoto: fra la riga delle scelte e la riga della versione c’è solo il solito intervallo (14 px)', G['msgDisplay'] == 'none' and abs(G['hint'][1] - G['row'][3] - 14) <= 1.5, (G['msgDisplay'], G['hint'][1] - G['row'][3]))
    check('«Dillo ad un amico!» è alto almeno 52 px', G['btn'][5] >= 51.5, G['btn'][5])
    check('nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    # ================= 2. Il menu «Condividi» (finto) =================
    page = make(browser)
    before = stored(page)
    tap(page)
    S = shares(page)
    check('un tocco: il menu «Condividi» viene chiesto una volta sola', len(S) == 1, S)
    check('...con il link giusto, lettera per lettera', len(S) == 1 and S[0].get('url') == LINK, S)
    check('...e con il nome dell’app («Ciuchino Level»); nessun altro dato inviato', len(S) == 1 and sorted(S[0].keys()) == ['title', 'url'] and S[0]['title'] == 'Ciuchino Level', S)
    check('il link è https, finisce con «/» ed è quello della pagina dell’app', LINK == 'https://tlprogames-blip.github.io/App_Livella_Pva_V2/' and LINK.startswith('https://') and LINK.endswith('/'))
    check('menu andato a buon fine: nessun messaggio e niente copiato negli appunti', msg(page) == ['', False] and clip(page) == [], (msg(page), clip(page)))
    check('i dati salvati non cambiano (impostazioni, piani, lingua)', stored(page) == before, (stored(page), before))
    check('resta la scheda Impostazioni, nessuna finestra di domanda aperta, nessun errore', page.is_visible('#tab-setup') and not page.is_visible('#dlg') and page.errors == [], page.errors)
    check('dopo la condivisione le due scelte restano aperte (si richiudono solo col pulsante «Ti piace Ciuchino Level?»)', is_open(page))
    tap(page); tap(page)
    check('il pulsante resta attivo: altri due tocchi = altre due richieste (tre in tutto)', len(shares(page)) == 3 and all(s['url'] == LINK for s in shares(page)) and page.evaluate("!document.getElementById('shareBtn').disabled"), len(shares(page)))
    page.focus('#shareBtn'); page.keyboard.press('Enter'); page.wait_for_timeout(250)
    check('si usa anche con la tastiera (Invio sul pulsante selezionato)', len(shares(page)) == 4, len(shares(page)))
    check('niente è stato copiato e nessun messaggio è comparso, in nessuno dei casi', clip(page) == [] and msg(page) == ['', False], (clip(page), msg(page)))
    page.context.close()

    # ================= 3. Menu chiuso senza scegliere =================
    page = make(browser, share='abort')
    tap(page)
    check('menu chiuso senza scegliere (AbortError): richiesta fatta, ma nessun messaggio e niente copiato', len(shares(page)) == 1 and msg(page) == ['', False] and clip(page) == [], (len(shares(page)), msg(page), clip(page)))
    check('...e nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    # ================= 4. Il menu non si apre: si copia il link =================
    for what in ('denied', 'busy'):
        page = make(browser, share=what)
        tap(page)
        name = 'menu non consentito (NotAllowedError)' if what == 'denied' else 'menu già aperto (InvalidStateError, ad esempio doppio tocco)'
        check(f'{name}: il link viene copiato negli appunti', clip(page) == [LINK], clip(page))
        check(f'{name}: compare «Link copiato.»', msg(page) == ['Link copiato.', True], msg(page))
        check(f'{name}: nessun errore in console', page.errors == [], page.errors)
        page.context.close()
    page = make(browser, share='denied')
    tap(page)
    mode(page, share='ok')
    tap(page)
    check('il messaggio «Link copiato.» sparisce al tocco successivo (se il menu funziona non resta niente di vecchio)', msg(page) == ['', False] and len(shares(page)) == 2 and clip(page) == [LINK], (msg(page), len(shares(page)), clip(page)))
    page.context.close()

    # ================= 5. Il telefono non ha il menu «Condividi» =================
    page = make(browser, noshare=True)
    tap(page)
    check('senza menu «Condividi» (computer, browser vecchi): nessuna richiesta, il link va negli appunti', shares(page) == [] and clip(page) == [LINK], (shares(page), clip(page)))
    check('...e compare «Link copiato.»', msg(page) == ['Link copiato.', True], msg(page))
    check('...senza errori in console', page.errors == [], page.errors)
    page.context.close()

    # ================= 6. Nemmeno la copia funziona: il link si mostra =================
    page = make(browser, noshare=True, clip='fail')
    tap(page)
    check('senza menu e senza appunti: il link compare scritto, da copiare a mano', msg(page) == ['Copia questo link: ' + LINK, True], msg(page))
    check('...senza errori in console', page.errors == [], page.errors)
    mode(page, clip='ok')
    tap(page)
    check('al tocco dopo, se la copia riesce, il messaggio cambia in «Link copiato.»', msg(page) == ['Link copiato.', True] and clip(page) == [LINK, LINK], (msg(page), clip(page)))
    page.context.close()

    # ================= 7. Inglese =================
    page = make(browser, lang='en', noshare=True, clip='fail')
    open_row(page)
    check('inglese: il pulsante mostra «TELL A FRIEND!»', page.inner_text('#shareBtn').strip() == 'TELL A FRIEND!', page.inner_text('#shareBtn'))
    tap(page)
    check('inglese: senza menu e senza appunti → «Copy this link: …» con lo stesso link', msg(page) == ['Copy this link: ' + LINK, True], msg(page))
    mode(page, clip='ok'); tap(page)
    check('inglese: con la copia riuscita → «Link copied.»', msg(page) == ['Link copied.', True] and clip(page)[-1] == LINK, (msg(page), clip(page)))
    page.context.close()
    page = make(browser, lang='en')
    tap(page)
    check('inglese: il menu «Condividi» riceve lo stesso link e il nome in inglese («Donkey Level»)', len(shares(page)) == 1 and shares(page)[0] == {'title': 'Donkey Level', 'url': LINK}, shares(page))
    page.context.close()

    # ================= 8. Tutte le misure di schermo, chiaro e scuro, col messaggio più lungo =================
    for scheme in ('light', 'dark'):
        for lang in (None, 'en'):
            for w, h in ((320, 568), (360, 740), (412, 915)):
                page = make(browser, w, h, scheme, lang, noshare=True, clip='fail')
                tap(page); bottom(page)
                G = page.evaluate(GEO)
                tag = f'{scheme} {lang or "it"} {w}×{h}'
                check(f'{tag}: «Dillo ad un amico!» dentro lo schermo, senza scorrimento di lato, testo non tagliato, alto almeno 52 px', G['btn'][0] >= 0 and G['btn'][2] <= w + 0.5 and G['docW'] <= w and G['btnScroll'][0] <= G['btnScroll'][1] + 1 and G['btnScroll'][2] <= G['btnScroll'][3] + 1 and G['btn'][5] >= 51.5, G)
                check(f'{tag}: il link lungo sta nello schermo (va a capo, non scorre di lato)', G['msg'][0] >= 0 and G['msg'][2] <= w + 0.5 and G['msgScroll'][0] <= G['msgScroll'][1] + 1, (G['msg'], G['msgScroll']))
                check(f'{tag}: ordine in verticale: Ripristina, «Ti piace…», le due scelte, messaggio, versione, senza sovrapposizioni', G['reset'][3] < G['main'][1] and G['main'][3] < G['row'][1] and G['row'][3] < G['msg'][1] and G['msg'][3] < G['hint'][1], (G['reset'], G['main'], G['row'], G['msg'], G['hint']))
                check(f'{tag}: in fondo alla pagina la riga della versione non finisce sotto la barra delle schede', G['hint'][3] <= G['bar'][1] + 0.5, (G['hint'], G['bar']))
                check(f'{tag}: il testo del pulsante si legge (contrasto almeno 4,5:1)', G['contrast'] >= 4.5, round(G['contrast'], 2))
                page.context.close()

    # ================= 9. Il resto di Impostazioni funziona come prima =================
    page = make(browser)
    tap(page)
    page.click('#resetBtn'); page.wait_for_timeout(150)
    check('«Ripristina impostazioni predefinite» chiede ancora la conferma (primo tocco: «Tocca ancora per confermare»)', page.text_content('#resetBtn').strip() == 'Tocca ancora per confermare', page.text_content('#resetBtn'))
    page.click('#resetBtn'); page.wait_for_timeout(250)
    label = page.text_content('#resetBtn').strip()
    tap(page)
    check('...e al secondo tocco ripristina; «Dillo ad un amico!» continua a funzionare', label == 'Ripristina impostazioni predefinite' and len(shares(page)) == 2, (label, len(shares(page))))
    check('nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    browser.close()

check.done()
