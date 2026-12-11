"""Suggerimento «per stare ancora meglio» (versione 1.6).
Il camper è già in piano (verde) con la tolleranza scelta, ma la tolleranza è più larga di ±0,5°: l'app resta verde e mostra in GRIGIO
quali ruote alzare, e di quanto, per scendere entro ±0,5° (sulle ruote, nell'elenco con il titolo «Per stare ancora meglio (±0,5°)»,
e con una seconda riga nel banner). Il neon resta spento; il suggerimento compare solo se i cunei scelti ci riescono davvero.
  - 1. verticale, scuro: in piano senza suggerimento, con il suggerimento (ruote grigie, elenco, banner), colore grigio e non verde, due ruote diverse, diagonale;
  - 2. fuori tolleranza: niente grigio, il consiglio è quello di sempre (arancione); dentro l'isteresi del verde il grigio resta;
  - 3. isteresi del consiglio: non compare e non sparisce a ogni misura (esce entro ±0,5°, rientra solo oltre ±0,625°);
  - 4. nessun consiglio: tolleranza già ≤ 0,5°, modello di cunei che non ci arriva, inclinazione fuori portata;
  - 5. inglese e cambio di lingua con il consiglio in mostra; 6. tema chiaro e scuro: il grigio si legge; 7. orizzontale a schermo fisso: niente scorrimento né sovrapposizioni;
  - 8. i testi stanno nelle ruote (anche «17,8 cm»); 9. senza segnale il grigio sparisce."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json
from uihelp import *
from playwright.sync_api import sync_playwright

check = Checker()

STATE = """() => {
  const g = id => document.getElementById(id), n = g('neon');
  const W = {};
  for (const k of ['FL', 'FR', 'RL', 'RR']) {
    const w = document.querySelector('.wheel[data-w="' + k + '"]');
    W[k] = { n: g('wn-' + k).textContent, u: g('wu-' + k).textContent, s: g('ws-' + k).textContent, cls: [...w.classList].join(' '), fill: getComputedStyle(g('wn-' + k)).fill,
      tyre: getComputedStyle(w.querySelector('.tyre')).fill };
  }
  const rows = [...document.querySelectorAll('#lifts .lift')].map(r => ({ soft: r.classList.contains('soft'), name: r.querySelector('.lt b').textContent, sub: r.querySelector('.lt span').textContent,
    cm: r.querySelector('.lv').childNodes[0].textContent, fill: getComputedStyle(r.querySelector('.lv')).color, dashed: getComputedStyle(r).borderTopStyle }));
  const h = document.querySelector('#lifts .softh');
  return { banner: g('banner').dataset.state, big: g('bigTxt').textContent, sub: g('subTxt').textContent, rig: g('rig').dataset.state, neon: n.dataset.neon || '', W, rows,
    head: h ? h.textContent : null, softWheels: [...document.querySelectorAll('.wheel.soft')].map(e => e.dataset.w), liftWheels: [...document.querySelectorAll('.wheel.lift')].map(e => e.dataset.w),
    notice: g('notice').hidden ? '' : g('notice').textContent, pitch: g('pN').textContent };
}"""
def st(page): return page.evaluate(STATE)

def simf(page, p, r, wait=1500):
    """Come sim(), ma con i cursori a passi di 0,01° (quelli veri vanno a 0,1°: 0,68° diventerebbe 0,7°, proprio sul bordo della tolleranza)."""
    page.evaluate("""([p, r]) => {
      const c = document.querySelector('#simOn');
      if (!c.checked) { c.checked = true; c.dispatchEvent(new Event('change')); }
      const set = (id, v) => { const e = document.querySelector(id); e.step = '0.01'; e.value = v; e.dispatchEvent(new Event('input')); };
      set('#simP', p); set('#simR', r); }""", [p, r])
    page.wait_for_timeout(wait)

def lines(s): return s['sub'].split('\n')
def cmnum(w): return w['n'] + w['u']
def soft_cm(s): return {k: s['W'][k]['n'] for k in s['softWheels']}

# luminanza relativa e contrasto (WCAG) di due colori «rgb(r, g, b)»
CONTRAST = """([a, b]) => {
  const p = c => (c.match(/[\\d.]+/g) || []).slice(0, 3).map(Number);
  const L = c => { const [r, g, b] = p(c).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const x = L(a), y = L(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); }"""
BG = """() => { let e = document.querySelector('#rig'); while (e) { const c = getComputedStyle(e).backgroundColor; if (c && !/rgba\\(0, 0, 0, 0\\)|transparent/.test(c)) return c; e = e.parentElement; } return getComputedStyle(document.body).backgroundColor; }"""

with sync_playwright() as pw:
    browser = pw.chromium.launch(**LAUNCH, args=['--no-sandbox'])

    # ---------- 1. verticale, scuro, impostazioni di serie (tolleranza ±0,7°, cunei da 2,5 cm fino a 10) ----------
    page = new_page(browser, scheme='dark')
    simf(page, 0, 0, 1800); s = st(page)
    check('in piano al centro: verde, nessun grigio (niente ruote, niente titolo, niente seconda riga)', s['banner'] == 'level' and s['softWheels'] == [] and s['head'] is None and s['rows'] == [] and len(lines(s)) == 1, (s['banner'], s['softWheels'], lines(s)))
    check('in piano al centro: su tutte le ruote c’è OK', all(s['W'][k]['n'] == 'OK' for k in s['W']), {k: s['W'][k]['n'] for k in s['W']})
    simf(page, 0.3, 0.2); s = st(page)
    check('0,3° / 0,2°: già entro ±0,5°, niente da suggerire', s['banner'] == 'level' and s['softWheels'] == [] and s['head'] is None and len(lines(s)) == 1, (s['softWheels'], lines(s)))

    simf(page, 0.66, 0, 1800); s = st(page)
    check('0,66° di beccheggio (verde, ±0,7°): il camper resta «In piano»', s['banner'] == 'level' and s['big'] == 'In piano' and s['rig'] == 'level', (s['banner'], s['big'], s['rig']))
    check('...le due ruote posteriori sono in grigio con 5,0 cm', sorted(s['softWheels']) == ['RL', 'RR'] and soft_cm(s) == {'RL': '5,0', 'RR': '5,0'} and s['W']['RL']['u'] == ' cm', (s['softWheels'], soft_cm(s)))
    check('...e sono segnate come ruote da alzare ma «grigie»: nessuna ruota è «lift» (arancione)', s['liftWheels'] == [] and 'soft' in s['W']['RL']['cls'] and 'lift' not in s['W']['RL']['cls'], (s['liftWheels'], s['W']['RL']['cls']))
    check('...il gradino sotto il numero (2 gradini), come nel consiglio normale', 'gradin' in s['W']['RL']['s'], s['W']['RL']['s'])
    check('...le due davanti restano OK', s['W']['FL']['n'] == 'OK' and s['W']['FR']['n'] == 'OK' and 'soft' not in s['W']['FL']['cls'], {k: s['W'][k]['n'] for k in s['W']})
    check('...il banner ha due righe: la solita e «Per stare ancora meglio (±0,5°): cm in grigio.»', lines(s) == ['Inclinazione entro ±0,7°. Fermati qui.', 'Per stare ancora meglio (±0,5°): cm in grigio.'], lines(s))
    check('...sotto il camper c’è il titolo «Per stare ancora meglio (±0,5°)» e due righe grigie con 5,0 cm', s['head'] == 'Per stare ancora meglio (±0,5°)' and len(s['rows']) == 2 and all(r['soft'] and r['cm'] == '5,0' for r in s['rows']), (s['head'], s['rows']))
    check('...le righe sono quelle delle ruote posteriori, e hanno il bordo tratteggiato', sorted(r['name'] for r in s['rows']) == ['Posteriore destra', 'Posteriore sinistra'] and all(r['dashed'] == 'dashed' for r in s['rows']), [(r['name'], r['dashed']) for r in s['rows']])
    check('...il neon resta spento', s['neon'] == '', s['neon'])
    check('...nessun avviso di cunei o pendenza', s['notice'] == '', s['notice'])
    fl = s['W']['FL']['fill']
    check('...il grigio non è il verde dell’OK: numero e gomma sono di un altro colore', s['W']['RL']['fill'] != fl and s['W']['RL']['tyre'] != s['W']['FL']['tyre'], (s['W']['RL']['fill'], fl, s['W']['RL']['tyre'], s['W']['FL']['tyre']))
    bg = page.evaluate(BG)
    ctr = page.evaluate(CONTRAST, [s['W']['RL']['fill'], bg])
    check('...scuro: il numero grigio si legge sullo sfondo (contrasto ≥ 3, testo grande)', ctr >= 3, round(ctr, 2))
    page.screenshot(path=f'{ROOT}/ideal_portrait_dark.png')

    simf(page, 0.6, 0.6); s = st(page)
    check('0,6° / 0,6° (in diagonale): RL 2,5 cm e RR 7,5 cm, la più bassa (post. destra) per prima nell’elenco', s['banner'] == 'level' and soft_cm(s) == {'RL': '2,5', 'RR': '7,5'} and [r['name'] for r in s['rows']] == ['Posteriore destra', 'Posteriore sinistra'], (soft_cm(s), [r['name'] for r in s['rows']]))
    simf(page, 0, 0.65); s = st(page)
    check('0° / 0,65° di rollio: le due ruote del lato destro, FR e RR, 2,5 cm', s['banner'] == 'level' and soft_cm(s) == {'FR': '2,5', 'RR': '2,5'} and s['head'] is not None, soft_cm(s))
    check('nessun errore in console', page.errors == [], page.errors)

    # ---------- 2. fuori tolleranza: niente grigio; dentro l'isteresi del verde il grigio resta ----------
    simf(page, 0.66, 0); s0 = st(page)
    check('(prima) di nuovo 0,66°: verde con il grigio', s0['banner'] == 'level' and sorted(s0['softWheels']) == ['RL', 'RR'], (s0['banner'], s0['softWheels']))
    simf(page, 0.8, 0); s = st(page)
    check('0,8° (oltre ±0,7° ma dentro il 25% in più del verde): resta «In piano», e il grigio resta', s['banner'] == 'level' and sorted(s['softWheels']) == ['RL', 'RR'] and s['head'] is not None, (s['banner'], s['softWheels']))
    simf(page, 0.95, 0, 2600); s = st(page)   # V2.1: il messaggio cambia dopo 1 secondo
    check('0,95° (fuori dal verde): V2.1 verde lampeggiante con il consiglio di sempre sulle ruote, niente grigio', s['banner'] == 'lift' and s['neon'] == 'green' and sorted(s['liftWheels']) == ['RL', 'RR'] and s['softWheels'] == [], (s['banner'], s['neon'], s['liftWheels'], s['softWheels']))
    check('...l’elenco è quello normale: nessun titolo grigio, righe piene', s['head'] is None and len(s['rows']) == 2 and not any(r['soft'] for r in s['rows']) and all(r['dashed'] != 'dashed' for r in s['rows']), (s['head'], [(r['soft'], r['dashed']) for r in s['rows']]))
    check('...e il banner non parla di grigio', 'grigio' not in s['sub'] and 'grigio' not in s['big'], s['sub'])
    page.context.close()

    # ---------- 3. isteresi del consiglio (tolleranza ±0,7°): esce entro ±0,5°, rientra solo oltre ±0,625° ----------
    page = new_page(browser)
    seq = []
    for pitch in (0.45, 0.58, 0.45, 0.58, 0.66, 0.58, 0.55, 0.45, 0.58, 0.66):
        simf(page, pitch, 0, 1300); s = st(page); seq.append((pitch, bool(s['softWheels']), s['banner']))
    on = [x[1] for x in seq]
    check('dentro ±0,5° e fino a 0,58° (partendo da dentro): nessun consiglio; a 0,66° compare', on[:5] == [False, False, False, False, True], seq)
    check('...una volta in mostra resta fino a ±0,5° (0,58° e 0,55° lo tengono), esce a 0,45°', on[5:8] == [True, True, False], seq)
    check('...e dopo l’uscita rientra solo oltre ±0,625° (a 0,58° no, a 0,66° sì)', on[8:] == [False, True], seq)
    check('...il camper è sempre «In piano»', all(x[2] == 'level' for x in seq), seq)
    # una misura che balla attorno al bordo non fa lampeggiare il consiglio
    flips = 0; last = None
    simf(page, 0.45, 0, 1300)
    for i in range(10):
        simf(page, 0.58 if i % 2 else 0.66, 0, 700); cur = bool(st(page)['softWheels'])
        if last is not None and cur != last: flips += 1
        last = cur
    check('inclinazione che balla fra 0,58° e 0,66°: il consiglio cambia al massimo una volta (compare e resta)', flips <= 1, flips)
    page.context.close()

    # ---------- 4. quando non c'è nessun consiglio ----------
    page = new_page(browser, settings={'tol': 0.5})
    simf(page, 0.45, 0, 1800); s = st(page)
    check('tolleranza ±0,5° (già bassa): verde, nessun grigio, una riga sola nel banner', s['banner'] == 'level' and s['softWheels'] == [] and s['head'] is None and len(lines(s)) == 1, (s['softWheels'], lines(s)))
    simf(page, 0.3, 0.2); s = st(page)
    check('tolleranza ±0,5°, 0,3° / 0,2°: ancora niente', s['softWheels'] == [] and len(lines(s)) == 1, (s['softWheels'], lines(s)))
    page.context.close()
    page = new_page(browser, settings={'tol': 0.6}, extra={'dv': 1})   # dv: senza, un 0,6° salvato sarebbe il vecchio predefinito e passerebbe a 0,7° (migrazione della V1.3)
    simf(page, 0.56, 0, 1800); s = st(page)
    check('tolleranza ±0,6° (poco sopra 0,5°): 0,56° è verde e il consiglio c’è (RL e RR a 5,0 cm)', s['banner'] == 'level' and soft_cm(s) == {'RL': '5,0', 'RR': '5,0'} and lines(s)[0] == 'Inclinazione entro ±0,6°. Fermati qui.', (soft_cm(s), lines(s)))
    page.context.close()
    page = new_page(browser, settings={'preset': 'fiamma-level-up-premium'})
    simf(page, 0.66, 0, 1800); s = st(page)
    check('Fiamma Level Up Premium (primo gradino 7 cm): a 0,66° nessun gradino porta entro ±0,5°, quindi niente in grigio', s['banner'] == 'level' and s['softWheels'] == [] and s['head'] is None and len(lines(s)) == 1 and all(s['W'][k]['n'] == 'OK' for k in s['W']), (s['softWheels'], lines(s)))
    page.context.close()
    page = new_page(browser, settings={'tol': 2})
    simf(page, 1.9, 1.9, 1800); s = st(page)
    check('tolleranza ±2° con 1,9° / 1,9°: i cunei da 10 cm non bastano per ±0,5°, niente grigio (resta verde)', s['banner'] == 'level' and s['softWheels'] == [] and s['head'] is None and len(lines(s)) == 1, (s['softWheels'], lines(s)))
    simf(page, 1.9, 0.6, 1800); s = st(page)
    check('±2°, 1,9° / 0,6°: invece il consiglio c’è (RL 7,5 e RR 10 cm), il neon resta spento', s['banner'] == 'level' and soft_cm(s) == {'RL': '7,5', 'RR': '10,0'} and s['neon'] == '', (soft_cm(s), s['neon']))
    check('...e dalla tolleranza larga: niente errori', page.errors == [], page.errors)
    page.context.close()

    # ---------- 5. inglese, e cambio di lingua con il consiglio in mostra ----------
    page = new_page(browser, settings={'lang': 'en'})
    simf(page, 0.66, 0, 1800); s = st(page)
    check('inglese: seconda riga «To be even more level (±0.5°): see the grey cm.» e titolo «To be even more level (±0.5°)»', lines(s)[1:] == ['To be even more level (±0.5°): see the grey cm.'] and s['head'] == 'To be even more level (±0.5°)', (lines(s), s['head']))
    check('inglese: i centimetri con il punto (5.0 cm) e le due ruote posteriori', soft_cm(s) == {'RL': '5.0', 'RR': '5.0'} and all(r['cm'] == '5.0' for r in s['rows']), (soft_cm(s), [r['cm'] for r in s['rows']]))
    page.context.close()
    page = new_page(browser)
    simf(page, 0.66, 0, 1800)
    tab(page, 'setup'); page.click('#langSeg button[data-lang="en"]'); page.wait_for_timeout(500); tab(page, 'level'); page.wait_for_timeout(900); s = st(page)
    check('cambiando lingua con il consiglio in mostra: titolo e riga del banner passano all’inglese', s['head'] == 'To be even more level (±0.5°)' and lines(s)[-1] == 'To be even more level (±0.5°): see the grey cm.', (s['head'], lines(s)))
    tab(page, 'setup'); page.click('#langSeg button[data-lang="it"]'); page.wait_for_timeout(500); tab(page, 'level'); page.wait_for_timeout(900); s = st(page)
    check('...e tornando all’italiano si riscrivono in italiano', s['head'] == 'Per stare ancora meglio (±0,5°)' and lines(s)[-1] == 'Per stare ancora meglio (±0,5°): cm in grigio.', (s['head'], lines(s)))
    page.context.close()

    # ---------- 6. tema chiaro ----------
    page = new_page(browser, scheme='light')
    simf(page, 0.66, 0, 1800); s = st(page)
    check('tema chiaro: stesso consiglio (RL e RR 5,0 cm), verde, neon spento', s['banner'] == 'level' and soft_cm(s) == {'RL': '5,0', 'RR': '5,0'} and s['neon'] == '', (soft_cm(s), s['banner']))
    bg = page.evaluate(BG); ctr = page.evaluate(CONTRAST, [s['W']['RL']['fill'], bg])
    check('tema chiaro: il numero grigio si legge sullo sfondo (contrasto ≥ 3, testo grande)', ctr >= 3, (round(ctr, 2), s['W']['RL']['fill'], bg))
    check('tema chiaro: il grigio non è il colore dell’OK', s['W']['RL']['fill'] != s['W']['FL']['fill'], (s['W']['RL']['fill'], s['W']['FL']['fill']))
    page.screenshot(path=f'{ROOT}/ideal_portrait_light.png')
    page.context.close()

    # ---------- 8. i testi stanno nelle ruote, anche i più lunghi ----------
    FIT = """() => { const vb = document.querySelector('#rig').viewBox.baseVal; const out = [];
      for (const k of ['FL', 'FR', 'RL', 'RR']) { const t = document.getElementById('wn-' + k).parentNode, b = t.getBBox(), s = document.getElementById('ws-' + k).parentNode ? null : null;
        if (b.x < vb.x - 0.5 || b.x + b.width > vb.x + vb.width + 0.5) out.push(k + ' ' + Math.round(b.x) + '..' + Math.round(b.x + b.width) + ' di ' + vb.width); }
      return out; }"""
    page = new_page(browser, settings={'preset': 'milenco-quattro-3', 'tol': 2})
    simf(page, 1.9, 1.9, 1800); s = st(page)
    check('Milenco con ±2°, 1,9° / 1,9°: tre ruote in grigio, la più bassa a 17,8 cm', s['banner'] == 'level' and soft_cm(s) == {'FR': '4,0', 'RL': '9,0', 'RR': '17,8'}, soft_cm(s))
    check('...il testo «17,8 cm» sta dentro il disegno del camper', page.evaluate(FIT) == [], page.evaluate(FIT))
    page.screenshot(path=f'{ROOT}/ideal_milenco.png')
    page.context.close()

    # ---------- 9. senza segnale il grigio sparisce ----------
    page = new_page(browser)
    simf(page, 0.66, 0, 1800)
    check('(prima) il consiglio è in mostra', st(page)['softWheels'] != [])
    tab(page, 'setup')
    page.evaluate("() => { const c = document.getElementById('simOn'); c.checked = false; c.dispatchEvent(new Event('change', { bubbles: true })); }")
    page.wait_for_timeout(1800); tab(page, 'level'); page.wait_for_timeout(300); s = st(page)
    check('senza segnale: nessuna ruota grigia, nessun titolo, nessuna riga', s['softWheels'] == [] and s['head'] is None and s['rows'] == [] and s['banner'] == 'wait', (s['softWheels'], s['head'], s['banner']))
    simf(page, 0, 0, 1800); s = st(page)
    check('...e riaccendendo la simulazione in piano il grigio non torna da solo', s['banner'] == 'level' and s['softWheels'] == [] and s['head'] is None, (s['softWheels'], s['head']))
    check('nessun errore in console', page.errors == [], page.errors)
    page.context.close()

    # ---------- 7. orizzontale a schermo fisso: niente scorrimento, niente fuori dal palco, niente sovrapposizioni ----------
    GEOM = """() => {
      const app = document.querySelector('#app'), A = app.getBoundingClientRect();
      const vis = e => { const cs = getComputedStyle(e); return cs.display !== 'none' && cs.visibility !== 'hidden' && e.getClientRects().length > 0; };
      const outside = [];
      document.querySelectorAll('#app *').forEach(e => {
        if (!vis(e)) return;
        if (e.closest('#neon') && e.id !== 'neon') return;
        const r = e.getBoundingClientRect(); if (!r.width && !r.height) return;
        if (r.left < A.left - 1 || r.right > A.right + 1 || r.top < A.top - 1 || r.bottom > A.bottom + 1) outside.push((e.id || e.tagName.toLowerCase()) + ' [' + [r.left, r.top, r.right, r.bottom].map(v => Math.round(v)).join(',') + ']');
      });
      const col = ['#banner', '#mvTxt', '#notice', '#sigBtns', '.readouts', '#ctrlBox'].map(s => document.querySelector(s)).filter(e => e && vis(e)).map(e => [e.id || e.className, e.getBoundingClientRect()]);
      const overlap = [];
      for (let i = 0; i < col.length; i++) for (let j = i + 1; j < col.length; j++) { const a = col[i][1], b = col[j][1];
        if (a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 1 && b.top < a.bottom - 1) overlap.push(col[i][0] + '/' + col[j][0]); }
      const sub = document.querySelector('#subTxt'), big = document.querySelector('#bigTxt');
      return { sw: document.documentElement.scrollWidth, sh: document.documentElement.scrollHeight, vw: innerWidth, vh: innerHeight, outside, overlap,
        bigCut: big.scrollWidth > big.clientWidth + 1, subCut: sub.scrollHeight > sub.clientHeight + 1, subH: sub.clientHeight, cls: document.querySelector('#tab-level').className,
        softOK: [...document.querySelectorAll('.wheel.soft')].every(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.left >= A.left - 1 && r.right <= A.right + 1; }) };
    }"""
    for (w, h) in ((915, 412), (800, 480), (640, 360), (915, 345), (915, 332), (1280, 720)):
        page = new_page(browser, w, h, scheme='dark', settings={'view': 'land'})
        simf(page, 0.66, 0, 1800); g = page.evaluate(GEOM); s = st(page)
        tag = f'orizzontale {w}x{h}'
        check(f'{tag}: con il consiglio grigio nessuno scorrimento', g['sw'] <= g['vw'] and g['sh'] <= g['vh'], (g['sw'], g['sh'], g['vw'], g['vh']))
        check(f'{tag}: niente fuori dal palco e niente sovrapposizioni nella colonna di destra', g['outside'] == [] and g['overlap'] == [], (g['outside'][:3], g['overlap']))
        check(f'{tag}: ruote posteriori in grigio dentro il palco; «In piano» intero', sorted(s['softWheels']) == ['RL', 'RR'] and g['softOK'] and not g['bigCut'], (s['softWheels'], g['softOK'], g['bigCut']))
        check(f'{tag}: la prima riga del banner c’è (la seconda può essere accorciata sugli schermi più bassi)', lines(s)[0] == 'Inclinazione entro ±0,7°. Fermati qui.' and lines(s)[-1] == 'Per stare ancora meglio (±0,5°): cm in grigio.', (lines(s), g['cls'], 'riga tagliata' if g['subCut'] else 'intero'))
        if (w, h) == (915, 412): page.screenshot(path=f'{ROOT}/ideal_land_dark.png')
        check(f'{tag}: nessun errore in console', page.errors == [], page.errors)
        page.context.close()

    browser.close()

check.done()
