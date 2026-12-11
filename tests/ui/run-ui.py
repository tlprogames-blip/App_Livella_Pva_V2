#!/usr/bin/env python3
"""Lancia i test nel browser e stampa un riepilogo. Richiede Python 3, Playwright per Python e Chrome o Chromium.

  python3 tests/ui/run-ui.py                    tutti i test
  python3 tests/ui/run-ui.py ui_test_v7         solo quelli indicati (senza .py)
  CHROME_PATH=/usr/bin/google-chrome python3 tests/ui/run-ui.py     per usare un Chrome preciso

Ogni test apre l'app da release/ (la versione 2.1), muove sensori finti e controlla cosa si vede.
Sono prove su Chrome del computer, non sul telefono. Le schermate vengono salvate in tests/ui/_out/.
"""
import os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
SUITES = [
    ('ui_test2', 'Schermate principali: stati, tolleranza, piani guidati (V2.1), verso del telefono, simulazione'),
    ('ui_test_land', 'Visualizzazione orizzontale a schermo fisso su molte dimensioni di schermo'),
    ('ui_test_ext', 'Sensori esterni Bluetooth con dispositivi finti (dalla V2.1 la scelta USB è nascosta)'),
    ('ui_test_bray', 'Raglio di conferma dopo 4 secondi di bolla verde'),
    ('ui_test_install', 'Pannello «Installa come app» e i suoi controlli'),
    ('ui_test_v7', 'Impostazioni: modelli di cunei, 2 o 3 cunei, un cuneo solo, arrotondamento, copia di sicurezza'),
    ('ui_test_neon', 'Neon a tre colori (V2.1): verde se i cunei portano nella tolleranza, arancione «Piano sconsigliato» se solo entro ±2°, rosso «Non è possibile mettere in piano» senza ruote né cm; soglie, isteresi, discesa verso il piano'),
    ('ui_test_ideal', 'Consiglio in grigio «Per stare ancora meglio (±0,5°)» (V1.6): resta verde ma mostra i cm per scendere sotto ±0,5°; isteresi, nessun consiglio se non si arriva, lingue, temi, orizzontale'),
    ('ui_test_golandscape', 'Icona «schermo intero in orizzontale» nella scheda Livella in verticale'),
    ('ui_test_lang', 'Lingue: italiano e inglese in tutta l’app, verticale e orizzontale'),
    ('ui_test_v13', 'Domande della V1.3: da che parte ruoti il telefono (sinistra/destra, ritorno verso la cabina), salvare la tolleranza (0,7° predefinita)'),
    ('ui_test_share', 'Condivisione («Dillo ad un amico!» in Impostazioni, dalla V1.3.1): menu Condividi, ripiego con copia del link, inglese'),
    ('ui_test_support', 'Pulsante «Ti piace Ciuchino Level?» in Impostazioni (V1.3.2): le due scelte, Dona con PayPal a sinistra e Dillo ad un amico! a destra'),
    ('ui_test_ios', 'Popup dell’asino per iPhone e iPad (V1.3.3): su Android non compare mai; su iPhone e iPad sì, l’app resta ferma sotto, il tocco fa il raglio'),
    ('ui_test_terrain', 'Tolleranza automatica dal terreno (V1.7, Mapbox Tilequery): di serie spenta, interruttore e token, sei terreni da ±0,5° a ±2°, «?» se la risposta è inattesa, nessuna rete, GPS, 15 secondi, tocco sull’icona, lingue, schermi stretti'),
    ('ui_test_theme', 'Tema chiaro o scuro (V1.5): parte scuro anche con il telefono chiaro, si sceglie in Impostazioni e resta salvato; italiano e inglese, ripristino, copia di sicurezza, schermi stretti'),
    ('ui_test_dash', 'Piano da cruscotto (V1.8): telefono in piedi, piano memorizzato, beccheggio e rollio giusti, riapertura, copia di sicurezza, inglese'),
    ('ui_test_drive', 'Sicurezza in viaggio e motore acceso (V1.9) e fumetto di istruzioni (V1.10): GPS finto oltre 10 km/h e sotto 8, quattro immagini, interruttore, permesso negato; vibrazione finta, icona nella cabina, filtro, piano con il motore acceso; silenzio mentre si memorizza'),
    ('pwa_test', 'PWA su un server locale: manifest, icone, service worker, funzionamento senza rete'),
    ('pwa_subpath_test', 'PWA in una sottocartella (come su GitHub Pages)'),
]
want = [a for a in sys.argv[1:] if not a.startswith('-')]
tot_ok = tot_ko = bad = 0
for name, what in SUITES:
    if want and name not in want:
        continue
    t0 = time.time()
    r = subprocess.run([sys.executable, os.path.join(HERE, name + '.py')], capture_output=True, text=True, cwd=HERE)
    lines = r.stdout.splitlines()
    ok = sum(1 for l in lines if l.startswith('OK'))
    ko = sum(1 for l in lines if l.startswith('FAIL'))
    tot_ok += ok; tot_ko += ko
    passed = r.returncode == 0 and ko == 0 and ok > 0
    if not passed:
        bad += 1
    print(('OK     ' if passed else 'FALLITO ') + f'{name:17s}{ok:4d} controlli superati' + (f', {ko} FALLITI' if ko else '') + f'  ({time.time() - t0:.0f} s)  — {what}')
    if not passed:
        for l in lines:
            if l.startswith('FAIL'):
                print('      ' + l[:200])
        if r.returncode != 0 and not ko:
            print('      uscita', r.returncode, (r.stderr or '')[-400:])
print()
print(('FALLITI: %d controlli (%d file di test).' % (tot_ko, bad)) if bad else 'Tutti i %d controlli superati.' % tot_ok)
sys.exit(1 if bad else 0)
