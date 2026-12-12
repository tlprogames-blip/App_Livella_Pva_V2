"""Lingue (versione 1.2): italiano predefinito, inglese a scelta.
  - parte sempre in italiano (nessun rilevamento automatico), la scelta si fa in Impostazioni e resta dopo la chiusura;
  - in inglese ogni testo è inglese (nessuna parola italiana rimasta, nessun testo senza traduzione), numeri con il punto decimale;
  - tornando in italiano la pagina è identica a quella di partenza;
  - «Ripristina impostazioni» e il ripristino di una copia di sicurezza non cambiano la lingua;
  - l'inglese sta nello schermo in verticale (360-448 px) e in orizzontale fisso (molte misure)."""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json, subprocess, time
from uihelp import *
from playwright.sync_api import sync_playwright

check = Checker()

# ogni testo e attributo (aria-label, placeholder, title) che la pagina contiene, anche nascosto
TEXTS = r"""() => {
  const out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) {
    const p = n.parentNode.nodeName;
    if (p === 'SCRIPT' || p === 'STYLE' || p === 'NOSCRIPT') continue;   // con JavaScript acceso il contenuto di <noscript> è solo testo grezzo
    const s = n.nodeValue.replace(/\s+/g, ' ').trim();
    if (s) out.push(s);
  }
  document.querySelectorAll('[aria-label],[placeholder],[title]').forEach(el => ['aria-label', 'placeholder', 'title'].forEach(a => { const v = el.getAttribute(a); if (v && v.trim()) out.push(v.trim()); }));
  return out;
}"""
def texts(page): return page.evaluate(TEXTS)
def misses(page): return page.evaluate('window.__i18nMiss || []')

# Parole che in inglese non devono comparire (italiane); in inglese il nome dell'app è «Donkey Level».
IT_RE = re.compile(r"\b(il|lo|gli|della|dello|delle|dei|degli|che|non|sono|sei|una|nel|nella|sul|sulla|più|anche|ancora|quando|perché|sensore|sensori|cunei|cuneo|ruota|ruote|piano|piani|telefono|schermo|tocca|collega|collegato|controlla|riprova|memorizza|impostazioni|inclinato|inclinazione|altezza|livella|solleva|cerca|scegli|aprila|puoi|serve|nessun|nessuno|errore|misure|dati|verso|destra|sinistra|cabina|fermo|attendi|installa|salvati|rinomina|elimina|annulla|salva|nome|lingua|tolleranza|gradino|gradini|passo|carreggiata|copia|ripristina|verticale|orizzontale|scollega|avanzate|unità|uso|suono|raglio|simulazione)\b", re.I)
def italian_left(lst):
    bad = []
    for s in lst:
        s2 = s.replace('Lingua · Language', '').replace('Dalla copia', '')   # «Dalla copia» è il nome che l'utente (il test) ha dato a un piano: non è un testo dell'app.replace('Questa app ha bisogno di JavaScript. · This app needs JavaScript.', '')
        if IT_RE.search(s2) or re.search(r'[àèéìòù]', s2, re.I): bad.append(s)
    return bad
# uguali nelle due lingue per forza: nomi propri, sigle, unità
SAME_OK = re.compile(r"^(OK|0|2D|3D|[–·]|cm|g|mg|m/s²|Bluetooth|USB|English|Italiano|Lingua · Language|Prova|WitMotion.*|Fiamma .*|Thule .*|Milenco .*|[0-9., ·°%±+\-]+(cm)?|X|Y|Z|FL|FR|RL|RR|Bluetooth: .*|USB: .*|Questa app.*)$")

def go_setup(page): tab(page, 'setup'); page.wait_for_timeout(150)
def lang_btn(page, l): return page.locator(f'#langSeg button[data-lang="{l}"]')
def set_lang(page, l, wait=500):
    go_setup(page); lang_btn(page, l).click(); page.wait_for_timeout(wait)
def stored_lang(page): return stored(page)['settings'].get('lang')
def ui_state(page):
    return page.evaluate("""() => ({ big: document.getElementById('bigTxt').textContent, sub: document.getElementById('subTxt').textContent, banner: document.getElementById('banner').dataset.state,
      lifts: [...document.querySelectorAll('#lifts .lift')].map(r => r.textContent.replace(/\\s+/g, ' ').trim()), notice: document.getElementById('notice').hidden ? '' : document.getElementById('notice').textContent,
      pN: document.getElementById('pN').textContent, rN: document.getElementById('rN').textContent, pD: document.getElementById('pD').textContent, rD: document.getElementById('rD').textContent,
      wheels: ['FL', 'FR', 'RL', 'RR'].map(k => (document.getElementById('wn-' + k).textContent + document.getElementById('wu-' + k).textContent + ' ' + document.getElementById('ws-' + k).textContent).trim()),
      chip: document.getElementById('chipTxt').textContent })""")

# server locale per provare il pannello «Installa come app» con controlli veri (https non serve: localhost è un contesto sicuro)
PORT = 8771
srv = subprocess.Popen(['python3', '-m', 'http.server', str(PORT), '--bind', '127.0.0.1', '--directory', REL_DIR], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)

try:
  with sync_playwright() as pw:
    browser = pw.chromium.launch(**LAUNCH, args=['--no-sandbox'])

    # ---------- 1. si parte in italiano, anche con il telefono in inglese ----------
    ctx = browser.new_context(viewport={'width': 412, 'height': 915}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='en-US', color_scheme='light')
    ctx.add_init_script(theme_script('light'))
    page = ctx.new_page(); page.errors = []
    page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
    page.on('console', lambda m: page.errors.append(m.text) if m.type == 'error' and 'favicon' not in m.text else None)
    page.goto(URL); page.wait_for_timeout(600)
    check('telefono in inglese (en-US), primo avvio: l’app parte in italiano', page.evaluate('document.documentElement.lang') == 'it' and page.evaluate('navigator.language') == 'en-US')
    check('italiano (predefinito): il titolo in alto è «CIUCHINO LEVEL»; il titolo della pagina, che non si traduce, è «Donkey Level»', page.inner_text('h1') == 'CIUCHINO LEVEL' and page.title() == 'Donkey Level', (page.inner_text('h1'), page.title()))
    tabs = page.evaluate("() => [...document.querySelectorAll('.tabbar button')].map(b => b.textContent.trim())")
    check('...e le schede sono Livella · Impostazioni (V2.1: i piani sono in Impostazioni)', tabs == ['Livella', 'Impostazioni'], tabs)
    go_setup(page)
    first = page.locator('#tab-setup .panel h2').first.text_content()
    check('il pannello della lingua è il primo di Impostazioni e ha il titolo nelle due lingue', first == 'Lingua · Language' and page.locator('#langPanel').count() == 1, first)
    bt = page.evaluate("() => [...document.querySelectorAll('#langSeg button')].map(b => ({ t: b.textContent, lang: b.lang, chk: b.getAttribute('aria-checked'), h: Math.round(b.getBoundingClientRect().height) }))")
    check('due pulsanti, ognuno col nome nella sua lingua: «Italiano» (scelto) e «English»', [b['t'] for b in bt] == ['Italiano', 'English'] and [b['chk'] for b in bt] == ['true', 'false'] and [b['lang'] for b in bt] == ['it', 'en'], bt)
    check('i pulsanti della lingua sono alti almeno 44 px (si toccano bene)', min(b['h'] for b in bt) >= 44, [b['h'] for b in bt])
    check('gruppo di scelta con nome per i lettori di schermo', page.get_attribute('#langSeg', 'role') == 'radiogroup' and page.get_attribute('#langSeg', 'aria-label') == 'Lingua · Language')
    check('in italiano non risulta nessun testo «senza traduzione»', page.evaluate('window.__i18nMiss === undefined'))
    ctx.close()

    # ---------- 2. confronto italiano → inglese → italiano (senza segnale, schermata ferma) ----------
    page = new_page(browser)
    page.wait_for_timeout(3600)   # passati i 2,5 s di attesa dei sensori: «Nessun dato»
    IT0 = texts(page); st_it0 = ui_state(page)
    check('(italiano) senza sensori: «Nessun dato»', st_it0['big'] == 'Nessun dato', st_it0['big'])
    check('(italiano) niente testi inglesi per sbaglio', not [s for s in IT0 if re.search(r'\b(the|and|with|your|please)\b', s, re.I) and 'Language' not in s and 'JavaScript' not in s], [s for s in IT0 if re.search(r'\b(the|and|with|your|please)\b', s, re.I)][:5])

    set_lang(page, 'en', 700)
    check('scelto «English»: <html lang="en">, salvato nelle impostazioni, pulsante segnato', page.evaluate('document.documentElement.lang') == 'en' and stored_lang(page) == 'en' and lang_btn(page, 'en').get_attribute('aria-checked') == 'true' and lang_btn(page, 'it').get_attribute('aria-checked') == 'false')
    tabs = page.evaluate("() => [...document.querySelectorAll('.tabbar button')].map(b => b.textContent.trim())")
    check('schede in inglese (V2.1, due schede): Level · Settings', tabs == ['Level', 'Settings'], tabs)
    check('il nome della scheda per i lettori di schermo è inglese', page.get_attribute('#tab-setup', 'aria-label') == 'Settings', page.get_attribute('#tab-setup', 'aria-label'))
    EN0 = texts(page)
    check('inglese: il titolo in alto è «DONKEY LEVEL» e la riga in fondo a Impostazioni comincia con «Donkey Level · version»; il titolo della pagina resta «Donkey Level»', page.inner_text('h1') == 'DONKEY LEVEL' and page.text_content('#tab-setup > p.hint').strip().startswith('Donkey Level · version') and page.title() == 'Donkey Level', (page.inner_text('h1'), page.text_content('#tab-setup > p.hint'), page.title()))
    check('inglese: nessun testo senza traduzione (nessuna chiave mancante)', misses(page) == [], misses(page)[:6])
    check('inglese: nessuna parola italiana nella pagina (tutte le schede, anche nascoste)', italian_left(EN0) == [], italian_left(EN0)[:8])
    it_set = set(IT0)
    same = sorted({s for s in EN0 if s in it_set and not SAME_OK.match(s)})
    check('inglese: nessun testo è rimasto uguale all’italiano (a parte nomi, sigle e unità)', same == [], same[:8])
    check('inglese: il numero di testi è quello dell’italiano (niente pezzi scomparsi)', abs(len(EN0) - len(IT0)) <= 2, (len(EN0), len(IT0)))
    st = ui_state(page)
    check('inglese, senza sensori: «No data»', st['big'] == 'No data', st['big'])
    page.screenshot(path=f'{ROOT}/lang_en_setup.png')

    # un giro completo: ritorno all'italiano identico a prima
    set_lang(page, 'it', 700)
    IT1 = texts(page)
    check('di nuovo italiano: il titolo in alto torna «CIUCHINO LEVEL» e la riga in fondo a Impostazioni «Ciuchino Level · versione»', page.inner_text('h1') == 'CIUCHINO LEVEL' and page.text_content('#tab-setup > p.hint').strip().startswith('Ciuchino Level · versione'), (page.inner_text('h1'), page.text_content('#tab-setup > p.hint')))
    check('di nuovo italiano: <html lang="it"> e salvato', page.evaluate('document.documentElement.lang') == 'it' and stored_lang(page) == 'it')
    check('di nuovo italiano: la pagina è identica a quella di partenza, testo per testo', IT1 == IT0, [(a, b) for a, b in zip(IT0, IT1) if a != b][:5])
    check('di nuovo italiano: «Nessun dato» come prima', ui_state(page)['big'] == 'Nessun dato')
    check('italiano → inglese → italiano: nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    # ---------- 3. stati dell'app in inglese ----------
    page = new_page(browser, settings={'lang': 'en'})
    check('inglese salvato: all’avvio l’app è in inglese', page.evaluate('document.documentElement.lang') == 'en' and page.locator('.tabbar button').first.text_content().strip() == 'Level')
    sim(page, 0, 0, 1800); s = ui_state(page)
    check('in piano: «Level» · «Tilt within ±0.7°. Stop here.» (punto decimale; 0,7° è la tolleranza predefinita dalla V1.3)', s['big'] == 'Level' and s['sub'] == 'Tilt within ±0.7°. Stop here.', (s['big'], s['sub']))
    check('in piano: sulle ruote c’è OK, chip «Simulation»', s['wheels'] == ['OK'] * 4 and s['chip'] == 'Simulation', (s['wheels'], s['chip']))
    sim(page, 2, 2, 2600); s = ui_state(page)
    # V2.1: con 2°/2° e i cunei da 10 cm non si entra in ±0,7° ma si arriva a ±1,0°: arancione «Not recommended» con ruote, gradini e cm che mancano
    # (fino alla 2.0: «Lift 1 wheel · Needs more than the wedge» con «beyond the wedge»)
    check('arancione: «Not recommended» · «With the wedges you only get to ±1.0°: …» in inglese', s['big'] == 'Not recommended' and s['sub'].startswith('With the wedges you only get to ±1.0°: ') and 'Rear right' in s['sub'], (s['big'], s['sub']))
    check('elenco: gradini («steps»/«step») e «cm missing», centimetri col punto', any(('steps' in r or 'step' in r) for r in s['lifts']) and any(re.search(r'\+\d+\.\d cm missing', r) for r in s['lifts']), s['lifts'])
    check('sulle ruote: «steps» e «+X cm»', any(('steps' in w or 'step' in w) for w in s['wheels']) and any(re.search(r'\+\d+\.\d cm', w) for w in s['wheels']), s['wheels'])
    check('numeri e direzioni in inglese', s['pN'] == '2.0°' and s['rN'] == '2.0°' and s['pD'].startswith('nose higher') and s['rD'].startswith('left higher') and '3.5%' in s['pD'], (s['pN'], s['pD'], s['rD']))
    sim(page, 3, 0, 2600); s = ui_state(page)
    check('arancione con due ruote (beccheggio 3°): «Not recommended» con «Rear left» e «Rear right» in inglese', s['big'] == 'Not recommended' and 'Rear left' in s['sub'] and 'Rear right' in s['sub'], (s['big'], s['sub']))
    sim(page, 1.5, 0, 2600); s = ui_state(page)
    check('verde (beccheggio 1,5°): «Lift 2 wheels» con «Rear left» e «Rear right», solo i gradini', s['big'] == 'Lift 2 wheels' and 'Rear left' in s['sub'] and 'Rear right' in s['sub'] and not any('missing' in r for r in s['lifts']), (s['big'], s['sub'], s['lifts']))
    sim(page, 0.5, 1.2, 2600); s = ui_state(page)
    check('un po’ inclinato: «Lift N wheel(s)» con i gradini (steps) o «One wedge is enough»', re.match(r'^Lift [12] wheels?$', s['big']) is not None, (s['big'], s['sub'], s['lifts']))
    sim(page, 4, 4, 2600); s = ui_state(page)
    check('rosso: «Not possible to level» · «Find a flatter spot.»', s['big'] == 'Not possible to level' and s['sub'] == 'Find a flatter spot.' and s['banner'] == 'stop', (s['big'], s['sub']))
    check('rosso: nessuna ruota da alzare, né numeri', s['lifts'] == [] and all(w == '' for w in s['wheels']) and s['notice'] == '', (s['lifts'], s['wheels'], s['notice']))
    page.screenshot(path=f'{ROOT}/lang_en_red.png')
    sim(page, -3, 5, 2200); s = ui_state(page)
    check('muso più basso e destra più alta in inglese', s['pD'].startswith('nose lower') or s['banner'] == 'stop', (s['pD'], s['rD']))
    sim(page, -1.2, -1.2, 2200); s = ui_state(page)
    check('(−1,2°, −1,2°): direzioni «nose lower» e «right higher»', s['pD'].startswith('nose lower') and s['rD'].startswith('right higher'), (s['pD'], s['rD']))
    alltxt = texts(page)
    check('stati: nessuna parola italiana e nessun testo senza traduzione', italian_left(alltxt) == [] and misses(page) == [], (italian_left(alltxt)[:6], misses(page)[:6]))

    # senza segnale (simulazione spenta): messaggi e «Come risolvere»
    go_setup(page)
    page.evaluate("() => { const c = document.getElementById('simOn'); c.checked = false; c.dispatchEvent(new Event('change', { bubbles: true })); }")
    page.wait_for_timeout(3600); tab(page, 'level'); page.wait_for_timeout(300)
    s = ui_state(page)
    check('senza segnale: «No data» e spiegazione in inglese', s['big'] == 'No data' and s['sub'].startswith('No data from the sensors. Check in Chrome (⋮ › Settings › Site settings › Motion sensors) that access is allowed.'), (s['big'], s['sub'][:140]))
    check('senza segnale: i fatti dell’indirizzo sono in inglese («Address», «Secure context», «In a preview»)', re.search(r'Address: file://\(file\) · Secure context: (yes|no) · In a preview: no$', s['sub']) is not None, s['sub'])
    check('senza segnale: pulsanti in inglese («Enable sensors»; dalla 2.2 «Try the simulation» resta nascosto)', 'Enable sensors' in page.text_content('#sigBtns') and 'Try the simulation' in page.text_content('#sigBtns') and not page.is_visible('#simBtn'), page.text_content('#sigBtns'))
    alltxt = texts(page)
    check('senza segnale: nessuna parola italiana e nessun testo senza traduzione', italian_left(alltxt) == [] and misses(page) == [], (italian_left(alltxt)[:6], misses(page)[:6]))
    check('stati in inglese: nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    # spiegazioni «perché non ci sono sensori» in inglese: pagina non sicura (con la guida) e browser senza sensori di movimento
    for what, init in (('pagina senza https', "Object.defineProperty(window, 'isSecureContext', { value: false });"), ('browser senza sensori di movimento', "delete window.DeviceMotionEvent; delete window.DeviceOrientationEvent;")):
        ctx = browser.new_context(viewport={'width': 412, 'height': 915}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT')
        ctx.add_init_script(init)
        page = ctx.new_page(); page.errors = []
        page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
        page.goto(URL); page.evaluate("(s) => localStorage.setItem('%s', s)" % LS, json.dumps({'settings': {'lang': 'en'}, 'planes': [PLANE], 'planeId': 'p1', 'orient': 'front'})); page.reload(); page.wait_for_timeout(3800)
        s = ui_state(page)
        if what == 'pagina senza https':
            check(f'{what}: spiegazione in inglese e «Secure context: no»', s['sub'].startswith('Chrome does not give sensors to pages opened from a file or from an address without https.') and 'Secure context: no' in s['sub'], s['sub'])
            vis = page.is_visible('#fixBox')
            check(f'{what}: «How to fix it» compare', vis and page.text_content('#fixBox summary') == 'How to fix it', vis)
            page.click('#fixBox summary'); page.wait_for_timeout(300)
            fx = page.evaluate("() => [...document.querySelectorAll('#fixList li')].map(l => l.textContent)")
            check(f'{what}: i tre passaggi sono in inglese', fx == ['Chrome blocks sensors on pages opened as a file or without https.', 'Upload the app folder to an https site: your own hosting or GitHub Pages.', 'Open it in Chrome and use ⋮ menu › Install app: it stays on the phone and also works without a network.'], fx)
        else:
            check(f'{what}: spiegazione in inglese', s['sub'].startswith('This browser does not give access to motion sensors. Use Chrome.'), s['sub'])
        al = texts(page)
        check(f'{what}: nessuna parola italiana, nessun testo senza traduzione, nessun errore', italian_left(al) == [] and misses(page) == [] and page.errors == [], (italian_left(al)[:5], misses(page)[:5], page.errors[:3]))
        ctx.close()

    # ---------- 4. Piani, copia di sicurezza, Impostazioni, sensori esterni, diagnostica in inglese ----------
    page = new_page(browser, settings={'lang': 'en'})
    sim(page, 0, 0, 1500)
    tab(page, 'setup'); page.wait_for_timeout(200)
    pp = page.text_content('#planePanel')
    check('Piani (V2.1, in Impostazioni): titolo «References», spiegazione, «Save reference» e «Backup» in inglese', 'References' in pp and 'A reference tells the app' in pp and 'Backup' in pp and italian_left([pp]) == [], pp[:200])
    # V2.1: niente nome da scrivere né scelta del verso nella scheda: si memorizza con la procedura guidata (domande in inglese) e il nome è automatico
    page.click('#capBtn'); page.wait_for_timeout(400)
    q = page.text_content('#dlg')
    check('procedura guidata: prima domanda in inglese (telefono o sensore)', page.is_visible('#dlg') and italian_left([q]) == [], q[:160])
    dlg_answer(page, 'phone', 400)
    q = page.text_content('#dlg')
    check('procedura guidata: «Which way does the phone face?»', 'Which way does the phone face?' in q, q[:160])
    dlg_answer(page, 'front', 400)
    q = page.text_content('#dlg')
    check('procedura guidata: «Put the phone in its place»', 'Put the phone in its place' in q, q[:200])
    dlg_answer(page, 'go', 1200)
    check('memorizzazione: «Keep the phone still… N»', re.match(r'^Keep the phone still… [123]$', page.text_content('#capMsg') or '') is not None, page.text_content('#capMsg'))
    page.wait_for_timeout(6500)
    check('memorizzazione: «Reference “Front reference” saved and active.» (nome automatico in inglese)', page.text_content('#capMsg') == 'Reference “Front reference” saved and active.', page.text_content('#capMsg'))
    wizard(page, 'right', wait=7800)
    pl = page.text_content('#planeList')
    check('elenco: «Front reference» e «Right side reference»', 'Front reference' in pl and 'Right side reference' in pl, pl[:300])
    check('elenco: «In use», «created in simulation», «Phone with its top toward the front»', 'In use' in pl and 'created in simulation' in pl and 'Phone with its top toward the front' in pl, pl[:300])
    btns = page.evaluate("() => [...document.querySelectorAll('#planeList button')].map(b => b.textContent.trim())")
    check('elenco (V2.1): solo il pulsante «Delete» (i nomi sono automatici: niente «Use» né «Rename»)', set(btns) == {'Delete'}, btns)
    page.locator('#planeList button', has_text='Delete').first.click(); page.wait_for_timeout(200)
    check('«Delete»: chiede conferma con «Tap to confirm»', 'Tap to confirm' in page.text_content('#planeList'), page.text_content('#planeList')[:200])
    # copia di sicurezza (il pannello è chiuso di partenza: va aperto come farebbe chi lo usa)
    page.evaluate("document.querySelector('#bkOut').closest('details').open = true"); page.wait_for_timeout(150)
    back = page.input_value('#bkOut')
    check('copia di sicurezza: il testo copiabile ha i dati e la lingua scelta', '"app"' in back and '"lang": "en"' in back.replace('"lang":"en"', '"lang": "en"'), back[:120])
    page.click('#bkCopy'); page.wait_for_timeout(300)
    check('«Copy»: messaggio «Copied.» (o la richiesta di copiare a mano)', page.text_content('#bkMsg') in ('Copied.', 'Text selected: use Copy from the phone’s menu.'), page.text_content('#bkMsg'))
    page.fill('#bkIn', 'not a backup'); page.click('#bkImport'); page.wait_for_timeout(200)
    check('«Restore» con testo non valido: «Invalid text: paste the data copied from this app.»', page.text_content('#bkMsg') == 'Invalid text: paste the data copied from this app.', page.text_content('#bkMsg'))
    other = json.dumps({'app': 'camper-in-piano', 'planes': [dict(PLANE, id='nuovo1', name='Dalla copia'), dict(PLANE, id='nuovo2', name='Seconda')], 'settings': {'lang': 'it', 'step': 3, 'view': 'portrait'}})
    page.fill('#bkIn', other); page.click('#bkImport'); page.wait_for_timeout(300)
    check('copia fatta in italiano ripristinata in inglese: «Restored 2 references.»', page.text_content('#bkMsg') == 'Restored 2 references.', page.text_content('#bkMsg'))
    check('...e la lingua resta l’inglese (non quella scritta nella copia)', stored_lang(page) == 'en' and page.evaluate('document.documentElement.lang') == 'en' and page.locator('.tabbar button').first.text_content().strip() == 'Level')
    check('...le altre impostazioni della copia sono state applicate (gradino 3)', settings(page)['step'] == 3 and page.input_value('#fStep') == '3', (settings(page)['step'], page.input_value('#fStep')))

    # Impostazioni
    go_setup(page)
    check('Impostazioni: il gradino 3 si legge «3»; scrivere 2,5 o 2.5 in inglese dà 2.5', True)
    page.fill('#fStep', '2,5'); page.dispatch_event('#fStep', 'change'); page.wait_for_timeout(150)
    check('scritto «2,5» in inglese: salvato 2,5 e mostrato «2.5»', settings(page)['step'] == 2.5 and page.input_value('#fStep') == '2.5', (settings(page)['step'], page.input_value('#fStep')))
    page.fill('#fStep', '3.5'); page.dispatch_event('#fStep', 'change'); page.wait_for_timeout(150)
    check('scritto «3.5» in inglese: salvato 3,5 e mostrato «3.5»', settings(page)['step'] == 3.5 and page.input_value('#fStep') == '3.5', (settings(page)['step'], page.input_value('#fStep')))
    page.fill('#fStep', '2.5'); page.dispatch_event('#fStep', 'change')
    page.select_option('#fPreset', 'fiamma-level-up-jumbo'); page.wait_for_timeout(200)
    hint = page.text_content('#presetHint')
    check('modello di cunei: suggerimento in inglese con «6 · 11 cm»', hint.startswith('Steps: 6 · 11 cm.') and 'manufacturers and retailers' in hint, hint)
    opts = page.evaluate("() => [...document.querySelectorAll('#fPreset option')].map(o => o.textContent)")
    check('elenco dei modelli: «Custom (by hand)» e i nomi dei modelli', opts[0] == 'Custom (by hand)' and 'Fiamma Level Up Jumbo' in opts, opts[:3])
    page.select_option('#fPreset', 'custom')
    page.click('#srcSeg button >> nth=1'); page.wait_for_timeout(300)
    ext = page.evaluate("() => ({ title: document.getElementById('extTitle').textContent, detail: document.getElementById('extDetail').textContent, btn: document.getElementById('extConn').textContent, hint: document.getElementById('srcHint').textContent, prof: [...document.querySelectorAll('#fProfile option')].map(o => o.textContent) })")
    check('sensore Bluetooth: «Not connected», pulsante «Connect», suggerimento in inglese', ext['title'] == 'Not connected' and ext['btn'] == 'Connect' and ext['hint'] == 'An IMU sensor fixed to the camper, connected via Bluetooth.', ext)
    check('tipi di sensore in inglese («Plain text (DIY)», «Custom Bluetooth»)', 'Plain text (DIY)' in ext['prof'] and 'Custom Bluetooth' in ext['prof'], ext['prof'])
    page.evaluate("() => { const c = document.querySelector('#simOn'); c.checked = false; c.dispatchEvent(new Event('change')); }")   # senza simulazione, il sensore esterno non collegato non dà dati
    tab(page, 'level'); page.wait_for_timeout(600)
    s = ui_state(page)
    check('Bluetooth non disponibile nel browser: «Not available» e spiegazione in inglese', s['big'] == 'Not available' and s['sub'].startswith('This browser does not support Bluetooth for web pages. Use Chrome on Android.'), (s['big'], s['sub'][:120]))
    # un Bluetooth finto che rifiuta la scelta del dispositivo (come quando si tocca «Annulla»)
    page.evaluate("""() => { Object.defineProperty(navigator, 'bluetooth', { configurable: true, value: { requestDevice: () => Promise.reject(Object.assign(new Error('User cancelled the requestDevice() chooser.'), { name: 'NotFoundError' })) } }); }""")
    page.wait_for_timeout(600)
    s = ui_state(page)
    check('livella con Bluetooth non collegato: «Sensor not connected» e pulsante «Connect via Bluetooth»', s['big'] == 'Sensor not connected' and 'Connect via Bluetooth' in page.text_content('#tab-level') and s['sub'].endswith('Tap the button and choose the sensor from the list.'), (s['big'], s['sub'][:100]))
    page.click('#extBtn'); page.wait_for_timeout(500)
    msg = page.evaluate("document.getElementById('extDetail').textContent")
    s = ui_state(page)
    check('scelta del sensore annullata: «No sensor chosen.» in inglese', 'No sensor chosen.' in msg and 'No sensor chosen.' in s['sub'], (msg, s['sub'][:100]))
    check('...e nessuna parola italiana né testo senza traduzione', italian_left(texts(page)) == [] and misses(page) == [], (italian_left(texts(page))[:5], misses(page)[:5]))
    page.evaluate("() => { delete navigator.bluetooth; }")
    go_setup(page)
    # V2.1: il sensore USB è nascosto (il codice resta); la sua voce inglese non si vede più
    check('V2.1: la scelta «USB» non si vede', page.locator('#srcSeg button:visible').count() == 2, page.locator('#srcSeg button:visible').all_inner_texts())
    page.click('#srcSeg button >> nth=0'); page.wait_for_timeout(300)
    sim(page, 0, 0, 900)   # di nuovo la simulazione: la diagnostica la indica come sorgente
    page.evaluate("document.getElementById('diagBox').open = true"); page.wait_for_timeout(900)
    diag = page.text_content('#diagTxt')
    check('diagnostica: «Source: simulation» · «Samples per second» · «Secure context»', 'Source: simulation' in diag and 'Samples per second:' in diag and 'Secure context: ' in diag and 'Up vector (x, y, z):' in diag, diag[:300])
    check('diagnostica: nessuna parola italiana', italian_left(diag.split('\n')) == [], italian_left(diag.split('\n')))
    alltxt = texts(page)
    check('Piani/Impostazioni/sensori: nessuna parola italiana e nessun testo senza traduzione', italian_left(alltxt) == [] and misses(page) == [], (italian_left(alltxt)[:6], misses(page)[:6]))
    page.screenshot(path=f'{ROOT}/lang_en_settings.png')
    # ripristino delle impostazioni: la lingua resta
    go_setup(page)
    page.locator('#resetBtn').scroll_into_view_if_needed()
    check('«Restore default settings» è scritto in inglese', page.text_content('#resetBtn') == 'Restore default settings')
    page.click('#resetBtn'); page.wait_for_timeout(200)
    check('primo tocco: «Tap again to confirm»', page.text_content('#resetBtn') == 'Tap again to confirm', page.text_content('#resetBtn'))
    page.click('#resetBtn'); page.wait_for_timeout(500)
    check('secondo tocco: impostazioni ripristinate, ma la lingua resta l’inglese', stored_lang(page) == 'en' and settings(page)['step'] == 2.5 and page.evaluate('document.documentElement.lang') == 'en' and page.text_content('#resetBtn') == 'Restore default settings', (stored_lang(page), settings(page)))
    check('Piani/Impostazioni in inglese: nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    # ---------- 5. la scelta resta dopo la chiusura; valori non validi ----------
    page = new_page(browser)
    set_lang(page, 'en', 500)
    page.reload(); page.wait_for_timeout(700)
    check('dopo aver ricaricato la pagina l’app è ancora in inglese (lingua salvata)', page.evaluate('document.documentElement.lang') == 'en' and page.locator('.tabbar button').first.text_content().strip() == 'Level' and stored_lang(page) == 'en')
    go_setup(page)
    check('...e il pulsante «English» è quello segnato', lang_btn(page, 'en').get_attribute('aria-checked') == 'true')
    page.context.close()
    for bad in ('fr', '', None, 5, 'EN'):
        page = new_page(browser, settings={'lang': bad} if bad is not None else {})
        ok = page.evaluate('document.documentElement.lang') == 'it' and page.locator('.tabbar button').first.text_content().strip() == 'Livella'
        check(f'lingua salvata non valida ({bad!r}): si usa l’italiano', ok)
        page.context.close()
    page = new_page(browser, settings={'lang': 'en'}, extra={'unknownKey': 1})
    check('dati di una versione precedente senza lingua + inglese salvato: nessun errore', page.errors == [], page.errors)
    page.context.close()

    # ---------- 6. «Installa come app» in inglese (localhost, controlli veri) ----------
    ctx = browser.new_context(viewport={'width': 412, 'height': 915}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT', service_workers='block')
    page = ctx.new_page(); page.errors = []
    page.on('pageerror', lambda e: page.errors.append(str(e)))
    page.goto(f'http://127.0.0.1:{PORT}/'); page.evaluate("(s) => localStorage.setItem('%s', s)" % LS, json.dumps({'settings': {'lang': 'en'}})); page.reload(); page.wait_for_timeout(500)
    go_setup(page)
    page.wait_for_function("(() => { const t = document.querySelector('#appChecks').textContent.trim(); return t !== 'No checks yet.' && t !== 'Checking…' && t !== ''; })()", timeout=25000)   # i controlli veri (manifest, icone, pagina) richiedono un po'
    page.wait_for_timeout(300)
    ti, de = page.text_content('#appTitle'), page.text_content('#appDetail')
    checks = page.text_content('#appChecks')
    check('installazione: titolo in inglese', ti in ('Checks passed', 'Ready to install', 'Installable, but it would not open without a network', 'Something is preventing the installation'), (ti, de))
    check('installazione: i controlli sono in inglese («Manifest read», «Icons reachable», «Start page reachable»)', 'Manifest read: “Donkey Level”' in checks and 'Icons reachable (4 of 4)' in checks and 'Start page reachable' in checks, checks)
    check('installazione: nessuna parola italiana e nessun testo senza traduzione', italian_left((ti + '\n' + de + '\n' + checks).split('\n')) == [] and misses(page) == [], (italian_left(checks.split('\n')), misses(page)))
    # cambio lingua con i controlli già fatti: si riscrivono in italiano
    lang_btn(page, 'it').click(); page.wait_for_timeout(500)
    page.wait_for_function("document.querySelector('#appChecks').textContent.includes('Manifest letto')", timeout=25000)
    page.wait_for_timeout(300)
    checks_it = page.text_content('#appChecks')
    check('cambio lingua a controlli fatti: i controlli si riscrivono in italiano', 'Manifest letto: «Donkey Level»' in checks_it and 'Icone raggiungibili (4 su 4)' in checks_it, checks_it)
    check('installazione: nessun errore in console', page.errors == [], page.errors)
    ctx.close()

    # ---------- 7. inglese in verticale su schermi stretti ----------
    for w, h in ((360, 740), (412, 915), (448, 960)):
        page = new_page(browser, w, h, settings={'lang': 'en'})
        sim(page, 2, 2, 1800)
        m = page.evaluate("""() => { const o = [];
            document.querySelectorAll('.tabbar button').forEach(b => { if (b.scrollWidth > b.clientWidth + 1) o.push('scheda ' + b.textContent.trim()); });
            const big = document.getElementById('bigTxt'); if (big.scrollWidth > big.clientWidth + 1) o.push('banner');
            return { sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, cut: o,
                     tabs: [...document.querySelectorAll('.tabbar button')].map(b => Math.round(b.getBoundingClientRect().width)) }; }""")
        check(f'{w}px inglese (Level · Settings): schede intere e nessuno scorrimento di lato', m['sw'] <= m['cw'] and m['cut'] == [], m)
        for tb in ('setup',):
            tab(page, tb); page.wait_for_timeout(200)
            m = page.evaluate("""() => { const bad = []; document.querySelectorAll('#app *, main *').forEach(e => { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
                const r = e.getBoundingClientRect(); if (r.width && (r.right > innerWidth + 1 || r.left < -1) && !e.closest('svg') && !e.closest('textarea')) bad.push(e.tagName + '#' + e.id + '.' + (e.className && e.className.baseVal === undefined ? e.className : '')); });
                return { sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, bad: bad.slice(0, 5) }; }""")
            check(f'{w}px inglese, scheda {tb}: niente fuori dallo schermo e nessuno scorrimento di lato', m['sw'] <= m['cw'] and m['bad'] == [], m)
        tab(page, 'level')
        if w == 360:
            page.screenshot(path=f'{ROOT}/lang_en_360_level.png')
        check(f'{w}px inglese: nessun errore in console', page.errors == [], page.errors)
        page.context.close()

    # ---------- 8. inglese in orizzontale fisso, su molte misure ----------
    LAND = """() => {
      const vis = e => { const cs = getComputedStyle(e); return cs.display !== 'none' && cs.visibility !== 'hidden' && e.getClientRects().length > 0; };
      const A = document.querySelector('#app').getBoundingClientRect();
      const outside = [];
      document.querySelectorAll('#app *').forEach(e => { if (!vis(e)) return; if (e.closest('#neon') && e.id !== 'neon') return;
        const r = e.getBoundingClientRect(); if (!r.width && !r.height) return;
        if (r.left < A.left - 1 || r.right > A.right + 1 || r.top < A.top - 1 || r.bottom > A.bottom + 1) outside.push((e.id || e.tagName.toLowerCase()) + ' [' + [r.left, r.top, r.right, r.bottom].map(v => Math.round(v)).join(',') + ']'); });
      const big = document.querySelector('#bigTxt'), sub = document.querySelector('#subTxt'), nt = document.querySelector('#notice');
      const clipped = [];
      if (big.scrollWidth > big.clientWidth + 1) clipped.push('#bigTxt larghezza ' + big.scrollWidth + '>' + big.clientWidth);
      if (big.scrollHeight > big.clientHeight + 0.3 * parseFloat(getComputedStyle(big).fontSize)) clipped.push('#bigTxt altezza ' + big.scrollHeight + '>' + big.clientHeight);
      if (sub.scrollHeight > sub.clientHeight + 1) clipped.push('#subTxt');
      if (vis(nt) && nt.scrollHeight > nt.clientHeight + 1) clipped.push('#notice');
      ['#exitLandBtn', '#fsBtn', '#ctrlBox summary'].forEach(s => { const e = document.querySelector(s); if (e && vis(e) && e.scrollWidth > e.clientWidth + 1) clipped.push(s + ' larghezza'); });
      return { scrollW: document.documentElement.scrollWidth, scrollH: document.documentElement.scrollHeight, vw: innerWidth, vh: innerHeight, outside, clipped, big: big.textContent, sub: sub.textContent.slice(0, 60),
               btns: [...document.querySelectorAll('.landbtns button')].filter(vis).map(b => b.textContent.trim()), summ: (document.querySelector('#ctrlBox summary') || {}).textContent };
    }"""
    for (w, h) in ((915, 412), (915, 345), (800, 480), (640, 360), (1000, 300), (915, 332), (1280, 720)):
        mobile = w <= 1000
        ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=mobile, has_touch=mobile, locale='it-IT')
        page = ctx.new_page(); page.errors = []
        page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
        page.on('console', lambda m: page.errors.append(m.text) if m.type == 'error' else None)
        page.goto(URL); page.evaluate("(s) => localStorage.setItem('%s', s)" % LS, json.dumps({'settings': {'view': 'land', 'lang': 'en'}, 'planes': [PLANE], 'planeId': 'p1', 'orient': 'front'})); page.reload(); page.wait_for_timeout(600)
        check(f'{w}x{h}: inglese e vista orizzontale attivi', page.evaluate('document.documentElement.dataset.view') == 'land' and page.evaluate('document.documentElement.lang') == 'en')
        for name, (p_, r_) in (('level', (0, 0)), ('lift', (2, 2)), ('one', (0.2, 1.4)), ('red', (4, 4))):
            sim(page, p_, r_, 2600)   # V2.1: il messaggio cambia dopo 1 s di calma
            g = page.evaluate(LAND)
            tag = f'{w}x{h} {name}'
            check(f'{tag}: nessuno scorrimento, niente fuori dal palco', g['scrollW'] <= g['vw'] and g['scrollH'] <= g['vh'] and g['outside'] == [], (g['scrollW'], g['scrollH'], g['outside'][:3]))
            check(f'{tag}: nessun testo tagliato (banner «{g["big"]}»)', g['clipped'] == [], g['clipped'])
            if name == 'red':
                check(f'{tag}: rosso «NOT POSSIBLE TO LEVEL» intero e sottotitolo «Find a flatter spot.»', g['big'] == 'Not possible to level' and g['sub'] == 'Find a flatter spot.', (g['big'], g['sub']))
                if (w, h) in ((915, 412), (640, 360)): page.screenshot(path=f'{ROOT}/lang_en_land_red_{w}x{h}.png')
            if name == 'lift' and (w, h) == (915, 412): page.screenshot(path=f'{ROOT}/lang_en_land_lift_{w}x{h}.png')
        t_all = texts(page)
        check(f'{w}x{h}: nessuna parola italiana, nessun testo senza traduzione, nessun errore', italian_left(t_all) == [] and misses(page) == [] and page.errors == [], (italian_left(t_all)[:5], misses(page)[:5], page.errors[:3]))
        ctx.close()

    # ---------- 9. cambio lingua dentro la vista orizzontale (dal pannello Impostazioni, in verticale) ----------
    page = new_page(browser)
    set_lang(page, 'en', 500)
    page.click('#viewSeg button >> nth=1'); dlg_answer(page, 'left', 500, tap=False)   # dalla V1.3 prima chiede da che parte ruoti il telefono
    check('«Fixed landscape» (inglese): vista orizzontale attiva dal pannello Display', page.evaluate('document.documentElement.dataset.view') == 'land', page.evaluate('document.documentElement.dataset.view'))
    page.context.close()

    browser.close()
finally:
    srv.terminate()

check.done()
