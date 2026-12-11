"""Neon a tre colori (versione 2.1, richiesta di Tiziano; fino alla 2.0 c'erano solo arancione e rosso, con 15 cm di margine oltre il cuneo).
  - verde lampeggiante: con i cunei che hai si entra nella tolleranza scelta → «Solleva …», ruote e gradini;
  - arancione: con i cunei si arriva solo entro ±2° (tolleranza del sonno) → «Piano sconsigliato», ruote, gradini e i cm che mancano;
  - rosso: neanche ±2° → «Non è possibile mettere in piano», niente ruote né centimetri;
  - in piano (nella bolla) e senza segnale: il neon è spento;
  - il rosso lampeggia più veloce degli altri; con «riduci animazioni» la luce resta ferma; il neon non intercetta i tocchi e non sposta niente."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json, sys
from uihelp import *
from playwright.sync_api import sync_playwright

check = Checker()

STATE = """() => {
  const n = document.getElementById('neon'), cs = getComputedStyle(n), g = id => document.getElementById(id);
  const wl = ['FL', 'FR', 'RL', 'RR'].map(k => (g('wn-' + k).textContent + g('wu-' + k).textContent + g('ws-' + k).textContent).trim());
  return { neon: n.dataset.neon || '', vis: cs.visibility, op: +(+cs.opacity).toFixed(2), anim: cs.animationName, dur: cs.animationDuration,
    banner: g('banner').dataset.state, big: g('bigTxt').textContent, sub: g('subTxt').textContent, rig: g('rig').dataset.state,
    lifts: document.querySelectorAll('#lifts .lift').length, liftsText: g('lifts').textContent.trim(), wl, wheelsLift: document.querySelectorAll('.wheel.lift').length,
    notice: g('notice').hidden ? '' : g('notice').textContent, pe: cs.pointerEvents };
}"""
def st(page): return page.evaluate(STATE)
def settle(page, ms=1600): page.wait_for_timeout(ms)

# Il piano memorizzato di prova (uihelp.PLANE) ha la stessa superficie della simulazione: con lui (0°, 0°) è davvero in piano.
# Cunei predefiniti: gradino 2,5 cm, altezza massima 10 cm, tolleranza 0,7°. Solo beccheggio (passo 330 cm):
#   verde fino a circa 2,4° (servono 330·sin(p) − 4,03 + 0,1 ≤ 10 cm), arancione fino a circa 3,7° (330·sin(p) − 11,5 + 0,1 ≤ 10 cm), poi rosso.
# Isteresi (NEON_HYST, 2 cm): da rosso si torna arancione solo se bastano 8 cm, e da arancione/rosso si torna verde solo con 8 cm.
GREEN = (1.5, 0)
ORANGE = (3, 0)
RED = (4, 4)

with sync_playwright() as pw:
    browser = pw.chromium.launch(**LAUNCH, args=['--no-sandbox'])

    # ---------- 1. i tre stati: in piano, arancione, rosso ----------
    page = new_page(browser)
    sim(page, 0, 0, 1800); s = st(page)
    check('in piano: banner verde, neon spento e nascosto', s['banner'] == 'level' and s['neon'] == '' and s['vis'] == 'hidden', s)
    check('in piano: sulle ruote c’è OK', all(w == 'OK' for w in s['wl']) and s['lifts'] == 0, s['wl'])

    sim(page, *GREEN, 2600); s = st(page)
    check('verde (V2.1): i cunei bastano per la tolleranza scelta → banner «Solleva …» e neon verde acceso', s['banner'] == 'lift' and s['neon'] == 'green' and s['vis'] == 'visible' and s['big'].startswith('Solleva'), (s['banner'], s['neon'], s['big']))
    check('verde: l’elenco dice quali ruote e quanti gradini, senza cm che mancano', s['lifts'] >= 1 and s['wheelsLift'] >= 1 and 'gradin' in s['liftsText'] and 'mancano' not in s['liftsText'], (s['lifts'], s['liftsText'][:80]))
    check('verde: sulle ruote da alzare c’è il numero di gradini', any('gradin' in w for w in s['wl']) and not any('cm' in w for w in s['wl']), s['wl'])
    check('verde: il disegno è nello stato «lift»', s['rig'] == 'lift', s['rig'])
    page.screenshot(path=f'{ROOT}/neon_green_portrait.png')

    sim(page, *ORANGE, 2600); s = st(page)
    check('arancione (V2.1): i cunei portano solo entro ±2° → «Piano sconsigliato» e neon arancione', s['banner'] == 'warn' and s['neon'] == 'orange' and s['vis'] == 'visible' and s['big'] == 'Piano sconsigliato', (s['banner'], s['neon'], s['big']))
    check('arancione: il sottotitolo dice fin dove si arriva («Con i cunei arrivi solo a ±1,3°»)', s['sub'].startswith('Con i cunei arrivi solo a ±1,3°'), s['sub'])
    check('arancione: l’elenco dice quali ruote, i gradini e i cm che mancano', s['lifts'] >= 1 and 'gradin' in s['liftsText'] and 'cm mancano' in s['liftsText'], s['liftsText'][:120])
    check('arancione: sulle ruote i gradini e «+X cm»', any('gradin' in w and '+' in w and 'cm' in w for w in s['wl']), s['wl'])
    page.screenshot(path=f'{ROOT}/neon_orange_portrait.png')

    sim(page, *RED, 2200); s = st(page)
    check('rosso: banner «Non è possibile mettere in piano»', s['banner'] == 'stop' and s['big'] == 'Non è possibile mettere in piano', (s['banner'], s['big']))
    check('rosso: il sottotitolo dice cosa fare, senza ruote né centimetri', s['sub'] == 'Cerca un punto meno inclinato.', s['sub'])
    check('rosso: nessuna riga nell’elenco «ruote da alzare»', s['lifts'] == 0 and s['liftsText'] == '', s['liftsText'][:80])
    check('rosso: sulle ruote non c’è nessun numero, nessun «cm», nessun gradino', all(w == '' for w in s['wl']) and s['wheelsLift'] == 0, s['wl'])
    check('rosso: niente avvisi sui cunei o sulla pendenza', s['notice'] == '', s['notice'])
    check('rosso: neon rosso acceso, disegno nello stato «stop»', s['neon'] == 'red' and s['vis'] == 'visible' and s['rig'] == 'stop', (s['neon'], s['rig']))
    txt = visible_text(page)
    check('rosso: nella scheda Livella non compare «Solleva» né un numero di ruote', 'Solleva' not in page.text_content('#tab-level') and 'ruote' not in s['big'].lower(), s['big'])
    page.screenshot(path=f'{ROOT}/neon_red_portrait.png')
    check('rosso: nessun errore in console', page.errors == [], page.errors)

    # ---------- 2. il lampeggio: rosso più vivace dell'arancione, entrambi lenti ----------
    s_red = st(page)
    check('il rosso lampeggia con periodo 2,4 s (neon-red)', s_red['anim'] == 'neon-red' and s_red['dur'] == '2.4s', (s_red['anim'], s_red['dur']))
    sim(page, *ORANGE, 2400); s_or = st(page)
    check('l’arancione respira con periodo 5,2 s (neon-orange), più lento del rosso', s_or['anim'] == 'neon-orange' and s_or['dur'] == '5.2s', (s_or['anim'], s_or['dur']))
    sim(page, *GREEN, 2600); s_gr = st(page)
    check('il verde respira come l’arancione (5,2 s), con un altro colore', s_gr['neon'] == 'green' and s_gr['anim'] == 'neon-orange' and s_gr['dur'] == '5.2s', (s_gr['neon'], s_gr['anim'], s_gr['dur']))
    cols = page.evaluate("() => { const n = document.getElementById('neon'); const c = getComputedStyle(n).getPropertyValue('--neon').trim(); return c; }")
    check('il verde è un verde fluo carico (#12D65A)', cols.upper() == '#12D65A', cols)
    sim(page, *ORANGE, 2600)
    # la luce sale e scende davvero (non è ferma): campiono l'opacità per un periodo e mezzo
    ops = []
    for _ in range(40):
        ops.append(page.evaluate("+getComputedStyle(document.getElementById('neon')).opacity")); page.wait_for_timeout(190)
    check('arancione: la luce varia nel tempo (minimo molto sotto il massimo)', max(ops) - min(ops) > 0.4, (round(min(ops), 2), round(max(ops), 2)))
    check('arancione: e non è mai spenta del tutto né sopra il massimo', min(ops) > 0 and max(ops) <= 1.0, (round(min(ops), 2), round(max(ops), 2)))

    # ---------- 3. il neon non disturba: tocchi, posizioni, scorrimento ----------
    sim(page, *RED, 1800)
    m = page.evaluate("""() => { const r = document.getElementById('rig').getBoundingClientRect();
        const e = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
        return { hit: e ? (e.id || e.tagName) : null, inNeon: !!(e && e.closest('#neon')), sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, rig: [r.left, r.top, r.width, r.height].map(v => Math.round(v)) }; }""")
    check('un tocco sul camper arriva a ciò che sta sotto (il neon non intercetta i tocchi)', not m['inNeon'], m)
    check('con il neon acceso la pagina non scorre di lato', m['sw'] <= m['cw'], m)
    before = page.evaluate("() => { const r = document.getElementById('rig').getBoundingClientRect(); return [r.left, r.top, r.width, r.height, document.documentElement.scrollHeight].map(v => Math.round(v)); }")
    page.add_style_tag(content='#neon{display:none !important}'); page.wait_for_timeout(200)
    after = page.evaluate("() => { const r = document.getElementById('rig').getBoundingClientRect(); return [r.left, r.top, r.width, r.height, document.documentElement.scrollHeight].map(v => Math.round(v)); }")
    check('il neon non occupa spazio: senza di lui il camper e la pagina restano identici', before == after, (before, after))
    page.context.close()

    # ---------- 4. confini, isteresi e niente sfarfallio ----------
    page = new_page(browser)
    sim(page, 2.2, 0, 2600); s = st(page)
    check('beccheggio 2,2° (servono ~8,8 cm, cunei da 10): verde', s['banner'] == 'lift' and s['neon'] == 'green', (s['banner'], s['neon']))
    sim(page, 3.6, 0, 2600); s = st(page)
    check('beccheggio 3,6° (per ±2° servono ~9,3 cm): arancione, con le ruote', s['banner'] == 'warn' and s['neon'] == 'orange' and s['lifts'] >= 1, (s['banner'], s['neon'], s['lifts']))
    sim(page, 4.0, 0, 2600); s = st(page)
    check('beccheggio 4,0° (per ±2° servono ~11,6 cm, oltre 10): rosso, niente ruote', s['banner'] == 'stop' and s['neon'] == 'red' and s['lifts'] == 0, (s['banner'], s['neon'], s['lifts']))
    sim(page, 3.6, 0, 2600); s = st(page)
    check('da rosso, a 3,6° resta rosso (isteresi di 2 cm: devono bastare 8 cm)', s['banner'] == 'stop' and s['neon'] == 'red', (s['banner'], s['neon']))
    sim(page, 3.2, 0, 2600); s = st(page)
    check('a 3,2° (servono ~7,0 cm) torna arancione e riappaiono le ruote', s['banner'] == 'warn' and s['neon'] == 'orange' and s['lifts'] >= 1, (s['banner'], s['neon'], s['lifts']))
    sim(page, 2.2, 0, 2600); s = st(page)
    check('da arancione, a 2,2° resta arancione (per tornare verde devono bastare 8 cm)', s['banner'] == 'warn' and s['neon'] == 'orange', (s['banner'], s['neon']))
    sim(page, 1.8, 0, 2600); s = st(page)
    check('a 1,8° (servono ~6,5 cm) torna verde', s['banner'] == 'lift' and s['neon'] == 'green', (s['banner'], s['neon']))
    # sfarfallio: un'inclinazione che balla attorno al confine arancione/rosso non deve far cambiare avanti e indietro né il testo né la luce
    sim(page, 3.6, 0, 2600)
    page.evaluate("""() => { window.__seq = []; const b = document.getElementById('banner'), n = document.getElementById('neon');
        const push = () => window.__seq.push((b.dataset.state || '') + '/' + (n.dataset.neon || '-'));
        new MutationObserver(push).observe(b, { attributes: true, attributeFilter: ['data-state'] });
        new MutationObserver(push).observe(n, { attributes: true, attributeFilter: ['data-neon'] }); }""")
    for i in range(8):
        sim(page, 3.6 if i % 2 else 4.0, 0, 1200)
    page.wait_for_timeout(1500)
    s = st(page); seq = page.evaluate('window.__seq')
    banners = [x.split('/')[0] for x in seq]; lights = [x.split('/')[1] for x in seq]
    first_stop = next((i for i, x in enumerate(banners) if x == 'stop'), None)
    check('inclinazione che balla attorno al confine: dal rosso il banner non torna più indietro', s['banner'] == 'stop' and first_stop is not None and 'warn' not in banners[first_stop:], seq)
    changes = sum(1 for i in range(1, len(lights)) if lights[i] != lights[i - 1])
    check('...e la luce cambia al massimo due volte (non lampeggia a ogni misura)', changes <= 2, (changes, seq))
    page.context.close()

    # ---------- 5. la soglia segue i cunei scelti ----------
    # Premium: gradino più alto 17 cm. 4° di beccheggio: arancione (con i cunei predefiniti da 10 cm è rosso); 5° (per ±2° servono ~17,3 cm): rosso.
    page = new_page(browser, settings={'preset': 'fiamma-level-up-premium'})
    sim(page, 4, 0, 2600); s = st(page)
    check('Fiamma Level Up Premium (17 cm): 4° di beccheggio è arancione', s['neon'] == 'orange' and s['banner'] == 'warn' and s['lifts'] >= 1, (s['neon'], s['banner'], s['lifts']))
    sim(page, 5, 0, 2600); s = st(page)
    check('Fiamma Level Up Premium: 5° (per ±2° servono più di 17 cm) è rosso', s['neon'] == 'red' and s['banner'] == 'stop' and s['lifts'] == 0, (s['neon'], s['banner'], s['lifts']))
    page.context.close()
    page = new_page(browser, settings={'maxLift': 20})
    sim(page, 5, 0, 2600); s = st(page)
    check('Cunei personalizzati alti 20 cm: 5° è arancione', s['neon'] == 'orange' and s['banner'] == 'warn', (s['neon'], s['banner']))
    page.context.close()
    page = new_page(browser)
    sim(page, 5, 0, 2600); s = st(page)
    check('Cunei predefiniti (10 cm): lo stesso 5° è rosso', s['neon'] == 'red' and s['banner'] == 'stop', (s['neon'], s['banner']))
    # cambiando l'altezza dei cunei nelle impostazioni, il colore segue subito
    tab(page, 'setup')
    page.fill('#fMax', '20'); page.dispatch_event('#fMax', 'change'); page.wait_for_timeout(300)
    tab(page, 'level'); settle(page, 2600); s = st(page)
    check('portando l’altezza massima a 20 cm dalle Impostazioni il rosso diventa arancione', s['neon'] == 'orange' and s['banner'] == 'warn', (s['neon'], s['banner'], s['big']))
    page.context.close()

    # ---------- 6. senza segnale e quando si spegne la simulazione ----------
    page = new_page(browser)
    sim(page, *RED, 2200)
    check('(prima) rosso acceso', st(page)['neon'] == 'red')
    tab(page, 'setup')
    page.evaluate("() => { const c = document.getElementById('simOn'); c.checked = false; c.dispatchEvent(new Event('change', { bubbles: true })); }")
    page.wait_for_timeout(1800); tab(page, 'level'); page.wait_for_timeout(300); s = st(page)
    check('senza segnale il neon si spegne (e si nasconde dopo la dissolvenza)', s['neon'] == '' and s['vis'] == 'hidden' and s['banner'] == 'wait', (s['neon'], s['vis'], s['banner']))
    check('senza segnale ruote e centimetri non ci sono', s['lifts'] == 0 and all(w in ('–', '') for w in s['wl']), s['wl'])
    page.context.close()

    # ---------- 7. da rosso a «in piano»: dissolvenza morbida, poi spento ----------
    page = new_page(browser)
    sim(page, *RED, 2200)
    sim(page, 0, 0, 100)
    seen = []
    for _ in range(14):
        seen.append(st(page)); page.wait_for_timeout(100)
    soft = [x['op'] for x in seen if x['neon'] == '' and x['vis'] == 'visible']
    check('in piano: il neon non scatta a zero, ma si dissolve (valori intermedi)', len(soft) >= 2 and soft[0] > soft[-1], soft)
    page.wait_for_timeout(1200); s = st(page)
    check('in piano: dopo la dissolvenza il neon è spento e nascosto, banner verde', s['neon'] == '' and s['vis'] == 'hidden' and s['banner'] == 'level', (s['neon'], s['vis'], s['banner']))
    page.context.close()

    # ---------- 8. «riduci animazioni»: la luce resta ferma ----------
    ctx = browser.new_context(viewport={'width': 412, 'height': 915}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT', reduced_motion='reduce')
    page = ctx.new_page(); page.errors = []
    page.on('pageerror', lambda e: page.errors.append(str(e)))
    page.goto(URL); page.evaluate("(s) => localStorage.setItem('%s', s)" % LS, json.dumps({'settings': {}, 'planes': [PLANE], 'planeId': 'p1', 'orient': 'front'})); page.reload(); page.wait_for_timeout(500)   # V2.1: con il piano di prova, come le altre pagine (senza piano il telefono vede già +0,7°)
    sim(page, *RED, 2200)
    ops = []
    for _ in range(10):
        ops.append(st(page)); page.wait_for_timeout(170)
    check('riduci animazioni: rosso acceso ma fermo (nessuna animazione, luce costante)', all(o['neon'] == 'red' and o['anim'] == 'none' for o in ops) and len({o['op'] for o in ops}) == 1, (ops[0]['anim'], sorted({o['op'] for o in ops})))
    sim(page, *ORANGE, 2600); o = st(page)
    check('riduci animazioni: arancione acceso e fermo', o['neon'] == 'orange' and o['anim'] == 'none' and o['op'] > 0.5, (o['neon'], o['banner'], o['anim'], o['op']))
    check('riduci animazioni: nessun errore', page.errors == [], page.errors)
    ctx.close()

    # ---------- 9. schermi stretti: niente scorrimento di lato, banner intero ----------
    for w, h in ((360, 740), (412, 915), (448, 960)):
        page = new_page(browser, w, h)
        sim(page, *RED, 2000)
        m = page.evaluate("""() => { const b = document.getElementById('bigTxt'), sub = document.getElementById('subTxt');
            return { sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, bigW: b.scrollWidth - b.clientWidth, subW: sub.scrollWidth - sub.clientWidth }; }""")
        check(f'{w}px: rosso senza scorrimento di lato e con il testo del banner intero', m['sw'] <= m['cw'] and m['bigW'] <= 1 and m['subW'] <= 1, m)
        if w == 360: page.screenshot(path=f'{ROOT}/neon_red_360.png')
        check(f'{w}px: nessun errore in console', page.errors == [], page.errors)
        page.context.close()

    # ---------- 10. scendendo verso il piano: rosso, arancione, verde, in piano; con ±2° l'arancione non c'è ----------
    page = new_page(browser)
    seq = []
    for pitch in (5, 4.5, 4, 3.6, 3.2, 3, 2.8, 2.6, 2.3, 2, 1.5, 1, 0.5, 0):
        sim(page, pitch, 0, 2400); s = st(page); seq.append((pitch, s['banner'], s['neon']))
    KIND = {'stop': 'red', 'warn': 'orange', 'lift': 'green', 'level': 'level'}
    kinds = [KIND.get(b, '?') for _, b, _ in seq]
    order = [k for i, k in enumerate(kinds) if i == 0 or k != kinds[i - 1]]
    check('±0,7°, da 5° a 0°: rosso, poi arancione, poi verde, poi in piano, senza salti né ritorni', order == ['red', 'orange', 'green', 'level'], kinds)
    check('...e il colore del neon va d’accordo col messaggio', all((n or 'level') == KIND.get(b, '?') or (b == 'level' and n == '') for _, b, n in seq), seq)
    pitches_or = [pt for (pt, _, _), k in zip(seq, kinds) if k == 'orange']
    # (scendendo, 3,6° è ancora rosso per l'isteresi e 2,3° ancora arancione: l'arancione va da 3,2° a 2,3°)
    check('±0,7°: l’arancione dura quasi 1° di inclinazione (campioni: ' + ', '.join(str(x) for x in pitches_or) + ')', len(pitches_or) >= 4 and max(pitches_or) - min(pitches_or) >= 0.85, pitches_or)
    page.context.close()
    page = new_page(browser, settings={'tol': 2})
    seq = []
    for pitch in (5, 4, 3.6, 3, 2, 1, 0):
        sim(page, pitch, 0, 2400); s = st(page); seq.append(KIND.get(s['banner'], '?'))
    check('±2° (uguale alla tolleranza del sonno): niente arancione, dal rosso si passa al verde', 'orange' not in seq and seq[0] == 'red' and 'green' in seq and seq[-1] == 'level', seq)
    check('nessun errore in console (discesa)', page.errors == [], page.errors)
    page.context.close()

    browser.close()

check.done()
