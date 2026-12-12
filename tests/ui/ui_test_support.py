"""Versione 1.3.2: il pulsante «Ti piace Ciuchino Level?» in Impostazioni (subito sopra la riga con la versione) apre due scelte affiancate:
  a sinistra «Dona con PayPal» (un collegamento alla pagina di donazione PayPal, che si apre fuori dall'app, in un'altra scheda),
  a destra «Dillo ad un amico!» (manda il link dell'app: i dettagli della condivisione sono in ui_test_share.py).
Si controllano: il posto e lo stato di partenza (chiuso), l'apertura e la chiusura (con la pagina che scorre da sola quando la riga, aperta, finirebbe
sotto la barra delle schede), il link PayPal lettera per lettera, le due lingue,
320/360/412 px in chiaro e scuro, la tastiera. La pagina di PayPal NON si apre davvero: la richiesta è intercettata e sostituita da una pagina finta.
Non si prova sul telefono: come Android apre il collegamento (scheda interna del browser o app PayPal) si vede solo lì."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json
from urllib.parse import urlsplit, parse_qsl
from uihelp import *
from playwright.sync_api import sync_playwright

check = Checker()
# Il link PayPal di Tiziano (dalla V1.3.3; quello della V1.3.2 aveva un altro titolo), scritto qui una seconda volta:
# deve restare identico, lettera per lettera.
DONATE = ('https://www.paypal.com/donate/?business=8PCTA32YYWJXU&no_recurring=0'
          '&item_name=Grazie+mille+-+Thank+you+so+much+-+Muito+obrigado+-+Merci+beacoup+-+Vielen+Dank%21'
          '&currency_code=EUR')
LINK = 'https://tlprogames-blip.github.io/App_Livella_Pva_V2/'

MOCK = """
(() => {
  window.__shares = []; window.__clip = []; window.__shareMode = 'ok'; window.__clipMode = 'ok';
  Object.defineProperty(navigator, 'share', { configurable: true, writable: true, value: async d => {
    window.__shares.push(JSON.parse(JSON.stringify(d)));
    if (window.__shareMode === 'abort') throw new DOMException('Share canceled', 'AbortError');
  } });
  Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: async t => {
    window.__clip.push(t);
    if (window.__clipMode === 'fail') throw new DOMException('Write permission denied', 'NotAllowedError');
  } } });
})();
"""
FAKE_PAYPAL = '<!doctype html><title>finta pagina PayPal</title><p>finta pagina PayPal</p>'

def make(browser, w=412, h=915, scheme='light', lang=None, noshare=False, clip='ok'):
    ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT', color_scheme=scheme)
    ctx.add_init_script(theme_script(scheme))
    ctx.add_init_script(MOCK)
    ctx.ext = []   # tutte le richieste verso l'esterno (file:, data: e blob: non contano)
    ctx.on('request', lambda r: ctx.ext.append(r.url) if not r.url.startswith(('file:', 'data:', 'blob:')) else None)
    ctx.route(lambda u: u.startswith('https://www.paypal.com/'), lambda route: route.fulfill(status=200, content_type='text/html', body=FAKE_PAYPAL))
    page = ctx.new_page(); page.errors = []
    page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
    page.on('console', lambda m: page.errors.append(m.text) if m.type == 'error' and 'favicon' not in m.text else None)
    page.goto(URL)
    st = {'settings': ({'lang': lang} if lang else {}), 'planes': [PLANE], 'planeId': 'p1', 'orient': 'front'}
    page.evaluate("(s) => localStorage.setItem('%s', s)" % LS, json.dumps(st))
    page.reload(); page.wait_for_timeout(500)
    page.evaluate("""([c, n]) => { window.__clipMode = c; if (n) Object.defineProperty(navigator, 'share', { configurable: true, value: undefined }); }""", [clip, noshare])
    tab(page, 'setup'); page.wait_for_timeout(250)
    return page

def shares(page): return page.evaluate('window.__shares')
def clip(page): return page.evaluate('window.__clip')
def msg(page): return page.evaluate("() => { const m = document.getElementById('shareMsg'); return [m.textContent, getComputedStyle(m).display !== 'none' && m.getBoundingClientRect().height > 0]; }")
def is_open(page): return page.evaluate("() => !document.getElementById('supportRow').hidden")
def expanded(page): return page.get_attribute('#supportBtn', 'aria-expanded')
def toggle(page, wait=200):
    page.tap('#supportBtn'); page.wait_for_timeout(wait)
def bottom(page):
    page.evaluate('window.scrollTo(0, document.documentElement.scrollHeight)'); page.wait_for_timeout(150)
def scroll_y(page): return page.evaluate('window.scrollY')
def put_main_above_bar(page, gap=12):
    # scorre la pagina (in su o in giù) finché il bordo basso di «Ti piace Ciuchino Level?» sta `gap` px sopra la barra delle schede:
    # così la riga, quando si apre sotto il pulsante, finirebbe sotto la barra se la pagina non scorresse da sola
    page.evaluate("""(gap) => { const b = document.getElementById('supportBtn').getBoundingClientRect(), bar = document.querySelector('.tabbar').getBoundingClientRect();
                              window.scrollBy(0, b.bottom - (bar.top - gap)); }""", gap)
    page.wait_for_timeout(150)
def txt(page, sel): return page.inner_text(sel).strip()

# misure dei tre pulsanti, della riga delle scelte, della barra delle schede e della riga della versione
GEO = """() => {
  const q = s => document.querySelector(s), vw = innerWidth;
  const r = e => { const x = e.getBoundingClientRect(); return [x.left, x.top, x.right, x.bottom, x.width, x.height]; };
  const rgb = s => (s.match(/[\\d.]+/g) || []).map(Number);
  const lin = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
  const L = a => 0.2126 * lin(a[0]) + 0.7152 * lin(a[1]) + 0.0722 * lin(a[2]);
  const cr = (a, c) => { const x = L(a), y = L(c); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const info = s => { const e = q(s), cs = getComputedStyle(e); return { r: r(e), sc: [e.scrollWidth, e.clientWidth, e.scrollHeight, e.clientHeight], contrast: cr(rgb(cs.color), rgb(cs.backgroundColor)) }; };
  return { main: info('#supportBtn'), donate: info('#donateBtn'), share: info('#shareBtn'), row: r(q('#supportRow')), reset: r(q('#resetBtn')),
           hint: r(q('#tab-setup > p.hint')), bar: r(q('.tabbar')), msg: r(q('#shareMsg')), docW: document.documentElement.scrollWidth, vw }; }"""
CHILDREN = """() => [...document.querySelectorAll('#tab-setup > *')].map(e => e.id || e.tagName.toLowerCase())"""
# gli elementi della scheda Impostazioni nella 1.3 (letti dalla 1.3 stessa): la 1.3.2 ne aggiunge soltanto tre, prima della riga della versione
V13_KIDS = ['langPanel', 'viewPanel', 'appPanel', 'div', 'wedgePanel', 'srcPanel', 'div', 'brayPanel', 'div', 'diagBox', 'resetBtn', 'p']
# dalla V1.5 c'è in più il riquadro «Tema» (themePanel), subito dopo «Lingua»
V15_KIDS = V13_KIDS[:1] + ['themePanel'] + V13_KIDS[1:]
# V2.1: dopo «Lingua» c'è il riquadro «Piani» (la scheda Piani non c'è più)
V15_KIDS = V15_KIDS[:1] + ['planePanel'] + V15_KIDS[1:]
# 2.2: il riquadro della simulazione (nascosto) ha un id: «simPanel» al posto del «div» dopo «brayPanel»
_i = V15_KIDS.index('brayPanel') + 1
V15_KIDS = V15_KIDS[:_i] + ['simPanel'] + V15_KIDS[_i + 1:]

with sync_playwright() as pw:
    browser = pw.chromium.launch(**LAUNCH, args=['--no-sandbox'])

    # ================= 1. Dove sta e com'è all'avvio =================
    page = make(browser)
    kids = page.evaluate(CHILDREN)
    check('Impostazioni: gli ultimi elementi sono «Ripristina», «Ti piace Ciuchino Level?», la riga delle scelte, il messaggio e la riga della versione (in quest’ordine)', kids[-5:] == ['resetBtn', 'supportBtn', 'supportRow', 'shareMsg', 'p'], kids[-6:])
    check('rispetto alla 1.3 la scheda ha solo i tre elementi in più della 1.3.2 (il pulsante, la riga delle scelte e il messaggio) e, dalla V1.5, il riquadro «Tema» dopo «Lingua»: tutto il resto è com’era', kids == V15_KIDS[:-1] + ['supportBtn', 'supportRow', 'shareMsg'] + V15_KIDS[-1:], kids)
    check('riga della versione: «Ciuchino Level · versione 2.5 stabile · i dati restano su questo dispositivo»', page.text_content('#tab-setup > p.hint').strip() == 'Ciuchino Level · versione 2.5 stabile · i dati restano su questo dispositivo', page.text_content('#tab-setup > p.hint'))
    check('il pulsante mostra «TI PIACE CIUCHINO LEVEL?» (scritto in minuscolo nel codice, maiuscolo a schermo come tutti i pulsanti)', txt(page, '#supportBtn') == 'TI PIACE CIUCHINO LEVEL?', txt(page, '#supportBtn'))
    check('è un vero pulsante (type=button, non invia moduli) con lo stile pieno degli altri pulsanti principali', page.evaluate("() => { const b = document.getElementById('supportBtn'); return b.tagName === 'BUTTON' && b.type === 'button' && b.className === 'btn'; }"))
    check('dichiara quale riga controlla e che è chiusa (aria-controls=supportRow, aria-expanded=false)', page.get_attribute('#supportBtn', 'aria-controls') == 'supportRow' and expanded(page) == 'false' and page.evaluate("!!document.getElementById('supportRow')"))
    check('all’avvio le due scelte sono chiuse: la riga è nascosta e né «Dona» né «Dillo ad un amico!» si vedono', not is_open(page) and not page.is_visible('#supportRow') and not page.is_visible('#donateBtn') and not page.is_visible('#shareBtn'))
    G = page.evaluate(GEO)
    check('chiuse, non occupano spazio: fra «Ti piace Ciuchino Level?» e la riga della versione c’è solo il solito intervallo (14 px)', abs(G['hint'][1] - G['main']['r'][3] - 14) <= 1.5, G['hint'][1] - G['main']['r'][3])
    check('il pulsante è sotto «Ripristina impostazioni predefinite» con il solito intervallo (14 px) ed è alto almeno 52 px', abs(G['main']['r'][1] - G['reset'][3] - 14) <= 1.5 and G['main']['r'][5] >= 51.5, (G['main']['r'][1] - G['reset'][3], G['main']['r'][5]))
    page.focus('#supportBtn'); page.keyboard.press('Tab')
    active = page.evaluate('document.activeElement.id')
    check('chiuse, le scelte non si raggiungono con la tastiera (Tab dal pulsante non arriva né a «Dona» né a «Dillo ad un amico!»)', active not in ('donateBtn', 'shareBtn'), active)
    check('all’avvio niente parte verso l’esterno (nessuna richiesta a PayPal o ad altri siti) e nessun errore in console', page.context.ext == [] and page.errors == [], (page.context.ext, page.errors))
    page.context.close()

    # ================= 2. Aprire e richiudere =================
    page = make(browser)
    before = stored(page)
    bottom(page); toggle(page)
    check('un tocco: la riga si apre e il pulsante lo dichiara (aria-expanded=true)', is_open(page) and page.is_visible('#supportRow') and expanded(page) == 'true', (is_open(page), expanded(page)))
    check('le scelte sono due, in quest’ordine: «Dona con PayPal» e «Dillo ad un amico!»', page.evaluate("[...document.getElementById('supportRow').children].map(e => e.id)") == ['donateBtn', 'shareBtn'])
    G = page.evaluate(GEO)
    dn, sh, mn = G['donate']['r'], G['share']['r'], G['main']['r']
    check('«Dona» sta a sinistra e «Dillo ad un amico!» a destra, sulla stessa riga', dn[0] < sh[0] and dn[2] <= sh[0] and abs(dn[1] - sh[1]) <= 0.5, (dn, sh))
    check('hanno la stessa larghezza (±1 px) e la stessa altezza, e sono alti almeno 52 px', abs(dn[4] - sh[4]) <= 1 and abs(dn[5] - sh[5]) <= 0.5 and dn[5] >= 51.5, (dn[4], sh[4], dn[5], sh[5]))
    check('fra le due c’è lo spazio di 10 px e insieme occupano tutta la larghezza di «Ti piace Ciuchino Level?»', abs(sh[0] - dn[2] - 10) <= 1.5 and abs(dn[0] - mn[0]) <= 0.5 and abs(sh[2] - mn[2]) <= 0.5, (dn, sh, mn))
    check('la riga sta sotto «Ti piace Ciuchino Level?» con il solito intervallo (14 px)', abs(G['row'][1] - mn[3] - 14) <= 1.5, G['row'][1] - mn[3])
    check('i testi sono «DONA CON PAYPAL» e «DILLO AD UN AMICO!»', txt(page, '#donateBtn') == 'DONA CON PAYPAL' and txt(page, '#shareBtn') == 'DILLO AD UN AMICO!', (txt(page, '#donateBtn'), txt(page, '#shareBtn')))
    check('partendo dal fondo della pagina, la riga aperta si vede tutta sopra la barra delle schede', G['row'][3] <= G['bar'][1] + 0.5 and G['row'][1] >= 0, (G['row'], G['bar']))
    toggle(page)
    check('secondo tocco: la riga si richiude (nascosta, aria-expanded=false)', not is_open(page) and not page.is_visible('#donateBtn') and not page.is_visible('#shareBtn') and expanded(page) == 'false', (is_open(page), expanded(page)))
    toggle(page); toggle(page); toggle(page)
    check('si può aprire e richiudere quante volte si vuole: dopo 5 tocchi in tutto è aperta, dopo il sesto chiusa', is_open(page) and expanded(page) == 'true')
    toggle(page)
    check('...sesto tocco: chiusa', not is_open(page) and expanded(page) == 'false')
    check('aprire e richiudere non cambia i dati salvati (impostazioni, piani, lingua) e non fa errori', stored(page) == before and page.errors == [], (stored(page) == before, page.errors))
    toggle(page)
    page.reload(); page.wait_for_timeout(500); tab(page, 'setup'); page.wait_for_timeout(250)
    check('lo stato aperto/chiuso non si ricorda: dopo aver riaperto l’app le due scelte sono chiuse', not is_open(page) and expanded(page) == 'false')
    page.context.close()

    # ================= 2b. Se il pulsante è appena sopra la barra delle schede, aprirlo fa scorrere la pagina =================
    # Dal fondo della pagina (sezione 2) la riga si vede anche senza scorrere: qui si parte da un punto in cui, senza lo scorrimento, finirebbe sotto la barra.
    page = make(browser)
    bottom(page); put_main_above_bar(page)
    y0 = scroll_y(page); G0 = page.evaluate(GEO)
    sotto = G0['main']['r'][3] + 14 + 52 > G0['bar'][1]
    check('prova: con «Ti piace Ciuchino Level?» appena sopra la barra (12 px), la riga aperta senza scorrere cadrebbe sotto la barra delle schede', abs(G0['bar'][1] - G0['main']['r'][3] - 12) <= 1.5 and sotto, (G0['main']['r'], G0['bar']))
    toggle(page)
    y1 = scroll_y(page); G1 = page.evaluate(GEO)
    check('toccato appena sopra la barra, il pulsante apre la riga e la pagina scorre da sola verso il basso (più di 20 px, meno di 100: solo quanto serve)', is_open(page) and 20 < y1 - y0 < 100, (is_open(page), y0, y1))
    check('...così le due scelte si vedono tutte sopra la barra delle schede e «Ti piace Ciuchino Level?» resta sullo schermo', G1['row'][3] <= G1['bar'][1] + 0.5 and G1['main']['r'][1] >= 0, (G1['row'], G1['bar'], G1['main']['r']))
    check('...e restano una accanto all’altra, «Dona» a sinistra (lo scorrimento non cambia la disposizione) e senza errori', G1['donate']['r'][2] <= G1['share']['r'][0] and abs(G1['donate']['r'][1] - G1['share']['r'][1]) <= 0.5 and page.errors == [], (G1['donate']['r'], G1['share']['r'], page.errors))
    page.context.close()

    # ================= 3. Il messaggio della condivisione sparisce quando si apre o richiude =================
    page = make(browser, noshare=True, clip='fail')
    toggle(page); page.tap('#shareBtn'); page.wait_for_timeout(250)
    check('senza menu «Condividi» e senza appunti compare «Copia questo link: …»', msg(page) == ['Copia questo link: ' + LINK, True], msg(page))
    toggle(page)
    check('richiudendo le scelte il messaggio sparisce (non resta sotto una riga chiusa)', msg(page) == ['', False] and not is_open(page), (msg(page), is_open(page)))
    toggle(page)
    check('...e riaprendole è ancora vuoto', msg(page) == ['', False] and is_open(page), (msg(page), is_open(page)))
    page.context.close()

    # ================= 4. Tastiera =================
    page = make(browser)
    page.focus('#supportBtn'); page.keyboard.press('Enter'); page.wait_for_timeout(200)
    check('Invio sul pulsante apre le due scelte', is_open(page) and expanded(page) == 'true')
    page.keyboard.press('Tab'); a1 = page.evaluate('document.activeElement.id')
    page.keyboard.press('Tab'); a2 = page.evaluate('document.activeElement.id')
    check('con Tab si passa da «Dona» a «Dillo ad un amico!» (da sinistra a destra)', (a1, a2) == ('donateBtn', 'shareBtn'), (a1, a2))
    page.focus('#supportBtn'); page.keyboard.press('Enter'); page.wait_for_timeout(200)
    check('Invio una seconda volta le richiude', not is_open(page) and expanded(page) == 'false')
    check('nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    # ================= 5. Dona con PayPal: il collegamento =================
    page = make(browser)
    toggle(page)
    check('«Dona» è un collegamento (<a>), con lo stile pieno degli altri pulsanti, dentro la riga delle scelte', page.evaluate("() => { const a = document.getElementById('donateBtn'); return a.tagName === 'A' && a.className === 'btn' && a.parentElement.id === 'supportRow'; }"))
    href = page.get_attribute('#donateBtn', 'href')
    check('il link è quello di PayPal scelto da Tiziano, lettera per lettera', href == DONATE, href)
    u = urlsplit(href); q = dict(parse_qsl(u.query, keep_blank_values=True))
    check('è https://www.paypal.com/donate/ e il beneficiario (business) è 8PCTA32YYWJXU', (u.scheme, u.netloc, u.path) == ('https', 'www.paypal.com', '/donate/') and q.get('business') == '8PCTA32YYWJXU', (u.scheme, u.netloc, u.path, q.get('business')))
    check('valuta EUR, donazione non ricorrente («no_recurring=0»: lascia la scelta a chi dona), come nel link originale', q.get('currency_code') == 'EUR' and q.get('no_recurring') == '0', q)
    check('il titolo della donazione (item_name) è il testo scelto da Tiziano: «grazie» in cinque lingue', q.get('item_name') == 'Grazie mille - Thank you so much - Muito obrigado - Merci beacoup - Vielen Dank!', repr(q.get('item_name')))
    check('il link finisce con «EUR»: niente «)», «}», «{» o spazi in più (erano i segni del messaggio, non parte del link)', href.endswith('currency_code=EUR') and not any(c in href for c in ')}{ \t\n'), href[-30:])
    check('si apre in un’altra scheda, senza dare all’altra pagina il controllo di questa (target=_blank, rel=noopener noreferrer)', page.get_attribute('#donateBtn', 'target') == '_blank' and set((page.get_attribute('#donateBtn', 'rel') or '').split()) >= {'noopener', 'noreferrer'}, (page.get_attribute('#donateBtn', 'target'), page.get_attribute('#donateBtn', 'rel')))
    check('finora nessuna richiesta verso l’esterno: aprire le scelte non contatta PayPal', page.context.ext == [], page.context.ext)
    before = stored(page)
    with page.expect_popup() as pop_info:
        page.tap('#donateBtn')
    pop = pop_info.value
    pop.wait_for_load_state(); page.wait_for_timeout(250)
    check('un tocco su «Dona»: si apre una scheda nuova con l’indirizzo di PayPal giusto, lettera per lettera', pop.url == DONATE, pop.url)
    check('...ed è l’unica richiesta verso l’esterno (nessun altro sito contattato)', page.context.ext == [DONATE], page.context.ext)
    check('la scheda nuova non ha accesso all’app (window.opener vuoto: noopener funziona)', pop.evaluate('window.opener') is None)
    check('l’app resta dov’era: stessa pagina, scheda Impostazioni, scelte ancora aperte, nessun messaggio', page.url == URL and page.is_visible('#tab-setup') and is_open(page) and msg(page) == ['', False], (page.url, is_open(page), msg(page)))
    check('«Dona» non attiva la condivisione: nessuna richiesta al menu «Condividi», niente negli appunti; i dati salvati non cambiano; nessun errore', shares(page) == [] and clip(page) == [] and stored(page) == before and page.errors == [], (shares(page), clip(page), page.errors))
    check('le schede aperte sono due: l’app e quella di PayPal', len(page.context.pages) == 2, len(page.context.pages))
    pop.close()
    page.context.close()

    # ================= 6. «Dillo ad un amico!» non apre nessuna scheda e non contatta nessuno =================
    page = make(browser)
    toggle(page); page.tap('#shareBtn'); page.wait_for_timeout(250)
    check('«Dillo ad un amico!» chiede il menu «Condividi» con il link dell’app e non apre schede nuove né contatta PayPal', [s.get('url') for s in shares(page)] == [LINK] and len(page.context.pages) == 1 and page.context.ext == [], (shares(page), len(page.context.pages), page.context.ext))
    page.context.close()

    # ================= 7. Inglese, e cambio di lingua con le scelte aperte =================
    page = make(browser, lang='en')
    check('inglese: il pulsante mostra «LIKE DONKEY LEVEL?»', txt(page, '#supportBtn') == 'LIKE DONKEY LEVEL?', txt(page, '#supportBtn'))
    toggle(page)
    check('inglese: le scelte sono «DONATE WITH PAYPAL» e «TELL A FRIEND!»', txt(page, '#donateBtn') == 'DONATE WITH PAYPAL' and txt(page, '#shareBtn') == 'TELL A FRIEND!', (txt(page, '#donateBtn'), txt(page, '#shareBtn')))
    check('inglese: la riga della versione è «Donkey Level · version 2.5 stable · your data stays on this device»', page.text_content('#tab-setup > p.hint').strip() == 'Donkey Level · version 2.5 stable · your data stays on this device', page.text_content('#tab-setup > p.hint'))
    check('inglese: il link PayPal è lo stesso (non si traduce)', page.get_attribute('#donateBtn', 'href') == DONATE)
    page.context.close()
    page = make(browser)
    toggle(page)
    page.tap('#langSeg button[data-lang="en"]'); page.wait_for_timeout(300)
    check('cambiando lingua con le scelte aperte, restano aperte e i testi passano all’inglese', is_open(page) and expanded(page) == 'true' and (txt(page, '#supportBtn'), txt(page, '#donateBtn'), txt(page, '#shareBtn')) == ('LIKE DONKEY LEVEL?', 'DONATE WITH PAYPAL', 'TELL A FRIEND!'), (is_open(page), txt(page, '#supportBtn'), txt(page, '#donateBtn'), txt(page, '#shareBtn')))
    page.tap('#langSeg button[data-lang="it"]'); page.wait_for_timeout(300)
    check('...e tornando all’italiano i testi tornano italiani, con le scelte sempre aperte', is_open(page) and (txt(page, '#supportBtn'), txt(page, '#donateBtn'), txt(page, '#shareBtn')) == ('TI PIACE CIUCHINO LEVEL?', 'DONA CON PAYPAL', 'DILLO AD UN AMICO!'), (is_open(page), txt(page, '#supportBtn'), txt(page, '#donateBtn'), txt(page, '#shareBtn')))
    check('il link PayPal non cambia con la lingua e non ci sono errori', page.get_attribute('#donateBtn', 'href') == DONATE and page.errors == [], page.errors)
    page.context.close()

    # ================= 8. Tutte le misure di schermo, chiaro e scuro, italiano e inglese =================
    for scheme in ('light', 'dark'):
        for lang in (None, 'en'):
            for w, h in ((320, 568), (360, 740), (412, 915)):
                page = make(browser, w, h, scheme, lang)
                tag = f'{scheme} {lang or "it"} {w}×{h}'
                bottom(page); toggle(page)
                G = page.evaluate(GEO)
                dn, sh, mn = G['donate'], G['share'], G['main']
                check(f'{tag}: le due scelte stanno nello schermo, una accanto all’altra (Dona a sinistra), senza scorrimento di lato', dn['r'][0] >= 0 and sh['r'][2] <= w + 0.5 and dn['r'][2] <= sh['r'][0] and G['docW'] <= w, (dn['r'], sh['r'], G['docW']))
                check(f'{tag}: stessa larghezza, stessa altezza, almeno 52 px e al massimo due righe di testo (meno di 80 px)', abs(dn['r'][4] - sh['r'][4]) <= 1 and abs(dn['r'][5] - sh['r'][5]) <= 0.5 and 51.5 <= dn['r'][5] < 80, (dn['r'], sh['r']))
                check(f'{tag}: nessun testo tagliato nei tre pulsanti', all(b['sc'][0] <= b['sc'][1] + 1 and b['sc'][2] <= b['sc'][3] + 1 for b in (mn, dn, sh)), (mn['sc'], dn['sc'], sh['sc']))
                check(f'{tag}: i testi dei tre pulsanti si leggono (contrasto almeno 4,5:1)', min(mn['contrast'], dn['contrast'], sh['contrast']) >= 4.5, [round(b['contrast'], 2) for b in (mn, dn, sh)])
                check(f'{tag}: aperte dal fondo della pagina, le scelte si vedono tutte sopra la barra delle schede', G['row'][3] <= G['bar'][1] + 0.5, (G['row'], G['bar']))
                bottom(page); G = page.evaluate(GEO)
                check(f'{tag}: in fondo alla pagina, anche con le scelte aperte, la riga della versione non finisce sotto la barra delle schede', G['hint'][3] <= G['bar'][1] + 0.5 and G['row'][3] < G['hint'][1], (G['hint'], G['bar'], G['row']))
                toggle(page); put_main_above_bar(page); y0 = scroll_y(page); toggle(page); y1 = scroll_y(page); G = page.evaluate(GEO)
                check(f'{tag}: con il pulsante appena sopra la barra delle schede, aprirlo fa scorrere la pagina e le scelte si vedono tutte sopra la barra', y1 > y0 + 20 and G['row'][3] <= G['bar'][1] + 0.5 and G['main']['r'][1] >= 0, (y0, y1, G['row'], G['bar'], G['main']['r']))
                page.context.close()

    # ================= 9. Telefono in orizzontale =================
    page = make(browser, 915, 412)
    bottom(page); toggle(page)
    G = page.evaluate(GEO)
    check('915×412 (telefono in orizzontale): le due scelte si aprono, una accanto all’altra, dentro lo schermo e sopra la barra delle schede', is_open(page) and G['donate']['r'][0] >= 0 and G['share']['r'][2] <= 915 + 0.5 and G['donate']['r'][2] <= G['share']['r'][0] and G['row'][3] <= G['bar'][1] + 0.5 and G['docW'] <= 915, (G['donate']['r'], G['share']['r'], G['row'], G['bar'], G['docW']))
    check('...senza errori', page.errors == [], page.errors)
    page.context.close()

    # ================= 10. Il resto di Impostazioni funziona come prima =================
    page = make(browser)
    toggle(page)
    page.click('#resetBtn'); page.wait_for_timeout(150)
    check('«Ripristina impostazioni predefinite» chiede ancora la conferma (primo tocco: «Tocca ancora per confermare»)', page.text_content('#resetBtn').strip() == 'Tocca ancora per confermare', page.text_content('#resetBtn'))
    page.click('#resetBtn'); page.wait_for_timeout(250)
    check('...e al secondo tocco ripristina; le due scelte restano come le hai lasciate (aperte) e funzionano', page.text_content('#resetBtn').strip() == 'Ripristina impostazioni predefinite' and is_open(page) and page.get_attribute('#donateBtn', 'href') == DONATE, (page.text_content('#resetBtn'), is_open(page)))
    toggle(page)
    check('...e si richiudono ancora col pulsante «Ti piace Ciuchino Level?»; nessun errore in console', not is_open(page) and page.errors == [], (is_open(page), page.errors))
    page.context.close()

    browser.close()

check.done()
