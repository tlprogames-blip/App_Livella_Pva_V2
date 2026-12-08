#!/usr/bin/env python3
"""Prove di rottura del popup dell'asino per iPhone e iPad (V1.3.3), nel browser.

In una COPIA temporanea di release/index.html si rompe l'app in un punto solo e si lancia tests/ui/ui_test_ios.py, che deve FALLIRE.
Ogni rottura dichiara anche quale controllo deve scattare (una parte del suo testo): così si vede che il test fallisce per il motivo giusto,
non per caso. Prima si prova la copia intatta: deve passare tutta, altrimenti le rotture non direbbero niente.
Non modifica niente nel progetto: lavora in una cartella temporanea che poi cancella.

   python3 tests/ui/mutate-ios.py             tutte le rotture (circa 10 minuti)
   python3 tests/ui/mutate-ios.py U1 U5       solo quelle indicate

Il riconoscimento (isAppleMobile) è provato anche, senza browser, da tests/mutation-check.mjs. Qui ci sono le parti che si vedono solo nella pagina:
velo, app ferma, popup che non si chiude, raglio, misure. Non sono prove su un iPhone vero.
Richiede Python 3, Playwright per Python e Chrome o Chromium (CHROME_PATH come per run-ui.py).
"""
import io, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
TEST = 'ui_test_ios.py'

# (sigla, che cosa si rompe, testo originale (UNA sola volta in release/index.html), testo rotto, pezzi del nome del controllo che deve fallire)
MUTS = [
 ('U1', 'il popup compare sempre (isAppleMobile sostituito da «true»)',
  "if (isAppleMobile(navigator.userAgent, navigator.platform, navigator.maxTouchPoints) || location.hash === '#iphone') showIosGate();",
  "if (true || location.hash === '#iphone') showIosGate();", ('Android (Pixel): niente popup', 'Mac (Safari', 'Windows con schermo', 'con un altro «#»')),
 ('U2', 'il popup non compare mai (nessuna chiamata a showIosGate)',
  "|| location.hash === '#iphone') showIosGate();", "|| location.hash === '#iphone') void 0;", ('iPhone: all’avvio compare il popup',)),
 ('U3', 'l’app sotto non è più ferma (inert tolto)',
  "  gate.hidden = false;\n  try { app.inert = true; } catch (e) { /* niente */ }\n", "  gate.hidden = false;\n", ('l’app è ferma',)),
 ('U4', 'l’app sotto resta letta dai lettori di schermo (aria-hidden tolto)',
  "  app.setAttribute('aria-hidden', 'true');\n", "", ('l’app è ferma',)),
 ('U5', 'il popup si chiude toccando lo sfondo',
  "  app.setAttribute('aria-hidden', 'true');\n",
  "  app.setAttribute('aria-hidden', 'true');\n  gate.addEventListener('click', e => { if (e.target === gate) { gate.hidden = true; app.inert = false; app.removeAttribute('aria-hidden'); } });\n",
  ('il popup non si chiude',)),
 ('U6', 'il tocco sull’asino non fa il raglio (gestore collegato all’evento sbagliato)',
  "  btn.addEventListener('click', async () => {\n    btn.classList.remove('hop');", "  btn.addEventListener('contextmenu', async () => {\n    btn.classList.remove('hop');",
  ('toccando l’asino si sente il raglio',)),
 ('U7', 'il raglio non parte: audio non preparato (ensureAudio tolto)',
  "    ensureAudio();\n    if (!actx) return;\n", "    if (!actx) return;\n", ('toccando l’asino si sente il raglio',)),
 ('U8', 'il raglio non parte: playBray() tolto',
  "    playBray();\n  });\n  gate.focus(", "  });\n  gate.focus(", ('toccando l’asino si sente il raglio',)),
 ('U9', 'l’immagine dell’asino non viene assegnata (src mancante)',
  "  $('#iosImg').src = 'data:image/webp;base64,' + DONKEY_B64;\n", "", ('iPhone: all’avvio compare il popup con l’asino',)),
 ('U10', 'il popup finisce dietro la barra delle schede (z-index 1 invece di 60)',
  ".iosgate{position:fixed;inset:0;z-index:60;", ".iosgate{position:fixed;inset:0;z-index:1;", ('non ci si arriva', 'tutte e tre le schede sono coperte')),
 ('U11', 'lo sfondo del popup è opaco (l’app sotto non si vede più)',
  "background:rgba(8,14,11,.6);", "background:rgb(8,14,11);", ('l’app resta visibile sullo sfondo',)),
 ('U12', 'l’asino è troppo piccolo (metà della larghezza)',
  "width:min(100%,560px,calc(", "width:min(50%,560px,calc(", ('l’asino sta tutto nello schermo, centrato',)),
 ('U13', 'l’asino sull’iPad è enorme (limite di 900 px invece di 560)',
  "width:min(100%,560px,calc(", "width:min(100%,900px,calc(", ('iPad: l’asino è grande ma non enorme',)),
 ('U14', 'l’asino in orizzontale esce dallo schermo (limite dell’altezza triplicato)',
  "* 720 / 733))", "* 720 / 733 * 3))", ('iPhone in orizzontale',)),
 ('U15', 'l’iPad moderno non viene riconosciuto (soglia del tocco a 5)',
  "Number(touchPoints) > 1;", "Number(touchPoints) > 5;", ('iPad moderno (nome da Mac',)),
 ('U16', 'un Mac senza schermo a tocco viene fermato (tocco ignorato)',
  "&& Number(touchPoints) > 1;", ";", ('Mac (Safari',)),
 ('U17', '«#iphone» non viene più riconosciuto',
  "|| location.hash === '#iphone'", "|| location.hash === '#iphon'", ('con «#iphone» in fondo all’indirizzo',)),
 ('U18', 'il nome inglese dell’asino per i lettori di schermo è sbagliato',
  "'Donkey with sunglasses", "'Donkey wearing sunglasses", ('inglese: l’etichetta',)),
 ('U19', 'il popup scrive nei dati salvati (una impostazione in più)',
  "  $('#iosImg').src = 'data:image/webp;base64,' + DONKEY_B64;\n",
  "  $('#iosImg').src = 'data:image/webp;base64,' + DONKEY_B64;\n  S.settings.iosGateSeen = true; save();\n", ('il popup non scrive nulla fra i dati salvati',)),
 ('U20', 'dopo il primo tocco l’asino non risponde più',
  "    btn.classList.remove('hop'); void btn.offsetWidth; btn.classList.add('hop');\n",
  "    if (btn.dataset.done) return; btn.dataset.done = '1';\n    btn.classList.remove('hop'); void btn.offsetWidth; btn.classList.add('hop');\n", ('un altro tocco: il raglio riparte',)),
]

def run_in_copy(tmp, key, old, new):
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
    r = subprocess.run([sys.executable, os.path.join(d, 'tests', 'ui', TEST)], capture_output=True, text=True, cwd=os.path.join(d, 'tests', 'ui'), timeout=600)
    lines = r.stdout.splitlines()
    return r.returncode, [l for l in lines if l.startswith('OK')], [l for l in lines if l.startswith('FAIL')], r.stderr

def main():
    only = [a for a in sys.argv[1:] if not a.startswith('-')]
    tmp = tempfile.mkdtemp(prefix='ciuchino-mut-ios-')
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
            code, ok, fails, err = run_in_copy(tmp, key, old, new)
            detected = code != 0 and bool(fails)
            hit = [l for l in fails if any(e in l for e in expect)]
            right = bool(hit)
            if detected and right: good += 1
            print('%s %-3s «%s» (%d OK, %d FAIL)%s' % ('OK   rilevata:' if detected and right else ('FAIL rilevata ma NON per il motivo atteso:' if detected else 'FAIL NON RILEVATA:'), key, what, len(ok), len(fails), ''), flush=True)
            for l in (hit or fails)[:1]: print('        → ' + l[:200], flush=True)
        print()
        print('RISULTATO: %d su %d rotture rilevate, ognuna per il motivo giusto.' % (good, tot))
        sys.exit(0 if good == tot and tot > 0 else 1)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == '__main__':
    main()
