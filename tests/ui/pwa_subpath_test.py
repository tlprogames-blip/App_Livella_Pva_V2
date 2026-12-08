"""Installabilità come su GitHub Pages: il pacchetto messo in una sottocartella di un sito, e i modi sbagliati di caricarlo.
Chrome stesso (profilo normale, non incognito) dice se l'app è installabile; il pannello dell'app deve dire la stessa cosa."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json, os, shutil, subprocess, tempfile, time
from playwright.sync_api import sync_playwright

PORT = 8792
SRC = REL_DIR
PKG = sorted(os.listdir(SRC))
fails = []
def check(name, cond, extra=''):
    print(('OK   ' if cond else 'FAIL ') + name + (('  ' + str(extra).replace('\n', ' ⏎ ')) if extra != '' else ''))
    if not cond: fails.append(name)

site = tempfile.mkdtemp(prefix='site_')
def put(folder, files, extra_copy=None):
    d = os.path.join(site, folder); os.makedirs(d, exist_ok=True)
    for f in files: shutil.copy(os.path.join(SRC, f), os.path.join(d, f))
    if extra_copy: shutil.copy(os.path.join(SRC, 'index.html'), os.path.join(d, extra_copy))
put('donkey-level', PKG, 'donkey-level.html')               # il pacchetto completo (+ la copia col nome lungo)
put('a/b/c', PKG)                                                  # molto in profondità
put('solo', ['index.html'])                                        # SOLO il file della pagina (il caso più probabile di errore)
put('senza-icone', [f for f in PKG if not f.endswith('.png')])      # niente icone
put('senza-sw', [f for f in PKG if f != 'sw.js'])                  # niente service worker
put('senza-manifest', [f for f in PKG if f != 'manifest.webmanifest'])
srv = subprocess.Popen(['python3', '-m', 'http.server', str(PORT), '--bind', '127.0.0.1', '--directory', site], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
ct = subprocess.run(['curl', '-sI', f'http://127.0.0.1:{PORT}/donkey-level/manifest.webmanifest'], capture_output=True, text=True).stdout.lower()
print('file nel pacchetto:', PKG)

def probe(p, path, wait=7500):
    pdir = tempfile.mkdtemp(prefix='chromeprof_')
    ctx = p.chromium.launch_persistent_context(pdir, **LAUNCH, args=['--no-sandbox', '--no-proxy-server'], viewport={'width': 412, 'height': 915}, is_mobile=True, has_touch=True, locale='it-IT')
    pg = ctx.new_page(); pg.goto(f'http://localhost:{PORT}{path}'); pg.wait_for_timeout(wait)
    cdp = ctx.new_cdp_session(pg)
    inst = [e['errorId'] for e in cdp.send('Page.getInstallabilityErrors')['installabilityErrors']]
    man = cdp.send('Page.getAppManifest')
    panel = (pg.text_content('#appTitle') or '').strip(), (pg.text_content('#appDetail') or '').strip(), (pg.text_content('#appChecks') or '').strip()
    ctx.close()
    return inst, man, panel

try:
    with sync_playwright() as p:
        for label, path in [('pacchetto in /donkey-level/', '/donkey-level/'),
                            ('…aperto come donkey-level.html', '/donkey-level/donkey-level.html'),
                            ('pacchetto in /a/b/c/', '/a/b/c/')]:
            inst, man, panel = probe(p, path)
            print(f'\n== {label}\n   Chrome: errori {inst} | pannello: {panel[0]}')
            check(f'{label}: Chrome non trova errori di installabilità', inst == [], inst)
            check(f'{label}: manifest letto senza errori', man.get('errors') == [] and man.get('url', '').endswith('/manifest.webmanifest'), man.get('errors'))
            check(f'{label}: il pannello non segnala problemi', panel[0] in ('Controlli superati', 'Pronta da installare'), panel[0])
            check(f'{label}: nei dettagli niente ✗', '✗' not in panel[2], panel[2])
        base = json.loads(open(SRC + '/manifest.webmanifest').read())
        inst, man, panel = probe(p, '/donkey-level/')
        parsed = man.get('parsed') or {}
        check('in sottocartella lo scope che Chrome calcola è la cartella dell’app, non la radice del sito', parsed.get('scope') == f'http://localhost:{PORT}/donkey-level/', parsed.get('scope'))

        BLOCCA = 'Qualcosa impedisce l’installazione'
        for label, path, must_chrome, title_exp, panel_has in [
            ('SOLO il file della pagina', '/solo/', True, BLOCCA, ['Manca il file manifest.webmanifest', 'errore 404', 'Manca il file sw.js']),
            ('senza icone', '/senza-icone/', True, BLOCCA, ['Mancano le icone']),
            ('senza manifest (ma con sw.js e icone)', '/senza-manifest/', True, BLOCCA, ['Manca il file manifest.webmanifest']),
            ('senza sw.js (Chrome lo installa lo stesso, ma offline non si apre)', '/senza-sw/', False, 'Installabile, ma senza rete non si aprirebbe', ['Manca il file sw.js']),
        ]:
            inst, man, panel = probe(p, path, wait=4000)
            print(f'\n== {label}\n   Chrome: errori {inst}\n   pannello: {panel[0]} | {panel[1]}')
            if must_chrome: check(f'{label}: Chrome conferma che NON è installabile', len(inst) > 0, inst)
            else: check(f'{label}: Chrome lo considera installabile (il service worker non è obbligatorio)', inst == [], inst)
            check(f'{label}: titolo del pannello «{title_exp}»', panel[0] == title_exp, panel[0])
            for s in panel_has: check(f'{label}: il pannello scrive «{s}»', s in panel[2], panel[2])
        browser_unused = None
finally:
    srv.terminate()

print()
print('TUTTO OK' if not fails else ('FALLITE: ' + '; '.join(fails)))
