#!/usr/bin/env python3
"""Prove di rottura del tema chiaro o scuro (V1.5), nel browser.

In una COPIA temporanea di release/index.html si rompe l'app in un punto solo e si lancia tests/ui/ui_test_theme.py, che deve FALLIRE.
Ogni rottura dichiara anche quale controllo deve scattare (una parte del suo testo): così si vede che il test fallisce per il motivo giusto,
non per caso. Prima si prova la copia intatta: deve passare tutta, altrimenti le rotture non direbbero niente.
Appena scatta il controllo atteso la prova si ferma (non serve aspettare il resto). Non modifica niente nel progetto: lavora in una cartella
temporanea che poi cancella.

   python3 tests/ui/mutate-theme.py             tutte le rotture (circa 4 minuti e mezzo, misurati su un contenitore con 2 CPU)
   python3 tests/ui/mutate-theme.py T1 T5       solo quelle indicate

La parte delle impostazioni salvate (valori ammessi, tema di serie) è provata anche, senza browser, da tests/mutation-check.mjs. Qui ci sono le parti
che si vedono solo nella pagina: colori, barra del browser, scelta attiva, salvataggio, ripristino, copia di sicurezza, lingue.
Non sono prove su un telefono vero. Richiede Python 3, Playwright per Python e Chrome o Chromium (CHROME_PATH come per run-ui.py).
"""
import io, os, shutil, signal, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
TEST = 'ui_test_theme.py'

# (sigla, che cosa si rompe, testo originale (UNA sola volta in release/index.html), testo rotto, pezzi del nome del controllo che deve fallire)
MUTS = [
 ('T1', 'il tema di serie è di nuovo il chiaro',
  "lang: 'it', theme: 'dark' });", "lang: 'it', theme: 'light' });", ('l’app parte SCURA',)),
 ('T2', 'applyTheme non mette più data-theme sulla pagina',
  "  document.documentElement.dataset.theme = th;\n", "", ('l’app parte SCURA',)),
 ('T3', 'applyTheme non aggiorna il colore della barra del browser (theme-color)',
  "  if (tc) tc.setAttribute('content', THEME_COLOR[th]);\n", "", ('l’app resta chiara', 'un tocco su «Chiaro»')),
 ('T4', 'applyTheme non aggiorna lo schema dei controlli (color-scheme)',
  "  if (cs) cs.setAttribute('content', th);\n", "", ('l’app resta chiara', 'un tocco su «Chiaro»')),
 ('T5', 'il tema torna a seguire quello del telefono',
  "  const th = themeOf(S.settings.theme);\n  document.documentElement.dataset.theme = th;",
  "  const th = matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';\n  document.documentElement.dataset.theme = th;", ('l’app parte SCURA',)),
 ('T6', 'la scelta non viene salvata (save() tolto da setTheme)',
  "  S.settings.theme = th; save(); applyTheme(); renderThemeUI();", "  S.settings.theme = th; applyTheme(); renderThemeUI();", ('dopo la riapertura', 'il salvataggio dice «light»')),
 ('T7', 'un secondo tocco sulla scelta già attiva scrive di nuovo nel salvataggio',
  "if (!THEMES.includes(th) || S.settings.theme === th) return;", "if (!THEMES.includes(th)) return;", ('un secondo tocco sulla scelta già attiva',)),
 ('T8', 'il primo disegno parte sempre scuro (lo script nella testa non fa più niente)',
  "=== 'light') document.documentElement.dataset.theme = 'light';", "=== 'light') void 0;", ('copia SENZA il programma principale',)),
 ('T9', 'lo script nella testa fa chiaro tutto ciò che non è «dark»',
  ".settings.theme === 'light')", ".settings.theme !== 'dark')", ('copia SENZA il programma principale',)),
 ('T10', '«Ripristina impostazioni predefinite» riporta anche il tema allo scuro',
  "S.settings = { ...DEFAULTS, lang: S.settings.lang, theme: S.settings.theme };", "S.settings = { ...DEFAULTS, lang: S.settings.lang };", ('lascia la lingua (inglese) e il tema (chiaro)',)),
 ('T11', 'il ripristino di una copia di sicurezza cambia il tema di questo telefono',
  "S.settings.lang = keepLang; S.settings.theme = keepTheme; }", "S.settings.lang = keepLang; }", ('il tema di questo telefono non cambia',)),
 ('T12', 'cambiando lingua i nomi del tema restano in italiano (le scelte non si ricostruiscono)',
  "['#wedgeSeg', '#viewSeg', '#themeSeg', '#fPreset'].forEach", "['#wedgeSeg', '#viewSeg', '#fPreset'].forEach", ('inglese: titolo «Theme»',)),
 ('T13', 'la scelta attiva è segnata al contrario (aria-checked invertito)',
  "String(b.dataset.th === S.settings.theme)", "String(b.dataset.th !== S.settings.theme)", ('l’app parte SCURA',)),
 ('T14', 'il tema salvato non viene ripulito (themeOf lascia passare tutto)',
  "const themeOf = v => (THEMES.includes(v) ? v : DEFAULTS.theme);", "const themeOf = v => v;", ('tema salvato',)),
 ('T15', 'i colori del tema chiaro cambiano (sfondo di un punto diverso)',
  "--bg:#EDF1EC; --panel:#FAFBF8;", "--bg:#EDF1ED; --panel:#FAFBF8;", ('l’app resta chiara', 'un tocco su «Chiaro»', 'colori della tavolozza')),
 ('T16', 'il pulsante «Chiaro» sceglie lo scuro',
  "b.addEventListener('click', () => setTheme(th));", "b.addEventListener('click', () => setTheme('dark'));", ('l’app resta chiara', 'un tocco su «Chiaro»')),
 ('T17', 'le icone del tema non sono più nascoste ai lettori di schermo',
  "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\">' + body + '</svg>';\n}\n// Mette il tema scelto", "<svg viewBox=\"0 0 24 24\">' + body + '</svg>';\n}\n// Mette il tema scelto", ('pulsanti veri',)),
 ('T18', 'il testo del tema scuro diventa troppo scuro (poco contrasto)',
  "--ink:#E6EEE8; --ink-2:#9BAEA2", "--ink:#46564C; --ink-2:#9BAEA2", ('l’app parte SCURA',)),
 ('T19', 'lo script nella testa dà errore quando non c’è niente di salvato (niente try/catch)',
  "catch (e) { /* niente di salvato: resta lo scuro */ }", "catch (e) { throw e; }", ('nessun errore in console',)),
 ('T20', 'le impostazioni salvate non riportano più il tema (sanitizeSettings lo azzera)',
  "    s.theme = themeOf(o.theme);\n", "    s.theme = DEFAULTS.theme;\n", ('dopo la riapertura',)),
]

def run_in_copy(tmp, key, old, new, expect=()):
    """Prova la copia (rotta se old non è None). Si ferma appena scatta uno dei controlli attesi. Ritorna (uscita, OK, FAIL, resto dell'output)."""
    d = os.path.join(tmp, 'w')
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(os.path.join(d, 'release'))
    shutil.copytree(os.path.join(REPO, 'tests', 'ui'), os.path.join(d, 'tests', 'ui'), ignore=shutil.ignore_patterns('_out', '__pycache__'))
    for f in os.listdir(os.path.join(REPO, 'release')):
        shutil.copy(os.path.join(REPO, 'release', f), os.path.join(d, 'release', f))
    p = os.path.join(d, 'release', 'index.html')
    if old is not None:
        s = io.open(p, encoding='utf-8', newline='').read()
        n = s.count(old)
        if n != 1:
            print('ROTTURA %s: il testo da rompere compare %d volte (deve essere una sola): non applicabile' % (key, n)); sys.exit(2)
        io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
    proc = subprocess.Popen([sys.executable, os.path.join(d, 'tests', 'ui', TEST)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                            cwd=os.path.join(d, 'tests', 'ui'), start_new_session=True)
    ok, fails, rest, stopped = [], [], [], False
    try:
        for line in proc.stdout:
            line = line.rstrip('\n')
            if line.startswith('OK'): ok.append(line)
            elif line.startswith('FAIL'):
                fails.append(line)
                if expect and any(e in line for e in expect): stopped = True; break
            else: rest.append(line)
    finally:
        if stopped or proc.poll() is None:
            try: os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
            except Exception: pass
        proc.wait()
    return (1 if stopped else proc.returncode), ok, fails, '\n'.join(rest)

def main():
    only = [a for a in sys.argv[1:] if not a.startswith('-')]
    tmp = tempfile.mkdtemp(prefix='ciuchino-mut-tema-')
    try:
        code, ok, fails, err = run_in_copy(tmp, 'base', None, None)
        if code != 0 or fails or not ok:
            print('FAIL prova di partenza: senza rotture il test non passa (%d OK, %d FAIL): le rotture non direbbero niente.' % (len(ok), len(fails)))
            for l in fails[:5]: print('      ' + l[:190])
            print(err[-400:]); sys.exit(1)
        print('OK   prova di partenza: senza rotture %s passa (%d controlli)' % (TEST, len(ok)), flush=True)
        good = tot = 0
        for key, what, old, new, expect in MUTS:
            if only and key not in only: continue
            tot += 1
            code, ok, fails, err = run_in_copy(tmp, key, old, new, expect)
            detected = code != 0 and bool(fails)
            hit = [l for l in fails if any(e in l for e in expect)]
            right = bool(hit)
            if detected and right: good += 1
            print('%s %-3s «%s» (%d OK, %d FAIL)' % ('OK   rilevata:' if detected and right else ('FAIL rilevata ma NON per il motivo atteso:' if detected else 'FAIL NON RILEVATA:'), key, what, len(ok), len(fails)), flush=True)
            for l in (hit or fails)[:1]: print('        → ' + l[:200], flush=True)
            if not detected and err: print('        ' + err[-300:].replace('\n', ' ⏎ '), flush=True)
        print()
        print('RISULTATO: %d su %d rotture rilevate, ognuna per il motivo giusto.' % (good, tot))
        sys.exit(0 if good == tot and tot > 0 else 1)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == '__main__':
    main()
