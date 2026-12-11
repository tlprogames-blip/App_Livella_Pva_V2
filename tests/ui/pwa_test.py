import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import subprocess, sys, time, json, socket, struct
from playwright.sync_api import sync_playwright

PORT = 8765
DIR = REL_DIR
IP = subprocess.check_output(['hostname', '-I']).decode().split()[0]
fails = []
def check(name, cond, extra=''):
    print(('OK   ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra != '' else ''))
    if not cond: fails.append(name)

srv = subprocess.Popen(['python3', '-m', 'http.server', str(PORT), '--bind', '0.0.0.0', '--directory', DIR], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.0)
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(**LAUNCH, args=['--no-sandbox', '--no-proxy-server'])

        # ---------- A. localhost: contesto sicuro, installabile, offline ----------
        ctx = browser.new_context(viewport={'width': 412, 'height': 915}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT')
        page = ctx.new_page()
        errs = []
        page.on('console', lambda m: errs.append(m.text) if m.type in ('error', 'warning') else None)
        page.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))
        page.goto(f'http://localhost:{PORT}/')
        page.wait_for_timeout(500)
        check('localhost: contesto sicuro', page.evaluate('window.isSecureContext') is True)
        ready = page.evaluate("""async () => { const r = await navigator.serviceWorker.ready; return r.active ? r.active.state : 'none'; }""")
        check('service worker attivo', ready == 'activated', ready)
        names = page.evaluate("""async () => await caches.keys()""")
        check('una sola memoria, versione 2.1', names == ['donkey-level-v2.1'], names)
        cached = page.evaluate("""async () => (await (await caches.open('donkey-level-v2.1')).keys()).map(r => new URL(r.url).pathname).sort()""")
        check('file in memoria per l’uso offline (pagina, indice, manifest)', {'/', '/index.html', '/manifest.webmanifest'} <= set(cached), cached)
        cdp = ctx.new_cdp_session(page)
        man = cdp.send('Page.getAppManifest')
        check('manifest letto senza errori', man.get('errors') == [] and man.get('url', '').endswith('manifest.webmanifest'), man.get('errors'))
        mj = json.loads(man['data'])
        check('manifest: schermo intero, avvio relativo, nessun id che leghi l’app all’indirizzo', mj['display'] == 'standalone' and mj['start_url'] == './' and mj['scope'] == './' and 'id' not in mj, mj)
        check('manifest: icone «any» e «maskable» separate, 192 e 512', sorted((i['sizes'], i['purpose']) for i in mj['icons']) == [('192x192', 'any'), ('192x192', 'maskable'), ('512x512', 'any'), ('512x512', 'maskable')], mj['icons'])
        def png_size(path):
            d = open(path, 'rb').read(24)
            return d[:8] == b'\x89PNG\r\n\x1a\n', '%dx%d' % struct.unpack('>II', d[16:24])
        check('manifest: le quattro icone esistono e sono PNG delle misure dichiarate', all(png_size(DIR + '/' + i['src']) == (True, i['sizes']) for i in mj['icons']), [(i['src'], png_size(DIR + '/' + i['src'])) for i in mj['icons']])
        # ricarico una volta (ora la pagina è controllata dal service worker), poi tolgo la rete
        page.reload(); page.wait_for_timeout(500)
        check('pagina controllata dal service worker', page.evaluate('!!navigator.serviceWorker.controller'))
        ctx.set_offline(True)
        page.reload(); page.wait_for_timeout(800)
        check('offline: l’app si apre', page.title() == 'Donkey Level' and page.is_visible('.tabbar'), page.title())
        check('offline: nessun errore di rete in pagina', not [e for e in errs if 'PAGEERROR' in e], errs)
        page.click('.tabbar button[data-tab="setup"]')
        page.click('#capBtn'); page.wait_for_timeout(400)   # V2.1: «Memorizza piano» apre la procedura guidata
        check('offline: l’app risponde («Memorizza piano» apre la prima domanda)', page.is_visible('#dlg'))
        page.keyboard.press('Escape')
        ctx.set_offline(False)
        ctx.close()

        # installabilità: serve un profilo normale, non l'incognito che Playwright usa di solito
        import tempfile
        pdir = tempfile.mkdtemp(prefix='chromeprof_')
        pctx = p.chromium.launch_persistent_context(pdir, **LAUNCH, args=['--no-sandbox', '--no-proxy-server'], viewport={'width': 412, 'height': 915}, is_mobile=True, has_touch=True, locale='it-IT')
        ppage = pctx.new_page()
        ppage.goto(f'http://localhost:{PORT}/')
        ppage.wait_for_timeout(1500)
        pcdp = pctx.new_cdp_session(ppage)
        inst = pcdp.send('Page.getInstallabilityErrors')
        check('installabile in un profilo normale (nessun errore)', inst.get('installabilityErrors') == [], inst)
        ppage.wait_for_timeout(3500)
        pan = ppage.evaluate("document.querySelector('#appTitle').textContent")
        print('     pannello «Installa come app» nel Chrome vero:', pan)
        check('il pannello dice «Pronta da installare» (avviso vero del browser) oppure «Controlli superati»', pan in ('Pronta da installare', 'Controlli superati'), pan)
        pctx.close()

        # ---------- B. indirizzo non sicuro (http su IP): spiegazione e passi per https ----------
        ctx = browser.new_context(viewport={'width': 412, 'height': 915}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT')
        page = ctx.new_page()
        errs_b = []
        page.on('console', lambda m: errs_b.append(m.text) if m.type in ('error', 'warning') else None)
        page.on('pageerror', lambda e: errs_b.append('PAGEERROR ' + str(e)))
        page.goto(f'http://{IP}:{PORT}/')
        page.wait_for_timeout(3500)
        sec = page.evaluate('window.isSecureContext')
        check('IP non locale: contesto NON sicuro', sec is False, sec)
        dm = page.evaluate("typeof DeviceMotionEvent")
        check('IP non locale: Chrome nasconde i sensori (DeviceMotionEvent assente)', dm == 'undefined', dm)
        big = page.text_content('#bigTxt'); sub = page.text_content('#subTxt')
        print('     banner:', big, '|', sub)
        check('banner: dice che serve https (non “browser non supportato”)', 'https' in sub.lower() and 'supporta' not in sub.lower(), sub)
        check('riquadro dei passi visibile', page.is_visible('#fixBox'))
        page.evaluate("document.querySelector('#fixBox').open = true")
        steps = page.locator('#fixList li').all_inner_texts()
        check('passi: citano Chrome e https', any('Chrome' in t for t in steps) and any('https' in t.lower() for t in steps), steps)
        check('http non sicuro: niente service worker, ma l’app funziona', page.evaluate("'serviceWorker' in navigator") is False and page.is_visible('.tabbar') and not [e for e in errs_b if 'PAGEERROR' in e], errs_b)
        page.screenshot(path=UI_OUT + '/p1_insecure.png', full_page=False)
        ctx.close()
        browser.close()
finally:
    srv.terminate()

print()
print('TUTTO OK' if not fails else ('FALLITE: ' + '; '.join(fails)))
