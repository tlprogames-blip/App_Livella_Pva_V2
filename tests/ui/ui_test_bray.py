import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json, re, sys, hashlib, base64
from playwright.sync_api import sync_playwright

ROOT = UI_OUT
URL = 'file://' + os.path.join(REL_DIR, 'index.html')
fails = 0
# La simulazione appoggia il telefono su un piano storto (0,7° e 0,4°): per essere davvero «in piano» i cursori vanno a (-0,7; +0,4).
LEVEL = (-0.7, 0.4)
TILT = (3, 0.4)


def check(name, cond, extra=''):
    global fails
    if not cond:
        fails += 1
    print(('OK   ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra != '' else ''), flush=True)


# Spia: conta le partenze del raglio (con durata, canali, guadagno) e registra quando la bolla è verde / il camper si muove.
SPY = r"""
(() => {
  window.__brays = [];
  const Src = window.AudioBufferSourceNode;
  if (Src) {
    const origConnect = AudioNode.prototype.connect;
    AudioNode.prototype.connect = function (dest, ...r) {
      try { if (this instanceof Src && dest instanceof GainNode) this.__gain = dest.gain.value; } catch (e) {}
      return origConnect.call(this, dest, ...r);
    };
    const origStart = Src.prototype.start;
    Src.prototype.start = function (...a) {
      try { window.__brays.push({ t: performance.now(), dur: this.buffer ? this.buffer.duration : null, ch: this.buffer ? this.buffer.numberOfChannels : null, gain: this.__gain, state: this.context ? this.context.state : null }); } catch (e) {}
      return origStart.apply(this, a);
    };
  }
  window.__trace = [];
  setInterval(() => {
    const rig = document.querySelector('#rig'), app = document.querySelector('#app');
    if (!rig || !app) return;
    const l = rig.dataset.state === 'level', mv = app.classList.contains('is-moving');
    const last = window.__trace[window.__trace.length - 1];
    if (!last || last[1] !== l || last[2] !== mv) window.__trace.push([performance.now(), l, mv]);
  }, 25);
})();
"""

# Come il telefono: un AudioContext creato prima di un vero tocco resta fermo, e si sblocca solo con resume() dopo un tocco.
GATE = r"""
(() => {
  let unlocked = false;
  const mark = e => { if (e.isTrusted) unlocked = true; };
  ['pointerup', 'click', 'keydown', 'touchend'].forEach(t => window.addEventListener(t, mark, true));
  const AC = window.AudioContext;
  const getState = Object.getOwnPropertyDescriptor(BaseAudioContext.prototype, 'state').get;
  window.AudioContext = class extends AC {
    constructor(...a) {
      super(...a);
      this.__blocked = !unlocked;
      Object.defineProperty(this, 'state', { get: () => (this.__blocked ? 'suspended' : getState.call(this)), configurable: true });
    }
    resume() {
      if (this.__blocked && !unlocked) return new Promise(() => {});
      const was = this.__blocked; this.__blocked = false;
      const p = super.resume();
      if (was) setTimeout(() => this.dispatchEvent(new Event('statechange')), 0);
      return p;
    }
  };
})();
"""

NOAUDIO = "delete window.AudioContext; delete window.webkitAudioContext;"


def open_page(b, w=412, h=915, settings=None, gate=False, noaudio=False, scheme='light', raw=None):
    ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, is_mobile=True, has_touch=True, locale='it-IT', color_scheme=scheme)
    ctx.add_init_script(theme_script(scheme))
    ctx.add_init_script(SPY)
    if gate:
        ctx.add_init_script(GATE)
    if noaudio:
        ctx.add_init_script(NOAUDIO)
    pg = ctx.new_page()
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.goto(URL)
    if raw is not None:
        pg.evaluate("s => localStorage.setItem('camper-in-piano.v1', s)", raw)
        pg.reload()
    elif settings is not None:
        pg.evaluate("s => localStorage.setItem('camper-in-piano.v1', JSON.stringify({settings: s}))", settings)
        pg.reload()
    pg.wait_for_timeout(400)
    return ctx, pg, errs


def setsim(pg, p, r):
    pg.evaluate("""([p, r]) => { const c = document.querySelector('#simOn'); if (!c.checked) { c.checked = true; c.dispatchEvent(new Event('change')); }
      const set = (id, v) => { const e = document.querySelector(id); e.value = v; e.dispatchEvent(new Event('input')); }; set('#simP', p); set('#simR', r); }""", [p, r])


def simoff(pg):
    pg.evaluate("() => { const c = document.querySelector('#simOn'); c.checked = false; c.dispatchEvent(new Event('change')); }")


def brays(pg):
    return pg.evaluate('window.__brays')


def wait_brays(pg, n, timeout=15000):
    try:
        pg.wait_for_function('n => window.__brays.length >= n', arg=n, timeout=timeout)
        return True
    except Exception:
        return False


def streak_dt(pg, i):
    """Secondi tra l'inizio dell'ultimo tratto «verde e fermo» e la partenza del raglio i (None se in quel momento non era verde e fermo)."""
    d = pg.evaluate("({ b: window.__brays, tr: window.__trace })")
    t = d['b'][i]['t']
    e = None
    for x in d['tr']:
        if x[0] <= t:
            e = x
    if e and e[1] and not e[2]:
        return (t - e[0]) / 1000
    return None


def out_durations(pg, after_ms):
    """Durata (s) dei tratti con bolla non verde che iniziano dopo l'istante dato."""
    tr = pg.evaluate('window.__trace')
    res, start = [], None
    for t, lvl, mv in tr:
        if t < after_ms:
            continue
        if not lvl and start is None:
            start = t
        if lvl and start is not None:
            res.append((t - start) / 1000)
            start = None
    if start is not None:   # uscita ancora in corso: conta fino ad ora
        res.append((now(pg) - start) / 1000)
    return res


def now(pg):
    return pg.evaluate('performance.now()')


def tab(pg, name):
    pg.tap('.tabbar button[data-tab="' + name + '"]')
    pg.wait_for_timeout(150)


def stored(pg):
    return json.loads(pg.evaluate("localStorage.getItem('camper-in-piano.v1') || 'null'") or 'null')


def checked(pg):
    return pg.evaluate("document.querySelector('#fBray').checked")


def notice(pg):
    return pg.evaluate("(() => { const n = document.querySelector('#notice'); return { hidden: n.hidden, text: n.textContent.trim() }; })()")


with sync_playwright() as p:
    b = p.chromium.launch(**LAUNCH, args=['--no-sandbox'])
    all_errs = []

    # ---------- 0. Il suono incorporato è proprio il file del raglio ----------
    h = open(os.path.join(REL_DIR, 'index.html'), encoding='utf-8').read()
    m = re.search(r"const BRAY_B64 = '([A-Za-z0-9+/=]+)';", h)
    raw = base64.b64decode(m.group(1)) if m else b''
    orig = open(os.path.join(REPO_DIR, 'src', 'assets', 'raglio_originale.mp3'), 'rb').read()
    check('nel file c’è il raglio dell’utente, byte per byte', raw == orig and len(raw) == 65246, hashlib.sha256(raw).hexdigest()[:12])
    h1 = open(OFFICIAL_HTML, encoding='utf-8').read()
    check('anche il file singolo contiene il raglio', h1 == h)

    # ---------- 1. Di fabbrica è spento: nessun raglio ----------
    ctx, pg, errs = open_page(b)
    check('di fabbrica l’opzione è spenta', checked(pg) is False)
    setsim(pg, *LEVEL)
    pg.wait_for_timeout(7500)
    tr = pg.evaluate('window.__trace')
    check('(premessa) la bolla è stata verde e ferma per tutto il tempo', bool(tr) and tr[-1][1] is True and tr[-1][2] is False and (now(pg) - tr[-1][0]) > 6000, tr[-1:] )
    check('spento: nessun raglio dopo 7 s in piano', len(brays(pg)) == 0)
    check('spento: nessun avviso sul raglio in Livella', 'raglio' not in notice(pg)['text'].lower())
    all_errs += errs; ctx.close()

    # ---------- 2. Acceso dal tocco: 4 s, uno solo, si ripete solo dopo essere usciti ----------
    ctx, pg, errs = open_page(b)
    tab(pg, 'setup')
    pg.tap('label.switch:has(#fBray)')
    pg.wait_for_timeout(250)
    check('toccando l’interruttore l’opzione si accende', checked(pg) is True)
    check('e viene salvata', (stored(pg) or {}).get('settings', {}).get('bray') is True)
    tab(pg, 'level')
    setsim(pg, *LEVEL)
    ok1 = wait_brays(pg, 1, 14000)
    check('con la bolla verde e il camper fermo il raglio parte', ok1)
    if ok1:
        dt = streak_dt(pg, 0)
        check('parte 4 secondi dopo che la bolla è verde e ferma (non prima)', dt is not None and 3.95 <= dt <= 4.5, dt)
        bb = brays(pg)[0]
        check('suona il file vero decodificato dal browser: 4,07 s, stereo', abs(bb['dur'] - 4.075) < 0.05 and bb['ch'] == 2, bb)
        check('con il guadagno previsto e l’audio acceso', bb['gain'] == 2 and bb['state'] == 'running', bb)
    pg.wait_for_timeout(6500)
    check('restando in piano non si ripete', len(brays(pg)) == 1, len(brays(pg)))
    t_before = now(pg)
    setsim(pg, *TILT)
    pg.wait_for_timeout(3300)
    outs = out_durations(pg, t_before)
    check('(premessa) la bolla è uscita dal verde per più di 2 s', bool(outs) and max(outs) >= 2.0, outs)
    setsim(pg, *LEVEL)
    ok2 = wait_brays(pg, 2, 14000)
    check('dopo essere uscito e tornato in piano raglia di nuovo', ok2)
    if ok2:
        dt2 = streak_dt(pg, 1)
        check('anche la seconda volta dopo 4 secondi', dt2 is not None and 3.95 <= dt2 <= 4.5, dt2)
    # uscita brevissima: non lo riarma
    pg.wait_for_timeout(1500)
    t_pulse = now(pg)
    setsim(pg, *TILT); pg.wait_for_timeout(250); setsim(pg, *LEVEL)
    pg.wait_for_timeout(9500)
    outs = out_durations(pg, t_pulse)
    check('(premessa) un’uscita breve dal verde c’è stata, sotto i 2 s', bool(outs) and 0 < max(outs) < 1.9, outs)
    check('dopo un’uscita breve non raglia una terza volta', len(brays(pg)) == 2, len(brays(pg)))
    pg.screenshot(path=ROOT + '/B_level_on.png')
    all_errs += errs; ctx.close()

    # ---------- 3. Spento a metà conteggio ----------
    ctx, pg, errs = open_page(b)
    tab(pg, 'setup'); pg.tap('label.switch:has(#fBray)'); pg.wait_for_timeout(200)
    tab(pg, 'level'); setsim(pg, *LEVEL)
    pg.wait_for_timeout(3000)
    tab(pg, 'setup'); pg.tap('label.switch:has(#fBray)'); pg.wait_for_timeout(200)
    check('(premessa) l’opzione è stata spenta durante il conteggio', checked(pg) is False)
    tab(pg, 'level')
    pg.wait_for_timeout(7000)
    check('spenta durante il conteggio: nessun raglio', len(brays(pg)) == 0)
    # riaccesa: il conteggio riparte da zero
    tab(pg, 'setup'); pg.tap('label.switch:has(#fBray)'); pg.wait_for_timeout(200)
    t_on = now(pg)
    tab(pg, 'level')
    pg.wait_for_timeout(2500)
    check('riaccesa: dopo 2,5 s ancora niente', len(brays(pg)) == 0)
    ok = wait_brays(pg, 1, 8000)
    check('riaccesa: parte dopo circa 4 s dalla riaccensione', ok and 3.5 <= (brays(pg)[0]['t'] - t_on) / 1000 <= 5.0, (brays(pg)[0]['t'] - t_on) / 1000 if ok else None)
    all_errs += errs; ctx.close()

    # ---------- 4. In movimento il raglio non parte ----------
    ctx, pg, errs = open_page(b, settings={'bray': True})
    pg.tap('h1')   # un tocco: sblocca l'audio
    setsim(pg, *LEVEL)
    pg.wait_for_timeout(1800)
    pg.evaluate("""() => { let k = 0; window.__osc = setInterval(() => { const e = document.querySelector('#simP'); e.value = (k++ % 2 ? 0.9 : -2.3); e.dispatchEvent(new Event('input')); }, 60); }""")
    pg.wait_for_timeout(7500)
    tr = pg.evaluate('window.__trace')
    both = [x for x in tr if x[1] and x[2]]
    check('(premessa) per un po’ la bolla è verde ma il camper risulta in movimento', len(both) > 0, tr[-4:])
    long_still = []
    for i, x in enumerate(tr):
        end = tr[i + 1][0] if i + 1 < len(tr) else now(pg)
        if x[1] and not x[2] and end - x[0] > 3900:
            long_still.append((x[0], end - x[0]))
    check('(premessa) mai 4 secondi di fila verdi e fermi', not long_still, long_still)
    check('verde ma in movimento: nessun raglio', len(brays(pg)) == 0, len(brays(pg)))
    pg.evaluate("clearInterval(window.__osc)")
    setsim(pg, *LEVEL)
    ok = wait_brays(pg, 1, 12000)
    check('quando si ferma, raglia dopo 4 secondi', ok and (streak_dt(pg, 0) or 0) >= 3.95, streak_dt(pg, 0) if ok else None)
    all_errs += errs; ctx.close()

    # ---------- 5. Senza dati il conteggio si azzera ----------
    ctx, pg, errs = open_page(b, settings={'bray': True})
    pg.tap('h1')
    setsim(pg, *LEVEL)
    pg.wait_for_timeout(2500)
    simoff(pg)
    pg.wait_for_timeout(3500)
    check('(premessa) senza dati l’app mostra «Nessun dato»', pg.evaluate("document.querySelector('#rig').dataset.state") == 'none')
    check('senza dati nessun raglio', len(brays(pg)) == 0)
    setsim(pg, *LEVEL)
    ok = wait_brays(pg, 1, 12000)
    dt = streak_dt(pg, 0) if ok else None
    check('tornati i dati, servono 4 secondi nuovi (non si sommano i vecchi)', ok and dt is not None and dt >= 3.95, dt)
    all_errs += errs; ctx.close()

    # ---------- 6. Audio bloccato dal telefono finché non si tocca ----------
    ctx, pg, errs = open_page(b, settings={'bray': True}, gate=True)
    setsim(pg, *LEVEL)
    pg.wait_for_timeout(7000)
    n = notice(pg)
    check('senza tocchi il raglio non parte', len(brays(pg)) == 0)
    check('e si vede come attivarlo: «Tocca lo schermo una volta…»', (not n['hidden']) and 'Tocca lo schermo' in n['text'] and 'raglio' in n['text'], n)
    pg.screenshot(path=ROOT + '/B_blocked_hint.png')
    pg.touchscreen.tap(80, 40)
    ok = wait_brays(pg, 1, 4000)
    check('al primo tocco parte il raglio che era già dovuto', ok)
    pg.wait_for_timeout(400)
    n = notice(pg)
    check('e l’avviso sparisce', n['hidden'] or 'raglio' not in n['text'], n)
    pg.wait_for_timeout(5500)
    check('senza ripetersi', len(brays(pg)) == 1, len(brays(pg)))
    all_errs += errs; ctx.close()

    # ---------- 7. Se esci dal verde prima di sbloccare, non perdi la conferma ----------
    ctx, pg, errs = open_page(b, settings={'bray': True}, gate=True)
    setsim(pg, *LEVEL)
    pg.wait_for_timeout(6500)
    setsim(pg, *TILT)
    pg.wait_for_timeout(2500)
    pg.touchscreen.tap(80, 40)
    pg.wait_for_timeout(1500)
    check('fuori dal verde, il tocco non fa partire il raglio', len(brays(pg)) == 0, len(brays(pg)))
    setsim(pg, *LEVEL)
    ok = wait_brays(pg, 1, 14000)
    check('tornato in piano, la conferma arriva dopo 4 secondi', ok and 3.95 <= (streak_dt(pg, 0) or 0) <= 4.5, streak_dt(pg, 0) if ok else None)
    all_errs += errs; ctx.close()

    # ---------- 8. Pulsante «Ascolta il raglio» ----------
    ctx, pg, errs = open_page(b)
    tab(pg, 'setup')
    pg.tap('#brayTest')
    ok = wait_brays(pg, 1, 5000)
    check('«Ascolta il raglio» lo fa partire (anche con l’opzione spenta)', ok)
    if ok:
        bb = brays(pg)[0]
        check('è il file vero: 4,07 s, stereo, guadagno 2', abs(bb['dur'] - 4.075) < 0.05 and bb['ch'] == 2 and bb['gain'] == 2, bb)
    check('nessun messaggio d’errore', pg.evaluate("document.querySelector('#brayMsg').textContent.trim()") == '')
    pg.tap('#brayTest'); pg.wait_for_timeout(600)
    check('premuto di nuovo riparte senza errori', len(brays(pg)) == 2)
    check('la prova del suono non accende l’opzione', checked(pg) is False)
    all_errs += errs; ctx.close()

    ctx, pg, errs = open_page(b, gate=True)
    tab(pg, 'setup')
    pg.tap('#brayTest')
    pg.wait_for_timeout(800)
    check('con l’audio da sbloccare, il tocco sul pulsante basta a farlo partire', len(brays(pg)) == 1, len(brays(pg)))
    all_errs += errs; ctx.close()

    ctx, pg, errs = open_page(b, noaudio=True)
    tab(pg, 'setup')
    pg.tap('#brayTest'); pg.wait_for_timeout(400)
    msg = pg.evaluate("document.querySelector('#brayMsg').textContent.trim()")
    check('browser senza audio: lo dice, senza errori', 'non riproduce' in msg, msg)
    pg.tap('label.switch:has(#fBray)'); pg.wait_for_timeout(300)
    check('e l’interruttore non provoca errori', not errs, errs)
    all_errs += errs; ctx.close()

    # ---------- 9. Salvataggio, copia di sicurezza, ripristino, dati vecchi ----------
    ctx, pg, errs = open_page(b)
    tab(pg, 'setup'); pg.tap('label.switch:has(#fBray)'); pg.wait_for_timeout(200)
    pg.reload(); pg.wait_for_timeout(500)
    check('dopo aver riaperto l’app l’opzione è ancora accesa', checked(pg) is True)
    tab(pg, 'planes')
    pg.click('details:has(#bkOut) summary')
    out = pg.evaluate("document.querySelector('#bkOut').value")
    check('la copia di sicurezza contiene l’opzione', json.loads(out)['settings'].get('bray') is True, out[:90])
    tab(pg, 'setup')
    pg.tap('label.switch:has(#fBray)'); pg.wait_for_timeout(200)
    check('(premessa) spenta di nuovo', checked(pg) is False)
    tab(pg, 'planes')
    pg.fill('#bkIn', out); pg.click('#bkImport'); pg.wait_for_timeout(300)
    check('ripristinando la copia l’opzione torna accesa', checked(pg) is True)
    tab(pg, 'setup')
    pg.click('#resetBtn'); pg.click('#resetBtn'); pg.wait_for_timeout(300)
    check('«Ripristina impostazioni predefinite» la spegne', checked(pg) is False and (stored(pg) or {}).get('settings', {}).get('bray') is False)
    all_errs += errs; ctx.close()

    for label, settings in [('dati vecchi senza l’opzione', {'wheelbase': 340}), ('valore non valido «sì»', {'bray': 'sì'}), ('valore non valido 1', {'bray': 1}), ('valore nullo', {'bray': None})]:
        ctx, pg, errs = open_page(b, settings=settings)
        check(label + ': l’opzione resta spenta', checked(pg) is False)
        all_errs += errs; ctx.close()
    ctx, pg, errs = open_page(b, raw='{non json')
    check('dati rovinati: l’app parte con l’opzione spenta', checked(pg) is False and not errs, errs)
    all_errs += errs; ctx.close()

    # ---------- 10. Orizzontale fisso: funziona e l'avviso non rompe lo schermo ----------
    def geom(pg):
        return pg.evaluate("""() => { const q = s => document.querySelector(s); const vw = innerWidth, vh = innerHeight, out = [];
          for (const s of ['#banner', '#notice', '.readouts', '#ctrlBox', '#rig']) { const e = q(s); if (!e || getComputedStyle(e).display === 'none') continue; const r = e.getBoundingClientRect(); if (r.left < -1 || r.top < -1 || r.right > vw + 1 || r.bottom > vh + 1) out.push(s); }
          const rows = ['#banner', '#mvTxt', '#notice', '#sigBtns', '.readouts', '#ctrlBox'].map(s => { const e = q(s); if (!e || getComputedStyle(e).display === 'none') return null; const r = e.getBoundingClientRect(); return [s, Math.round(r.top), Math.round(r.bottom)]; }).filter(Boolean);
          const over = []; for (let i = 1; i < rows.length; i++) if (rows[i][1] < rows[i - 1][2] - 1) over.push(rows[i - 1][0] + '/' + rows[i][0]);
          return { sw: document.documentElement.scrollWidth, sh: document.documentElement.scrollHeight, vw, vh, out, over, cls: q('#tab-level').className }; }""")

    for (w, h_) in [(915, 412), (915, 345), (640, 360)]:
        ctx, pg, errs = open_page(b, w=w, h=h_, settings={'bray': True, 'view': 'land'}, gate=True)
        setsim(pg, *LEVEL)
        pg.wait_for_timeout(2200)
        g = geom(pg); n = notice(pg)
        check('orizzontale %dx%d: l’avviso del raglio è visibile e dentro lo schermo, senza scorrimento' % (w, h_), (not n['hidden']) and 'raglio' in n['text'] and g['sw'] <= g['vw'] and g['sh'] <= g['vh'] and not g['out'] and not g['over'], g)
        if w == 915 and h_ == 412:
            pg.screenshot(path=ROOT + '/B_land_hint.png')
        pg.wait_for_timeout(3000)
        pg.touchscreen.tap(30, 30)
        ok = wait_brays(pg, 1, 4000)
        pg.wait_for_timeout(500)
        g = geom(pg); n = notice(pg)
        check('orizzontale %dx%d: al tocco il raglio parte e l’avviso sparisce' % (w, h_), ok and (n['hidden'] or 'raglio' not in n['text']) and g['sw'] <= g['vw'] and g['sh'] <= g['vh'] and not g['out'], g)
        all_errs += errs; ctx.close()

    # ---------- 11. Pannello in Impostazioni: aspetto e niente scorrimento orizzontale ----------
    for (w, h_, scheme, name) in [(412, 915, 'light', 'B_panel_412'), (360, 740, 'dark', 'B_panel_360_dark')]:
        ctx, pg, errs = open_page(b, w=w, h=h_, scheme=scheme)
        tab(pg, 'setup')
        pg.evaluate("document.querySelector('#brayPanel').scrollIntoView({block: 'center'})")
        pg.wait_for_timeout(200)
        r = pg.evaluate("(() => { const e = document.querySelector('#brayPanel'); const r = e.getBoundingClientRect(); return { l: r.left, r: r.right, vw: innerWidth, sw: document.documentElement.scrollWidth, btn: document.querySelector('#brayTest').getBoundingClientRect().width }; })()")
        check('Impostazioni %d px: il pannello entra e la pagina non scorre di lato' % w, r['l'] >= 0 and r['r'] <= r['vw'] and r['sw'] <= r['vw'], r)
        pg.screenshot(path=ROOT + '/' + name + '.png')
        all_errs += errs; ctx.close()

    check('nessun errore in console in tutte le prove', not all_errs, all_errs[:3])
    b.close()

print('\nTUTTO OK' if not fails else '\nCI SONO %d ERRORI' % fails)
sys.exit(1 if fails else 0)
