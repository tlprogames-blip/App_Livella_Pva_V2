"""Funzioni comuni per i test dell'interfaccia (v7)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import *
import json, math, sys
ROOT = UI_OUT
URL = 'file://' + os.path.join(REL_DIR, 'index.html')
LS = 'camper-in-piano.v1'
PLANE = {'id': 'p1', 'name': 'Prova', 'orient': 'front', 'ref': [0.0122, -0.0070, 1], 'savedAt': 1700000000000, 'sim': True, 'src': 'phone', 'dev': ''}

class Checker:
    def __init__(self): self.fails = []
    def __call__(self, name, cond, extra=''):
        print(('OK   ' if cond else 'FAIL ') + name + (('  ' + str(extra).replace('\n', ' ⏎ ')) if extra != '' else ''))
        if not cond: self.fails.append(name)
    def done(self):
        print(); print('TUTTO OK' if not self.fails else ('FALLITE: ' + '; '.join(self.fails)))
        sys.exit(0 if not self.fails else 1)

def new_page(browser, w=412, h=915, settings=None, scheme='light', planes=True, extra=None, url=None):
    ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='it-IT', color_scheme=scheme)
    ctx.add_init_script(theme_script(scheme))
    page = ctx.new_page()
    page.errors = []
    page.on('pageerror', lambda e: page.errors.append('PAGEERROR ' + str(e)))
    page.on('console', lambda m: page.errors.append(m.text) if m.type == 'error' and 'favicon' not in m.text else None)
    page.goto(url or URL)
    state = {'settings': dict(settings or {}), 'planes': [PLANE] if planes else [], 'planeId': 'p1' if planes else None, 'orient': 'front'}
    state.update(extra or {})
    page.evaluate("(s) => localStorage.setItem('%s', s)" % LS, json.dumps(state))
    page.reload(); page.wait_for_timeout(500)
    return page

def sim(page, p, r, wait=1300):
    page.evaluate("""([p, r]) => {
      const c = document.querySelector('#simOn');
      if (!c.checked) { c.checked = true; c.dispatchEvent(new Event('change')); }
      const set = (id, v) => { const e = document.querySelector(id); e.value = v; e.dispatchEvent(new Event('input')); };
      set('#simP', p); set('#simR', r); }""", [p, r])
    page.wait_for_timeout(wait)

ROWS = """() => [...document.querySelectorAll('#lifts .lift')].map(r => [r.querySelector('.lt b').textContent, r.querySelector('.lt span').textContent, r.querySelector('.lv').childNodes[0].textContent])"""
def rows(page): return {n: (cm, sub) for n, sub, cm in page.evaluate(ROWS)}
def cms(page): return {n: float(cm.replace(',', '.')) for n, (cm, _) in rows(page).items()}
def stored(page): return json.loads(page.evaluate("localStorage.getItem('%s')" % LS))
def settings(page): return stored(page)['settings']
def tab(page, name): page.click(f'.tabbar button[data-tab="{name}"]')
def visible_text(page):
    return page.evaluate("() => [...document.body.children].filter(e => e.tagName !== 'SCRIPT' && e.tagName !== 'STYLE').map(e => e.textContent).join(' ')")
def notice(page): return page.text_content('#notice') if page.is_visible('#notice') else ''
d = lambda x: math.sin(math.radians(x))

# V1.3: domande in una finestra al centro (#dlg). I test che entrano in orizzontale devono rispondere a «da che parte ruoti il telefono?»
def dlg_open(page): return page.is_visible('#dlg')
def dlg_answer(page, value, wait=900, tap=True):
    """Tocca il pulsante della domanda aperta con quel valore ('left', 'right', 'cancel', 'yes', 'no') e aspetta."""
    page.wait_for_selector('#dlg:not([hidden])', timeout=4000)
    (page.tap if tap else page.click)(f'#dlgBtns button[data-v="{value}"]')
    page.wait_for_timeout(wait)
def ask_land(page, side='right', wait=900, tap=True):
    """Risponde alla domanda dell'orizzontale a schermo intero (side = 'left' | 'right' | 'cancel')."""
    dlg_answer(page, side, wait, tap)
